# Caption fixes from pass two. In the Word docs a run of images shares the next
# caption, and some runs mix in yearbook pages, official records or clippings from
# other years. These fixes come from reading the text inside each image (OCR),
# checked against life dates in working/data/family.json.
# key: (doc slug, image position) -> (new caption, why)
# Anything not certain is left alone and listed in open-questions.md instead.

CAPTION_FIXES = {
    # Papa: images 4-8 sat under "The Enquirer 21 Oct 1934" (which is image 9).
    ('papa', 4): ('Xavier Musketeer yearbook, 1935, page 148 (senior activities list)',
                  'page text: senior list incl. "SCHMIDT, THOMAS J." and "Page one hundred forty-eight"'),
    ('papa', 5): ('Xavier Musketeer yearbook, 1935 (Senior Class President)',
                  'page text: "MUSKETEER ... THOMAS J. SCHMIDT ... President Senior Class"'),
    ('papa', 6): ('Xavier Musketeer yearbook, 1935 (Class of 1935 photo)',
                  'page text: "XAVIER, 1935 ... The Class of 1935"'),
    ('papa', 7): ('Xavier Musketeer yearbook, 1933 (Sophomore Class President)',
                  'page text: "Sophomore Class President ... the scholastic year 1932-33"; year of the book inferred'),
    ('papa', 8): ('Xavier Musketeer yearbook, 1933 (Sophomore A-B class photo)',
                  'page text: "The MUSKETEER Sophomore A-B"; same class year as image 7; year of the book inferred'),
    # Gerhardt: image 6 is his own 1923 death notice, not the 11/8/1925 page (image 7).
    ('gerhardt-schmidt', 6): ('Cincinnati Enquirer, January 1923 (death notice of Gerhard Schmidt)',
                              'text: "Gerhard Schmidt ... Saturday, January 27 ... aged 81"; he died 1923-01-27'),
    # Gerhardt 12-15: probate papers for his estate, not the 12/20/1930 clipping (image 16).
    ('gerhardt-schmidt', 12): ('Hamilton County probate record: inventory of the estate of Gerhard Schmidt',
                               'text: "INVENTORY OF ESTATE ... the estate of Gerhard Schmidt deceased"'),
    ('gerhardt-schmidt', 13): ('Hamilton County probate record: inventory of the estate of Gerhard Schmidt (continued)',
                               'text: "the Estate of Gerhard Schmidt deceased"'),
    ('gerhardt-schmidt', 14): ('Hamilton County probate record (Gerhard Schmidt estate, continued)',
                               'text: "PROBATE COURT" form; same run as images 12-13'),
    ('gerhardt-schmidt', 15): ('Official record form (Gerhard Schmidt estate papers, continued)',
                               'text: printed form "THIS IS A PERMANENT RECORD"; same run as images 12-14'),
    # Gerhardt/JJ 23: the 1938 "Milk Firm To Lose Official" story; 24 is the 1931 hospital benefit.
    ('gerhardt-schmidt', 23): ('Cincinnati Enquirer 3/20/1938 ("Milk Firm To Lose Official")',
                               'same article as JJ Schmidt images 8-10, captioned 3/20/1938 there'),
    ('jj-schmidt', 23): ('Cincinnati Enquirer 3/20/1938 ("Milk Firm To Lose Official")',
                         'same article as JJ Schmidt images 8-10, captioned 3/20/1938 there'),
    # JJ 14: cemetery society interment form, not the 4/16/1937 clipping (image 15).
    ('jj-schmidt', 14): ('Cincinnati Catholic Cemetery Society interment record: John J. Schmidt, died 11/20/1961',
                         'text: "Name of Deceased John J. Schmidt ... Date of Death 11/20/61"'),
    # Schmidt doc 1: death certificate, not the 11/18/1930 notice (image 2).
    ('schmidt', 1): ('Ohio certificate of death (probably Lillian Schmidt, 1930)',
                     'text: "CERTIFICATE OF DEATH"; shares the run with Lillian\'s 11/16/1930 death notice; name not readable'),
    # Peter O'Shaughnessy 8: Kentucky marriage license, not the 1854 land assessment (image 9).
    ('peter-oshaughnessy', 8): ('Commonwealth of Kentucky marriage license (O\'Shaughnessy; date not readable)',
                                'text: "THE COMMONWEALTH OF KENTUCKY ... TO ANY MINISTER OF THE GOSPEL ... TO SOLEMNIZE MATRIMONY"'),
    # Sam 3: Paul Benedict's obituary, decades after the 1971 wedding.
    ('sam', 3): ('Obituary of Paul Cannon Benedict, died March 5, about 2017 (paper not shown)',
                 'text: "Paul Cannon Benedict, 68 ... died March 5 ... wife of 46 years Mary Anne (nee Schmidt)"; married 1971 so about 2017'),
    # Schmidt uncles 11: Fr. Robert W. Schmidt's 1999 obituary, not the 1927 St. X yearbook (image 12).
    ('schmidt-uncles-and-aunt', 11): ('The Cincinnati Enquirer, July 1999 (obituary of Rev. Robert W. Schmidt, S.J.)',
                                      'text: "BY NICOLE HAMILTON The Cincinnati Enquirer ... died Thursday, July 15 ... He was 90 ... born in 1909"'),
    # Uihlein 22: Rose Uihlein's 1934 obituary, not the 1914 wedding (images 23-25).
    ('uihlein', 22): ('Obituary of Mrs. Rose Uihlein, 1934 (paper not shown)',
                      'text: "MRS. ROSE UIHLEIN, MUSICIAN, DIES AT 70 ... wife of Julius Uihlein"; Euphronia Rose Wetterer Uihlein 1863-1934'),
    # Wenning 1-2: estate inventory of Lizette (Elizabeth Goas) Wenning, sworn Sept 1917.
    ('wenning', 1): ('Hamilton County probate record: inventory of the estate of Lizette Wenning, September 1917',
                     'text: "80952. LIZETTE WENNING, Inventory of Estate ... 19th day of September A D 1917"'),
    ('wenning', 2): ('Hamilton County probate record: estate of Lisette Wenning (continued), 1917',
                     'text: "the said Lisette Wenning deceased"'),
    # Wenning 15-16: death certificates, not the 2/4/1941 obituary (image 17).
    ('wenning', 15): ('Florida standard certificate of death (name not readable)',
                      'text: "State Board of Health of Florida ... STANDARD CERTIFICATE OF DEATH"'),
    ('wenning', 16): ('Ohio certificate of death (probably Laura Wenning, 1941)',
                      'text: "STATE OF OHIO ... CERTIFICATE OF DEATH"; shares the run with Laura\'s 1941 obituary; name not readable'),
    # Wenning 35-36: estate inventory papers for Frances (Fannie Bruhl) Wenning, 1929.
    ('wenning', 35): ('Hamilton County probate record: inventory of estate (Frances X. Wenning, 1929)',
                      'text: "INVENTORY OF ESTATE ... the estate of ... Wenning deceased"; image 37 is her will story'),
    ('wenning', 36): ('Hamilton County probate record: estate inventory (Frances X. Wenning, continued)',
                      'text: list of securities; same run as image 35'),
    # William P. & Marie 6 and 8: Marie's 1971 obituary and death notice.
    ('william-p-oshaughnessy-and-marie-uihlein', 6): ('Obituary of Mrs. Marie Uihlein O\'Shaughnessy, 1971 (paper not shown)',
                                                      'text: "Mrs. O\'Shaughnessy former resident dies ... survived by one daughter Mrs. Thomas Schmidt ... brother H. C. Uihlein"; she died 1971'),
    ('william-p-oshaughnessy-and-marie-uihlein', 8): ('Death notice of Marie O\'Shaughnessy, 1971 (paper not shown)',
                                                      'text: "Marie, widow of the late William O\'Shaughnessy of Lawrenceburg ... sister of Mr. H. C. Uihlein"'),
    # Settled 2026-12-22 under Jim's rules (best-supported date; mark estimates).
    ('wenning', 3): ('The Catholic Telegraph 8/16/1917',
                     'Lizette Goas Wenning died 1917-08-14; 8/16/1917 was a Thursday, the Telegraph day; 1919 is a typo (Q59)'),
    ('eugene-oshaughnessy', 5): ('The Aurora Bulletin, about 1934 (estimated)',
                                 'the story mentions Seagram and repeal, so about 1934 (Q72, estimate)'),
    ('eugene-oshaughnessy', 6): ('The Aurora Bulletin, about 1934 (estimated)',
                                 'same clipping as image 5 (Q72, estimate)'),
    ('papa', 15): ('Tennis team photo, probably from a Xavier or St. Xavier yearbook (year unknown)',
                  'seated: Dorsey, Schmidt, McMullen; the 1943 caption belongs to the wedding clipping next to it (Q84, estimate)'),
    ('jj-schmidt', 7): ('Cincinnati Post 8/4/1956',
                        'his 80th birthday and 50th anniversary were in 1956 (born 1876, married 1906) (Q73)'),
}

