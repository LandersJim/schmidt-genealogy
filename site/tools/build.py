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
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
conv, fam_path, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
research = Path(sys.argv[4]) if len(sys.argv) > 4 else None
MAX_W, MAX_H = 1000, 1800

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
    (r'^(ww(i|ii) draft|marriage licen|death certif|passenger list|\d{4} census|hamilton county property)', 'Records'),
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
        im.thumbnail((MAX_W, MAX_H), Image.LANCZOS)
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

# ---------- portraits (hand-picked crops) ----------
for pid, cfg in json.loads((ROOT / 'tools/portraits.json').read_text()).items():
    if pid.startswith('_') or not (conv / cfg['file']).exists():
        continue
    im = Image.open(conv / cfg['file']).convert('RGB')
    l, t, r, b = cfg['box']
    im = im.crop((int(l * im.width), int(t * im.height), int(r * im.width), int(b * im.height)))
    im.thumbnail((480, 640), Image.LANCZOS)
    dst = out / 'img/portraits' / f'{pid}.jpg'
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, 'JPEG', quality=80, optimize=True)
    portraits[pid] = {'src': str(dst.relative_to(out)), 'caption': cfg.get('caption'), 'from': cfg['file']}

# ---------- people ----------
DROP_ROWS = {('mother-celeste-oshaughnessy', 'Ordained')}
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

# Jim (2026-12-22): keep Bill's grandchildren's birth dates off the site and out of the published data
BILL = 'william-j-schmidt-ii'
byid = {q['id']: q for q in people}
GRANDKIDS = {g for k in byid[BILL].get('children', []) for g in byid.get(k, {}).get('children', [])}
for g in GRANDKIDS:
    q = byid.get(g)
    if not q: continue
    for f in ('birth', 'baptism'):
        q.pop(f, None)
    for f in ('timeline', 'census', 'schools', 'extra_timeline'):
        q.pop(f, None)
for pl in fam['places']:
    pl['people'] = [e for e in pl.get('people', []) if not (e['id'] in GRANDKIDS and e['role'] in ('birth', 'baptism'))]
# Jim (2026-12-22): for now these people show only their name, birth and death dates and family links.
# Their own clippings leave the site; family clippings that name them stay, without a link to them.
NAME_ONLY = {'donald-oshaughnessy'}
NAME_ONLY_CLIPS = {'images/oshaughnessy-brothers/oshaughnessy-brothers-23.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-24.png',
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
site = {'generated': fam['meta']['generated'], 'people': people,
        'families': fam['families'], 'images': images, 'history': hist, 'portraits': portraits,
        'places': [{k: pl[k] for k in ('id', 'name', 'kind', 'area', 'lat', 'lng', 'precision', 'geo', 'geonote', 'people') if pl.get(k) is not None}
                   for pl in fam['places'] if pl.get('lat') is not None]}
(out / 'data').mkdir(parents=True, exist_ok=True)
(out / 'data/text.json').write_text(json.dumps(texts, ensure_ascii=False, separators=(',', ':')))
(out / 'data/site.json').write_text(json.dumps(site, ensure_ascii=False, separators=(',', ':')))

shutil.copytree(ROOT / 'src', out, dirs_exist_ok=True)
print(f'{len(people)} people, {len(images)} images, {len(hist)} history rows -> {out}')
