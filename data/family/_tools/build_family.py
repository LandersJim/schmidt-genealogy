"""Build family.json from the converted person pages plus family_curated.py.

Usage: python3 -I build_family.py <converted-dir> <out-dir>
"""
import json, re, sys, os, glob, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import family_curated as C

CONV, OUT = sys.argv[1], sys.argv[2]
PEOPLE_DIR = os.path.join(CONV, 'people')
CENSUS_YEARS = {str(y) for y in range(1790, 1960, 10)}


def parse_page(path):
    t = open(path, encoding='utf-8').read()
    _, fm, body = t.split('---', 2)
    meta = {}
    for k in ('id', 'name', 'nickname', 'family', 'source'):
        m = re.search(r'^%s: (.*)$' % k, fm, re.M)
        if m:
            v = m.group(1).strip()
            meta[k] = json.loads(v) if v.startswith('"') else v
    meta['images'] = [dict(file=f, link=l) for f, l in
                      re.findall(r'- file: (\S+)\n\s+link: (\w+)', fm)]
    rows = []
    if '## Timeline' in body:
        sec = body.split('## Timeline', 1)[1].split('\n## ', 1)[0]
        for line in sec.split('\n'):
            if not line.startswith('| ') or line.startswith('| Date') or line.startswith('|---'):
                continue
            c = [x.strip().replace('\\|', '|') for x in line.strip()[1:-1].split(' | ')]
            if len(c) < 5:
                c += [''] * (5 - len(c))
            date, written, age, event, source = c[:5]
            approx = date.endswith('~')
            date = date.rstrip(' ~').strip()
            rows.append(dict(date=date, approx=approx, as_written=written, age=age, event=event, source=source))
    notes = {}
    if '## Other notes from the tab' in body:
        sec = body.split('## Other notes from the tab', 1)[1].split('\n## ', 1)[0]
        cur = None
        for line in sec.split('\n'):
            m = re.match(r'\*\*(.+?)\*\*', line.strip())
            if m:
                cur = m.group(1).strip()
                notes[cur] = []
            elif line.strip().startswith('- ') and cur:
                item = line.strip()[2:]
                if item.lower() in ('residences', 'office'):  # bare sub-heading inside a list
                    cur = item.capitalize()
                    notes.setdefault(cur, [])
                    continue
                notes[cur].append(item)
    caps = {}
    for m in re.finditer(r'`(images/[^`]+)` \| (.*?) \| (.*?) \| (\w+) \|', body):
        caps[m.group(1)] = dict(caption=m.group(2), source_doc=m.group(3))
    for im in meta['images']:
        im.update(caps.get(im['file'], {}))
    return meta, rows, notes


def ev(date, approx=False, place=None, source=None, text=None, guess=None):
    d = {}
    if date and date != '?':
        d['date'] = date
    if approx:
        d['approx'] = True
    for k, v in (('place', place), ('source', source), ('text', text), ('guess', guess)):
        if v:
            d[k] = v
    return d


BIRTH = re.compile(r'^(born|birth)\b(?!\s+of\b)', re.I)
DEATH = re.compile(r'^(died|dies\b|death\b(?!\s+of\b))', re.I)
FUNERAL = re.compile(r'^funeral', re.I)
BURIAL = re.compile(r'^(burial|buried)', re.I)
SCHOOL = re.compile(r"(school|college|academy|\bHS\b|\bXU\b|universit|seminary|novitiate|graduat)", re.I)
LIFE_EVENT = re.compile(r'marri|emigr|immigr|born|birth|naturali', re.I)


def after_colon(e):
    e = re.sub(r'^(funeral( mass)?|burial|buried)\s*(mass)?\s*(at|in|-|:)?\s*', '', e, flags=re.I).strip(' :-')
    return e or None


