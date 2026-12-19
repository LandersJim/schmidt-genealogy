#!/usr/bin/env python3
"""Pass two: find family members named in the text of each image (OCR).

usage: python3 -I index_people.py <converted_dir> <family.json>
reads  <converted>/data/docs.json, <converted>/ocr/<doc>/<name>.txt
writes <converted>/data/ocr-mentions.json   file -> list of mentions

A mention is a surname (fuzzy, to survive OCR noise) with the person's given name,
nickname, initials or "Mrs. <husband's given name>" right before it, or
"SURNAME, Given" right after (yearbook lists). Only people alive around the item's
year are accepted (born <= year <= died + 3); "the late X" is accepted after death.
level: named      = one family member fits
       ambiguous  = two or more family members fit the same words (e.g. father and son)
"""
import json
import os
import re
import sys
from collections import defaultdict

from rapidfuzz import fuzz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from caption_fixes import CAPTION_FIXES  # noqa: E402

OUT, FAMILY = sys.argv[1], sys.argv[2]

GIVEN_VARIANTS = {
    'william': ['bill', 'billie', 'billy', 'will', 'wm', 'willie', 'wilhelm'],
    'thomas': ['tom', 'thos', 'tommy'], 'john': ['jack', 'johann', 'jno'],
    'robert': ['bob', 'bobby'], 'richard': ['dick'], 'margaret': ['peg', 'peggy', 'margarette'],
    'elizabeth': ['betty', 'lizette', 'lisette', 'eliza', 'elisabeth', 'liz'],
    'frances': ['fannie', 'fanny', 'francisca'], 'francisca': ['fannie', 'frances', 'fanny'],
    'lawrence': ['larry'], 'edward': ['ed', 'eddie'], 'joseph': ['joe'], 'charles': ['charlie', 'chas'],
    'donald': ['don'], 'eugene': ['gene'], 'james': ['jim', 'jas'], 'catherine': ['kate', 'katherine'],
    'gerhardt': ['gerhard'], 'gerhard': ['gerhardt'], 'mary': ['mae', 'marie'], 'marie': ['maria', 'mary'],
    'henry': ['heinrich'], 'theodore': ['ted', 'theo'], 'euphronia': ['rose'],
}
STOP_GIVEN = {'mrs', 'mr', 'miss', 'rev', 'dr', 'the', 'and', 'of', 'sr', 'jr', 'baby', 'mother', 'sister', 'father'}


def norm(w):
    return re.sub(r"[^a-z]", '', w.lower())


def year_of(caption):
    ys = [int(y) for y in re.findall(r'\b(1[789]\d\d|20[0-2]\d)\b', caption or '')]
    return min(ys) if ys else None


def yr(d):
    m = re.match(r'(\d{4})', (d or {}).get('date') or '') if isinstance(d, dict) else None
    return int(m.group(1)) if m else None


fam = json.load(open(FAMILY))
people = {p['id']: p for p in fam['people']}

# --- name keys per person
persons = []
for p in fam['people']:
    n = p['name']
    given = norm(n.get('given') or '')
    if not given or given in STOP_GIVEN:
        given = ''
    middle = norm((n.get('middle') or '').split()[0]) if n.get('middle') else ''
    surnames = {norm(s) for s in [n.get('birth_surname'), n.get('married_surname')] if s}
    for aka in p.get('also_known_as') or []:
        parts = aka.split()
        if len(parts) >= 2 and norm(parts[-1]) and parts[-1][0].isupper():
            surnames.add(norm(parts[-1]))
    surnames = {s for s in surnames if len(s) >= 4}
    givens = {given} if given else set()
    givens |= set(GIVEN_VARIANTS.get(given, []))
    for nk in (p.get('nicknames') or []) + (p.get('also_known_as') or []):
        w = norm(nk.split()[0])
        if len(w) >= 3 and w not in STOP_GIVEN and w not in ('papa', 'dad', 'mom', 'grandma', 'grandpa'):
            givens.add(w)
    initials = (given[:1] + middle[:1]) if given else ''
    husbands = []
    if p.get('sex') == 'F':
        for s in p.get('spouses') or []:
            h = people.get(s['id'])
            if h:
                hg = norm(h['name'].get('given') or '')
                hm = norm((h['name'].get('middle') or ' ').split()[0]) if h['name'].get('middle') else ''
                husbands.append((hg, set([hg] + GIVEN_VARIANTS.get(hg, [])), hg[:1] + hm[:1], norm(h['name'].get('birth_surname') or '')))
    suffix = (n.get('suffix') or '').lower().strip('.')
    marr = [int(sp['married'][:4]) for sp in (p.get('spouses') or []) if sp.get('married')]
    persons.append(dict(id=p['id'], givens=givens, given=given, middle=middle, initials=initials, surnames=surnames,
                        husbands=husbands, born=yr(p.get('birth')), died=yr(p.get('death')), suffix=suffix,
                        married=min(marr) if marr else None, birth_surname=norm(n.get('birth_surname') or ''),
                        sex=p.get('sex'), clergy=(n.get('prefix') or '').strip('.').lower() in ('fr', 'rev', 'mother'),
                        display=n.get('display') or n.get('full')))
