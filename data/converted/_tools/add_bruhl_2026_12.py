"""Add Kristen's Bruhl document (27 Dec 2026) to the converted data.

Usage: python3 -I add_bruhl_2026_12.py <Bruhl Updates.docx> <converted dir>

Runs on top of the finished conversion, after the other add_*.py scripts and tidy_text_2026_12.py, and can be re-run.
 - 14 new images go to images/bruhl-2026-12/, numbered in document order, with manifest and index rows.
 - Theodore Bruhl's timeline is replaced with the fuller one, and a few Bruhl and Schmidt rows are corrected.
Every image was read by hand; each has a short hand transcript.

Where the records differ from the document, the timeline follows the records:
 - 1920 home: the census margin says Hamilton Ave beside Theodore's name (Groesbeck Road is the street of the households above him).
 - ages are worked out from his birth date, 12 Nov 1858.
 - the San Francisco to Honolulu trip was in June 1929; the document's 1923 was a slip (Jim, 27 Dec 2026).
 - the Gdynia to Boston voyage was in August 1929, as the passenger list shows; the document's 1923 was a slip. Jim sent the list on 27 Dec 2026. It isn't
   in the document, so images/bruhl-2026-12/bruhl-2026-12-15.png must already be in the converted dir.
 - number 16, the German family chart, also came straight from Jim and must be there too.
"""
import csv, hashlib, io, json, re, sys, zipfile
from pathlib import Path
from PIL import Image

DOCX, CONV = sys.argv[1], Path(sys.argv[2])
SLUG, DOC = 'bruhl-2026-12', 'Bruhl Updates.docx'
CLIP, REC = 'clipping or document', 'record'
WHY = "from Kristen's December 2026 Bruhl document; read from the image"
GUS, MAG, LEO, FAN, CHAS, THEO, OSCAR = ('gustavus-bruhl', 'magdalena-reis-bruhl', 'leo-p-bruhl', 'fannie-bruhl-wenning', 'charles-w-bruhl',
    'theodore-a-bruhl', 'oscar-bruhl')

