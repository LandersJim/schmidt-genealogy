"""Add Kristen's December 2026 research (raw inputs/23.docx) to the converted data.

Usage: python3 -I add_kristen_2026_12.py <23.docx> <ocr_dir with oN.txt per Word imageN> <converted dir>

Runs on top of the finished conversion (after extract_docs, index_people and build), and can be re-run.
 - 35 new images go to images/kristen-2026-12/, numbered in document order, with manifest and index rows.
 - 4 repeats of clippings we already had: 3 replace a poorer scan (the file keeps its name), 1 is skipped.
 - Corrects captions and person-page rows that the new material settles. Every change is listed below.
Links to people were made by reading each image. Handwritten records have a short hand transcript
instead of OCR.
"""
import csv, hashlib, io, json, re, sys, zipfile
from pathlib import Path
from PIL import Image

DOCX, OCR, CONV = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
SLUG, DOC = 'kristen-2026-12', '23.docx'
CLIP, REC, YB, PHOTO = 'clipping or document', 'record', 'yearbook page', 'photo or image (little or no text)'
JJ, ELSA, TED, BOB, FWILL, PAPA, DICK, BETTY = ('jj-schmidt', 'elsa-wenning-schmidt', 'ted-schmidt', 'fr-robert-schmidt-sj',
    'fr-william-schmidt-sj', 'thomas-j-schmidt', 'dr-richard-schmidt', 'betty-schmidt-schoettinger')
GER, ANG, CLARA = 'gerhardt-schmidt', 'angela-nadermann-schmidt', 'clara-schmidt-kiefer'
BOYS = [TED, BOB, FWILL, PAPA, DICK]
ICE = 'J.J. Schmidt Ice Cream Co.'

