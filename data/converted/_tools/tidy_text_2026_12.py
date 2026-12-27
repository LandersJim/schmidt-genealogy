"""Tidy captions and timeline notes that read as unfinished (approved by Jim, 2026-12-27).

Usage: python3 -I tidy_text_2026_12.py <converted dir>

Runs on top of the finished conversion, after the add_*.py scripts, and can be re-run.
New captions live in caption_fixes.py (TIDY_CAPTIONS); this applies them to the manifests, index and people
pages (sources/ keeps the documents' own words). The web address a caption used to hold stays in the manifests' caption_links column.
ROWS replaces or removes single timeline rows on the people pages.
"""
import csv, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from caption_fixes import TIDY_CAPTIONS, TIDY_KINDS  # noqa: E402

CONV = Path(sys.argv[1])
name = lambda k: f'images/{k[0]}/{k[0]}-{k[1]:02d}.png'
CAPS = {name(k): v[0] for k, v in TIDY_CAPTIONS.items()}
KINDS = {name(k): v for k, v in TIDY_KINDS.items()}

SETON = 'https://ohiomemory.org/digital/collection/p16007coll85/id/'
CNA_THEODORE = 'https://www.thecatholicnewsarchive.org/?a=d&d=TCT19261028-01.1.48&e=-------en-20--1--txt-txIN-%22wenning%22--------TCT19261028%252D01'
LANCET = 'The Cincinnati Lancet - Clinic; 14 March 1903, pg 284 - 286   https://images.findagrave.com/photos/2026/215/104597860_27856a54-8bd3-4c63-96ee-f3590428c952.jpeg'
# person -> [(row as the notes have it, its replacements: none = remove)]
ROWS = {
    'peter-oshaughnessy': [
        ('| 1858/1870 | 1858 - 1870 |  | Immigration???? | Various census |',
         ['| 1858/1870 | 1858 - 1870 |  | Came to America. The census records disagree on the year, from 1858 to 1870 | Various census |'])],
    'angela-nadermann-schmidt': [
        ('| 1869/1872 | 1869-1872 |  | Emmigration? |  |',
         ['| 1869/1872 | 1869-1872 |  | Left Germany for America, sometime between 1869 and 1872 (estimate) |  |'])],
    'mayme-schmidt-meyer': [
        ('| 1910 |  |  |  | 1910 Census |', ['| 1910 |  |  | Listed in the 1910 census | 1910 Census |'])],
    # the household is from the 1920 rows of her parents and husband
    'cecilia-schmidt-tobin': [
        ('| 1920 |  | 31 |  | 1920 Census |', ['| 1920 |  | 31 | Riddle Road; living w/ parents, sister, husband & daughter | 1920 Census |'])],
    # the address is from Victor's rows for the same years
    'agnes-haverscek-oshaughnessy': [
        ('| 1930 |  | 33 |  | 1930 Census |', ['| 1930 |  | 33 | Living on Ridge Avenue, Lawrenceburg w/ husband, Victor | 1930 Census |']),
        ('| 1940 |  | 43 |  | 1940 Census |', ['| 1940 |  | 43 | Living on Ridge Avenue, Lawrenceburg w/ husband, Victor | 1940 Census |'])],
    # no event, and the date (November 1908) doesn't match the article it cites (7 February 1907)
    'mother-celeste-oshaughnessy': [
        ("| 1908-11-20 |  | 26 |  | The Catholic Telegraph LXXVI No 6; https://www.thecatholicnewsarchive.org/?a=d&d=TCT19070207-01.2.61&srpos=1&e=-------en-20--1--txt-txIN-celeste+o%27shaughnessy--------TCT19070207%252D01 |", [])],
    # read from the pages themselves: the club report is in the March issue (485), her poem in April's (376)
    'rosemary-oshaughnessy-schmidt': [
        (f'| 1932-03 ~ | 1932-03-01 |  | Member of Nature Club | The Mother Seton Journal; {SETON}376/rec/1 |',
         [f'| 1932-03 ~ | 1932-03-01 |  | Member of Nature Club; wrote its report for the school paper | The Mother Seton Journal, March 1932; {SETON}485/rec/10 |',
          f'| 1932-04 ~ | 1932-04-01 |  | Her poem "Nature" printed in the school paper; played guard for the sophomores in the class basketball tournament | The Mother Seton Journal, April 1932; {SETON}376/rec/1 |']),
        (f'|  |  |  |  | {SETON}485/rec/10 |', [])],
    'william-h-wenning': [
        (f'|  |  |  |  | {CNA_THEODORE} |',
         [f'| 1926-10-28 |  |  | The Catholic Telegraph profiles his son, Dr. Theodore Wenning | The Catholic Telegraph 10/28/1926, page 16; https://thecatholicnewsarchive.org/?a=d&d=TCT19261028-01.1.48 |'])],
    'edward-i-davies': [
        ('| 1936 |  | Working as an eye, ear, nose, & throat doctor in Clay Center, Kansas |  | The Economist 10/7/1936 |',
         ['| 1936 |  |  | Working as an eye, ear, nose, & throat doctor in Clay Center, Kansas | The Economist 10/7/1936 |'])],
    'gustavus-bruhl': [
        ('|  |  |  |  | https://mki.wisc.edu/gustav-bruhl-1826-1903/ |', []),   # already under his sources
        (f'|  |  |  |  | {LANCET} |', [f'| 1903-03-14 |  |  | Obituary in a medical journal, The Cincinnati Lancet-Clinic | {LANCET} |'])],
}