# (Word image number, caption, kind, people, transcript)
NEW = [
 (1, 'The Cincinnati Enquirer 9/19/1923', CLIP, [THEO],
  'Friends still anxious. Although more than two weeks have elapsed since the earthquake disaster in Japan, relatives of Theodore Bruehl, former Cincinnati attorney, have received no word from him, according to his uncle, Dr. Theodore Wenning, 3466 Cornell place. Mr. Bruehl was last heard from in Yokohama. He is the son of the late Dr. Gustave Bruehl, and was for many years a practising attorney in Cincinnati. He has devoted the last few years to travel.'),
 (8, 'The Cincinnati Enquirer 3/14/1906', CLIP, [GUS, THEO],
  "Valued at $30,000 is the Bruhl collection of books presented to the University. Theodore A. Bruhl has recently presented the library of his father, the late Dr. Gustav A. Bruhl, to the local university. Dr. Bruhl's collection deals with the life and customs of the aborigines in Spanish America. Some of the volumes represent the earliest specimens of book making upon the American continent, and bear the imprint of the sixteenth century presses of the City of Mexico. One manuscript, which was brought to Mexico by one of the Spanish monks, and is a work of considerable antiquity, was loaned to the Mexican Government two years ago by the university, in order that reprints might be made from it by the Government. This copy of the old work is the only one in existence and is of very great value. The Bruhl collection of books ranks third in America among its class, and is valued at $30,000."),
 (6, 'Baptism record of Gustavus Bruehl, Herdorf, 3 June 1826 (Ancestry index)', REC, [GUS],
  'Gustavus Bruehl. Male. Birth date 31 May 1826. Baptism date 3 June 1826. Baptism place: Katholisch, Herdorf, Rheinland, Prussia. Father Johanni Petro Bruehl. Mother Maria Margareta Catharina Bender. FHL film number 565612.'),
 (4, 'Marriage record of Gustav Bruhl and Magdalena Reis, Hamilton County, 31 January 1850', REC, [GUS, MAG],
  'The State of Ohio, Hamilton County. Page 412. Gustaph Bruehl and Magdalena Reis. Married on the 31st day of January, A.D. 1850.'),
 (9, 'The Cincinnati Post 3/17/1943', CLIP, [GUS],
  "Drop in river brings city valuable collection of books. If it hadn't been for temporary cessation of river traffic on the Ohio at Cincinnati 95 years ago, the University of Cincinnati could not boast today of one of the finest collections of books on early North, Central, and South America in the Middle West. The story of this valuable collection came to light Wednesday in connection with the University's Institute on Inter-American Affairs. Several pieces from the collection are being displayed in the campus library. Dr. Edward A. Henry, U. C. director of libraries, revealed Wednesday the University collection was gathered by a German emigrant who, traveling down the Ohio by steamboat in 1848 to St. Louis, decided to settle in Cincinnati when low water forced the boat to lie over here. The collection represents the avocation of the late Dr. Gustav Bruehl, the emigrant who became a prominent Cincinnati physician of the last century, member of the faculty of the Miami Medical College, forerunner of the present U. C. College of Medicine; member of the original university board of directors, Historical and Philosophical Society of Ohio curator, world traveler,"),
 (14, 'Passport application of Dr. Gustav Bruhl, 27 December 1895', REC, [GUS],
  'United States of America, State of Ohio, County of Hamilton. I, Gustav Brühl, a naturalized and loyal citizen. Born at Herdorf, Germany, 31 May 1826; emigrated from Antwerp June 1848; resided 47 years in Cincinnati; naturalized before the Common Pleas Court of Hamilton County, 6 October 1853. Occupation (retired) physician. Sworn 27 December 1895 before T. A. Brühl, notary public. Hair gray; complexion fair; eyes grayish brown; face oval. Identified by T. A. Brühl. Address: N.W. corner John and Hopkins Streets, Cincinnati, Ohio.'),
 (5, '1850 census page, Dr. Gustavus and Magdalena Bruhl, 8th Ward, Cincinnati', REC, [GUS, MAG],
  '1850 census, 8th Ward, Cincinnati, 20 August 1850. Dwelling 1639: Gustof Bruhl, 23, physician, born Germany; Magdalena, 16, born Ohio; Caspar Speakerworth, 14, born Germany; Marg Ludwig, 24.'),
 (13, '1860 census page, Dr. Gustavus and Magdalena Bruhl, 8th Ward, Cincinnati', REC, [GUS, MAG, LEO],
  '1860 census, 8th Ward, Cincinnati, 18 June 1860, page 158. Dwelling 709: Gustavus Bruhl, 33, doctor, real estate $8,000, personal estate $1,000, born Prussia; Magdeline, 25, born Ohio; Leo, 8. (The household continues on the next page.)'),
 (2, '1860 census page, the Bruhl children, 8th Ward, Cincinnati (next page)', REC, [FAN, CHAS, THEO],
  '1860 census, 8th Ward, Cincinnati, 18 June 1860. The Bruhl household continued: Frances, 6, at school; Charles, 4; Theodore, 1; and two servants.'),
 (3, '1870 census page, Dr. Gustavus and Magdalena Bruhl, 8th Ward, Cincinnati', REC, [GUS, MAG, LEO, FAN, CHAS, THEO],
  '1870 census, 8th Ward, Cincinnati, 6 July 1870. Dwelling 510: Bruehl, Gustavus, 44, physician, real estate $75,000, personal estate $5,000, born Prussia; Magdaline, 36, keeps house; Leo, 18, marble cutter; Frances, 16; Charles, 14; Theodore, 12; Mary Higgins, 19, domestic servant, born Ireland.'),
 (12, '1880 census page, Dr. Gustavus and Magdalena Bruhl, 382 John Street, Cincinnati', REC, [GUS, MAG, THEO, OSCAR],
  '1880 census, Cincinnati, 15 June 1880. 382 John Street: Bruhl, Gustave, 52, doctor; Maggie, 45, wife, keeping house; Theodore, 21, son, lawyer; Oscar, 6, son; Rosa Shrower, 20, servant; George Brown, 25, servant, hostler.'),
 (7, '1900 census page, Dr. Gustavus Bruhl and his son Theodore, 1301 John Street, Cincinnati', REC, [GUS, THEO],
  '1900 census, Cincinnati, 5 June 1900. 1301 to 1303 John Street: Bruehl, Gustav, born May 1826, 74, widowed, born Prussia, immigrated 1848, physician, owns home free of mortgage; Theo A., son, born Nov 1858, 41, single, lawyer; Anna Clark, 34, housekeeper.'),
 (11, '1910 census page, Theodore Bruhl, 1303 John Street, Cincinnati', REC, [THEO],
  '1910 census, Cincinnati. 1303 John Street: Brühl, Theodore, head, 51, single, own income, owns home free of mortgage; Anna B. Clark, 44, housekeeper.'),
 (10, '1920 census page, Theodore Bruhl, 5449 Hamilton Avenue, Cincinnati', REC, [THEO],
  '1920 census, Cincinnati, Ward 26. Supplemental entries, 10 February 1920. 5449 Hamilton Ave: Bruhl, Theodore Anthony, head, rents, 61, single, retired; Anna Belle Clark, 53, housekeeper.'),
]
assert sorted(n[0] for n in NEW) == list(range(1, 15))
SENT = 'Sent by Jim, 27 Dec 2026'
NEW.append((None, 'Passenger list of the City of Fairbury, Gdynia to Boston, August 1929', REC, [THEO],
  'List of United States citizens. First cabin. S.S. City of Fairbury, sailing from Gdynia, Poland, and Copenhagen Roads, 5 and 6 August 1929, arriving at Boston, Mass., 18 August 1929. Line 3: Bruhl, Theodore, 70, male, single, born Cincinnati, Ohio, 11/12/1858; address 2061 Eastern Ave, Cincinnati, Ohio.'))