# (Word image number, caption, kind, people, topic, hand transcript or None to use the OCR)
NEW = [
 (5, 'Marriage license and return, J.J. Schmidt and Elsa Wenning, Hamilton County, 10-11 Aug 1906', REC, [JJ, ELSA], '',
  'Application for a marriage license, Hamilton County, Ohio, no. 184. John J. Schmidt, 29, of 650 Riddle Rd, born in Cincinnati, secretary; father Gerhard, mother Angella Naderman. Elsa Wenning, 25, of 722 Laurel St, born in Cincinnati; father Wm. H., mother Frances Bruhl. Sworn 10 Aug 1906. Married 11 Aug 1906 by a Catholic priest.'),
 (21, 'WWI draft card, J.J. Schmidt, 12 Sep 1918', REC, [JJ, ELSA], '',
  'Registration card. John Joseph Schmidt, 449 Riddle Rd, Cincinnati. Age 42, born August 11, 1876. Native born. Manager and president, Merchants Ice and Cold Storage, Freeman and Bank, Cincinnati. Nearest relative: Elsa Schmidt, 449 Riddle Rd. Tall, slender build, grey eyes, brown hair. Registered Sept 12, 1918.'),
 (2, 'The Cincinnati Enquirer 5/1/1953', CLIP, [JJ], '', None),
 (4, '1920 census page, J.J. and Elsa Schmidt, 66 Morris Avenue, Athens, Ohio', REC, [JJ, ELSA] + BOYS, '', '1920 census, Athens, Ohio, 9 January 1920. 66 Morris Avenue: John J. Schmidt, Elsa W., Theodore G., Robert W., William J., Thomas J., Richard. Manager, ice cream company.'),
 (17, '1930 census page, J.J. and Elsa Schmidt, 1577 Elizabeth Place, Cincinnati', REC, [JJ, ELSA] + BOYS + [BETTY], '', '1930 census, Cincinnati, 14 April 1930. 1577 Elizabeth Place: John J. Schmidt, Elsa, Theodore G., Robert W., William J., Thomas J., Richard T., Mary E. General manager, ice cream.'),
 (10, '1940 census page, J.J. and Elsa Schmidt and Ted, 1577 Elizabeth Place, Cincinnati', REC, [JJ, ELSA, TED], '', '1940 census, Cincinnati, 11 April 1940, sheet 9B. 1577 Elizabeth Place: John J. Schmidt, Elsa W., Theodore G. The rest of the family is at the top of the next sheet.'),
 (18, '1940 census page (next sheet), Thomas, Richard and Betty Schmidt, Elizabeth Place, Cincinnati', REC, [PAPA, DICK, BETTY], '', '1940 census, Cincinnati, 11 April 1940, sheet 10A. Continued from the sheet before: Thomas Schmidt, Richard, Betty.'),
 (23, '1880 census page, Gerhardt and Angela Schmidt, Cincinnati', REC, [GER, ANG, JJ], '', '1880 census, Cincinnati, 1 June 1880. Schmidt, "Geo", dairy; his wife, keeping house; John, son, 4.'),
 (19, '1910 census page, J.J. and Elsa Schmidt, 449 Riddle Road, Cincinnati', REC, [JJ, ELSA, TED, BOB], '', '1910 census, Cincinnati, 22 April 1910. 449 Riddle Road: John J. Schmidt, Elsa W., Theodore G., Robert W. Manager, office, ice cream company.'),
 (39, 'WWII draft card, Thomas J. Schmidt (front), 16 Oct 1940', REC, [PAPA], '',
  'Registration card. Thomas Joseph Schmidt, 1577 Elizabeth Place, Cincinnati. Age 26, born Dec 18, 1913, Cincinnati, Ohio. Person who will always know your address: John Joseph Schmidt, father, 1577 Elizabeth Place. Employer: John J. Schmidt Inc., 2140 Freeman Ave, Cincinnati. Signed Tom J. Schmidt.'),
 (25, 'WWII draft card, Thomas J. Schmidt (back), 16 Oct 1940', REC, [PAPA], '', 'Registrar\'s report. 6 ft, 175 lbs, brown eyes, brown hair, dark complexion. Registered Oct 16, 1940, Selective Service Board 16, Pleasant Ridge School, Cincinnati.'),
 (24, 'Papa\'s house at 1047 Kreis Lane, Cincinnati, as it looks now (Google Maps, 2026)', PHOTO, [PAPA, 'rosemary-oshaughnessy-schmidt'], '', ''),
 (28, '1950 census page, Thomas and Rosemary Schmidt, 1047 Kreis Lane, Cincinnati', REC, [PAPA, 'rosemary-oshaughnessy-schmidt', 'tom-schmidt', 'william-j-schmidt-ii', 'mary-ann-schmidt-benedict'], '', '1950 census, Cincinnati, sheet 73. 1047 Kreis Lane: Thomas J. Schmidt, 36, secretary-treasurer, ice cream manufacturing, 60 hours; Rosemary, 32, born Indiana; Thomas J., 5, born Connecticut; William, 4, born Ohio; Mary Anne, 2, born Ohio.'),
 (36, '1940 census page, Robert W. Schmidt, West Baden College, Indiana', REC, [BOB], '', '1940 census, West Baden Springs, Indiana, 3 May 1940. West Baden College: Schmidt, Robert W., student, 31, born Ohio; living in Jersey, English Channel, in 1935.'),
 (34, 'Athens High School yearbook (The Arena), 1925, page 83: the orchestra, with Robert Schmidt on clarinet', YB, [BOB], '', None),
 (38, 'WWII draft card, Theodore G. Schmidt (front), 16 Oct 1940', REC, [TED], '',
  'Registration card. Theodore Gerard Schmidt, 1577 Elizabeth Place, Cincinnati. Age 33, born June 20, 1907, Cincinnati, Ohio. Employer: G. P. Gundlach, 4530 Montgomery Rd, Norwood, Cincinnati.'),
 (31, 'WWII draft card, Theodore G. Schmidt (back), 16 Oct 1940', REC, [TED], '', 'Registrar\'s report. 5 ft 9 in, 165 lbs, blue eyes, brown hair, light complexion. Registered Oct 16, 1940, by a registrar in Scranton, Pa., for Selective Service Board 16, Cincinnati.'),
 (37, 'Obituary of Michael R. "Mike" Schmidt, March 2025', CLIP, ['michael-richard-schmidt', 'judith-ann-spraul', TED], '', None),
 (35, 'Athens High School yearbook, 1925: Ted Schmidt, "The sunshine of our High School"', YB, [TED], '', None),
 (16, 'University of Cincinnati yearbook, 1944, page 118: Richard T. Schmidt, M.D.', YB, [DICK], '', None),
 (6, '1950 census page, J.J. and Elsa Schmidt and Betty, 1577 Elizabeth Place, Cincinnati', REC, [JJ, ELSA, BETTY], '', '1950 census, Cincinnati, 3 April 1950. 1577 Elizabeth Place: John J. Schmidt, 73, proprietor, ice cream; Elsa W., 69; Betty E., 22, home lighting advisor, gas and electric company.'),
 (15, 'Death certificate of Gerhard Schmidt, 27 Jan 1923', REC, [GER, ANG], '',
  'Ohio certificate of death. Gerhard Schmidt, 650 Riddle Rd, Cincinnati. Husband of Angela Naderman. Age 81 years 8 months; dairyman, retired; born in Germany. Father: John Schmidt, born in Germany. Maiden name of mother: Unknown; born in Germany. Informant: Angela Schmidt, 650 Riddle Rd. Died Jan 27, 1923, of chronic myocarditis and arteriosclerosis. Signed Theodore H. Wenning, M.D. Undertaker Busse & Borgmann; burial Jan 30, 1923.'),
 (8, '1900 census page, Gerhardt and Angela Schmidt, Marshall Avenue, Cincinnati', REC, [GER, ANG, 'lillian-schmidt', 'mayme-schmidt-meyer', CLARA, 'cecilia-schmidt-tobin'], '', '1900 census, Cincinnati, 9 June 1900. Marshall Avenue: Schmidt, head, dairyman, born Germany May 1841; Eugel, wife; Lillie, Mary, Clara and Cecilia, daughters; four farm laborers boarding.'),
 (3, 'Passenger list of the steamer Union, New York, 16 Mar 1867 (first page)', REC, [GER], '', 'List of passengers on board the steamer Union, H. J. von Santen master, from Bremen and Southampton. First page of the list.'),
 (11, 'Passenger list of the steamer Union, New York, 16 Mar 1867 (page with Gerhard Schmidt)', REC, [GER], '', 'Gerhard Schmidt, 26, butcher, from Germany, is on this page of the list.'),
 (9, 'Hamilton County property card for 650 Riddle Road, 1937-1961', REC, [GER, JJ, CLARA], '',
  'Schmidt, John J. 1-4 et al. 3-4, 650 Riddle Rd. Transferred: 8/24/37 Keifer, Clara S.; 8/30/37 A C Const. Co.; 5/22/40 Woodward Bldg & Loan Co.; 1/2/41 Nathan, Abe; 2/26/47 Nathan, Philip; 7/24/61 Conservative Mennonite Bd. of Missions & Charities.'),
 (1, 'The Cincinnati Post 11/15/1934', CLIP, [CLARA], '', None),
 (13, 'The Cincinnati Post 8/7/1958', CLIP, ['joseph-peter-kiefer', CLARA], '', None),
 (14, '1940 census page, the Meyers at 656 and the Kiefers at 646 Riddle Road, Cincinnati', REC,
  ['william-anthony-meyer', 'mayme-schmidt-meyer', 'paul-gerald-meyer', 'mary-virginia-meyer', 'anthony-meyer', 'joseph-peter-kiefer', CLARA,
   'joseph-j-kiefer', 'edward-gerard-kiefer', 'rosemary-agnes-kiefer', 'helen-kiefer-kruse'], '',
  '1940 census, Cincinnati, 5-6 April 1940. 656 Riddle Road: Wm. A. Meyer, organist; Mary, wife; Paul, son, 26, teacher; Mary V., daughter, 23; Anthony Meyer, father, born Germany. 646 Riddle Road: J. P. Kiefer; Clara R., wife; Joseph J., 28; Edward G., 26; Rose Mary; Helen M., 17.'),
 (7, 'The Cincinnati Enquirer 12/13/1956', CLIP, [TED, PAPA], ICE, None),
 (22, 'The Cincinnati Enquirer 1/9/1993', CLIP, [], ICE, None),
 (20, 'The Cincinnati Post 2/13/1992', CLIP, [], ICE, None),
 (29, 'The Cincinnati Post 11/17/1961', CLIP, [JJ], ICE, None),
 (32, 'The Cincinnati Post 6/5/1969: Xavier University graduates, with William J. Schmidt', CLIP, ['william-j-schmidt-ii'], '',
  'Xavier Awards 1475 Degrees. Fourteen hundred seventy-five degrees were awarded at the 131st commencement exercises at Xavier University in ceremonies held Wednesday night at Xavier Stadium. Sen. George S. McGovern gave the commencement address. Business Administration, B.S. in Business Administration, June 4, 1969: ... William J. Schmidt ...'),
 (30, 'The Cincinnati Post 6/10/1964: St. Xavier High School graduates, with William J. Schmidt', CLIP, ['william-j-schmidt-ii'], '',
  'Seniors Win Diplomas at High Schools in City, County. St. Xavier High School: ... William J. Schmidt ... (marked in yellow).'),
]
# Same item as one we have: new scan replaces the old file. word image -> file
BETTER = {12: 'images/gerhardt-schmidt/gerhardt-schmidt-17.png', 26: 'images/ice-cream-co/ice-cream-co-02.png', 33: 'images/papa/papa-03.png'}
SAME = {27: 'images/ice-cream-co/ice-cream-co-03.png'}  # nothing gained, skipped
assert sorted([n[0] for n in NEW] + list(BETTER) + list(SAME)) == list(range(1, 40))

