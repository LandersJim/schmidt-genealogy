"""Add Kristen's updated Dr. Theodore Wenning document (24 Dec 2026) to the converted data.

Usage: python3 -I add_wenning_2026_12.py <Updated Wenning 12_24.docx> <converted dir>

Runs on top of the finished conversion, after add_kristen_2026_12.py and add_library_2026_12.py, and can be re-run.
 - 24 new images go to images/wenning-2026-12/, numbered in document order, with manifest and index rows.
   The Social Security number on the headstone application is covered before the image is saved.
 - Dr. Theodore Wenning's timeline is replaced with Kristen's fuller one, and a few Wenning rows are corrected.
Every image was read by hand; each has a short hand transcript.
"""
import csv, hashlib, io, json, re, sys, zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

DOCX, CONV = sys.argv[1], Path(sys.argv[2])
SLUG, DOC = 'wenning-2026-12', 'Updated Wenning 12_24.docx'
CLIP, REC, PHOTO = 'clipping or document', 'record', 'photo or image (little or no text)'
WHY = "from Kristen's December 2026 Wenning document; read from the image"
THEO, WILL, FAN, LAURA, ELEANOR, ALMA, ELSA = ('dr-theodore-wenning', 'william-h-wenning', 'fannie-bruhl-wenning', 'laura-wenning',
    'eleanor-wenning-davies', 'alma-wenning', 'elsa-wenning-schmidt')
WILHELM, LIZ, HEN, CHAS, GUS, EMMA, LOUIS = ('wilhelm-wenning', 'elizabeth-goas-wenning', 'henriette-wenning-allard', 'charles-c-wenning',
    'gustave-h-wenning', 'emma-wenning', 'louis-wenning')

