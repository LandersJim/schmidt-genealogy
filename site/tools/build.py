#!/usr/bin/env python3
"""Build the static genealogy site.

Usage: python3 -I tools/build.py <converted_dir> <family_json> <out_dir> [<research_images_dir>]

The optional research folder holds photos found online (tools/research_photos.json
lists them with credits); without it they are left out.

Reads the pass-one conversion (person pages, image manifest, historical
timeline) and family.json, then writes:
  out/data/site.json   everything the pages need (people, images, history)
  out/img/...          web-sized JPEG copies of every image
  out/*.html|css|js    copied from src/
Nothing under <converted_dir> is changed.
"""
import csv, json, re, shutil, sys
import datetime
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
conv, fam_path, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
research = Path(sys.argv[4]) if len(sys.argv) > 4 else None
MAX_W, MAX_H = 1000, 1800
BIG = {'library-2026-12': (1800, 3300), 'updates-2026-12': (1600, 1600), 'bill-service-2026-12': (1600, 1800)}   # full newspaper and census pages, where the names are too small to read at the usual size

fam = json.loads(fam_path.read_text())

# ---------- timelines from the person pages ----------
def md_table(md, heading):
    m = re.search(r'^## ' + re.escape(heading) + r'\s*$(.*?)(?=^## |\Z)', md, re.M | re.S)
    if not m:
        return []
    rows = [l for l in m.group(1).splitlines() if l.startswith('|')]
    if len(rows) < 3:
        return []
    head = [c.strip() for c in rows[0].strip('|').split('|')]
    res = []
    for l in rows[2:]:
        cells = [c.strip() for c in l.strip().strip('|').split('|')]
        res.append(dict(zip(head, cells)))
    return res

def clean_date(d):
    d = d.strip()
    approx = d.endswith('~')
    d = d.rstrip('~').strip()
    return d, approx

def timeline(page):
    p = conv / page
    if not p.exists():
        return []
    rows = []
    for r in md_table(p.read_text(), 'Timeline'):
        d, approx = clean_date(r.get('Date', ''))
        ev = r.get('Event', '').strip()
        if not ev and not r.get('Source'):
            continue
        src = r.get('Source', '').strip()
        rows.append({k: v for k, v in {
            'date': d if d != '?' else '', 'approx': approx or None,
            'as_written': r.get('As written', '').strip() or None,
            'age': r.get('Age', '').strip() or None,
            'event': ev, 'source': src or None}.items() if v})
    return rows

hist = []
# the history table sits under the H1, so read its rows directly
for l in (conv / 'context/historical-timeline.md').read_text().splitlines():
    if l.startswith('| ') and not l.startswith('| Date') :
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if len(c) >= 3 and re.match(r'\d{4}', c[0]):
            d, _ = clean_date(c[0])
            hist.append({'date': d, 'event': c[2], 'source': c[3] if len(c) > 3 and c[3] else None})

# ---------- images ----------
PAPERS = [
    # kinds of record and yearbooks, matched on how the caption starts, so they come before the newspapers
    (r'^(ww(i|ii) draft|civil war (draft|militia)|birth certif|marriage (licen|record)|baptism record|death certif|passenger list|\d{4} census|hamilton county property|passport appl|certificate of registration|army passenger|official roster|headstone appl)', 'Records'),
    # a postcard, and two journals whose names the general rules below would cut short
    (r'\(postcard', 'Postcard'), (r'^butter, cheese', 'Butter, Cheese & Egg Journal'), (r'mother seton journal', 'Mother Seton Journal'),
    (r'^athens high', 'Athens High School yearbook'), (r'^university of cincinnati yearbook', 'UC yearbook'),
    (r'^obituary of', 'Obituary'), (r'google maps', 'Google Maps'), (r'^photo of', 'Family photos'),
    (r'enqu', 'Cincinnati Enquirer'), (r'cincinnati post|^(the )?post\b', 'Cincinnati Post'),
    (r'kentucky post', 'Kentucky Post'), (r'lawrence\w* press|^tlp\b', 'Lawrenceburg Press'),
    (r'lawrence\w* register', 'Lawrenceburg Register'), (r'dearborn', 'Dearborn County Register'),
    (r'catholic telegraph', 'Catholic Telegraph'), (r'daily star', 'Cincinnati Daily Star'),
    (r'commercial tribune', 'Commercial Tribune'), (r'times.star|times star', 'Cincinnati Times-Star'),
    (r'xu |xavier|musketeer', 'Xavier yearbook'), (r'st\.? x', 'St. Xavier High School'),
    (r'family ?search|ancestry|census|certificate', 'Records'),
]
MONTHS = {m: i + 1 for i, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}