# undated people: earliest possible birth = a parent's birth + 15 (parents of parents if needed)
def est_born(pid, depth=0):
    p = people.get(pid)
    if not p or depth > 3:
        return None
    b = yr(p.get('birth'))
    if b:
        return b
    ps = [est_born(x['id'], depth + 1) for x in p.get('parents') or []]
    ps = [x for x in ps if x]
    return max(ps) + 15 if ps else None


for q in persons:
    if not q['born']:
        q['earliest'] = est_born(q['id'])
by_surname = defaultdict(list)
for q in persons:
    for s in q['surnames']:
        by_surname[s].append(q)
ALL_SURNAMES = list(by_surname)


def clean_text(t):
    t = t.replace('\u2019', "'").replace('\u2018', "'").replace('`', "'")
    t = re.sub(r"(\w)-\s*\n\s*(\w)", r'\1\2', t)          # rejoin hyphenated line breaks
    t = re.sub(r"\bO'?\s*-\s*(Shaugh)", r"O'\1", t)          # O'- Shaughnessy
    t = re.sub(r"\bO\s+'?(Shaugh)", r"O'\1", t)
    return re.sub(r'\s+', ' ', t)


def tokens(t):
    return [(m.group(0), m.start()) for m in re.finditer(r"[A-Za-z][A-Za-z'\u2019]*\.?", t)]


def surname_hit(tok):
    w = norm(tok)
    if len(w) < 4:
        return []
    out = []
    for s in ALL_SURNAMES:
        if w == s:
            out.append(s)
        elif len(s) >= 6 and abs(len(w) - len(s)) <= 2 and fuzz.ratio(w, s) >= 84:
            out.append(s)
        elif len(s) == 5 and len(w) == 5 and fuzz.ratio(w, s) >= 80:
            out.append(s)
    return out


def given_match(w, q):
    if not w or len(w) < 3:
        return False
    for g in q['givens']:
        if w == g or (len(g) >= 4 and len(w) >= 4 and fuzz.ratio(w, g) >= 85):
            return True
    return False


def alive(q, year, late):
    if year is None:
        return True
    if q['born'] and year < q['born']:
        return False
    if not q['born'] and q.get('earliest') and year < q['earliest']:
        return False
    if q['died'] and year > q['died'] + 3 and not late:
        return False
    return True


CLERGY_WORDS = {'rev', 'father', 'fr', 'sj', 'reverend', 'mother', 'sister', 'msgr', 'monsignor', 'pastor'}


def fits_context(q, s, year, before, after, mrs):
    """Rules that drop a candidate outright."""
    if mrs and q['sex'] != 'F':
        return False
    if 'miss' in before[-3:] and (q['sex'] != 'F' or (q['married'] and year and year > q['married'])):
        return False
    # a married surname is only used after the wedding
    if s != q['birth_surname'] and year:
        if q['married'] and year < q['married']:
            return False
        if not q['married'] and q['born'] and year < q['born'] + 16:
            return False
    # "Miss Celeste" after Mother Celeste took vows is the younger Celeste
    if q['clergy'] and 'miss' in before[-3:] and q['born'] and year and year > q['born'] + 30:
        return False
    return True


def prefer(cands, year, before, after):
    """When several people fit the same words, use context to pick one."""
    if len(cands) < 2:
        return cands
    nxt = after[0] if after else ''
    if nxt in ('jr', 'sr', 'ii', 'iii'):   # Jr./Sr./II right after the name
        narrowed = {k: v for k, v in cands.items()
                    if v[1]['suffix'] == nxt or (nxt == 'sr' and not v[1]['suffix'])
                    or (nxt == 'jr' and v[1]['suffix'] == 'ii')}
        if narrowed:
            cands = {k: (v[0] + f' + "{nxt}"', v[1], v[2]) for k, v in narrowed.items()}
            if len(cands) == 1:
                return cands
    ctx = set(before[-3:]) | set(after[:2])
    clergy = {k: v for k, v in cands.items() if v[1]['clergy']}
    if ctx & CLERGY_WORDS and clergy:
        return {k: (v[0] + ' + title (Rev./Fr./Mother)', v[1], v[2]) for k, v in clergy.items()}
    if clergy and not ctx & CLERGY_WORDS and len(clergy) < len(cands):
        lay = {k: v for k, v in cands.items() if not v[1]['clergy']}
        if year and all(v[1]['born'] and year > v[1]['born'] + 25 for v in clergy.values()):
            cands = lay  # adult clergy are almost always printed with their title
    if year:
        adults = {k: v for k, v in cands.items() if v[1]['born'] and year - v[1]['born'] >= 18}
        minors = {k: v for k, v in cands.items() if v[1]['born'] and year - v[1]['born'] < 18}
        undated = {k: v for k, v in cands.items() if not v[1]['born']}
        if adults and minors and not undated:
            cands = {k: (v[0] + ' (only adult of that name then)', v[1], v[2]) for k, v in adults.items()}
    return cands