# Kind of item, from the fixed caption or the image text. First match wins.
# Everything else is 'clipping or photo'.
KIND_RULES = [
    ('yearbook page', r'MUSK\s?ETEER|XAVIER, 19\d\d|Page one hundred|^\s*Xavier Musketeer yearbook'),
    ('death certificate', r'CERTIFICATE\s+OF\s+DEATH|certificate of death'),
    ('probate record', r'INVENTORY\s+O\w\s+ESTATE|PROBATE\s+CO|Inventory of Estate|probate record|Minister.s License'),
    ('cemetery record', r'Cemetery Society|interment record'),
    ('marriage record', r'SOLEMNIZE|MATRIMONY|MARRIAGE LICENSE|marriage license'),
    ('census record', r'\bCENSUS\b(?!.*CERTIFICATE)|ENUMERATION'),
    ('military record', r'REGISTRATION C\w+D|REGISTRAR|PASSENGER LIST|PORT OF EMBARKATION|Tall, medium, or short'),
]

# Who the fixed item is about, checked by hand against the image text.
# key -> list of (person id, link level). 'confirmed' = the text names them as the subject.
SUBJECTS = {
    ('papa', 4): [('thomas-j-schmidt', 'confirmed')], ('papa', 5): [('thomas-j-schmidt', 'confirmed')],
    ('papa', 6): [('thomas-j-schmidt', 'confirmed')], ('papa', 7): [('thomas-j-schmidt', 'confirmed')],
    ('papa', 8): [('thomas-j-schmidt', 'confirmed')],
    ('gerhardt-schmidt', 6): [('gerhardt-schmidt', 'confirmed')],
    ('gerhardt-schmidt', 12): [('gerhardt-schmidt', 'confirmed')],
    ('gerhardt-schmidt', 13): [('gerhardt-schmidt', 'confirmed')],
    ('gerhardt-schmidt', 14): [('gerhardt-schmidt', 'likely')],
    ('gerhardt-schmidt', 15): [('gerhardt-schmidt', 'likely')],
    ('gerhardt-schmidt', 23): [('jj-schmidt', 'confirmed')], ('jj-schmidt', 23): [('jj-schmidt', 'confirmed')],
    ('jj-schmidt', 14): [('jj-schmidt', 'confirmed')],
    ('schmidt', 1): [('lillian-schmidt', 'uncertain')],
    ('peter-oshaughnessy', 8): [('peter-oshaughnessy', 'uncertain')],
    ('sam', 3): [('paul-benedict', 'confirmed'), ('mary-ann-schmidt-benedict', 'confirmed')],
    ('schmidt-uncles-and-aunt', 11): [('fr-robert-schmidt-sj', 'confirmed')],
    ('uihlein', 22): [('euphronia-rose-uihlein', 'confirmed')],
    ('wenning', 1): [('elizabeth-goas-wenning', 'confirmed')], ('wenning', 2): [('elizabeth-goas-wenning', 'confirmed')],
    ('wenning', 15): [],
    ('wenning', 16): [('laura-wenning', 'uncertain')],
    ('wenning', 35): [('fannie-bruhl-wenning', 'uncertain')], ('wenning', 36): [('fannie-bruhl-wenning', 'uncertain')],
    ('william-p-oshaughnessy-and-marie-uihlein', 6): [('marie-agatha-uihlein-oshaughnessy', 'confirmed')],
    ('william-p-oshaughnessy-and-marie-uihlein', 8): [('marie-agatha-uihlein-oshaughnessy', 'confirmed')],
}

