"""Add newspaper clippings from the Cincinnati Library's archive (approved by Jim, 2026-12-24) to the converted data.

Usage: python3 -I add_library_2026_12.py <folder with mary-beth/ and jim-landers/> <converted dir>

Runs on top of the finished conversion, after add_kristen_2026_12.py, and can be re-run.
Images go to images/library-2026-12/, with manifest and index rows. Each has a short hand transcript.
"""
import csv, hashlib, json, sys
from pathlib import Path
from PIL import Image

SRC, CONV = Path(sys.argv[1]), Path(sys.argv[2])
SLUG, DOC = 'library-2026-12', 'Cincinnati Library newspaper archive'
KIND = 'clipping or document'
BETH, JIM = 'mary-beth-braeuning-schmidt', 'jim-landers'
WHY = 'named in the clipping; confirmed by Jim, December 2026'

# (file, caption, person, short transcript)
NEW = [
 ('mary-beth/1972-06-14-straight-a-summit-list-crop.jpg', 'The Cincinnati Enquirer 6/14/1972: "Straight A" students at Summit Country Day, with Beth Braeuning', BETH,
  'Summit Country Day for Boys: ... Beth Braeuning ...'),
 ('mary-beth/1972-06-14-cincinnati-enquirer-p88-straight-a.jpg', 'The Cincinnati Enquirer 6/14/1972: "Straight A" Students, page 14 (full page)', BETH,
  'An Enquirer Straight A promotional supplement. Summit Country Day for Boys: ... Beth Braeuning ...'),
 ('mary-beth/1991-05-08-cincinnati-enquirer-pA7-nurses-day.jpg', 'The Cincinnati Enquirer 5/8/1991: The Jewish Hospitals salute their nurses, with Marybeth Schmidt', BETH,
  'The Boards of Trustees and Management salute the nurses of The Jewish Hospitals, Inc. on National Nurses\' Day. "Surrounding you with the best." ... Marybeth Schmidt ...'),
 ('jim-landers/1995-03-19-cincinnati-enquirer-E4-honor-roll-crop.jpg', 'The Cincinnati Enquirer 3/19/1995: Anderson High School honor roll, eighth grade, with James Landers', JIM,
  'Eighth Grade: ... James Landers ...'),
 ('jim-landers/1998-09-24-cincinnati-post-3C-anderson-football-crop.jpg', 'The Cincinnati Post 9/24/1998: "Anderson learns from best"', JIM,
  'Anderson learns from best. By Tom Gamble. The Redskins also have gotten solid play from their line, which comprises Adam Brown at left tackle, Ryan Merkle at left guard, Jeff Carnine at center, Taylor Hayden at right guard, Pat Ward at right tackle, and Jim Landers at tight end.'),
 ('jim-landers/1999-06-11-cincinnati-enquirer-B4-track-crop.jpg', 'The Cincinnati Enquirer 6/11/1999: All-Star track and field honorable mention, with Jim Landers', JIM,
  'Boys Honorable Mention. Discus: ... Jim Landers, Anderson.'),
]

(CONV / 'images' / SLUG).mkdir(parents=True, exist_ok=True)
(CONV / 'ocr' / SLUG).mkdir(parents=True, exist_ok=True)

def write(path, rows, fields):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

mpath = CONV / 'manifests/all-images.csv'
rows = list(csv.DictReader(open(mpath, newline='')))
fields = list(rows[0])
rows = [r for r in rows if r['doc_slug'] != SLUG]
fresh = []
for k, (src, cap, person, text) in enumerate(NEW, 1):
    stem = f'{SLUG}/{SLUG}-{k:02d}'
    data = (SRC / src).read_bytes()
    (CONV / f'images/{stem}.jpg').write_bytes(data)
    (CONV / f'ocr/{stem}.txt').write_text(text + '\n')
    w, h = Image.open(SRC / src).size
    fresh.append(dict.fromkeys(fields, '') | dict(source_doc=DOC, doc_slug=SLUG, position=k, file=f'images/{stem}.jpg',
        duplicate_of_earlier='False', caption=cap, caption_basis='read from the page', kind=KIND, ocr_text=f'ocr/{stem}.txt',
        cropped_in_word='False', width=w, height=h, original_media=Path(src).name, sha256=hashlib.sha256(data).hexdigest(),
        people=f'{person} (confirmed)'))
rows += fresh
write(mpath, rows, fields)
write(CONV / f'manifests/{SLUG}.csv', fresh, fields)

ip = CONV / 'index/people-files.json'
idx = json.loads(ip.read_text())
for e in idx.values():
    e['files'] = [x for x in e['files'] if f'/{SLUG}/' not in x['file']]
names = {JIM: 'James David Landers'}
for r, (_, _, person, _) in zip(fresh, NEW):
    idx.setdefault(person, dict(name=names.get(person, person), has_page=False, files=[]))['files'].append(dict(
        file=r['file'], link='confirmed', why=WHY, caption=r['caption'], source_doc=DOC, kind=KIND))
ip.write_text(json.dumps(idx, indent=1, ensure_ascii=False))
pf = [dict(person_id=pid, name=e['name'], in_family_json=True, file=x['file'], link=x['link'], kind=x.get('kind', ''),
           caption=x['caption'], source_doc=x['source_doc'], why=x['why']) for pid, e in idx.items() for x in e['files']]
write(CONV / 'index/people-files.csv', pf, list(pf[0]))
fpath = CONV / 'index/files-people.csv'
fp = [r for r in csv.DictReader(open(fpath, newline='')) if f'/{SLUG}/' not in r['file']]
fp += [dict(file=r['file'], caption=r['caption'], kind=KIND, source_docs=DOC, people=r['people'], ocr_text=r['ocr_text']) for r in fresh]
write(fpath, fp, list(fp[0]))
print(len(fresh), 'clippings added')