def parse_caption(c):
    low = c.lower()
    paper = next((name for pat, name in PAPERS if re.search(pat, low)), None)
    if not paper and c and '://' not in c:
        # fall back to the words before the date, e.g. "The Lexington Herald 6/7/1914"
        head = re.split(r'\s\d|,', c)[0].strip()
        if 3 < len(head) < 40:
            paper = re.sub(r'^The ', '', head)
    elif '://' in (c or ''):
        paper = 'Web'
    date = None
    m = re.search(r'(\d{1,2})/(\d{1,2})/(\d{4})', c)
    if m:
        date = f'{m[3]}-{int(m[1]):02d}-{int(m[2]):02d}'
    else:
        m = re.search(r'(\d{1,2}) ([A-Za-z]{3})\w* (\d{4})', c)
        if m and m[2].lower() in MONTHS:
            date = f'{m[3]}-{MONTHS[m[2].lower()]:02d}-{int(m[1]):02d}'
        else:
            m = re.search(r'\b(1[789]\d\d|20\d\d)\b', c)
            if m:
                date = m[1]
    return paper, date

people_by_img = {}
for p in fam['people']:
    for im in p.get('images', []):
        people_by_img.setdefault(im['file'], []).append({'id': p['id'], 'link': im['link']})

(out / 'img').mkdir(parents=True, exist_ok=True)
images, texts = {}, {}
for r in csv.DictReader(open(conv / 'manifests/all-images.csv')):
    if r['duplicate_of_earlier'] == 'True':
        continue
    f = r['file']
    src = conv / f
    dst = out / 'img' / Path(f).relative_to('images').with_suffix('.jpg')
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        im = Image.open(src)
        if im.mode in ('RGBA', 'LA', 'P'):
            im = im.convert('RGBA')
            bg = Image.new('RGB', im.size, 'white')
            bg.paste(im, mask=im.split()[-1])
            im = bg
        else:
            im = im.convert('RGB')
        im.thumbnail(BIG.get(r['doc_slug'], (MAX_W, MAX_H)), Image.LANCZOS)
        im.save(dst, 'JPEG', quality=72, optimize=True, progressive=True)
    w, h = Image.open(dst).size
    paper, date = parse_caption(r['caption'])
    kind = r.get('kind', '')
    kind = ('photo' if kind.startswith('photo') else 'yearbook' if kind.startswith('yearbook')
            else 'clipping' if kind.startswith('clipping') else 'record' if kind else None)
    named = [x.split(' (')[0] for x in (r.get('named_in_text') or '').split(';') if x.strip()]
    if r.get('ocr_text') and (conv / r['ocr_text']).exists():
        t = ' '.join((conv / r['ocr_text']).read_text(errors='ignore').split())
        if t:
            texts[f] = t
    images[f] = {k: v for k, v in {
        'src': str(dst.relative_to(out)), 'w': w, 'h': h,
        'caption': r['caption'] or None, 'label': r['label'] or None,
        'url': (r.get('caption_links') or '').split()[0] if r.get('caption_links') else None,
        'paper': paper, 'date': date, 'topic': r['topic'] or None,
        'doc': r['source_doc'], 'people': people_by_img.get(f), 'kind': kind,
        'named': [n.strip() for n in named if n.strip()] or None}.items() if v}

# ---------- photos found online (credited) ----------
def web_jpeg(src, dst, size=(MAX_W, MAX_H)):
    dst.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
    else:
        im = im.convert('RGB')
    im.thumbnail(size, Image.LANCZOS)
    im.save(dst, 'JPEG', quality=72, optimize=True, progressive=True)
    return im