# Captions that were missing, or only a web address or an abbreviation (Jim, 2026-12-27). Each was written from the
# image itself. Applied by tidy_text_2026_12.py, and by build.py through CAPTION_FIXES.
TIDY_CAPTIONS = {
    ('st-marys-hospital', 1): ('St. Mary\'s Hospital, Cincinnati (postcard, "Betts Street Hospital")', 'printed on the card'),
    ('st-marys-hospital', 2): ('St. Mary\'s Hospital, Betts and Linn Streets, Cincinnati', 'same building as image 1; streets from the document\'s text'),
    ('st-x-church-and-college', 1): ('St. Xavier\'s Church and College, Sycamore Street, Cincinnati (postcard, 1910)', 'printed on the card'),
    ('uihlein', 18): ('Cincinnati Enquirer 7/1/1944 (the will of Julius Uihlein)', 'the caption was a stray backslash; paper and date were its label'),
    ('uihlein', 28): ('Death notice of Rose Uihlein Eckert, November 1970 (paper not shown)', 'text: "Sunday, November 29, 1970"'),
    ('wwi', 1): ('Army passenger list of the Venezia, Marseille to Brooklyn, March 1919 (Eugene O\'Shaughnessy, line 4)', 'read from the form'),
    ('wwi', 2): ('WWI draft registration card of Eugene O\'Shaughnessy, 5 June 1917', 'read from the card; date from image 3'),
    ('wwi', 3): ('WWI draft registration card of Eugene O\'Shaughnessy, 5 June 1917 (back)', 'registrar\'s report, dated June 5 1917'),
    ('celeste', 1): ('Professor Celeste O\'Shaughnessy, 1956 (Thomas More University Archives)', 'printed under the photo'),
    ('celeste', 21): ('The Lawrenceburg Press 6/21/1956 (Miss O\'Shaughnessy enrolls at Notre Dame)', 'TLP = The Lawrenceburg Press; headline'),
    ('jj-schmidt', 4): ('Butter, Cheese & Egg Journal, 19 May 1926, page 16 (J.J. Schmidt to speak on ice cream)', 'page header and text'),
    ('rosemary-schmidt', 1): ('The Mother Seton Journal, April 1932, page 7 (Rosemary\'s poem "Nature")', 'page header and text'),
    ('rosemary-schmidt', 2): ('The Mother Seton Journal, February 1932, page 7 (Rosemary\'s "Do You Follow This Plan?")', 'page header and text'),
    ('schmidt', 9): ('Cincinnati Catholic Cemetery Society interment record: Mary (Mayme) Schmidt Meyer, 1 October 1957', 'read from the form; the caption was only "Family Search"'),
    ('schmidt', 21): ('Hamilton County probate record: inventory of the estate of George J. Tobin, 25 April 1922', 'read from the form'),
    ('oshaughnessy-girls', 5): ('The Washington Post, February 1907 (Celeste O\'Shaughnessy to become a nun)', 'text: "Special to The Washington Post ... Jan 31", about a Saturday ceremony; the caption was cut off at "The Ci"'),
    # the two advertisements: paper and date here, what is advertised in TIDY_LABELS
    ('wenning-2026-12', 19): ('The Catholic Telegraph 10/28/1926', 'same page as Dr. Wenning\'s profile'),
    ('wenning-2026-12', 24): ('The Catholic Telegraph 10/28/1926', 'same page as Dr. Wenning\'s profile'),
}
CAPTION_FIXES.update(TIDY_CAPTIONS)
# The headline of a clipping, shown under the paper and date (Jim, 2026-12-28). Applied by tidy_text_2026_12.py.
TIDY_LABELS = {
    ('wenning-2026-12', 16): 'Death notice: Dr. Theodore Wenning',
    ('wenning-2026-12', 17): '“New Officers Installed” at St. Mary’s Hospital',
    ('wenning-2026-12', 18): '“Mixup in Dressing Blamed for Death”',
    ('wenning-2026-12', 19): 'Advertisement: College of the Sacred Heart, Clifton',
    ('wenning-2026-12', 20): '“A Present for an M.D.”, from the Cincinnatus column',
    ('wenning-2026-12', 21): '“Honor Veteran Doctors”',
    ('wenning-2026-12', 23): '“Doctor Honored”: St. Mary’s Hospital gives testimonial to Dr. William Wenning',
    ('wenning-2026-12', 24): 'Advertisement: Mount Notre Dame Academy, Reading',
}
TIDY_KINDS = {('wwi', 2): 'military record', ('wwi', 3): 'military record', ('schmidt', 21): 'probate record',
              ('st-x-church-and-college', 1): 'photo or image (little or no text)'}