CAPTIONS = {  # file -> (new caption, why)
 'images/ice-cream-co/ice-cream-co-01.png': ('Photo of the old Sterling Ice Cream building (date not known)', 'a modern color photo; the 1952 caption in Word belongs to image 3'),
 'images/ice-cream-co/ice-cream-co-02.png': ('The Cincinnati Enquirer 4/28/1949', 'Kristen, Dec 2026 (Q63); the page header reads Thursday, April 28, 1949'),
 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-18.png': ('The Xavier News 11/9/1950', 'the caption was a dead exhibit.xavier.edu address; the date is in that address'),
}
ROWS = {  # person page -> [(old row text, new row text or '' to drop)]
 'gerhardt-schmidt': [('Germany to (unknown parents) | Census |', 'Germany to John Schmidt (mother unknown) | Census; Death certificate |'), ('ship - Union |  |', 'ship - Union | Passenger list, 16 Mar 1867 |')],
 'fr-william-schmidt-sj': [('https://www.exhibit.xavier.edu/cgi/viewcontent.cgi?params=/context/student_newspaper/article/2869/&path_info=1950_11_09.pdf', 'The Xavier News 11/9/1950')],
 'william-j-schmidt-ii': [
  ('| 1964 |  | 18 | Graduated from St. X HS |  |', '| 1964 |  | 18 | Graduated from St. X HS | The Cincinnati Post 6/10/1964 |'),
  ('| 1968 |  | 22 | Graduated XU |  |', '| 1969-06-04 | 1968 | 23 | Graduated XU with a B.S. in Business Administration | The Cincinnati Post 6/5/1969 |')],
 'jj-schmidt': [  # both now dated facts in family_curated.py
  ('| 1917 |  |  | Registered for WWI draft | WWI draft card |\n', ''),
  ('|  |  |  | Vice President & Director of Hamilton Mutual Insurance Co of Cincinnati |  |\n', '')],
 'mayme-schmidt-meyer': [('w/ father-in-law, & 3 kids;', 'w/ husband, father-in-law, & 2 kids;')],
 'rosemary-oshaughnessy-schmidt': [('| 1047 Kries |', '| 1047 Kries Lane |')],
 'thomas-j-schmidt': [
  ('| 1950 |  | 36 | Treasurer - Ice cream mfg;', '| 1950 |  | 36 | 1047 Kries Lane; treasurer - Ice cream mfg;'),
  ('| 2002-10-07 |  |  | Died |  |', '| 2002-10-06 | 10/7/2002 |  | Died at Good Samaritan Hospital | The Cincinnati Enquirer 10/15/2002 |')],
 'fr-robert-schmidt-sj': [
  ('; https://www.exhibit.xavier.edu/cgi/viewcontent.cgi?article=1217&context=student_newspaper', ''),
  ('; https://www.exhibit.xavier.edu/cgi/viewcontent.cgi?article=1274&context=student_newspaper', '')],
 'clara-schmidt-kiefer': [('| 1935/1937 | 1935 - 1937 |', '| 1934/1937 | 1935 - 1937 |'),
  ("Owner of Peggy's Dress Shop, 344 Ludlow Ave | Cincinnati Enquirer Ads |", "Owner of Peggy's Dress Shop, 344 Ludlow Ave | Cincinnati Enquirer Ads; The Cincinnati Post 11/15/1934 |")],
}