portraits = {}
extra_links = {}   # person id -> research image keys
family_links = {}  # person id -> family photo links
if research:
    for r in json.loads((ROOT / 'tools/research_photos.json').read_text())['photos']:
        src = research / r['file']
        if not src.exists():
            print('missing research photo', r['file']); continue
        key = 'research/' + r['file']
        dst = out / 'img/research' / (Path(r['file']).stem + '.jpg')
        im = web_jpeg(src, dst)
        images[key] = {k: v for k, v in {
            'src': str(dst.relative_to(out)), 'w': im.width, 'h': im.height, 'caption': r['caption'],
            'paper': r.get('paper'), 'date': r.get('date'), 'kind': r['kind'],
            'doc': 'Find a Grave' if 'findagrave' in r['url'] else 'Wikimedia Commons' if 'wikimedia' in r['url'] else 'Legacy.com',
            'credit': r['credit'], 'credit_url': r['url'],
            'people': [{'id': pid, 'link': 'confirmed'} for pid in r['people']]}.items() if v}
        for pid in r['people']:
            extra_links.setdefault(pid, []).append(key)
        if r.get('portrait'):
            im = Image.open(src).convert('RGB')
            l, t, rr, b = r['portrait']
            im = im.crop((int(l * im.width), int(t * im.height), int(rr * im.width), int(b * im.height)))
            im.thumbnail((480, 640), Image.LANCZOS)
            pd = out / 'img/portraits' / f"{r['people'][0]}.jpg"
            pd.parent.mkdir(parents=True, exist_ok=True)
            im.save(pd, 'JPEG', quality=80, optimize=True)
            portraits[r['people'][0]] = {'src': str(pd.relative_to(out)), 'caption': f"{r['caption']}. Photo: {r['credit']}", 'from': key}

# ---------- family photos scanned by relatives (tools/family_photos.json) ----------
if research:
    for r in json.loads((ROOT / 'tools/family_photos.json').read_text())['photos']:
        src = research / r['file']
        if not src.exists():
            print('missing family photo', r['file']); continue
        key = 'images/' + r['file']
        dst = out / 'img' / Path(r['file']).with_suffix('.jpg')
        im = web_jpeg(src, dst, BIG.get(Path(r['file']).parts[0], (MAX_W, MAX_H)))
        if r.get('text'): texts[key] = r['text']
        links = {i.rstrip('?'): 'uncertain' if i.endswith('?') else 'confirmed' for i in r['people']}
        images[key] = {'src': str(dst.relative_to(out)), 'w': im.width, 'h': im.height, 'caption': r['caption'], 'when': r['when'],
                       'date': r['date'], 'kind': r.get('kind', 'photo'), 'people': [{'id': i, 'link': l} for i, l in links.items()]}
        for pid, link in links.items():
            family_links.setdefault(pid, []).append({'file': key, 'link': link})

# ---------- portraits (hand-picked crops) ----------
for pid, cfg in json.loads((ROOT / 'tools/portraits.json').read_text()).items():
    if pid.startswith('_'):
        continue
    src = conv / cfg['file']
    if not src.exists() and research:   # a photo from family_photos.json
        src = research / cfg['file'].removeprefix('images/')
    if not src.exists():
        print('missing portrait source', cfg['file']); continue
    im = Image.open(src).convert('RGB')
    l, t, r, b = cfg['box']
    im = im.crop((int(l * im.width), int(t * im.height), int(r * im.width), int(b * im.height)))
    im.thumbnail((480, 640), Image.LANCZOS)
    dst = out / 'img/portraits' / f'{pid}.jpg'
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, 'JPEG', quality=80, optimize=True)
    portraits[pid] = {'src': str(dst.relative_to(out)), 'caption': cfg.get('caption'), 'from': cfg['file']}

# ---------- people ----------
DROP_ROWS = {('mother-celeste-oshaughnessy', 'Ordained'), ('william-j-schmidt-ii', 'Vietnam')}
KEEP = ['id', 'name', 'nicknames', 'also_known_as', 'sex', 'family', 'birth', 'death', 'funeral',
        'burial', 'parents', 'spouses', 'children', 'siblings', 'residences', 'census', 'schools',
        'religious_life', 'note', 'guess', 'stub', 'sources', 'about']