def auto_extract(rows):
    out = dict(birth=None, death=None, funeral=None, burial=None, census=[], schools=[], marriages=[])
    for r in rows:
        e = r['event']
        if not out['birth'] and (BIRTH.match(e) or r['age'] == 'Birth'):
            out['birth'] = ev(r['date'], r['approx'], source=r['source'] or None, text=e)
        elif not out['death'] and DEATH.match(e):
            out['death'] = ev(r['date'], r['approx'], source=r['source'] or None, text=e)
        elif not out['funeral'] and FUNERAL.match(e):
            out['funeral'] = dict(place=after_colon(e), source=r['source'] or None)
        elif not out['burial'] and BURIAL.match(e):
            out['burial'] = dict(place=after_colon(e), source=r['source'] or None)
        if 'census' in r['source'].lower() and r['date'][:4] in CENSUS_YEARS and len(r['date']) == 4 \
                and not LIFE_EVENT.search(e):
            parts = [x.strip() for x in e.split(';')] if e else []
            address = None
            if parts and re.search(r'\b(st|street|ave|avenue|road|rd|place|pl|ward|apt|apartment|lane|dr|park|convent|college|university|novitiate)\b\.?',
                                   parts[0], re.I):
                address = re.sub(r'^(living|boarding|renting)\s+(on|at|in)\s+', '', parts[0], flags=re.I)
                address = re.split(r',\s*(occupation|owns|living|in school|at school)', address)[0].strip()
            c = dict(year=int(r['date'][:4]), age=r['age'] or None, address=address, text=e or None, source=r['source'])
            out['census'].append({k: v for k, v in c.items() if v is not None})
        if SCHOOL.search(e) and not LIFE_EVENT.search(e) and 'census' not in r['source'].lower():
            out['schools'].append({k: v for k, v in dict(date=r['date'] or None, approx=r['approx'] or None, text=e,
                                                         source=r['source'] or None).items() if v})
    for k in ('funeral', 'burial'):
        if out[k]:
            out[k] = {a: b for a, b in out[k].items() if b}
    return out


def residences(notes):
    res = []
    for key, items in notes.items():
        if key.lower() not in ('residences', 'residence', 'adresses', 'addresses', 'address', 'home', 'office'):
            continue
        for it in items:
            parts = [x.strip() for x in it.split(' · ')]
            if re.match(r'^\d{4}', parts[0]) and len(parts) > 1:
                when, addr, rest = parts[0], parts[1], parts[2:]
            elif re.match(r'^\d{4}$', parts[0]):
                continue  # year with no address
            else:
                when, addr, rest = None, parts[0], parts[1:]
            if addr.startswith('http'):
                continue
            r = dict(when=when, address=addr, kind='office' if key.lower() == 'office' else None)
            if rest:
                r['source'] = '; '.join(rest)
            res.append({k: v for k, v in r.items() if v})
    return res


# ---------------------------------------------------------------- load pages
pages = {}
for f in sorted(glob.glob(os.path.join(PEOPLE_DIR, '*.md'))):
    meta, rows, notes = parse_page(f)
    pages[meta['id']] = (meta, rows, notes)