# (Word image number, caption, kind, people, transcript)
NEW = [
 (6, '1860 census page, Wilhelm and Elizabeth Wenning, 8th Ward, Cincinnati', REC, [WILHELM, LIZ, WILL, HEN, CHAS, GUS],
  '1860 census, 8th Ward, Cincinnati, 18 June 1860. William Wenning, 38, soap manufacturer, born Prussia; Elizabeth, 33; William; Henriette, 8; Charles, 5; Gustoff, 2.'),
 (9, '1870 census page, Wilhelm and Elizabeth Wenning, Cincinnati', REC, [WILHELM, LIZ, WILL, CHAS, GUS, EMMA, LOUIS],
  '1870 census, Cincinnati, 2 July 1870. Wenning, William, watch maker, born Prussia; Elizett, keeps house, born Hanover; William Jr., 21, physician; Charles, apprentice jeweler; August, 12, attends school; Emma, 10, at school; Louis, 2.'),
 (12, '1880 census page, Dr. William and Fannie Wenning, 146 Laurel Street, Cincinnati', REC, [WILL, FAN, 'sylvia-wenning', 'gustav-bruno-wenning'],
  '1880 census, Cincinnati, 8 June 1880. 146 Laurel Street: Wenning, Wm. H., 30, physician; Fannie, 27; Sylvia, 4; Gustave, 1.'),
 (17, '1900 census page, Dr. William and Fannie Wenning, 722 Laurel Street, Cincinnati', REC, [WILL, FAN, ELSA, THEO, ALMA, LAURA, ELEANOR],
  '1900 census, Cincinnati, 5 June 1900. 722 Laurel Street: Wenning, William H., 50, physician and surgeon; Fannie, wife; Elsa, 19; Theodore, 15, at school; Alma, 13, at school; Laura, 10, at school; Elenor, 7, at school.'),
 (15, '1910 census page, Dr. William and Fannie Wenning, 3466 Evans Place, Cincinnati', REC, [WILL, FAN, THEO, ALMA, LAURA, ELEANOR],
  '1910 census, Cincinnati, 26 April 1910, sheet 13 A. 3466 Evans Place: Wenning, William H., 59, physician, gynecologist; Frances X., 57, married 34 years, 9 children, 5 living; Theodore H., 25; Alma M., 22; Laura E., 20; Eleanor M., 17; Mary Sutton, servant, 39.'),
 (23, '1920 census page, Dr. William and Fannie Wenning, 3466 Cornell Place, Cincinnati', REC, [WILL, FAN, THEO, LAURA, ELEANOR],
  '1920 census, Cincinnati, 2 January 1920. Cornell Place: Wenning, William H., 69, doctor, medical; Fannie X., 66; Theodore H., son, doctor, medical, own account; Laura, 29; Eleanor M., 26.'),
 (21, '1930 census page, Dr. William Wenning and his children, 3466 Cornell Place, Cincinnati', REC, [WILL, THEO, LAURA, ELEANOR],
  '1930 census, Cincinnati, 8 April 1930. Cornell Place: Wenning, William H., 79, widowed, physician; Theodore, son, physician and surgeon, veteran of the World War; Laura; Eleanor, musician; a servant.'),
 (20, '1940 census page, Theodore, Laura and Eleanor Wenning, 3466 Cornell Place, Cincinnati', REC, [THEO, LAURA, ELEANOR],
  '1940 census, Cincinnati, April 1940. 3466 Cornell Place: Wenning, Theodore, 55, medical doctor, private practice, 72 hours; Laura E., sister, 50; Eleanor M., sister, 47, music teacher; Katherine Shuller, servant, 34, born Rumania, maid.'),
 (5, '1950 census page, Dr. Theodore Wenning, 3121 Riddleview Lane, Cincinnati', REC, [THEO],
  '1950 census, Cincinnati, April 1950. 3121 Riddleview Lane: Wenning, Theodore H., 65, never married, physician, general practice, private practice; Katharina Schuller, housekeeper, 44, divorced, born Romania.'),
 (18, 'Hamilton County property card for 3466 Cornell Place, 1940-1990', REC, [THEO, LAURA, ELEANOR],
  'Wenning, Theo. H., Laura E. & Eleanor M., 3466 Cornell Pl., Cinti., O. Lot 15, Seth Evans Sub., 50 x 158.50. Transferred to: 11/7/40 Pritchett, Ida M.; 1/16/46 Bennett; 4/5/51 Klappert; 10/1/63 Meeker; 8/31/70 Poe; 10/9/81 Groh.'),
 (13, 'Official Roster of Ohio Soldiers, Sailors and Marines in the World War, 1917-18, page 18463: Theodore Henry Wenning', REC, [THEO],
  'Wenning, Theodore Henry, Capt., White, 3466 Cornell Pl., Cincinnati, O. Br Cincinnati, O. Jan 14/85. 1 Lt MC July 27/18 fr ORC; Capt Sept 25/18. Evac Hosp 34 to Sept 12/18; BH 69 to -; BH 119 to disch. Cp Sheridan Ala. AEF Nov 12/18 to July 5/19. Hon disch July 8/19.'),
 (19, 'Army passenger list of the Leviathan, Brest to Hoboken, 29 June to 5 July 1919: Capt. Theodore Henry Wenning (line 17)', REC, [THEO],
  'Passenger list of organizations and casuals returning to the United States. Brest Casual Company. U.S.S. Leviathan, Brest, France, 29 June 1919; Hoboken, N.J., 5 July 1919. 17: Wenning, Theodore Henry, Capt. M.C., Base Hosp. No. 119. Notify Dr. William H. Wenning, father, 3466 Cornell Place, Cincinnati, Ohio.'),
 (24, 'Certificate of registration of American citizen, Belgrade, Serbia, April 1913: Dr. Theodore H. Wenning', REC, [THEO],
  'I, Maddin Summers, Consul of the United States of America at Belgrade, Servia, hereby certify that Dr. Theodore H. Wenning is registered as an American citizen in this consulate. He was born Jan. 14, 1885, at Cincinnati, Ohio. He arrived in Belgrade on April 3, 1913, where he is now residing for the purpose of assisting in Red Cross work. He is not married. Relative: Dr. William H. Wenning, No. 3466 Cornell Place, Cincinnati, Ohio.'),
 (14, '3466 Cornell Place, Cincinnati, the Wennings\' house, as it looks now (Google Maps, 2026)', PHOTO, [WILL, FAN, THEO, LAURA, ELEANOR], ''),
 (4, 'Headstone application for Dr. Theodore H. Wenning, 15 Feb 1977, signed by his nephew Ted Schmidt', REC, [THEO],
  'Application for headstone or marker. Theodore H. Wenning, Captain, Medical Corps, USA, WW I. Born 1885, died 1977. Flat granite marker, Latin cross. St. Mary Cemetery, St. Bernard, Ohio. Applicant: Ted Schmidt, 6524 Michael Drive, Cincinnati, nephew, 2-15-77. Inscription: Capt US Army / WW I.'),
 (1, 'The Cincinnati Post 2/14/1977', CLIP, [THEO],
  'Dr. Theodore Wenning. Funeral Mass for Dr. Theodore Wenning, 93, will be at 9:30 a.m. Wednesday at Bellarmine Chapel at Xavier University. Dr. Wenning, of 1960 Madison Road, died Saturday at home. He practiced surgery in Cincinnati for 67 years, retiring when he was 70 years old. He graduated from Johns Hopkins University in 1910 and served as a surgeon in the Army Medical Corps during World War I. Dr. Wenning leaves a sister, Mrs. Eleanor Davies; five nephews; and a niece. There will be no visitation. Gilligan Funeral Home is in charge of arrangements.'),
 (3, 'The Cincinnati Enquirer 2/10/1927', CLIP, [THEO],
  "New officers installed at St. Mary's Hospital. 2,706 patients treated last year. Dr. Walter Griess, President; Dr. W. A. Teveluwe, Vice President; Dr. James T. Clear, Secretary and Treasurer, newly elected staff officers at St. Mary's Hospital, were installed at a recent meeting by Dr. Frank U. Swing. ... Surgery: Dr. E. M. Keefe, Dr. W. A. Teveluwe, Dr. F. F. Kraemer, Dr. W. R. Greiss, Dr. Charles T. Souther, Dr. Theodore Wenning, Dr. James T. Clear, Dr. E. O. Porter and Dr. Wm. R. Abbott ..."),
 (7, 'The Cincinnati Post 2/10/1931, page 1', CLIP, [THEO],
  "Mixup in dressing blamed for death. Man dies after falling with both feet in one trouser leg. A fall which Frank J. Harperink, 64, of 729 Doll-av, suffered Jan. 5 while dressing led to his death at St. Mary Hospital Monday night. In the dark Harperink put both his feet thru one trouser leg and was not aware of it until he tried to take a step and fell. His left hip was fractured. Dr. Theodore Wenning said Harperink had been suffering from heart disease and shock, superinduced by the fall."),
 (2, 'Advertisement for the College of the Sacred Heart, Clifton, The Catholic Telegraph 10/28/1926', CLIP, [],
  'College of the Sacred Heart, Clifton, Cincinnati. Standard courses leading to Degrees. Training School for High School Teachers. Department of Music affiliated to the Conservatory of Music. Academy: Preparatory and High School Departments. Accredited to St. Xavier College, Avondale. Conducted by the Religious of the Sacred Heart.'),
 (11, 'The Cincinnati Post 12/25/1951', CLIP, [THEO],
  'Cincinnatus, by Alfred Segal. A present for an M.D. Cincinnatus well knows the ethics of the members of the Cincinnati Academy of Medicine. It offends them to receive any public notice for decent things they do, for kindnesses given, for successful results of their medical ministrations. But this is Christmas and Cincinnatus has in hand a Christmas present to give to Dr. Theodore W. Wenning at 22 W. Seventh street. It\'s in the form of a letter of praise: "I wonder if you would be so kind as to mention in your column a few words of praise for our family doctor. Although he is not old enough to be a doctor of the horse and buggy era he is in that category: kind, conscientious, patient always, never failing to make a call even in the hour of early morning. His name is Dr. Theodore Wenning. These sentiments are expressed by me and my sister-in-law, Mrs. James Molinari. Truly yours, Mrs. Robert Ammann, 3000 Jefferson avenue."'),
 (10, 'The Cincinnati Enquirer 11/17/1960', CLIP, [THEO],
  'Honor veteran doctors. Five physicians were honored last night by the Cincinnati Academy of Medicine and the Ohio State Medical Association for completing 50 years of service. Receiving certificates from the state association and gold lapel pins from the academy were, left to right, back row, Dr. Fred H. Harris, Dr. Drue M. Purdon, and Dr. Theodore H. Wenning; front row, Dr. Charles K. Ervin and Dr. L. Howard Schriver.'),
 (22, 'Passport application of Dr. Theodore H. Wenning, 23 July 1912', REC, [THEO],
  'United States of America, State of Ohio, County of Hamilton. I, Theodore H. Wenning, a native and loyal citizen. Born at Cincinnati, 14 January 1885. Occupation physician. To return within 2 years. About to proceed to Londonderry. Sworn 23 July 1912. Age 27; stature 5 feet 6 inches; forehead high; eyes blue; nose medium; mouth large; chin round; hair light; complexion fair; face oval.'),
 (16, 'The Cincinnati Post 4/22/1921', CLIP, [WILL],
  "Doctor honored. St. Mary's Hospital gives testimonial to Wenning. Dr. William H. Wenning, 3466 Cornell-pl, is the only physician in the country who has served on a hospital staff for 50 years, according to staff doctors of St. Mary's Hospital, Betts and Linn streets. In celebration of his record, sisters of the hospital gave a surprise banquet Thursday night to Dr. Wenning and the staff. A bronze tablet, on which was etched a picture of the hospital and in the center a picture of Dr. Wenning, was presented to him by the sisters. Staff doctors presented Dr. Wenning with a silver loving cup engraved with the name of his associates. Sisters of St. Claire Convent gave him a medallion of the Madonna. Dr. Wenning continues as president of the hospital staff."),
 (8, 'Advertisement for Mount Notre Dame Academy, Reading, The Catholic Telegraph 10/28/1926', CLIP, [],
  'Mount Notre Dame Academy, Reading, near Cincinnati, Ohio. A Boarding School and Select Day School for Girls conducted by the Sisters of Notre Dame of Namur. Affiliated to the Catholic University and to Trinity College, Washington, D.C. Primary, Intermediate, Academic and College Preparatory Courses. Special Advantages for Music and Art. Extensive Grounds, Outdoor Sports, Gymnasium.'),
]
assert sorted(n[0] for n in NEW) == list(range(1, 25))