NEW.append((None, 'Brühl family chart, handwritten in German, undated', REC, [GUS, THEO, 'johann-peter-bruhl', 'peter-r-bruehl-sr', 'maria-m-roeder', 'johann-peter-bruhl-1727',
  'anna-maria-assmann-bruhl', 'johann-bruhl-bruhlhof', 'maria-stahl-bruhl'],
  'Chart of the Brühl family, handwritten in German. Read and translated for this site. Key: * born; + died; ∞ married; mit = with; 1. Ehe, 2. Ehe = first, second marriage; a square is a son, a circle a daughter; a Roman numeral is the month; ? = not known. Johann Brühl, Brühlhof near Kirchen, and Maria Stahl. Their son Johann Peter Brühl, born 16 Nov 1727 in Kirchen on the Sieg, died 26 Mar 1778 in Herdorf, married 20 Feb 1764 Anna Maria Assmann, born 6 Aug 1741 and died 10 Sep 1796 in Herdorf. Their children: (1) Peter Regulatus Brühl, born 10 Feb 1765 in Kirchen (Herdorf crossed out), died 20 Oct 1858; married first, 21 Sep 1791, Maria Marg. Röder, born 5 Mar 1771 and died 24 Oct 1807 in Herdorf; second, Veronika Adams. (2) Johann Peter Brühl, born 10 Mar 1771 in Kirchen, died in Herdorf, married 12 Apr 1796 Anna Maria Röder, born 25 Apr 1776 in Herdorf. (3) Margarete Brühl. Children of Peter Regulatus: by the first marriage, Johann Peter Brühl II, born 1795 and died 10 Jul 1861 in Herdorf, married first a Bender, second Marianne Weitz; by the second marriage, Dr. Peter Brühl, born 14 Apr 1812 in Herdorf, died 20 Apr 1906 in Siegburg, married 2 Jul 1851 in Siegburg Maria Kath. Strunck, born 9 Aug 1828 in Hennef, died 12 Nov 1909 in Siegburg. Children of Johann Peter Brühl II: Dr. med. Gustav Brühl (Kara Giorg), born 31 May 1826 in Herdorf, died 16 Feb 1903 in Cincinnati, wife not known; his son Theo Brühl, attorney. Helene Brühl, born 13 Mar 1842 and died 1 Jun 1906 in Herdorf, married 29 Nov 1860 Carl Brühl II. Children of Johann Peter Brühl (born 1771): Johann Peter Brühl, born 27 Jan 1802 in Herdorf, died 3 Nov 1863 in Dermbach, married 11 Jan 1826 Kath. Düber, born 4 Dec 1806 and died 4 Feb 1876 in Dermbach; and a son who is not named. Their sons: Carl Brühl II (Hotel), born 1 Nov 1833 in Dermbach, died 7 Dec 1886 in Herdorf, who married Helene Brühl; their daughter Emilie Auguste was born in Herdorf in 1863. Gustav Eugen Brühl, born 28 Jan 1847 in Dermbach, died 4 Oct 1916 in M. Gladbach, married 20 Sep 1879 Therese Soherr, born 20 Feb 1856 in Bingen, died 31 Aug 1910 in M. Gladbach; their son Jak. Hermann was born 20 May 1888 in Bingerbrück.'))