# ---------------------------------------------------------------- people
people = {}
problems = []  # automatic checks
for pid, cur in C.P.items():
    page_ids = [pid] + [a for a, t in C.ALIAS_PAGES.items() if t == pid]
    page_ids = [x for x in page_ids if x in pages]
    full_given = cur['given'] + (' ' + cur['middle'] if cur.get('middle') else '')
    surname_now = cur.get('married') or cur['surname']
    full = ' '.join(x for x in [cur.get('prefix'), full_given,
                                (cur['surname'] if cur.get('married') and cur['surname'] != '(unknown)' else None),
                                surname_now] if x)
    if cur.get('suffix'):
        full += (', ' if cur['suffix'] in ('SJ', 'SDP', 'MD') else ' ') + cur['suffix']
    display = ' '.join(x for x in [cur.get('prefix'), cur.get('call') or cur['given'], surname_now] if x)
    if cur.get('suffix') in ('II', 'III', 'Jr.', 'I'):
        display += ' ' + cur['suffix']
    person = dict(id=pid, name=dict(full=full, display=display, given=cur['given'], middle=cur.get('middle'),
                                    birth_surname=cur['surname'], married_surname=cur.get('married'),
                                    prefix=cur.get('prefix'), suffix=cur.get('suffix')),
                  nicknames=cur.get('nick', []), also_known_as=cur.get('aka', []), sex=cur.get('sex'))
    person['name'] = {k: v for k, v in person['name'].items() if v}
    if page_ids:
        meta, rows, notes = pages[page_ids[0]]
        a = auto_extract(rows)
        person['family'] = meta.get('family')
        person['page'] = 'people/%s.md' % page_ids[0]
        if len(page_ids) > 1:
            person['other_pages'] = ['people/%s.md' % x for x in page_ids[1:]]
        person['source_tab'] = meta.get('source')
        person['timeline_rows'] = len(rows)
        imgs = []
        for x in page_ids:
            imgs += pages[x][0]['images']
        person['images'] = imgs
        birth, death = a['birth'] or {}, a['death'] or {}
        for x in page_ids[1:]:
            b2 = auto_extract(pages[x][1])
            if not birth and b2['birth']:
                birth = b2['birth']
        person['residences'] = residences(notes)
        person['census'] = a['census']
        person['schools'] = a['schools']
        if a['funeral']:
            person['funeral'] = a['funeral']
        if a['burial']:
            person['burial'] = a['burial']
    else:
        birth, death = {}, {}
        person['page'] = None
        person['images'] = []
    # curated overrides
    for key, auto in (('born', birth), ('died', death)):
        c = cur.get(key) or {}
        merged = dict(auto)
        if c.get('date') and auto.get('date') and c['date'] != auto['date']:
            merged['page_says'] = auto['date']
        merged.update(c)
        if 'date' in c and not c.get('approx'):
            merged.pop('approx', None)
        person['birth' if key == 'born' else 'death'] = {k: v for k, v in merged.items() if v not in (None, '')} or None
    if person['death'] is None and person['birth'] and person['birth'].get('date', '9999') < '1900' and pid in pages:
        problems.append((pid, 'gap', 'No death date recorded'))
    if cur.get('note'):
        person['note'] = cur['note']
    if cur.get('guess'):
        person['guess'] = cur['guess']
    if cur.get('religious'):
        person['religious_life'] = cur['religious']
    person['stub'] = not page_ids
    people[pid] = person

# date decisions (Jim, 2026-12-22): best-supported date wins; tree = relationships
for pid, fx in getattr(C, 'DATES', {}).items():
    for key, out_key in (('born', 'birth'), ('died', 'death')):
        new = fx.get(key)
        if not new:
            continue
        cur = dict(people[pid].get(out_key) or {})
        before = cur.get('date')
        for k in ('approx', 'guess'):
            cur.pop(k, None)
        if 'source' in new:
            cur.pop('source', None)
        cur.update({k: v for k, v in new.items() if k != 'others'})
        r = getattr(C, 'DATE_REFS', {}).get((pid, key))
        if r:
            cur['refs'] = list(r)
        others = [dict(date=d, source=src) for d, src in new.get('others', [])]
        if before and cur.get('date') and before != cur['date'] and not cur['date'].startswith(before) \
                and not any(o['date'] == before for o in others):
            others.append(dict(date=before, source='previous value'))
        if cur.get('page_says') and (cur.get('page_says') == cur.get('date') or any(o['date'] == cur.get('page_says') for o in others)):
            cur.pop('page_says', None)
        if others:
            cur['others'] = others
        people[pid][out_key] = cur