def key(row):
    return row.strip('|').split('|')[0].strip().rstrip('~').strip()


for pid, fixes in ROWS.items():
    p = CONV / 'people' / f'{pid}.md'
    lines = p.read_text().split('\n')
    for old, new in fixes:
        if old not in lines:
            assert all(n in lines for n in new), (pid, old)   # already done
            continue
        at = lines.index(old)
        lines.pop(at)
        for n in new:
            if not key(old) and key(n):   # a row that now has a date moves to its place among the dated ones
                rows = [i for i, l in enumerate(lines) if re.match(r'\| \d{4}', l) and key(l)[:10] <= key(n)]
                at = max(rows) + 1
            lines.insert(at, n)
            at += 1
    p.write_text('\n'.join(lines))

# captions
old_caps = {}
for path in [CONV / 'manifests/all-images.csv'] + sorted({CONV / 'manifests' / f'{k[0]}.csv' for k in TIDY_CAPTIONS}):
    raw = path.read_text(newline='') if sys.version_info >= (3, 13) else open(path, newline='').read()
    rd = csv.DictReader(raw.splitlines(keepends=True))
    rows, fields = list(rd), rd.fieldnames
    for r in rows:
        if r['file'] in CAPS:
            if r['caption'] != CAPS[r['file']]: old_caps[r['file']] = r['caption']
            r['caption'] = CAPS[r['file']]
            r['label'] = ''
            r['kind'] = KINDS.get(r['file'], r['kind'])
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fields, lineterminator='\r\n' if '\r\n' in raw else '\n')
        w.writeheader(); w.writerows(rows)

for path in (CONV / 'index/files-people.csv', CONV / 'index/people-files.csv'):
    raw = open(path, newline='').read()
    rd = csv.DictReader(raw.splitlines(keepends=True))
    rows, fields = list(rd), rd.fieldnames
    for r in rows:
        if r['file'] in CAPS: r['caption'], r['kind'] = CAPS[r['file']], KINDS.get(r['file'], r['kind'])
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fields, lineterminator='\r\n' if '\r\n' in raw else '\n')
        w.writeheader(); w.writerows(rows)

p = CONV / 'index/people-files.json'
raw = p.read_text()
d = json.loads(raw)
for v in d.values():
    for f in v['files']:
        if f['file'] in CAPS: f['caption'], f['kind'] = CAPS[f['file']], KINDS.get(f['file'], f['kind'])
p.write_text(json.dumps(d, indent=1 if raw.startswith('{\n "') else 2, ensure_ascii='\\u' in raw) + ('\n' if raw.endswith('\n') else ''))

for p in (CONV / 'people').glob('*.md'):
    lines = p.read_text().split('\n')
    for i, l in enumerate(lines):
        m = re.match(r'(\| !\[\]\(\S+\) <br>`(images/\S+?)` \| )(.*?)( \| [^|]*\.docx \| .*)$', l)
        if m and m[2] in CAPS: lines[i] = m[1] + CAPS[m[2]] + m[4]
    p.write_text('\n'.join(lines))

print(len(CAPS), 'captions,', sum(len(v) for v in ROWS.values()), 'timeline rows')