ENQ23, SHIP, OBIT = 'The Cincinnati Enquirer 9/19/1923', 'Ship manifest', 'Cincinnati Enquirer 12/15/1936'
THEO_ROWS = [  # date, as written, age, event, source
 ('1858-11-12', '1858', '', 'Born', 'Find a Grave'),
 ('1860', '', '1', 'Living at 709 Cincinnati Ward 8', '1860 Census'),
 ('1870', '', '12', 'Living at 510 Cincinnati Ward 8; in school', '1870 Census'),
 ('1871', '', '12', 'Student at St. Xavier College', ''),
 ('1878', '', '19', 'Graduated from St. Xavier College with a Bachelor of Arts degree', 'The Cincinnati Daily Star 6/27/1878'),
 ('1880', '', '21', 'Graduated from the University of Cincinnati College of Law', 'The Cincinnati Enquirer 5/28/1880'),
 ('1880', '', '21', 'Living on John Street, occupation - lawyer', '1880 Census'),
 ('1900', '', '41', 'Living at 1301 John Street with father; occupation - lawyer; 1 housekeeper', '1900 Census'),
 ('1910', '', '51', 'Living at 1303 John Street with a housekeeper; owns home, no mortgage; occupation - none, living on his own income', '1910 Census'),
 ('1920', '', '61', '5449 Hamilton Avenue with a housekeeper; home rented; retired', '1920 Census'),
 ('1923-03', 'March 1923', '64', 'Traveled to Japan', ''),
 ('1923-09-19', '', '64', 'Feared lost in the great Japan earthquake of September 1. His relatives had heard nothing for more than two weeks; his last news had come from Yokohama.', ENQ23),
 ('1926-05-06', '5/6/1926', '67', 'Sailed from Durban, South Africa, on the ship Walmer Castle, which called at East London, Algoa Bay, Cape Town and Madeira', SHIP),
 ('1926-05-24', '5/24/1926', '67', 'Arrived in Southampton, England', SHIP),
 ('1926-07-03', '7/3/1926', '67', 'Sailed from Belfast, Ireland, on the ship Metagama', SHIP),
 ('1926-07-11', '7/11/1926', '67', 'Arrived in Quebec, Canada', SHIP),
 ('1929', '', '70', 'President of Friars Board of Trustees', 'Cincinnati Enquirer 5/14/1929'),
 ('1929-06-14', '6/14/1923', '70', 'Sailed from San Francisco on the ship President Lincoln', SHIP),
 ('1929-06-19', '6/19/1923', '70', 'Arrived in Honolulu, Hawaii', SHIP),
 ('1929-08-05', '8/5/1929', '70', 'Sailed from Gdynia, Poland, on the ship City of Fairbury, in first cabin. He was one of five Americans on this passenger list and gave his address as 2061 Eastern Avenue, Cincinnati.', SHIP),
 ('1929-08-18', '8/18/1929', '70', 'Arrived in Boston', SHIP),
 ('1930-09-03', '9/3/1930', '71', 'Sailed from Hamburg, Germany, on the ship Cleveland', SHIP),
 ('1930-09-15', '9/15/1930', '71', 'Arrived in New York', SHIP),
 ('1935', '', '77', 'Moved in with his niece Clara, Mrs. E. A. Dowling, on North Bend Road, about a year before he died', OBIT),
 ('1936-12-14', '', '78', 'Died at Good Samaritan Hospital after a 5 month long illness (chronic myocarditis)', OBIT),
 ('', '', '', 'Funeral mass at St. Edward Church', 'Cincinnati Post 12/15/1936'),
 ('', '', '', 'Burial: St. Mary Cemetery, St. Bernard', OBIT),
 ('1937-01-09', '', '', 'Cincinnati Bar holds service for deceased members', 'Cincinnati Enquirer 1/9/1937'),
]
ROWS = {  # person page -> [(old text, new text)]; an empty new text removes the row
 GUS: [
  ('| Birth in Herdof, Prussia to parents Johanni Petro Bruhl & Maria Magareta Catharina Bender |  |',
   '| Born in Herdorf, Prussia, to Johann Peter Bruhl and Maria Margareta Catharina Bender | Baptism record |'),
  ('| Baptism, Rheinland, Prussia | Baptism Record |', '| Baptized in the Catholic parish at Herdorf | Baptism record |'),
  ("| 1895 |  | 69.5 | Passport- greyish brown eyes, 5'6 1/4\" | 1895 US Passport |",
   "| 1895-12-27 |  | 69 | Applied for a passport. His son Theodore, a notary, took his oath. It calls him a retired physician, 5 feet 6 1/4, with grayish brown eyes, gray hair and a fair complexion. | Passport application |"),
  # the city death record and his obituaries give the 16th
  ("| 1903-02-06 |  | 77 | Died from cerebral hemorrhage at Theodore's house | Directory of Deceased American Physicians |",
   "| 1903-02-16 |  | 76 | Died from cerebral hemorrhage at the house he shared with Theodore | City death record; Directory of Deceased American Physicians |"),
  ('(aka Betts Street Hopsital) with German nuns Aixla-Chapelle', '(aka Betts Street Hospital) with German nuns from Aix-la-Chapelle (Aachen)'),
  ('Real estate valve $8,000, Personal estate valve $1,000', 'real estate value $8,000, personal estate value $1,000'),
  ('Real estate valve $75,000, Personal estate valve $5,000', 'real estate value $75,000, personal estate value $5,000'),
  ('Edited the "Der Deutsche Pionier"', 'Edited "Der Deutsche Pionier"'), ('furious rainstom', 'furious rainstorm'),
  ('Gave a lecture an evening at', 'Gave an evening lecture at'), ('aquired', 'acquired'), ('Physican at', 'Physician at'),
  ('years studing', 'years studying'), ('civilations', 'civilizations'), ('num de plume', 'nom de plume'),
  ('|  |  |  | Founder of German Literary Cub | The Cincinnati Lancet - Clinic |\n', '')],   # now dated, in family_curated.py
 CHAS: [('Daughter, Ida, marries John Farger, Jr', 'Daughter Ida marries John C. Fanger')],
 'william-j-schmidt-ii': [('| Married Mary Beth Braeuning |', '| Married Marybeth Braeuning in the Mater Dei Chapel at the College of Mount St. Joseph |')],
}