CT = 'The Catholic Telegraph 10/28/1926, page 16; https://thecatholicnewsarchive.org/?a=d&d=TCT19261028-01.1.48'
OBIT = 'The Cincinnati Post 2/14/1977'
ROSTER = 'Official Roster of Ohio Soldiers, Sailors and Marines in the World War'
LIST = 'Army passenger list of the Leviathan'
THEO_ROWS = [  # date, as written, age, event, source
 ('1885-01-14', '1/14/1885', '', 'Born in Cincinnati', ''),
 ('1900', '', '15', '722 Laurel Street; in school', '1900 Census'),
 ('1904', '', '19', 'Graduated from St. Xavier College', CT),
 ('1904/1906', '1904 - 1906', '', 'Studied chemical, biological and physical sciences at the University of Cincinnati', CT),
 ('1906/1910', '1906 - 1910', '', 'Attended Johns Hopkins medical school in Baltimore, graduating in 1910', OBIT),
 ('1910', '', '25', '3466 Evans Place, now Cornell Place; in school', '1910 Census'),
 ('1910/1912', '1910 - 1912', '', 'Internship at Roosevelt Hospital, New York City, in the gynecological, pathological and surgical services', CT),
 ('1912-07-23', '', '27', 'Applied for a passport to go to Londonderry for up to two years. It describes him as 5 feet 6, with blue eyes, light hair and a fair complexion.', 'Passport application'),
 ('1912/1913', '1912 - 1913', '', 'Visited clinics in Scotland, England, Germany and Austria', CT),
 ('1913-04-03', '', '28', 'Arrived in Belgrade, Serbia, to help with Red Cross work', 'Certificate of registration of American citizen, Belgrade'),
 ('1913-04/1913-05', 'April & May 1913', '28', 'Volunteer surgeon with the Serbian Medical Corps in the Balkan War, at the military hospital in Kragujevac', 'The Cincinnati Post 7/25/1918; ' + CT),
 ('1913-08-26', '', '28', 'Landed in New York from Boulogne-sur-Mer, France, on the ship Noordam', 'Ship manifest'),
 ('1918-07-27', '', '33', 'Commissioned a first lieutenant in the Army Medical Corps. He was off to the Rockefeller Institute in New York for a course in treating infected wounds.', ROSTER + '; The Cincinnati Post 7/25/1918'),
 ('1918-09-25', '', '33', 'Promoted to captain. He served with Evacuation Hospital 34, then Base Hospitals 69 and 119.', ROSTER),
 ('1918-11-12', '', '33', 'Began his service overseas, the day after the Armistice. He was in France until the next summer.', ROSTER),
 ('1919-06-29', '', '34', 'Sailed home from Brest, France, on the Leviathan', LIST),
 ('1919-07-05', '', '34', 'Landed at Hoboken, New Jersey', LIST),
 ('1919-07-08', '', '34', 'Honorably discharged from the Army', ROSTER),
 ('1920', '', '35', '3466 Cornell Place; single; occupation - medical doctor, working on own account', '1920 Census'),
 ('1926', '', '41', 'Taught biology at the College of the Sacred Heart, Clifton', 'The Cincinnati Post 9/22/1926'),
 ('1927-02-10', '', '42', "On the surgery staff of St. Mary's Hospital, which had treated 2,706 patients the year before", 'The Cincinnati Enquirer 2/10/1927'),
 ('1929-01-11', '1929', '44', 'Mother, Fannie, died', ''),
 ('1930', '', '45', 'Cornell Place; single; occupation - physician & surgeon; World War veteran', '1930 Census'),
 ('1931-02-10', '', '46', "Quoted on the Post's front page about a patient who died after a fall: dressing in the dark, he had put both feet through one trouser leg", 'The Cincinnati Post 2/10/1931'),
 ('1935', '', '50', "Vice president of the staff at St. Mary's Hospital", 'Cincinnati Post 1/9/1936'),
 ('1935-12-25', '1935', '50', 'Father, William, died', ''),
 ('1936', '', '51', "President of the staff at St. Mary's Hospital", 'Cincinnati Post 1/9/1936; Cincinnati Enquirer, 10 Jan 1936'),
 ('1938-06-01', '', '53', "Honored with three other doctors for 25 years on the St. Mary's staff. J.J. Schmidt, his sister Elsa's husband, spoke for him at the dinner.", 'Cincinnati Enquirer 6/2/1938'),
 ('1940', '', '55', '3466 Cornell Place; owns home, home value $7,500; single, living with Laura, Eleanor & a servant; doctor in private practice, works 72hrs/wk, worked 52 wks in 1939', '1940 Census'),
 ('1940-11-07', '', '55', 'He, Laura and Eleanor sold the house at 3466 Cornell Place', 'Hamilton County property card'),
 ('1950', '', '65', '3121 Riddleview Lane; never married, living with a housekeeper; general practice physician, private practice, works 50hrs/wk', '1950 Census'),
 ('1951-12-25', '', '66', 'A Post columnist gave him a Christmas present: a letter from a patient calling him "kind, conscientious, patient always, never failing to make a call even in the hour of early morning." His office was at 22 W. Seventh Street.', 'The Cincinnati Post 12/25/1951'),
 ('1955', '', '70', 'Retired', OBIT),
 ('1977-02-12', '1977', '92', 'Died at home', OBIT),
 ('1977-02-16', '', '', 'Funeral: Bellarmine Chapel', OBIT),
 ('', '', '', "Burial: St. Mary's Cemetery", ''),
 ('', '', '', "Went back to general practice in Cincinnati after the war, and to his duties as an attending physician at St. Mary's Hospital", CT),
 ('', '', '', 'Taught biology at St. Xavier College', CT),
]
THEO_NOTES = """**Occupation**

- Physician and surgeon

**Adresses**

- 1900 · 722 Laurel Street
- 1910 · 3466 Evans Place
- 1920/1940 · 3466 Cornell Place
- 1941 · 1285 Crestwood Ave
- 1950 · 3121 Riddleview Lane, Apartment 2
- 1977 · 1960 Madison Road (St. Margaret Hall)
"""
ROWS = {  # person page -> [(old text, new text)]
 'william-h-wenning': [
  ('| ? | ???? |  | Married Francis Xavier Bruhl |  |', '| 1876-01-20 | 1/20/1876 | 25 | Married Fannie Bruhl |  |'),
  ('| 13A Evans Place; owns home', '| 3466 Evans Place, now Cornell Place; owns home'),
  ('- 1910 · 13A Evans Place', '- 1910 · 3466 Evans Place')],
}