z = zipfile.ZipFile(DOCX)
img = lambda n: z.read(f'word/media/image{n}.png')
(CONV / 'images' / SLUG).mkdir(parents=True, exist_ok=True)
(CONV / 'ocr' / SLUG).mkdir(parents=True, exist_ok=True)

def dedup_ws(t):
    return '\n'.join(l for l in t.splitlines() if l.strip()) + '\n'

mpath = CONV / 'manifests/all-images.csv'
rows = list(csv.DictReader(open(mpath, newline='')))
fields = list(rows[0])
rows = [r for r in rows if r['doc_slug'] != SLUG]
fresh = []
for k, (n, cap, kind, people, topic, text) in enumerate(NEW, 1):
    f = f'images/{SLUG}/{SLUG}-{k:02d}.png'
    data = img(n)
    (CONV / f).write_bytes(data)
    t = dedup_ws((OCR / f'o{n}.txt').read_text(errors='ignore')) if text is None else text
    o = ''
    if t:
        o = f'ocr/{SLUG}/{SLUG}-{k:02d}.txt'
        (CONV / o).write_text(t)
    w, h = Image.open(io.BytesIO(data)).size
    fresh.append(dict.fromkeys(fields, '') | dict(source_doc=DOC, doc_slug=SLUG, position=k, file=f, duplicate_of_earlier='False',
        caption=cap, caption_basis='read from the image and its heading in the doc', kind=kind, ocr_text=o, cropped_in_word='False',
        width=w, height=h, original_media=f'word/media/image{n}.png', sha256=hashlib.sha256(data).hexdigest(),
        people='; '.join(p + ' (confirmed)' for p in people), topic=topic))