people = []
for p in fam['people']:
    q = {k: p[k] for k in KEEP if p.get(k) not in (None, [], {})}
    q['parents'] = [x['id'] if isinstance(x, dict) else x for x in p.get('parents', [])]
    q['children'] = [x['id'] if isinstance(x, dict) else x for x in p.get('children', [])]
    q['images'] = [{k: i[k] for k in ('file', 'link', 'why') if i.get(k)} for i in p.get('images', []) if i['file'] in images]
    q['images'] += [{'file': k, 'link': 'confirmed', 'why': 'Photo found online, credited to its contributor'} for k in extra_links.get(p['id'], [])]
    q['images'] += family_links.get(p['id'], [])
    if p.get('page'):
        q['timeline'] = timeline(p['page'])
    # notes rows replaced by a corrected research row (Jim approved Q82)
    if q.get('timeline'):
        q['timeline'] = [r for r in q['timeline'] if (p['id'], r.get('event')) not in DROP_ROWS]
    # rows added from research (Jim-approved), each {date, event, source, url or links}
    if p.get('extra_timeline'):
        tl = q.setdefault('timeline', [])
        for r in p['extra_timeline']:
            at = next((i for i, x in enumerate(tl) if x.get('date') and r.get('date') and x['date'] > r['date']), len(tl))
            tl.insert(at, r)
    people.append(q)

# Jim (2026-12-22): keep Bill's grandchildren's birth dates off the site and out of the published data.
# Jim (2026-12-27): all five show their birth year, never the full date.
BIRTH_YEAR_ONLY = {'jack-landers', 'quincy-landers', 'connor-brown', 'hannah-brown', 'elliot-brown'}
BILL = 'william-j-schmidt-ii'
byid = {q['id']: q for q in people}
GRANDKIDS = {g for k in byid[BILL].get('children', []) for g in byid.get(k, {}).get('children', [])}
for g in GRANDKIDS:
    q = byid.get(g)
    if not q: continue
    born = (q.get('birth') or {}).get('date')
    for f in ('birth', 'baptism'):
        q.pop(f, None)
    if g in BIRTH_YEAR_ONLY and born:
        q['birth'] = {'date': born[:4]}
    for f in ('timeline', 'census', 'schools', 'extra_timeline'):
        q.pop(f, None)
for pl in fam['places']:
    pl['people'] = [e for e in pl.get('people', []) if not (e['id'] in GRANDKIDS and e['role'] in ('birth', 'baptism'))]
# Jim (2026-12-22): for now these people show only their name, birth and death dates and family links.
# Their own clippings leave the site; family clippings that name them stay, without a link to them.
NAME_ONLY = {'donald-oshaughnessy'}
NAME_ONLY_CLIPS = {'images/oshaughnessy-brothers/oshaughnessy-brothers-22.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-23.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-24.png',
                   'images/oshaughnessy-brothers/oshaughnessy-brothers-25.png'}
for pid in NAME_ONLY:
    q = byid.get(pid)
    if not q: continue
    for k in list(q):
        if k not in ('id', 'name', 'sex', 'family', 'birth', 'death', 'parents', 'spouses', 'children', 'siblings'):
            q.pop(k)
    q['name'] = {k: v for k, v in q['name'].items() if k != 'call'}
    for f in ('birth', 'death'):
        if q.get(f):
            q[f] = {'date': q[f]['date']}
    q['images'] = []
    portraits.pop(pid, None)
for f in NAME_ONLY_CLIPS:
    im = images.pop(f, None); texts.pop(f, None)
    if im: (out / im['src']).unlink(missing_ok=True)
for q in people:
    q['images'] = [i for i in q.get('images', []) if i['file'] not in NAME_ONLY_CLIPS]
for im in images.values():
    if im.get('people'):
        im['people'] = [x for x in im['people'] if x['id'] not in NAME_ONLY]
        if not im['people']: im.pop('people')
    if im.get('named'):
        im['named'] = [x for x in im['named'] if x not in NAME_ONLY]
        if not im['named']: im.pop('named')