def write(path, rs, fs):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fs)
        w.writeheader()
        w.writerows(rs)

z = zipfile.ZipFile(DOCX)
for d in ('images', 'ocr'):
    (CONV / d / SLUG).mkdir(parents=True, exist_ok=True)
mpath = CONV / 'manifests/all-images.csv'
rows = list(csv.DictReader(open(mpath, newline='')))
fields = list(rows[0])
rows = [r for r in rows if r['doc_slug'] != SLUG]
fresh = []
for k, (n, cap, kind, people, text) in enumerate(NEW, 1):
    stem = f'{SLUG}/{SLUG}-{k:02d}'
    media = f'word/media/image{n}.png' if n else ''
    data = z.read(media) if n else (CONV / f'images/{stem}.png').read_bytes()
    (CONV / f'images/{stem}.png').write_bytes(data)
    (CONV / f'ocr/{stem}.txt').write_text(text + '\n')
    w, h = Image.open(io.BytesIO(data)).size
    fresh.append(dict.fromkeys(fields, '') | dict(source_doc=DOC if n else SENT, doc_slug=SLUG, position=k, file=f'images/{stem}.png',
        duplicate_of_earlier='False', caption=cap, caption_basis='read from the image and its heading in the doc', kind=kind,
        ocr_text=f'ocr/{stem}.txt', cropped_in_word='False', width=w, height=h, original_media=media,
        sha256=hashlib.sha256(data).hexdigest(), people='; '.join(p + ' (confirmed)' for p in people)))