for (pid, key), fx in getattr(C, 'PLACE_FIX', {}).items():
    out_key = 'birth' if key == 'born' else 'death'
    cur = dict(people[pid].get(out_key) or {})
    if cur.get('place') and cur['place'] != fx['place']:
        cur['place_was'] = cur['place']
    cur.pop('place_id', None)
    refs = cur.get('refs', []) + list(fx.get('refs', []))
    cur.update({k: v for k, v in fx.items() if k != 'refs'})
    if refs:
        cur['refs'] = refs
    people[pid][out_key] = cur
for pid, b in list(getattr(C, 'BURIALS', {}).items()) + [(k, dict(v, _kind='funeral')) for k, v in getattr(C, 'FUNERALS', {}).items()]:
    kind = b.pop('_kind', 'burial')
    cur = dict(people[pid].get(kind) or {})
    if b.get('place') and cur.get('place') and cur['place'] != b['place']:
        cur['place_was'] = cur['place']
        cur.pop('place_id', None)
    if b.get('place') and not cur.get('date') and (people[pid].get('death') or {}).get('date'):
        cur['date'] = people[pid]['death']['date'][:4]
        cur['date_estimated'] = 'death year'
    if 'source' in b and cur.get('source') and cur['source'] != b['source']:
        b = dict(b, source=cur['source'] + '; ' + b['source'])
    refs = list(b.get('refs', [])) + (list(getattr(C, 'BURIAL_REFS', {}).get(pid, [])) if kind == 'burial' else [])
    cur.update({k: v for k, v in b.items() if k != 'refs'})
    if refs:
        cur['refs'] = refs
    people[pid][kind] = cur

# pages not used
for pid in pages:
    if pid not in people and pid not in C.ALIAS_PAGES:
        problems.append((pid, 'error', 'Page has no entry in family_curated.py'))

# ---------------------------------------------------------------- unions
families = []
for i, un in enumerate(C.U):
    for x in un['partners']:
        assert x in people, x
    fid = 'f-' + '+'.join(un['partners']) if len(un['partners']) > 1 else 'f-' + un['partners'][0] + '+unknown'
    kids = []
    for ch in un.get('children', []):
        cid, g = (ch if isinstance(ch, tuple) else (ch, None))
        assert cid in people, cid
        kids.append(dict(id=cid, guess=g) if g else dict(id=cid))
    fam = dict(id=fid, partners=un['partners'], children=kids)
    if un.get('married'):
        fam['marriage'] = {k: v for k, v in dict(date=un['married'], place=un.get('place'), source=un.get('source')).items() if v}
    elif un.get('place'):
        fam['marriage'] = dict(place=un['place'])
    for k in ('order', 'ended', 'note', 'guess'):
        if un.get(k):
            fam[k] = un[k]
    families.append(fam)

for p in people.values():
    p['parents'], p['spouses'], p['children'], p['siblings'] = [], [], [], []
for fam in families:
    for a in fam['partners']:
        for b in fam['partners']:
            if a != b:
                people[a]['spouses'].append({k: v for k, v in dict(id=b, family=fam['id'], married=fam.get('marriage', {}).get('date'),
                                                                     order=fam.get('order'), ended=fam.get('ended')).items() if v})
        if len(fam['partners']) == 1 and fam.get('marriage'):
            people[a]['spouses'].append(dict(id=None, name='(not named)', family=fam['id'], married=fam['marriage'].get('date')))
        for ch in fam['children']:
            people[a]['children'].append({k: v for k, v in dict(id=ch['id'], guess=ch.get('guess')).items() if v})
    for ch in fam['children']:
        for a in fam['partners']:
            people[ch['id']]['parents'].append({k: v for k, v in dict(id=a, guess=ch.get('guess')).items() if v})
        people[ch['id']]['parent_family'] = fam['id']
        for o in fam['children']:
            if o['id'] != ch['id']:
                people[ch['id']]['siblings'].append(o['id'])

# ---------------------------------------------------------------- checks
def year(d):
    m = re.match(r'(\d{4})', (d or {}).get('date', '') if isinstance(d, dict) else (d or ''))
    return int(m.group(1)) if m else None