for pl in fam['places']:
    pl['people'] = [e for e in pl.get('people', []) if e['id'] not in NAME_ONLY]
# carry "probably" (research 60-84% sure) from a person's fact onto the place record that shows it
FACT = {'birth': 'birth', 'death': 'death', 'burial': 'burial', 'funeral': 'funeral'}
famP = {p['id']: p for p in fam['people']}
for pl in fam['places']:
    for e in pl.get('people', []):
        f = famP.get(e['id'], {}).get(FACT.get(e['role'], ''), None)
        if isinstance(f, dict) and f.get('probably') and (f.get('place_id') in (None, pl['id'])):
            e['probably'] = True
# ---------- whose page a clipping belongs on ----------
# Jim (2026-12-24): a person's page shows a clipping only when they are a subject of it, not when they are
# just named in it (survivors in an obituary, wedding guests). tools/clip_subjects.json has the ones read by hand.
stem = lambda f: re.sub(r'\.\w+$', '', f.split('/')[-1])
byid = {q['id']: q for q in people}
for f, ids in json.loads((ROOT / 'tools/clip_subjects.json').read_text())['subjects'].items():
    im = images.get(f)
    if not im: continue
    subj = {i.rstrip('?'): 'uncertain' if i.endswith('?') else 'confirmed' for i in ids if i.rstrip('?') not in NAME_ONLY}
    for q in people:
        had = any(i['file'] == f for i in q['images'])
        q['images'] = [i for i in q['images'] if i['file'] != f or q['id'] in subj]
        if q['id'] in subj:
            for i in q['images']:
                if i['file'] == f: i['link'] = subj[q['id']]
            if not had: q['images'].append({'file': f, 'link': subj[q['id']]})
        elif had:
            im['named'] = sorted({*im.get('named', []), q['id']})
    im['people'] = [{'id': i, 'link': l} for i, l in subj.items()]
    im['named'] = [i for i in im.get('named', []) if i not in subj]
    for k in ('people', 'named'):
        if not im[k]: im.pop(k)

# ---------- sources ----------
# Jim (2026-12-24): no sources that are only a person, the family's own notes or a note document.
def clean_source(s):
    s = re.sub(r'\s*(\((his|her|their) tab\)|and (his|her) tab)', '', s or '')
    keep = [x.strip() for x in s.split(';') if x.strip()]
    keep = [x for x in keep if not re.search(r"^(jim landers|kristen oelrich|family tree|family$|family notes|online research|obit$|(newspaper )?clip(ping)?$)|\btabs?\b", x, re.I)]
    return '; '.join(keep)
HIDE = ('basis', 'others', 'note', 'why', 'as_written', 'when_basis')
def tidy(o, person=False):
    if isinstance(o, list):
        for x in o: tidy(x)
    elif isinstance(o, dict):
        for k in HIDE:
            if not (k == 'note' and person and o.get('stub') and not re.search(r'\btab\b|\btree\b|\bnotes\b', o.get('note', ''))): o.pop(k, None)
        # the page only needs to know that it is one, and whether only the mother is in doubt (the relationship page uses that)
        if o.get('guess'): o['guess'] = 'mother' if re.search(r"mother not stated|as Kittie's son", str(o['guess'])) else True
        if isinstance(o.get('source'), str):
            c = clean_source(o['source'])
            if c: o['source'] = c
            else: o.pop('source')
        for v in o.values(): tidy(v)

# ---------- timeline rows linked to their clippings ----------
# Jim (2026-12-24): every timeline entry that has a clipping links to it. A row gets the clippings that match the
# paper and date it cites, the census page for its year, the obituary or wedding story for a death or marriage,
# and whatever tools/row_clips.json adds by hand.
ROWS = json.loads((ROOT / 'tools/row_clips.json').read_text())
by_stem, by_cite, by_url = {}, {}, {}
for f, i in images.items():
    by_stem[stem(f)] = f
    for text in (i.get('caption'), i.get('label')):
        p, d = parse_caption(text or '')
        if p and d and p not in ('Records', 'Web'): by_cite.setdefault((p, d), []).append(f)
    m = re.search(r'/collection/\w+/id/\d+', i.get('url') or i.get('caption') or '')
    if m: by_url.setdefault(m[0], []).append(f)