def find(text, year):
    toks = tokens(text)
    found = []
    for i, (tok, pos) in enumerate(toks):
        hits = surname_hit(tok)
        if not hits:
            continue
        before = [norm(t) for t, _ in toks[max(0, i - 4):i]]
        raw_before = [t for t, _ in toks[max(0, i - 4):i]]
        after = [norm(t) for t, _ in toks[i + 1:i + 4]]
        late = 'late' in before
        mrs = any(b in ('mrs',) for b in before[-4:])
        cands, dead = {}, {}
        for s in hits:
            for q in by_surname[s]:
                why = None
                near = before[-3:]
                key = 'x'
                # "Mrs. John Smith" is the wife, but "Mrs. Cecilia Tobin" is Cecilia herself
                gm = [j for j, b in enumerate(near) if given_match(b, q)] if (not mrs or q['sex'] == 'F') else []
                if gm:
                    why = 'given name'
                    key = f'g{gm[-1]}'
                elif q['initials'] and len(q['initials']) == 2:
                    inits = ''.join(norm(t)[:1] for t in raw_before[-2:] if len(norm(t)) == 1)
                    if inits == q['initials'] and len(raw_before) >= 2 and all(len(norm(t)) == 1 for t in raw_before[-2:]):
                        why = 'initials'
                if why is None and q['given'] and after and given_match(after[0], q) and toks[i][0].isupper():
                    why = 'SURNAME, Given'
                if why is None and mrs:
                    for hg, hgs, hinit, hsur in q['husbands']:
                        if s != hsur and s not in q['surnames']:
                            continue
                        if any(b in hgs for b in before[-3:]) or (hinit and len(hinit) == 2 and
                                                                 ''.join(b[:1] for b in before[-2:] if len(b) == 1) == hinit):
                            why = "Mrs. + husband's name"
                            break
                if why and fits_context(q, s, year, before, after, mrs):
                    if alive(q, year, late):
                        cands[q['id']] = (why, q, key)
                    else:
                        dead[q['id']] = (why + ' (but died before this date)', q, key)
        if cands and dead and all(not v[1]['born'] and not v[1]['died'] for v in cands.values()):
            cands.update(dead)   # only undated people are left: keep the dead one in play too
        if not cands:
            continue
        groups = defaultdict(dict)   # "Victor and Eugene O'Shaughnessy": one group per given-name word
        for k, v in cands.items():
            groups[v[2]][k] = v
        for g in groups.values():
            g = prefer(g, year, before, after)
            found.append(dict(cands={k: v[0] for k, v in g.items()},
                              snippet=text[max(0, pos - 60):pos + 60].strip()))
    return found



docs = json.load(open(os.path.join(OUT, 'data', 'docs.json')))
seen = set()
result = {}
for doc in docs:
    for b in doc['blocks']:
        if b['type'] != 'img' or b['file'] in seen:
            continue
        seen.add(b['file'])
        rel = b['file'][len('images/'):].rsplit('.', 1)[0] + '.txt'
        path = os.path.join(OUT, 'ocr', rel)
        if not os.path.exists(path):
            continue
        cap = CAPTION_FIXES.get((doc['slug'], b['n']), (b['caption'],))[0]
        year = year_of(cap)
        text = clean_text(open(path, encoding='utf-8', errors='replace').read())
        per = {}
        for m in find(text, year):
            level = 'named' if len(m['cands']) == 1 else 'ambiguous'
            for pid, why in m['cands'].items():
                cur = per.get(pid)
                if cur is None or (cur['level'] == 'ambiguous' and level == 'named'):
                    per[pid] = dict(id=pid, level=level, why=why, snippet=m['snippet'],
                                    others=sorted(set(m['cands']) - {pid}))
        if per:
            result[b['file']] = sorted(per.values(), key=lambda x: (x['level'] != 'named', x['id']))

with open(os.path.join(OUT, 'data', 'ocr-mentions.json'), 'w') as fh:
    json.dump(result, fh, indent=1, ensure_ascii=False)
n_named = sum(1 for v in result.values() for m in v if m['level'] == 'named')
n_amb = sum(1 for v in result.values() for m in v if m['level'] == 'ambiguous')
print(f'{len(result)} images name someone; {n_named} named mentions, {n_amb} ambiguous')