for p in people.values():
    by, dy = year(p['birth']), year(p['death'])
    if by and dy and dy < by:
        problems.append((p['id'], 'conflict', 'Death (%s) before birth (%s)' % (dy, by)))
    if by and dy and dy - by > 105:
        problems.append((p['id'], 'conflict', 'Lifespan of %d years' % (dy - by)))
    for par in p['parents']:
        q = people[par['id']]
        pb, pd = year(q['birth']), year(q['death'])
        if by and pb and by - pb < 14:
            problems.append((p['id'], 'conflict', 'Born %s, when parent %s was %d' % (by, q['name']['display'], by - pb)))
        if by and pb and by - pb > (55 if q.get('sex') == 'F' else 80):
            problems.append((p['id'], 'conflict', 'Born %s, when parent %s was %d' % (by, q['name']['display'], by - pb)))
        if by and pd and by > pd + (1 if q.get('sex') == 'M' else 0):
            problems.append((p['id'], 'conflict', 'Born %s, after parent %s died (%s)' % (by, q['name']['display'], pd)))
    for s in p['spouses']:
        my = year(s.get('married'))
        if my and by and my - by < 15:
            problems.append((p['id'], 'conflict', 'Married %s at about %d' % (my, my - by)))
    if not p['stub'] and not p['parents']:
        problems.append((p['id'], 'gap', 'Parents not recorded'))
    if not p['stub'] and not (p['birth'] or {}).get('date'):
        problems.append((p['id'], 'gap', 'Birth date not recorded'))
    if (p['birth'] or {}).get('page_says'):
        problems.append((p['id'], 'conflict', 'Birth date: page says %s, used %s' % (p['birth']['page_says'], p['birth']['date'])))
    if (p['death'] or {}).get('page_says'):
        problems.append((p['id'], 'conflict', 'Death date: page says %s, used %s' % (p['death']['page_says'], p['death']['date'])))

# ---------------------------------------------------------------- places (gazetteer)
import places_curated as G
CACHE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'geocode_cache.json')
cache = json.load(open(CACHE_PATH)) if os.path.exists(CACHE_PATH) else {}
unmatched = {}


def resolve(name):
    if not name:
        return None
    key = re.sub(r'\s+', ' ', name.strip()).lower()
    for pat, pid in G.ALIASES:
        if re.search(pat, key):
            return pid
    unmatched[name] = unmatched.get(name, 0) + 1
    return None


gaz = {}
for pid, g in G.P.items():
    town = G.TOWNS[g['area']]
    e = dict(id=pid, name=g['name'], kind=g['kind'], area=town[0], lat=town[1], lng=town[2], precision=town[3],
             target_precision=g['target'], geocode_query=g.get('q'), note=g.get('note'), raw_names=[], people=[])
    hit = cache.get(g.get('q') or '')
    if pid in G.PINS:
        hit = dict(zip(('lat', 'lng', 'precision', 'source'), G.PINS[pid]), match='checked by hand')
    elif pid in G.NO_PIN:
        hit = None
    if pid in G.GEONOTES:
        e['geonote'] = G.GEONOTES[pid]
    if hit and hit.get('lat') is not None:
        e.update(lat=hit['lat'], lng=hit['lng'], precision=hit.get('precision', g['target']), geocoder=hit.get('source'),
                 geocoder_match=hit.get('match'))
        if 'OpenStreetMap' in (hit.get('source') or ''):
            e['geo'] = 'osm'  # needs the OpenStreetMap credit on the map
    gaz[pid] = e


def link(rec, name_key, kind, pid, when=None):
    if not rec or not rec.get(name_key):
        return
    gid = resolve(rec[name_key])
    if gid:
        rec['place_id'] = gid
        g = gaz[gid]
        if rec[name_key] not in g['raw_names']:
            g['raw_names'].append(rec[name_key])
        g['people'].append({k: v for k, v in dict(id=pid, role=kind, when=when).items() if v})