subjects = {f: [x['id'] for x in i.get('people', [])] for f, i in images.items()}

def cited(source):
    """(paper, date) pairs in a citation; a date on its own belongs to the paper before it"""
    res, paper = [], None
    # the notes give 1928 for Peter O'Shaughnessy's August 1926 obituary
    source = (source or '').replace('Catholic Telegraph 5 Aug 1928', 'Catholic Telegraph 5 Aug 1926')
    for piece in re.split(r';|,| and (?=The )', source):
        piece = re.sub(r'\b(\d{1,2}/\d{1,2})/(\d\d)\b(?!\d)', r'\1/19\2', piece.strip())
        p, d = parse_caption(piece)
        if re.match(r'\d', piece): p = paper
        paper = p or paper
        if p and d and p not in ('Records', 'Web'): res.append((p, d))
    return res

def days(a, b):
    try: return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days
    except ValueError: return 0 if a[:len(b)] == b or b[:len(a)] == a else None   # one of them is only a year or month

def near(when, lo, hi, ids):
    """clippings and records about all of ids, dated between lo and hi days after when"""
    res = []
    for f, i in images.items():
        if i.get('date') and set(ids) <= set(subjects[f]) and i.get('kind') != 'photo' and 'estate' not in i.get('caption', ''):
            n = days(when, i['date'])
            if n is not None and lo <= n <= hi and (n or len(i['date']) > 4 or re.search('obituary|death|certif', i.get('caption', ''), re.I)): res.append(f)
    return sorted(res, key=lambda f: images[f]['date'])
OBIT = {q['id']: near(q['death']['date'], -1, 45, [q['id']]) for q in people if (q.get('death') or {}).get('date')}
WED = []
for u in fam['families']:
    d = (u.get('marriage') or {}).get('date')
    if d and len(u.get('partners', [])) == 2: WED.append((d, u['partners'], near(d, -16, 40, u['partners'])))
FEMALE, MALE = r'\b(wife|mother|mom|daughter|sister|grandmother)\b', r'\b(husband|father|dad|papa|son|brother|grandfather)\b'

def row_clips(q, r):
    ev, src, when = r.get('event') or '', r.get('source') or '', r.get('date') or ''
    got = [f for c in cited(src) for f in by_cite.get(c, [])]
    got += [f for u in re.findall(r'/collection/\w+/id/\d+', src) for f in by_url.get(u, [])]
    m = re.match(r'(1[89]\d0)$', when)
    if m and re.search('census', src, re.I):
        got += [f for f in (i['file'] for i in q['images']) if (images[f].get('caption') or '').startswith(when + ' census page')]
    text = ev or src
    own = re.match(r'\W*(died|death\b(?! of)|funeral|buri|bural)', text, re.I)
    if own:
        got += OBIT.get(q['id'], [])
    elif re.search(r'\b(died|dies|death)\b', text, re.I) and not re.search('certificate', text, re.I):
        sibs, up = set(q.get('siblings', [])), set(q.get('parents', []))
        kin = set()
        for words, ids in ((r'mother|mom|father|dad|papa', up), (r'daughter|son', set(q.get('children', []))), (r'sister|brother', sibs),
                           (r'wife|husband', {s['id'] for s in q.get('spouses', [])}),
                           (r'grandfather|grandmother', {g for x in up for g in byid.get(x, {}).get('parents', [])})):
            if re.search(rf'\b({words})\b', text, re.I): kin |= ids
        if not kin: kin = sibs | up | set(q.get('children', []))   # named without the relation: "Celeste died"
        sexes = {s for s, w in (('F', FEMALE), ('M', MALE)) if re.search(w, text, re.I)}
        for k in sorted(kin):
            x = byid.get(k) or {}
            if when and (x.get('death') or {}).get('date', '')[:4] == when[:4] and (not sexes or x.get('sex') in sexes): got += OBIT.get(k, [])
    if re.search(r'\b(marri|married|marries|marriage|wedding)', text, re.I) and not re.search('licen[sc]e|engag|announce', text, re.I):
        for d, couple, clips in WED:
            if when[:4] == d[:4] and (q['id'] in couple or set(couple) & (set(q.get('children', [])) | set(q.get('siblings', [])))): got += clips
    for pid, d, words, clips in ROWS['add']:
        if pid == q['id'] and d == when and words in ev:
            used.add((pid, d, words)); got += [by_stem[c] for c in clips]
    no = {by_stem[c] for pid, words, c in ROWS['exclude'] if pid == q['id'] and words in ev}
    got = [f for f in dict.fromkeys(got) if f not in no and f in images]
    return sorted(got, key=lambda f: images[f].get('kind') == 'record')   # newspapers first
