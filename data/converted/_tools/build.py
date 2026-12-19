"""Build: spreadsheets -> person markdown, docs.json -> manifests, image links.

Usage: python3 -I build.py <raw_inputs_dir> <out_dir> [family.json]
(out_dir must already hold images/ and data/docs.json from extract_docs.py.
 Pass two adds: ocr/ text, data/ocr-mentions.json from index_people.py, caption fixes
 from caption_fixes.py, and with family.json the index/ folder keyed by family ids.)
"""
import csv
import datetime as dt
import json
import os
import re
import sys
from collections import defaultdict, OrderedDict

import openpyxl
from openpyxl.utils import get_column_letter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people_config import TABS, STUBS, DOC_PEOPLE, DOC_FAMILIES, TOPIC_DOCS, LABEL_PEOPLE  # noqa: E402
from caption_fixes import CAPTION_FIXES, KIND_RULES, SUBJECTS  # noqa: E402

RAW, OUT = sys.argv[1], sys.argv[2]
FAMILY = sys.argv[3] if len(sys.argv) > 3 else None
_om = os.path.join(OUT, 'data', 'ocr-mentions.json')
OCR_MENTIONS = json.load(open(_om)) if os.path.exists(_om) else {}
FENCE = '`' * 3


def ocr_rel(f):
    return 'ocr/' + f[len('images/'):].rsplit('.', 1)[0] + '.txt'


def ocr_text(f):
    pth = os.path.join(OUT, ocr_rel(f))
    return open(pth, encoding='utf-8', errors='replace').read().strip() if os.path.exists(pth) else None


def item_kind(cap, text):
    if re.search(r'yearbook|\bSt\.? X HS\b', cap or '', re.I):
        return 'yearbook page'
    for k, rx in KIND_RULES:
        if re.search(rx, cap or '') or re.search(rx, text or '', re.S):
            return k
    if not (text or '').strip() or len(re.findall(r'[A-Za-z]{3,}', text or '')) < 8:
        return 'photo or image (little or no text)'
    return 'clipping or document'

WORKBOOKS = ['Schmidt.xlsx', 'O_Shaughnessy.xlsx', 'Wenning.xlsx', 'Bruhl.xlsx', 'Uihlein.xlsx']
EXTRA_FAMILY = {'marie-agatha-uihlein-oshaughnessy': 'Uihlein', 'elsa-wenning-schmidt': 'Wenning',
                'fannie-bruhl-wenning': 'Bruhl', 'rosemary-oshaughnessy-schmidt': 'Schmidt',
                'mary-beth-braeuning-schmidt': 'Braeuning'}

LABELS = {'parents', 'siblings', 'children', 'child', 'grandchildren', 'residences', 'residence', 'will',
          'occupation', 'spouse', 'membership', 'member', 'wife', 'home', 'address', 'addresses', 'adresses'}