# Undated funerals and burials take the death year, marked estimated (Jim, 2026-12-19).
for p in people.values():
    dyear = ((p.get('death') or {}).get('date') or '')[:4]
    for k in ('funeral', 'burial'):
        rec = p.get(k)
        if rec and not rec.get('date') and dyear:
            rec['date'] = dyear
            rec['date_estimated'] = 'death year'

for p in people.values():
    link(p['birth'], 'place', 'birth', p['id'], (p['birth'] or {}).get('date'))
    link(p['death'], 'place', 'death', p['id'], (p['death'] or {}).get('date'))
    link(p.get('funeral'), 'place', 'funeral', p['id'], (p.get('funeral') or {}).get('date'))
    link(p.get('burial'), 'place', 'burial', p['id'], (p.get('burial') or {}).get('date'))
    for r in p.get('residences', []):
        link(r, 'address', r.get('kind') or 'residence', p['id'], r.get('when'))
    for c in p.get('census', []):
        link(c, 'address', 'census', p['id'], str(c['year']))
for fam in families:
    m = fam.get('marriage')
    if m and m.get('place'):
        gid = resolve(m['place'])
        if gid:
            m['place_id'] = gid
            if m['place'] not in gaz[gid]['raw_names']:
                gaz[gid]['raw_names'].append(m['place'])
            for a in fam['partners']:
                gaz[gid]['people'].append({k: v for k, v in dict(id=a, role='marriage', when=m.get('date')).items() if v})
place_list = sorted([g for g in gaz.values() if g['people']], key=lambda g: g['id'])

# ---------------------------------------------------------------- write

# ---------------------------------------------------------------- source links ("link it out", Jim 2026-12-22)
_RL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'research_links.json')
UC_IDS = {}
if os.path.exists(_RL):
    for sec in json.load(open(_RL, encoding='utf-8')).values():
        for l in sec['links']:
            m = re.search(r'drc\.libraries\.uc\.edu/items/([0-9a-f-]{36})', l['url'])
            if m:
                UC_IDS[m.group(1)[:8]] = l['url']
SITE_LABELS = [('findagrave.com', 'Find a Grave'), ('drc.libraries.uc.edu', 'Cincinnati birth and death records (UC Libraries)'),
               ('catholicnewsarchive.org', 'Catholic News Archive'), ('familysearch.org', 'FamilySearch'),
               ('usgenwebsites.org/KYCampbell', 'Campbell County, KY records (KYGenWeb)'), ('wikipedia.org', 'Wikipedia'),
               ('loc.gov', 'Library of Congress, Chronicling America'), ('legacy.com', 'Legacy.com'),
               ('politicalgraveyard.com', 'The Political Graveyard'), ('web.bc.edu', 'Jesuit Educational Quarterly (Boston College)'),
               ('mki.wisc.edu', 'Max Kade Institute'), ('genlookups.com', 'GenLookups'), ('ancestry.com', 'Ancestry')]


def site_label(url):
    for k, v in SITE_LABELS:
        if k in url:
            return v
    m = re.match(r'https?://(?:www\.)?([^/]+)', url)
    return m.group(1) if m else url


def ref_link(r):
    if r.startswith('uc:'):
        u = UC_IDS.get(r[3:])
        if not u:
            problems.append(('-', 'gap', 'Unknown UC record id ' + r))
            return None
        return dict(label='City record (UC Libraries)', url=u)
    if r.startswith('fag:'):
        return dict(label='Find a Grave', url='https://www.findagrave.com/memorial/' + r[4:])
    if r.startswith('cna:'):
        return dict(label='Catholic News Archive', url='https://thecatholicnewsarchive.org/?a=d&d=' + r[4:])
    return dict(label=site_label(r), url=r)