rows += fresh
write(mpath, rows, fields)
write(CONV / f'manifests/{SLUG}.csv', fresh, fields)

# people <-> files index
ip = CONV / 'index/people-files.json'
idx = json.loads(ip.read_text())
for e in idx.values():
    e['files'] = [x for x in e['files'] if f'/{SLUG}/' not in x['file']]
for r, (_, _, _, people, _) in zip(fresh, NEW):
    for pid in people:
        idx.setdefault(pid, dict(name=pid, has_page=False, files=[]))['files'].append(dict(
            file=r['file'], link='confirmed', why=WHY if r['original_media'] else SENT + '; read from the image', caption=r['caption'], source_doc=r['source_doc'], kind=r['kind']))
ip.write_text(json.dumps(idx, indent=1, ensure_ascii=False))
pf = [dict(person_id=pid, name=e['name'], in_family_json=True, file=x['file'], link=x['link'], kind=x.get('kind', ''),
           caption=x['caption'], source_doc=x['source_doc'], why=x['why']) for pid, e in idx.items() for x in e['files']]
write(CONV / 'index/people-files.csv', pf, list(pf[0]))
fpath = CONV / 'index/files-people.csv'
fp = [r for r in csv.DictReader(open(fpath, newline='')) if f'/{SLUG}/' not in r['file']]
fp += [dict(file=r['file'], caption=r['caption'], kind=r['kind'], source_docs=r['source_doc'], people=r['people'], ocr_text=r['ocr_text']) for r in fresh]
write(fpath, fp, list(fp[0]))

# person pages
p = CONV / f'people/{THEO}.md'
t = p.read_text()
table = '\n'.join('| ' + ' | '.join(r) + ' |' for r in THEO_ROWS)
t, a = re.subn(r'(\| Date \| As written \| Age \| Event \| Source \|\n\|[-|]+\|\n)(?:\|.*\n)+', lambda m: m[1] + table + '\n', t, count=1)
assert a == 1
p.write_text(t)
for pid, subs in ROWS.items():
    p = CONV / f'people/{pid}.md'
    t = p.read_text()
    for old, new in subs:
        if old in t:
            t = t.replace(old, new, 1)
        elif new and new not in t:
            raise SystemExit(f'{pid}: row not found: {old}')
    p.write_text(t)

md = ['# The Bruhl family, December 2026 (Bruhl Updates.docx)', '', "Images in document order. Theodore Bruhl's timeline is on his person page.", '']
for r in fresh:
    md += [f"![{r['caption']}](../{r['file']})", '', r['caption'], '']
(CONV / f'sources/{SLUG}.md').write_text('\n'.join(md))
print(len(fresh), 'new images,', len({r['file'] for r in rows}), 'images in all')