def cover(data):
    """cover the Social Security number on the headstone application"""
    im = Image.open(io.BytesIO(data)).convert('RGB')
    assert im.size == (1617, 1003)
    d = ImageDraw.Draw(im)
    d.rectangle((50, 664, 412, 702), fill=(222, 216, 204))
    d.text((60, 670), 'number removed for this website', fill=(70, 60, 50), font=ImageFont.load_default(20))
    b = io.BytesIO()
    im.save(b, 'PNG')
    return b.getvalue()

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
    data = z.read(f'word/media/image{n}.png')
    if n == 4:
        data = cover(data)
    (CONV / f'images/{stem}.png').write_bytes(data)
    if text:
        (CONV / f'ocr/{stem}.txt').write_text(text + '\n')
    w, h = Image.open(io.BytesIO(data)).size
    fresh.append(dict.fromkeys(fields, '') | dict(source_doc=DOC, doc_slug=SLUG, position=k, file=f'images/{stem}.png',
        duplicate_of_earlier='False', caption=cap, caption_basis='read from the image and its heading in the doc', kind=kind,
        ocr_text=f'ocr/{stem}.txt' if text else '', cropped_in_word='False', width=w, height=h, original_media=f'word/media/image{n}.png',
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
            file=r['file'], link='confirmed', why=WHY, caption=r['caption'], source_doc=DOC, kind=r['kind']))