URL_RE = re.compile(r'https?://[^\s;,)]+[^\s;,.)]')
RESEARCH_RE = re.compile(r'[;,]?\s*\(?research(?: finding)?s? ([A-N]\d+(?:\s*(?:,|and)\s*[A-N]\d+)*)\)?\.?', re.I)


def linkify(d):
    """Turn refs and web addresses in d['source'] into links[] and url; move 'research X' tags out of the text."""
    if not isinstance(d, dict):
        return []
    links = [l for l in (ref_link(r) for r in d.pop('refs', []) or []) if l]
    src = d.get('source')
    if isinstance(src, str):
        for u in URL_RE.findall(src):
            links.append(dict(label=site_label(u), url=u))
        for m in re.findall(r'memorial (\d{6,})', src):
            links.append(dict(label='Find a Grave', url='https://www.findagrave.com/memorial/' + m))
        rs = RESEARCH_RE.findall(src)
        if rs:
            d['research'] = ', '.join(rs)
        txt = RESEARCH_RE.sub('', URL_RE.sub('', src))
        txt = re.sub(r'\s*\(memorial \d+\)', '', txt)
        txt = re.sub(r'(\s*;\s*)+', '; ', txt).strip(' ;,')
        if txt:
            d['source'] = txt
        else:
            d.pop('source')
    seen, out = set(), []
    for l in links:
        if l['url'] not in seen:
            seen.add(l['url'])
            out.append(l)
    if out:
        d['url'] = out[0]['url']
        d['links'] = out
    return out


for pid, p in people.items():
    all_links = []
    for key in ('birth', 'death', 'funeral', 'burial'):
        all_links += linkify(p.get(key))
    for key in ('census', 'schools', 'residences'):
        for rec in p.get(key) or []:
            all_links += linkify(rec)
    timeline, about = [], []
    for f in getattr(C, 'FACTS', {}).get(pid, []):
        f = dict(f)
        all_links += linkify(f)
        row = dict(event=f.pop('text'), **{k: v for k, v in f.items()})
        (timeline if row.get('date') else about).append(row)
    if timeline:
        p['extra_timeline'] = timeline
    if about:
        p['about'] = about
    seen, srcs = set(), []
    for l in all_links:
        if l['url'] not in seen:
            seen.add(l['url'])
            srcs.append(l)
    if srcs:
        p['sources'] = srcs
for fam in families:
    if fam['id'] in getattr(C, 'PROBABLY_FAMILIES', set()) and fam.get('marriage'):
        fam['marriage']['probably'] = True
    if fam.get('marriage'):
        for r in getattr(C, 'FAMILY_REFS', {}).get(fam['id'], []):
            fam['marriage'].setdefault('refs', []).append(r)
        linkify(fam['marriage'])
    elif getattr(C, 'FAMILY_REFS', {}).get(fam['id']):
        fam['marriage'] = dict(refs=list(C.FAMILY_REFS[fam['id']]))
        linkify(fam['marriage'])

for (pid, plid), (when, why) in getattr(C, 'RESIDENCE_WHEN', {}).items():
    for r in people[pid].get('residences') or []:
        if r.get('place_id') == plid and not r.get('when'):
            r.update(when=when, when_estimated=True, when_basis=why)
    for pl in place_list:
        if pl['id'] == plid:
            for e in pl['people']:
                if e['id'] == pid and e.get('role') == 'residence' and not e.get('when'):
                    e.update(when=when, when_estimated=True)
# images: prefer the pass-two index (covers people without pages too)
IDX = os.path.join(CONV, 'index', 'people-files.json')
if os.path.exists(IDX):
    idx = json.load(open(IDX, encoding='utf-8'))
    for pid, ent in idx.items():
        if pid in people:
            people[pid]['images'] = [{k: v for k, v in f.items() if v} for f in ent.get('files', [])]
        else:
            problems.append((pid, 'error', 'Image index has an id that is not in family.json'))