for n, f in BETTER.items():
    data = img(n)
    (CONV / f).write_bytes(data)
    w, h = Image.open(io.BytesIO(data)).size
    t = dedup_ws((OCR / f'o{n}.txt').read_text(errors='ignore'))
    for r in rows:
        if r['file'] == f:
            r.update(width=w, height=h, sha256=hashlib.sha256(data).hexdigest(), original_media=f'{DOC} word/media/image{n}.png (better scan)',
                     cropped_in_word='False', crop='')
            (CONV / r['ocr_text']).write_text(t)
for r in rows:
    if r['file'] in CAPTIONS and r['caption'] != CAPTIONS[r['file']][0]:
        r['caption_in_word'] = r['caption_in_word'] or r['caption']
        r['caption'], why = CAPTIONS[r['file']]
        r['caption_basis'], r['caption_links'] = 'fixed: ' + why, ''
rows += fresh

def write(path, rs, fs):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fs)
        w.writeheader()
        w.writerows(rs)
write(mpath, rows, fields)
for slug in {SLUG} | {f.split('/')[1] for f in [*BETTER.values(), *CAPTIONS]}:
    write(CONV / f'manifests/{slug}.csv', [r for r in rows if r['doc_slug'] == slug], fields)
write(CONV / 'manifests/jj-schmidt.csv', [r for r in rows if r['doc_slug'] == 'jj-schmidt'], fields)

# people <-> files index
ip = CONV / 'index/people-files.json'
idx = json.loads(ip.read_text())
for e in idx.values():
    e['files'] = [x for x in e['files'] if f'/{SLUG}/' not in x['file']]
    for x in e['files']:
        if x['file'] in CAPTIONS:
            x['caption'] = CAPTIONS[x['file']][0]
for r in fresh:
    for p in r['people'].split('; '):
        if p:
            pid = p.split(' (')[0]
            idx.setdefault(pid, dict(name=pid, has_page=False, files=[]))['files'].append(dict(file=r['file'], link='confirmed',
                why='from Kristen\'s December 2026 research; read from the image', caption=r['caption'], source_doc=DOC, kind=r['kind']))
ip.write_text(json.dumps(idx, indent=1, ensure_ascii=False))
pf = [dict(person_id=pid, name=e['name'], in_family_json=True, file=x['file'], link=x['link'], kind=x.get('kind', ''), caption=x['caption'],
           source_doc=x['source_doc'], why=x['why']) for pid, e in idx.items() for x in e['files']]
write(CONV / 'index/people-files.csv', pf, list(pf[0]))
seen = {}
for r in rows:
    seen.setdefault(r['file'], r)
write(CONV / 'index/files-people.csv', [dict(file=f, caption=r['caption'], kind=r['kind'], people=r['people'], ocr_text=r['ocr_text'],
      source_docs='; '.join(sorted({x['source_doc'] for x in rows if x['file'] == f}))) for f, r in seen.items()],
      ['file', 'caption', 'kind', 'source_docs', 'people', 'ocr_text'])

for pid, subs in ROWS.items():
    p = CONV / f'people/{pid}.md'
    t = p.read_text()
    for old, new in subs:
        if old in t:
            t = t.replace(old, new, 1)
        elif not new or new not in t:
            if new:
                raise SystemExit(f'{pid}: row not found: {old}')
    p.write_text(t)

md = ['# Kristen\'s research, December 2026 (23.docx)', '', 'Images in document order. Her typed notes are in the family data (`family_curated.py`).', '']
for r in fresh:
    md += [f"![{r['caption']}](../{r['file']})", '', r['caption'], '']
(CONV / f'sources/{SLUG}.md').write_text('\n'.join(md))
print(len(fresh), 'new images,', len(BETTER), 'better scans,', len({r['file'] for r in rows}), 'images in all')