used, linked = set(), 0
for q in people:
    for r in q.get('timeline', []) + q.get('about', []):
        c = row_clips(q, r)
        if c: r['clips'] = c; linked += 1
    for s in q.get('schools', []):   # same fact as a timeline row, so the same clippings
        c = next((r['clips'] for r in q.get('timeline', []) if r.get('clips') and r.get('event') == s.get('text') and r.get('date') == s.get('date')), None)
        if c: s['clips'] = c
    for k in ('birth', 'death'):
        c = [f for x in cited((q.get(k) or {}).get('source')) for f in by_cite.get(x, [])]
        if c: q[k]['clips'] = list(dict.fromkeys(c))
for a in ROWS['add']:
    if tuple(a[:3]) not in used: sys.exit(f'row_clips.json: no such row {a[:3]}')
print(linked, 'timeline rows linked to clippings')

# ---------- pages that open with a statement ----------
# Added after the clippings are linked, so these rows stay plain text (the family asked for no links on the page).
for pid, cfg in json.loads((ROOT / 'tools/page_statements.json').read_text()).items():
    if pid.startswith('_'): continue
    q = byid[pid]
    page = next(x['page'] for x in fam['people'] if x['id'] == pid)
    rows = timeline(page)
    for fix in cfg.get('fix_rows', []):
        r = next((r for r in rows if r.get('date') == fix['date'] and r.get('event') == fix['event']), None)
        if not r: sys.exit(f"page_statements.json: no such row {fix['date']} {fix['event']}")
        r.update(fix['set'])
        for k in [k for k, v in r.items() if v is None]: r.pop(k)
    # stable sort: added rows go before the notes' own rows of the same date
    q['timeline'] = sorted([dict(r) for r in cfg.get('add_rows', [])] + rows, key=lambda r: r.get('date') or '9999')
    q['name'] = cfg['name']
    q['statement'], q['statement_source'] = cfg['statement'], cfg['source']

for q in people: tidy(q, person=True)
# short written passages above the timeline; added after tidy so the wording stays exactly as approved
for pid, bio in json.loads((ROOT / 'tools/page_bios.json').read_text()).items():
    if not pid.startswith('_'): byid[pid]['bio'] = bio
tidy(fam['families']); tidy(fam['places'])
# the Word document an image came from matters only for grouping two sets of images on the school pages
for f, i in images.items():
    if not i.get('credit') and i.get('doc') not in ('St X Church & College.docx', 'St Mary_s Hospital.docx'): i.pop('doc', None)
site = {'generated': fam['meta']['generated'], 'people': people,
        'families': fam['families'], 'images': images, 'history': hist, 'portraits': portraits,
        'places': [{k: pl[k] for k in ('id', 'name', 'kind', 'area', 'lat', 'lng', 'precision', 'geo', 'geonote', 'people') if pl.get(k) is not None}
                   for pl in fam['places'] if pl.get('lat') is not None]}
(out / 'data').mkdir(parents=True, exist_ok=True)
(out / 'data/text.json').write_text(json.dumps(texts, ensure_ascii=False, separators=(',', ':')))
(out / 'data/site.json').write_text(json.dumps(site, ensure_ascii=False, separators=(',', ':')))

shutil.copytree(ROOT / 'src', out, dirs_exist_ok=True)
print(f'{len(people)} people, {len(images)} images, {len(hist)} history rows -> {out}')