def strip_research(o):
    if isinstance(o, dict):
        for k, v in list(o.items()):
            if k in ('guess', 'note', 'basis', 'ended') and isinstance(v, str):
                t = re.sub(r'\s+', ' ', RESEARCH_RE.sub('', v)).strip(' ;,')
                o[k] = t if t.endswith(('.', ')', '"')) or k != 'note' else t + '.'
            else:
                strip_research(v)
    elif isinstance(o, list):
        for x in o:
            strip_research(x)


strip_research(people)
strip_research(families)
strip_research(place_list)

order = list(C.P)
out = dict(
    meta=dict(generated=datetime.date.today().isoformat(),
              description='Structured family data for the William J Schmidt II genealogy site.',
              built_from='working/converted/people/*.md, the two family-tree PDFs (converted/sources/family-trees.md, source of truth for relationships), and hand-curated relationships (family_curated.py)',
              conventions={
                  'dates': 'ISO: YYYY, YYYY-MM or YYYY-MM-DD; ranges as start/end. approx=true marks an approximate or inferred date.',
                  'guess': 'A "guess" field means the fact is inferred, not stated in the sources; the text says why.',
                  'page_says': 'The notes (person page) give a different date that was not used; source/basis say why.',
                  'date_rule': 'Jim, 2026-12-22: the family trees are the source of truth for relationships, but their birth and death years may be slightly off. Where the tree, the notes and outside records disagree, the best-supported date is used. source = where the date comes from; basis = why it was chosen; others = the other values seen (tree, notes, earlier value).',
                  'links': 'Source links (Jim, 2026-12-22: link out every source we have an address for). Any record with a source may carry url (main link) and links[{label, url}]; source stays the citation text; research = internal finding ids (not for display). people[].sources = every link used on that person. extra_timeline[{date, event, source, url, links}] = dated facts not in the notes; about[{event, source, url, links}] = undated facts.',
                  'probably': 'probably=true (on a date, place, burial, funeral, marriage or fact) = research confidence 60-84%: show it marked "probably" (Jim, 2026-12-22). when_estimated=true on a residence = estimated period, when_basis says why.',
                  'stub': 'stub=true: named in someone else\'s notes but has no page of their own.',
                  'images': 'From converted/index/people-files.json (pass two). Paths are relative to working/converted/. link = confirmed | likely | uncertain; why says how the link was made; kind = clipping, yearbook page, certificate...',
                  'places': 'One entry per real place (raw spellings under raw_names). precision = how exact lat/lng is now: address, street, landmark, neighborhood, town, county, state, region. target_precision = what a geocoder lookup should reach. Records in people[] carry place_id.',
              },
              counts=dict(people=len(people), with_page=sum(1 for p in people.values() if not p['stub']),
                          stubs=sum(1 for p in people.values() if p['stub']), families=len(families),
                          places=len(place_list))),
    people=[people[k] for k in order],
    census={str(y): sorted([dict(id=p['id'], **{k: v for k, v in c.items() if k != 'year'})
                            for p in people.values() for c in p.get('census', []) if c['year'] == y],
                           key=lambda r: r.get('address', '~'))
            for y in sorted({c['year'] for p in people.values() for c in p.get('census', [])})},
    families=families,
    places=place_list,
)


def clean(o):
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items() if v not in (None, [], {})}
    if isinstance(o, list):
        return [clean(x) for x in o]
    return o


os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'family.json'), 'w', encoding='utf-8') as f:
    json.dump(clean(out), f, ensure_ascii=False, indent=1)
with open(os.path.join(OUT, '_unmatched_places.json'), 'w', encoding='utf-8') as f:
    json.dump(unmatched, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUT, '_auto_checks.json'), 'w', encoding='utf-8') as f:
    json.dump(problems, f, ensure_ascii=False, indent=1)
print(json.dumps(out['meta']['counts']))
print(len(problems), 'automatic check findings')