ip.write_text(json.dumps(idx, indent=1, ensure_ascii=False))
pf = [dict(person_id=pid, name=e['name'], in_family_json=True, file=x['file'], link=x['link'], kind=x.get('kind', ''),
           caption=x['caption'], source_doc=x['source_doc'], why=x['why']) for pid, e in idx.items() for x in e['files']]
write(CONV / 'index/people-files.csv', pf, list(pf[0]))
fpath = CONV / 'index/files-people.csv'
fp = [r for r in csv.DictReader(open(fpath, newline='')) if f'/{SLUG}/' not in r['file']]
fp += [dict(file=r['file'], caption=r['caption'], kind=r['kind'], source_docs=DOC, people=r['people'], ocr_text=r['ocr_text']) for r in fresh]
write(fpath, fp, list(fp[0]))

# person pages
p = CONV / f'people/{THEO}.md'
t = p.read_text()
table = '\n'.join('| ' + ' | '.join(r) + ' |' for r in THEO_ROWS)
t, a = re.subn(r'(\| Date \| As written \| Age \| Event \| Source \|\n\|[-|]+\|\n)(?:\|.*\n)+', lambda m: m[1] + table + '\n', t, count=1)
t, b = re.subn(r'(## Other notes from the tab\n\n).*?(?=\n## )', lambda m: m[1] + THEO_NOTES, t, count=1, flags=re.S)
assert a == b == 1
p.write_text(t)
for pid, subs in ROWS.items():
    p = CONV / f'people/{pid}.md'
    t = p.read_text()
    for old, new in subs:
        if old in t:
            t = t.replace(old, new, 1)
        elif new not in t:
            raise SystemExit(f'{pid}: row not found: {old}')
    p.write_text(t)

md = ["# Dr. Theodore Wenning, December 2026 (Updated Wenning 12_24.docx)", '', "Images in document order. Kristen's timeline is on his person page.", '']
for r in fresh:
    md += [f"![{r['caption']}](../{r['file']})", '', r['caption'], '']
(CONV / f'sources/{SLUG}.md').write_text('\n'.join(md))
print(len(fresh), 'new images,', len({r['file'] for r in rows}), 'images in all')