MONTHS = {m: i for i, m in enumerate(
    ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'], 1)}
SEASONS = {'spring', 'summer', 'fall', 'autumn', 'winter'}


# ------------------------------------------------------------------ helpers
def cell_str(v):
    if v is None:
        return ''
    if isinstance(v, dt.datetime):
        return v.strftime('%Y-%m-%d')
    if isinstance(v, float):
        return str(int(v)) if v.is_integer() else str(v)
    return str(v).strip()


def month_num(tok):
    t = tok.lower().rstrip('.')
    if t[:3] in MONTHS and (len(t) <= 3 or t.startswith(t[:3])):
        full = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september',
                'october', 'november', 'december'][MONTHS[t[:3]] - 1]
        if full.startswith(t) or t in ('sept',):
            return MONTHS[t[:3]]
    return None


def norm_single(s, year_hint=None):
    """Normalise one date expression. Returns (iso, flag) flag '' exact, '~' approx, '?' failed."""
    s = s.strip().strip(',').strip()
    if not s:
        return '', '?'
    m = re.fullmatch(r'(\d{1,2})/\s*(\d{1,2})/\s*(\d{4})', s)
    if m:
        mo, d, y = map(int, m.groups())
        try:
            return dt.date(y, mo, d).isoformat(), ''
        except ValueError:
            return '', '?'
    m = re.fullmatch(r'(\d{1,2})/\s*(\d{4})', s)
    if m:
        return f'{int(m.group(2)):04d}-{int(m.group(1)):02d}', ''
    m = re.fullmatch(r'(\d{4})', s)
    if m:
        return s, ''
    m = re.fullmatch(r'(\d{4})-(\d{2})-(\d{2})', s)
    if m:
        return s, ''
    m = re.fullmatch(r'(\d{1,2})\s+([A-Za-z]+)\.?\s+(\d{4})', s)  # 27 Oct 1920
    if m and month_num(m.group(2)):
        try:
            return dt.date(int(m.group(3)), month_num(m.group(2)), int(m.group(1))).isoformat(), ''
        except ValueError:
            return '', '?'
    m = re.fullmatch(r'([A-Za-z]+)\.?\s+(\d{1,2}),?\s+(\d{4})', s)  # Oct 27, 1920
    if m and month_num(m.group(1)):
        try:
            return dt.date(int(m.group(3)), month_num(m.group(1)), int(m.group(2))).isoformat(), ''
        except ValueError:
            return '', '?'
    m = re.fullmatch(r'([A-Za-z]+)\.?\s+(\d{4})', s)  # Sept 1917 / Summer 1921
    if m:
        if month_num(m.group(1)):
            return f'{m.group(2)}-{month_num(m.group(1)):02d}', ''
        if m.group(1).lower() in SEASONS:
            return m.group(2), '~'
    m = re.fullmatch(r'([A-Za-z]+)\.?\s+(\d{1,2})', s)  # July 23 (year from the other end of a range)
    if m and month_num(m.group(1)) and year_hint:
        return dt.date(int(year_hint), month_num(m.group(1)), int(m.group(2))).isoformat(), '~'
    m = re.fullmatch(r'(?:c\.|ca\.?|abt\.?|about|circa)\s*(\d{4})', s, re.I)
    if m:
        return m.group(1), '~'
    return '', '?'


def norm_date(v):
    """Returns (iso, flag, as_written)."""
    if v is None:
        return '', '', ''
    if isinstance(v, dt.datetime):
        iso = v.strftime('%Y-%m-%d')
        if v.day == 1:
            # Excel turns "8/1904" into 1904-08-01; the day is probably not real.
            return v.strftime('%Y-%m'), '~', iso
        return iso, '', ''
    if isinstance(v, (int, float)):
        if float(v).is_integer() and 1000 < v < 2100:
            return str(int(v)), '', ''
        return '', '?', cell_str(v)
    s = str(v).strip()
    if not s:
        return '', '', ''
    if re.fullmatch(r'\?+', s):
        return '', '?', s
    # trailing question mark = the researcher's own guess
    m = re.fullmatch(r'(.*?\d)\s*\?+', s)
    if m:
        iso, flag, _ = norm_date(m.group(1))
        if iso:
            return iso, '~', s
    # 1943-45 -> 1943/1945
    m = re.fullmatch(r'(\d{2})(\d{2})\s*[-–]\s*(\d{2})', s)
    if m:
        return f'{m.group(1)}{m.group(2)}/{m.group(1)}{m.group(3)}', '', s
    # lists: "1944, 1945"
    if re.fullmatch(r'\d{4}(\s*,\s*\d{4})+', s):
        return ', '.join(x.strip() for x in s.split(',')), '', s
    # ranges
    m = re.fullmatch(r'(.+?)\s*[-–]\s*(.+)', s)
    if m and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', s):
        a, b = m.group(1), m.group(2)
        yb = re.search(r'(\d{4})\s*$', b)
        ia, fa = norm_single(a, yb.group(1) if yb else None)
        ib, fb = norm_single(b)
        if ia and ib:
            flag = '~' if '~' in (fa + fb) else ''
            return f'{ia}/{ib}', flag, s
    iso, flag = norm_single(s)
    if iso:
        written = s if iso != s else ''
        return iso, flag, written
    return '', '?', s


def md_cell(s):
    return s.replace('|', '\\|').replace('\r', '').replace('\n', '<br>').strip()


def is_label(v):
    return isinstance(v, str) and v.strip().rstrip(':').lower() in LABELS


def yaml_str(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


# ------------------------------------------------------------------ spreadsheets
def parse_block(rows, cols):
    """rows: list of (rownum, {col: value}). cols: (date, age, event, source, extra...) col numbers."""
    out = []
    for rn, cells in rows:
        vals = [cells.get(c) for c in cols]
        if all(v is None or cell_str(v) == '' for v in vals):
            continue
        date_v, age_v, event_v, src_v = vals[:4]
        extra = [cell_str(v) for v in vals[4:] if cell_str(v)]
        iso, flag, written = norm_date(date_v)
        sources = [x for x in [cell_str(src_v)] + extra if x]
        out.append(dict(row=rn, date=iso, flag=flag, as_written=written, age=cell_str(age_v),
                        event=cell_str(event_v), source='; '.join(sources)))
    return out


def parse_tab(ws, cfg):
    rows = []
    for row in ws.iter_rows():
        cells = {c.column: c.value for c in row
                 if c.value is not None and not (isinstance(c.value, str) and not c.value.strip())}
        if cells:
            rows.append((row[0].row, cells))
    if not rows:
        return None
    # heading row: first row whose col A is not a date-like value
    first_rn, first = rows[0]
    title_cells = []
    if not cfg.get('title_name'):
        title_cells = sorted(first.items())
        rows = rows[1:]
    heading = ' | '.join(cell_str(v) for _, v in title_cells)
    spouse_col = cfg.get('spouse_col')
    if spouse_col is None and len(title_cells) > 1:
        spouse_col = title_cells[1][0]
    # header rows like "Date | Age | Source"
    rows = [(rn, c) for rn, c in rows if cell_str(c.get(1, '')).lower() not in ('date', 'year')]
    primary_end = (spouse_col - 1) if spouse_col else 5
    spouse_end = spouse_col + 4 if spouse_col else None
    timeline_rows, fact_rows = [], []
    facts_mode = False
    for rn, cells in rows:
        if not facts_mode:
            if is_label(cells.get(1)) or (1 not in cells and is_label(cells.get(2))) or \
                    (spouse_col and is_label(cells.get(spouse_col))):
                facts_mode = True
        (fact_rows if facts_mode else timeline_rows).append((rn, cells))
    pcols = list(range(1, primary_end + 1))
    scols = list(range(spouse_col, spouse_end + 1)) if spouse_col else []
    primary = parse_block(timeline_rows, pcols)
    spouse = parse_block(timeline_rows, scols) if spouse_col else []

    def facts(cols):
        groups = OrderedDict()
        label = None
        for rn, cells in fact_rows:
            vals = [(c, cells[c]) for c in cols if c in cells]
            if not vals:
                continue
            items = []
            for c, v in vals:
                if is_label(v) and label_ok(c, cols):
                    label = cell_str(v).rstrip(':').strip().title()
                    continue
                items.append(cell_str(v))
            if items:
                groups.setdefault(label or 'Other notes', []).append(' · '.join(items))
        return groups

    def label_ok(c, cols):
        return c in (cols[0], cols[1])

    pfacts = facts(pcols)
    sfacts = facts(scols) if spouse_col else OrderedDict()
    used = set(pcols) | set(scols)
    stray = []
    for rn, cells in rows:
        for c, v in sorted(cells.items()):
            if c not in used:
                stray.append(f'{get_column_letter(c)}{rn}: {cell_str(v)}')
    return dict(heading=heading, spouse_heading=cell_str(title_cells[1][1]) if len(title_cells) > 1 else '',
                primary=primary, spouse=spouse, facts=pfacts, spouse_facts=sfacts, stray=stray,
                spouse_col=get_column_letter(spouse_col) if spouse_col else None)


people = OrderedDict()   # id -> person dict
tab_report = []          # rows for README

for wbname in WORKBOOKS:
    wb = openpyxl.load_workbook(os.path.join(RAW, wbname), data_only=True)
    for ws in wb.worksheets:
        cfg = TABS.get((wbname, ws.title))
        if cfg is None:
            raise SystemExit(f'No config for {wbname} / {ws.title!r}')
        src = f'raw inputs/{wbname}, tab "{ws.title.strip()}"'
        if cfg.get('skip'):
            tab_report.append((wbname, ws.title.strip(), 'skipped', cfg['skip']))
            if cfg.get('pointer'):
                people.setdefault('__pointers__', []).append((cfg['pointer'], src, cfg['skip'], ws))
            continue
        if cfg.get('split'):
            bounds = cfg['split'] + [(10 ** 6, None, None)]
            for (start, pid, name), (nxt, _, _) in zip(bounds, bounds[1:]):
                class Sub:  # a view over a row range
                    pass
                sub_rows = [r for r in ws.iter_rows(min_row=start, max_row=min(nxt - 1, ws.max_row))]
                fake = Sub()
                fake.iter_rows = lambda sub_rows=sub_rows: iter(sub_rows)
                parsed = parse_tab(fake, {})
                people[pid] = dict(id=pid, name=name, family=cfg['family'], source=src + f' (rows {start}-{nxt - 1 if nxt < 10**6 else ws.max_row})',
                                   parsed=parsed, role='primary')
            tab_report.append((wbname, ws.title.strip(), 'converted',
                               f'{len(cfg["split"])} people on one tab, split into separate pages'))
            continue
        parsed = parse_tab(ws, cfg)
        if parsed is None:
            tab_report.append((wbname, ws.title.strip(), 'skipped', 'Empty tab'))
            continue
        pid = cfg['id']
        people[pid] = dict(id=pid, name=cfg['name'], family=cfg['family'], nickname=cfg.get('nickname', ''),
                           note=cfg.get('note', ''), source=src, parsed=parsed, role='primary')
        note = f'{len(parsed["primary"])} timeline rows'
        if cfg.get('spouse'):
            sp = cfg['spouse']
            people[pid]['spouse_id'] = sp['id']
            fam = cfg['family'] + (' / ' + EXTRA_FAMILY[sp['id']] if sp['id'] in EXTRA_FAMILY else '')
            people[sp['id']] = dict(id=sp['id'], name=sp['name'], family=fam, nickname=sp.get('nickname', ''),
                                    source=src + f' (spouse columns from {parsed["spouse_col"]})',
                                    parsed=dict(heading=parsed['spouse_heading'], primary=parsed['spouse'], spouse=[],
                                                facts=parsed['spouse_facts'], spouse_facts={}, stray=[]),
                                    role='spouse', spouse_id=pid)
            note += f'; spouse {sp["name"]}: {len(parsed["spouse"])} rows'
        if parsed['stray']:
            note += f'; {len(parsed["stray"])} stray cells kept in conversion notes'
        tab_report.append((wbname, ws.title.strip(), 'converted', note))

pointers = people.pop('__pointers__', [])
for pid, st in STUBS.items():
    people[pid] = dict(id=pid, name=st['name'], family=st['family'], nickname=st.get('nickname', ''),
                       source='(no spreadsheet tab)', parsed=None, role='stub', note=st['note'])
for pid in people:
    if pid in EXTRA_FAMILY and EXTRA_FAMILY[pid] not in people[pid]['family']:
        people[pid]['family'] += ' / ' + EXTRA_FAMILY[pid]

# ------------------------------------------------------------------ caption matching
DATE_PATTERNS = [
    (re.compile(r'\b(\d{1,2})/(\d{1,2})/(\d{4}|\d{2})\b'), 'mdy'),
    (re.compile(r'\b(\d{1,2})\s+([A-Za-z]{3,9})\.?,?\s+(\d{4})\b'), 'dmy'),
    (re.compile(r'\b([A-Za-z]{3,9})\.?\s+(\d{1,2}),?\s+(\d{4})\b'), 'mdy_text'),
]
STOP = {'the', 'cincinnati', 'daily', 'and', 'times', 'star', 'record', 'page', 'vol', 'news'}


def find_dates(s):
    out = set()
    for rx, kind in DATE_PATTERNS:
        for m in rx.finditer(s or ''):
            try:
                if kind == 'mdy':
                    mo, d, y = int(m.group(1)), int(m.group(2)), m.group(3)
                    y = int(y) if len(y) == 4 else (1900 + int(y))
                elif kind == 'dmy':
                    d, mo, y = int(m.group(1)), month_num(m.group(2)), int(m.group(3))
                else:
                    mo, d, y = month_num(m.group(1)), int(m.group(2)), int(m.group(3))
                if mo:
                    out.add(dt.date(y, mo, d).isoformat())
            except (ValueError, TypeError):
                pass
    return out


def paper_words(s):
    s = re.sub(r'\d+', ' ', (s or '').lower())
    words = set()
    for w in re.findall(r'[a-z]+', s):
        if len(w) >= 4 and w not in STOP:
            words.add(w[:6])  # "enquire"/"enquirer"/"enqurier" -> "enquir"/"enquri"
    words = {('enquir' if w.startswith('enq') else 'lawren' if w.startswith('lawren') else w) for w in words}
    return words


# index person rows by cited date
cited = defaultdict(list)  # iso -> [(pid, row)]
for pid, p in people.items():
    if not p.get('parsed'):
        continue
    for r in p['parsed']['primary']:
        for d in find_dates(r['source']):
            cited[d].append((pid, r))

docs = json.load(open(os.path.join(OUT, 'data', 'docs.json')))
canon_info = {}    # file -> first placement info
LABELS_BY_FILE = {}
for _d in docs:
    for _b in _d['blocks']:
        if _b['type'] == 'img' and _b.get('labels') and _b['file'] not in LABELS_BY_FILE:
            LABELS_BY_FILE[_b['file']] = ' / '.join(x.strip() for x in _b['labels'])
links = defaultdict(dict)   # pid -> file -> dict(level, why, caption, doc)
LEVEL_RANK = {'confirmed': 3, 'likely': 2, 'uncertain': 1}


def add_link(pid, f, level, why, caption, doc):
    cur = links[pid].get(f)
    if cur is None or LEVEL_RANK[level] > LEVEL_RANK[cur['level']]:
        links[pid][f] = dict(level=level, why=why, caption=caption + (f' ({LABELS_BY_FILE[f]})' if LABELS_BY_FILE.get(f) else ''), doc=doc)
    elif cur and level == cur['level'] and why not in cur['why']:
        cur['why'] += '; ' + why


def death_year(pid):
    p = people.get(pid)
    if not p or not p.get('parsed'):
        return None
    m = re.search(r'\(\s*(\d{4})\s*-\s*(\d{4})\s*\)', p['parsed'].get('heading', ''))
    return int(m.group(2)) if m else None


def fam_ok(pid, fams):
    return any(f in people[pid]['family'] for f in fams)


manifest_rows = []
for doc in docs:
    slug = doc['slug']
    for b in doc['blocks']:
        if b['type'] != 'img':
            continue
        fix = CAPTION_FIXES.get((slug, b['n']))
        cap = fix[0] if fix else b['caption']
        text = ocr_text(b['file'])
        people_here = []
        # 1. caption date cited in someone's notes
        for d in find_dates(cap):
            for pid, r in cited.get(d, []):
                strong = bool(paper_words(cap) & paper_words(r['source']))
                row_desc = f'{r["date"] or "undated"} "{r["event"][:80]}"'
                if strong:
                    add_link(pid, b['file'], 'confirmed', f'caption matches the source cited for {row_desc}', cap, doc['file'])
                    people_here.append((pid, 'confirmed'))
                elif fam_ok(pid, DOC_FAMILIES.get(slug, [])):
                    add_link(pid, b['file'], 'uncertain', f'caption date matches the source date (different paper) for {row_desc}', cap, doc['file'])
                    people_here.append((pid, 'uncertain'))
        # 2. a label in the doc names the person
        for lab in [cap] + list(b.get('labels') or []):
            for pid in LABEL_PEOPLE.get((slug, lab.strip()), []):
                add_link(pid, b['file'], 'confirmed', f'label in the Word doc: "{lab.strip()}"', cap, doc['file'])
                people_here.append((pid, 'confirmed'))
        # 3. doc dedicated to a person
        for pid, lvl in DOC_PEOPLE.get(slug, {}).items():
            if lvl == 'uncertain':
                death = death_year(pid)
                years = [int(d[:4]) for d in find_dates(cap)] or [int(y) for y in re.findall(r'\b(1[89]\d\d|20\d\d)\b', cap)]
                if death and years and min(years) > death + 2:
                    continue  # clipping is from after this person's death; leave it for pass two
            add_link(pid, b['file'], lvl, f'from {doc["file"]}', cap, doc['file'])
            people_here.append((pid, lvl))
        # 4. subject of a fixed caption, checked by hand against the image text (pass two)
        for pid, lvl in SUBJECTS.get((slug, b['n']), []):
            add_link(pid, b['file'], lvl, 'pass two: the image text shows this item is about them', cap, doc['file'])
            people_here.append((pid, lvl))
        # 5. named in the image's own text (OCR, pass two)
        for m in OCR_MENTIONS.get(b['file'], []):
            lvl = 'likely' if m['level'] == 'named' else 'uncertain'
            why = f'named in the image text ({m["why"]}): "{m["snippet"][:90]}"'
            if m['others']:
                why += ' (could also be ' + ', '.join(m['others']) + ')'
            add_link(m['id'], b['file'], lvl, why, cap, doc['file'])
            people_here.append((m['id'], lvl))
        best = {}
        for pid, lvl in people_here:
            if pid not in best or LEVEL_RANK[lvl] > LEVEL_RANK[best[pid]]:
                best[pid] = lvl
        manifest_rows.append(dict(
            source_doc=doc['file'], doc_slug=slug, position=b['n'], file=b['file'],
            duplicate_of_earlier=b['duplicate'], caption=cap,
            caption_in_word=b['caption'] if fix else '',
            label=' / '.join(x.strip() for x in b.get('labels') or []),
            caption_basis=('fixed from the image text: ' + fix[1]) if fix else b['caption_basis'],
            kind=item_kind(cap, text),
            ocr_text=ocr_rel(b['file']) if text is not None else '',
            named_in_text='; '.join(f'{m["id"]} ({m["level"]})' for m in OCR_MENTIONS.get(b['file'], [])),
            caption_links=' '.join(b.get('caption_links') or []),
            cropped_in_word=b['cropped'], crop=json.dumps(b['crop_raw']) if b['cropped'] else '',
            width=b['width'], height=b['height'], original_media=b['media'], sha256=b['sha256'],
            people='; '.join(f'{k} ({v})' for k, v in best.items()),
            topic=TOPIC_DOCS.get(slug, '')))

# people column = every person linked to that image file, from any doc it appears in
file_people = defaultdict(dict)
for pid in links:
    for f, info in links[pid].items():
        file_people[f][pid] = info['level']
for r in manifest_rows:
    fp = sorted(file_people.get(r['file'], {}).items(), key=lambda kv: -LEVEL_RANK[kv[1]])
    r['people'] = '; '.join(f'{k} ({v})' for k, v in fp)

# ------------------------------------------------------------------ write manifests
os.makedirs(os.path.join(OUT, 'manifests'), exist_ok=True)
fields = list(manifest_rows[0].keys())
with open(os.path.join(OUT, 'manifests', 'all-images.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader()
    w.writerows(manifest_rows)
by_doc = defaultdict(list)
for r in manifest_rows:
    by_doc[r['doc_slug']].append(r)
for slug, rows in by_doc.items():
    with open(os.path.join(OUT, 'manifests', f'{slug}.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

# ------------------------------------------------------------------ source doc pages
os.makedirs(os.path.join(OUT, 'sources'), exist_ok=True)
for doc in docs:
    slug = doc['slug']
    lines = ['---', f'source_doc: {yaml_str("raw inputs/" + doc["file"])}', f'slug: {slug}']
    if slug in TOPIC_DOCS:
        lines.append(f'topic: {yaml_str(TOPIC_DOCS[slug])}')
    lines += ['---', '', f'# {doc["file"]}', '']
    if slug == 'uihlein':
        lines += ['_File name is spelled "Uilein" in raw inputs; the family name is Uihlein._', '']
    lines += ['Everything in the Word document, in order. Images are the extracted files (Word crops applied). '
              'Under each image is the text read from it by OCR (machine-read, so expect errors). '
              'Captions marked fixed were corrected from that text in pass two.', '']
    rows = {r['position']: r for r in by_doc[slug]}
    for b in doc['blocks']:
        if b['type'] == 'img':
            r = rows[b['n']]
            alt = (r['caption'] or 'image').replace('[', '(').replace(']', ')').replace('\n', ' ')
            lines.append(f'![{alt}](../{b["file"]})')
            meta = [f'image {b["n"]}']
            if b['duplicate']:
                meta.append('same image as an earlier doc')
            if b['cropped']:
                meta.append('cropped as in Word')
            if r['people']:
                meta.append('people: ' + ', '.join(f'[{x.split(" (")[0]}](../people/{x.split(" (")[0]}.md)' for x in r['people'].split('; ')))
            if r['caption_in_word']:
                meta.append(f'caption fixed to "{md_cell(r["caption"])}" (Word doc had "{md_cell(r["caption_in_word"])}")')
            meta.append(r['kind'])
            lines.append('')
            lines.append('_' + '; '.join(meta) + '_')
            lines.append('')
            t = ocr_text(b['file'])
            if t:
                lines += ['<details><summary>Text in this image (OCR)</summary>', '', FENCE + 'text',
                          t.replace(FENCE, '` ` `'), FENCE, '', '</details>', '']
        else:
            t = b['text']
            for url in b.get('links') or []:
                if url not in t:
                    t += f' ({url})'
            if b.get('is_caption'):
                lines.append(f'> {md_cell(t)}')
            elif b.get('is_label'):
                lines.append(f'> _Label:_ {md_cell(t)}')
            else:
                lines.append(t.replace('\n', '  \n'))
            lines.append('')
    with open(os.path.join(OUT, 'sources', f'{slug}.md'), 'w') as fh:
        fh.write('\n'.join(lines))

# ------------------------------------------------------------------ person pages
os.makedirs(os.path.join(OUT, 'people'), exist_ok=True)
LEGEND = ('Dates are ISO (YYYY, YYYY-MM or YYYY-MM-DD; ranges as start/end). '
          '`~` marks an approximate or inferred date, `?` one that could not be normalised. '
          'The "As written" column keeps the original spreadsheet value whenever it differs.')


def timeline_table(rows):
    out = ['| Date | As written | Age | Event | Source |', '|---|---|---|---|---|']
    for r in rows:
        d = r['date'] + (f' {r["flag"]}' if r['flag'] == '~' else '') if r['date'] else ('?' if r['flag'] == '?' else '')
        out.append(f'| {md_cell(d)} | {md_cell(r["as_written"])} | {md_cell(r["age"])} | {md_cell(r["event"])} | {md_cell(r["source"])} |')
    return out


def facts_md(groups):
    out = []
    for label, items in groups.items():
        out.append(f'**{label}**')
        out.append('')
        out += [f'- {md_cell(x)}' for x in items]
        out.append('')
    return out


pointer_notes = defaultdict(list)
for pid, src, why, ws in pointers:
    extra = []
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None and cell_str(c.value):
                extra.append(f'{c.coordinate}: {cell_str(c.value)}')
    pointer_notes[pid].append(f'{src}: {why}. Cells: ' + '; '.join(extra))

person_index = []
for pid, p in people.items():
    pl = sorted(links.get(pid, {}).items(), key=lambda kv: (-LEVEL_RANK[kv[1]['level']], kv[0]))
    fm = ['---', f'id: {pid}', f'name: {yaml_str(p["name"])}']
    if p.get('nickname'):
        fm.append(f'nickname: {yaml_str(p["nickname"])}')
    fm.append(f'family: {yaml_str(p["family"])}')
    fm.append(f'source: {yaml_str(p["source"])}')
    if p.get('spouse_id'):
        fm.append(f'spouse: {p["spouse_id"]}')
    if pl:
        fm.append('images:')
        for f, info in pl:
            fm.append(f'  - file: {f}')
            fm.append(f'    link: {info["level"]}')
    fm.append('---')
    body = ['', f'# {p["name"]}' + (f' ("{p["nickname"]}")' if p.get('nickname') else ''), '']
    parsed = p.get('parsed')
    if p['role'] == 'stub':
        body += [p['note'], '']
    else:
        if p.get('note'):
            body += [p['note'], '']
        if parsed['heading']:
            body += [f'Spreadsheet heading: _{md_cell(parsed["heading"])}_', '']
        body.append(f'Source: `{p["source"]}`')
        body.append('')
        if p.get('spouse_id') and p['spouse_id'] in people:
            sp = people[p['spouse_id']]
            rel = 'Spouse' if p['role'] == 'primary' else 'Spouse (main person on this tab)'
            body += [f'{rel}: [{sp["name"]}]({sp["id"]}.md)', '']
        body += ['## Timeline', '', LEGEND, '']
        if parsed['primary']:
            body += timeline_table(parsed['primary'])
        else:
            body.append('_No dated rows on this tab._')
        body.append('')
        if parsed['facts']:
            body += ['## Other notes from the tab', ''] + facts_md(parsed['facts'])
    for n in pointer_notes.get(pid, []):
        body += ['## Pointer tabs', '', f'- {md_cell(n)}', '']
    if pl:
        body += ['## Images', '',
                 'Link strength: **confirmed** = the caption matches a source cited on this page, a label names them, '
                 'or the image text shows the item is about them (checked by hand); '
                 '**likely** = from a Word doc about this person, or the person is named in the image text; '
                 '**uncertain** = needs checking (for example the text names someone who shares this name).', '',
                 '| Image | Caption | Source doc | Link | Why |', '|---|---|---|---|---|']
        for f, info in pl:
            body.append(f'| ![](../{f}) <br>`{f}` | {md_cell(info["caption"])} | {md_cell(info["doc"])} | {info["level"]} | {md_cell(info["why"])} |')
        body.append('')
    if parsed and parsed.get('stray'):
        body += ['## Conversion notes', '',
                 'Cells outside the date/age/event/source columns (often copies pasted from other tabs). '
                 'Kept here so nothing is lost:', '']
        body += [f'- {md_cell(s)}' for s in parsed['stray']]
        body.append('')
    with open(os.path.join(OUT, 'people', f'{pid}.md'), 'w') as fh:
        fh.write('\n'.join(fm + body))
    lv = defaultdict(int)
    for _, info in pl:
        lv[info['level']] += 1
    person_index.append(dict(id=pid, name=p['name'], family=p['family'], role=p['role'],
                             timeline_rows=len(parsed['primary']) if parsed else 0,
                             images_confirmed=lv['confirmed'], images_likely=lv['likely'],
                             images_uncertain=lv['uncertain'], source=p['source']))

with open(os.path.join(OUT, 'people', 'index.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(person_index[0].keys()))
    w.writeheader()
    w.writerows(person_index)

# ------------------------------------------------------------------ context timeline
wb = openpyxl.load_workbook(os.path.join(RAW, 'Dad Timeline.xlsx'), data_only=True)
ws = wb['Timeline']
trows = []
for row in ws.iter_rows(values_only=True):
    if not any(v is not None for v in row):
        continue
    iso, flag, written = norm_date(row[0])
    trows.append(dict(date=iso, flag=flag, as_written=written, age='', event=cell_str(row[1]),
                      source=cell_str(row[2] if len(row) > 2 else None)))
trows.sort(key=lambda r: r['date'] or '9999')
os.makedirs(os.path.join(OUT, 'context'), exist_ok=True)
with open(os.path.join(OUT, 'context', 'historical-timeline.md'), 'w') as fh:
    fh.write('\n'.join(['---', 'source: "raw inputs/Dad Timeline.xlsx, tab \\"Timeline\\""', 'kind: context', '---', '',
                        '# Historical context timeline', '',
                        'Background events for the family story (not family events). Sorted by date; '
                        'the spreadsheet had one row out of order (Korean War). The "St. X" tab is empty.', '',
                        LEGEND, '', '| Date | As written | Event | Source |', '|---|---|---|---|'] +
                       [f'| {md_cell(r["date"] + (" ~" if r["flag"] == "~" else ""))} | {md_cell(r["as_written"])} | {md_cell(r["event"])} | {md_cell(r["source"])} |'
                        for r in trows]) + '\n')

# ------------------------------------------------------------------ stats for README
unassigned = list({r['file']: r for r in manifest_rows if not r['people'] and not r['topic']}.values())
stats = dict(
    people=len(people), primary=sum(1 for p in people.values() if p['role'] == 'primary'),
    spouse=sum(1 for p in people.values() if p['role'] == 'spouse'), stubs=len(STUBS),
    placements=len(manifest_rows), unique=len({r['file'] for r in manifest_rows}),
    dups=sum(1 for r in manifest_rows if r['duplicate_of_earlier']),
    cropped=sum(1 for r in manifest_rows if r['cropped_in_word'] and not r['duplicate_of_earlier']),
    nocap=sum(1 for r in manifest_rows if r['caption_basis'] == 'none'),
    shared=sum(1 for r in manifest_rows if r['caption_basis'].startswith('shared')),
    fixed=sum(1 for r in manifest_rows if r['caption_in_word']),
    kinds={k: sum(1 for r in {x['file']: x for x in manifest_rows}.values() if r['kind'] == k)
           for k in sorted({r['kind'] for r in manifest_rows})},
    ocr_files=sum(1 for r in {x['file']: x for x in manifest_rows}.values() if r['ocr_text']),
    ocr_images_naming=len(OCR_MENTIONS),
    ocr_named=sum(1 for v in OCR_MENTIONS.values() for m in v if m['level'] == 'named'),
    ocr_ambiguous=sum(1 for v in OCR_MENTIONS.values() for m in v if m['level'] == 'ambiguous'),
    unassigned=len(unassigned), unassigned_unique=len({r['file'] for r in unassigned}),
    links={lvl: sum(1 for pid in links for f, i in links[pid].items() if i['level'] == lvl) for lvl in LEVEL_RANK},
    images_with_person=len({f for pid in links for f in links[pid]}),
    tab_report=tab_report,
    unassigned_by_doc={k: sum(1 for r in unassigned if r['doc_slug'] == k) for k in sorted({r['doc_slug'] for r in unassigned})},
    undated_flags=sum(1 for p in people.values() if p.get('parsed') for r in p['parsed']['primary'] if r['flag'] == '?'),
    approx_flags=sum(1 for p in people.values() if p.get('parsed') for r in p['parsed']['primary'] if r['flag'] == '~'),
    rows=sum(len(p['parsed']['primary']) for p in people.values() if p.get('parsed')),
)
json.dump(stats, open(os.path.join(OUT, 'data', 'stats.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in stats.items() if k != 'tab_report'}, indent=1))

# ------------------------------------------------------------------ people <-> files index (family.json ids)
if FAMILY:
    fam = json.load(open(FAMILY))
    fam_people = {p['id']: p for p in fam['people']}
    kind_of = {r['file']: r['kind'] for r in manifest_rows}
    not_in_family = sorted(pid for pid in links if pid not in fam_people)
    os.makedirs(os.path.join(OUT, 'index'), exist_ok=True)
    pf_rows, pf_json = [], {}
    for pid in sorted(links, key=lambda x: (x not in fam_people, x)):
        fp = fam_people.get(pid)
        name = (fp['name'].get('full') if fp else people.get(pid, {}).get('name', pid))
        items = sorted(links[pid].items(), key=lambda kv: (-LEVEL_RANK[kv[1]['level']], kv[0]))
        pf_json[pid] = dict(name=name, has_page=bool(fp and fp.get('page')) or pid in people,
                            files=[dict(file=f, link=i['level'], why=i['why'], caption=i['caption'],
                                        source_doc=i['doc'], kind=kind_of.get(f, '')) for f, i in items])
        for f, i in items:
            pf_rows.append(dict(person_id=pid, name=name, in_family_json=bool(fp), file=f, link=i['level'],
                                kind=kind_of.get(f, ''), caption=i['caption'], source_doc=i['doc'], why=i['why']))
    with open(os.path.join(OUT, 'index', 'people-files.json'), 'w') as fh:
        json.dump(pf_json, fh, indent=1, ensure_ascii=False)
    with open(os.path.join(OUT, 'index', 'people-files.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(pf_rows[0].keys()))
        w.writeheader()
        w.writerows(pf_rows)
    seen_f = {}
    for r in manifest_rows:
        seen_f.setdefault(r['file'], r)
    with open(os.path.join(OUT, 'index', 'files-people.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['file', 'caption', 'kind', 'source_docs', 'people', 'ocr_text'])
        w.writeheader()
        for f, r in seen_f.items():
            w.writerow(dict(file=f, caption=r['caption'], kind=r['kind'],
                            source_docs='; '.join(sorted({x['source_doc'] for x in manifest_rows if x['file'] == f})),
                            people=r['people'], ocr_text=r['ocr_text']))
    print(f'index: {len(pf_json)} people, {len(pf_rows)} person-file links; ids not in family.json: {not_in_family}')
