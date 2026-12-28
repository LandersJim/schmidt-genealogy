"""Hand-curated facts for family.json, read from the 74 person pages (2026-12-19).

Dates and places here override what the builder reads from the timeline rows.
Anything marked guess=... is an inference, not a fact stated in the sources.
The two family-tree PDFs (sources/family-trees.md) are the source of truth (Jim, 2026-12-19):
where a tree year differs from the notes, the tree wins and the notes value is kept as page_says.
"""
TREE = 'Family tree (raw inputs, 2026-12-19)'
JIM = 'Jim Landers, 2026-12-19'
# Photo from Jim, 27 Dec 2026 (images/bruhl-2026-12/bruhl-2026-12-16.png); he approved the two older couples on 28 Dec 2026. Writer and date unknown.
CHART = 'Handwritten Brühl family chart, in German, undated'

# ---------------------------------------------------------------------------
# People. key = stable id (page ids reused; new ids for people without a page).
# name: given / middle / surname (birth surname) / married (surname by marriage)
# born / died: dict(date=ISO, place=..., approx=True, guess=reason, source=...)
# ---------------------------------------------------------------------------
P = {}


def p(id, given, surname, middle=None, married=None, sex=None, nick=None, prefix=None, suffix=None,
      born=None, died=None, aka=None, note=None, guess=None, religious=None, call=None):
    P[id] = {k: v for k, v in dict(given=given, middle=middle, surname=surname, married=married, sex=sex,
                                   nick=nick or [], prefix=prefix, suffix=suffix, born=born, died=died,
                                   aka=aka or [], note=note, guess=guess, religious=religious, call=call).items()
             if v not in (None, [])}


H = 'Good Samaritan Hospital, Cincinnati, OH'

# ----------------------------- Schmidt -------------------------------------
p('gerhardt-schmidt', 'Gerhardt', 'Schmidt', sex='M', aka=['Gerhard'],
  born=dict(place='Hannover, Lower Saxony, Germany'))
p('john-schmidt-father-of-gerhardt', 'John', 'Schmidt', sex='M',
  note='Father of Gerhardt Schmidt. Known only from Gerhardt\'s 1923 death certificate, where Gerhardt\'s widow Angela gave the name and said he was born in Germany.')
p('angela-nadermann-schmidt', 'Angela', 'Nadermann', married='Schmidt', sex='F', aka=['Eugel', 'Angela Naderman'],
  born=dict(place='Hannover, Germany'))
p('jj-schmidt', 'John', 'Schmidt', middle='Joseph', sex='M', nick=['J.J.'], born=dict(date='1877', source=TREE), died=dict(place=H))
p('lillian-schmidt', 'Lillian', 'Schmidt', middle='Elizabeth', sex='F', aka=['Elizabeth Schmidt'],
  note='Listed as "Elizabeth" on the 1920 and 1930 censuses.')
p('mayme-schmidt-meyer', 'Mary', 'Schmidt', married='Meyer', sex='F', nick=['Mayme'])
p('clara-schmidt-kiefer', 'Clara', 'Schmidt', middle='R.', married='Kiefer', sex='F')
p('cecilia-schmidt-tobin', 'Cecilia', 'Schmidt', middle='E.', married='Tobin', sex='F', aka=['Cecelia'])
p('elsa-wenning-schmidt', 'Mary', 'Wenning', middle='Elsa', call='Elsa', married='Schmidt', sex='F', nick=['Elsa'],
  aka=['Maria Elizabeth Wenning'], born=dict(date='1881', source=TREE),
  died=dict(date='1962-10-27', place=H, source='Ted\'s tab gives the full date; Elsa\'s own tab says 1962'),
  note='The family tree names her Mary Elsa Wenning. Merged with the "Maria Elizabeth Wenning" page (same birth date '
       'in the notes, 1880-11-13); the tree has no separate Maria Elizabeth.')
p('ted-schmidt', 'Theodore', 'Schmidt', middle='Gerard', sex='M', nick=['Ted'], died=dict(place=H))
p('clara-schrand-schmidt', 'Clara', 'Schrand', middle='Phyllis', married='Schmidt', sex='F', died=dict(place=H))
p('fr-robert-schmidt-sj', 'Robert', 'Schmidt', middle='William', sex='M', nick=['Bob'], prefix='Fr.', suffix='SJ',
  religious='Jesuit priest, ordained 1942-06-17')
p('fr-william-schmidt-sj', 'William', 'Schmidt', middle='John', sex='M', nick=['Bill'], prefix='Fr.', suffix='SJ',
  died=dict(place='Oak Park, IL'), religious='Jesuit priest, ordained 1943-06-16 at West Baden College, IN')
p('thomas-j-schmidt', 'Thomas', 'Schmidt', middle='Joseph', sex='M', nick=['Papa', 'Tom'])
p('dr-richard-schmidt', 'Richard', 'Schmidt', middle='Thomas Francis', sex='M', nick=['Dick'], prefix='Dr.',
  died=dict(place='Les Cheneaux, MI'))
p('peg-manchester-schmidt', 'Margaret', 'Manchester', married='Schmidt', sex='F', nick=['Peg', 'Peggy'], died=dict(place=H),
  note='The Schmidt tree shows her as "Living"; her tab records her death in 1984 (Cincinnati Enquirer 10/29/1984).')
p('betty-schmidt-schoettinger', 'Mary', 'Schmidt', middle='Elizabeth', married='Schoettinger', sex='F', nick=['Betty'])
p('robert-schoettinger', 'Robert', 'Schoettinger', middle='Anthony', sex='M')
p('william-anthony-meyer', 'William', 'Meyer', middle='Anthony', sex='M', died=dict(place='Bethesda Oak Hospital, Cincinnati, OH'))
p('joseph-peter-kiefer', 'Joseph', 'Kiefer', middle='Peter', sex='M', died=dict(place=H))
p('george-joseph-tobin', 'George', 'Tobin', middle='Joseph', sex='M', born=dict(place='Ohio'))
p('william-j-schmidt-ii', 'William', 'Schmidt', middle='John', suffix='II', sex='M', nick=['Dad', 'Bill'],
  note='Grandchildren: Jack and Quincy Landers; Connor, Hannah and Elliot William Brown.')
p('mary-beth-braeuning-schmidt', 'Marybeth', 'Braeuning', married='Schmidt', sex='F', nick=['Mom', 'Beth'], aka=['Mary Beth Braeuning', 'Beth Braeuning'],
  born=dict(date='1956', source=TREE))
p('mary-ann-schmidt-benedict', 'Mary Anne', 'Schmidt', aka=['Mary Ann'], married='Benedict', sex='F', nick=['Sam'],
  born=dict(date='1948-02-07', source='The Cincinnati Post 2/12/1948'))
# no page
p('tom-schmidt', 'Thomas', 'Schmidt', middle='J.', suffix='II', call='Tom', sex='M', nick=['Tom'], born=dict(date='1945-01-16', place='Connecticut',
  source="Tom's birth certificate"),
  note="Dad's older brother. The Schmidt tree names him Thomas J Schmidt, II.")
p('linda-diane-crider', 'Linda', 'Crider', middle='Diane', married='Schmidt', sex='F', born=dict(date='1950', source=TREE))
p('paul-benedict', 'Paul', 'Benedict', middle='C.', sex='M', born=dict(date='1949', source=TREE), died=dict(date='2017', source=TREE))
p('laura-schmidt', 'Laura', 'Schmidt', married='Landers', sex='F', born=dict(date='1982-06-05'))
p('jim-landers', 'James', 'Landers', middle='David', call='Jim', sex='M', nick=['Jim'], born=dict(date='1981-04-22', source=JIM))
p('jack-landers', 'Jackson', 'Landers', middle='Robert', call='Jack', sex='M', nick=['Jack'], born=dict(date='2009'))  # birth year only (Jim, 2026-12-27)
p('quincy-landers', 'Quincy', 'Landers', middle='James', sex='M', born=dict(date='2012'))  # birth year only (Jim, 2026-12-27)
p('kristen-schmidt', 'Kristen', 'Schmidt', middle='Elizabeth', married='Oelrich', sex='F', born=dict(date='1984-11-30'))
p('patrick-oelrich', 'Patrick', 'Oelrich', middle='Ray', sex='M', born=dict(date='1984-08-23'))
p('juliane-schmidt', 'Juliane', 'Schmidt', middle='Rose', married='Brown', sex='F', born=dict(date='1986-02-12'))
p('larry-brown', 'Larry', 'Brown', middle='Alan', suffix='Jr.', sex='M', born=dict(date='1981-01-28'))
# birth years only for these three as well, here and on the site (Jim, 2026-12-27)
p('connor-brown', 'Connor', 'Brown', middle='Lawrence', sex='M', born=dict(date='2013'))
p('hannah-brown', 'Hannah', 'Brown', middle='Rose', sex='F', born=dict(date='2015'))
p('elliot-brown', 'Elliot', 'Brown', middle='William', sex='M', born=dict(date='2017'))
p('heinrich-nadermann', 'Heinrich', 'Nadermann', sex='M')
p('mary-dames-nadermann', 'Mary', 'Dames', married='Nadermann', sex='F')
p('schmidt-child-unknown', 'Infant', 'Schmidt', note='Sixth child implied by the 1900 census (6 births, 5 living) for Angela. No other record has turned up; the child most likely died within days of birth.',
  guess='Implied by the 1900 census only')
p('joseph-j-schrand', 'Joseph', 'Schrand', middle='J.', sex='M')
p('mary-tillan-schrand', 'Mary', 'Tillan', married='Schrand', sex='F')
p('michael-richard-schmidt', 'Michael', 'Schmidt', middle='Richard', sex='M', nick=['Mike'],
  born=dict(date='1951'), died=dict(date='2025-03-21', age='73', place='Cincinnati, OH', source='Obituary, March 2025'))
p('marcie-schmidt', 'Marcie', 'Schmidt', middle='M.', sex='F')
p('raymond-manchester', 'Raymond', 'Manchester', middle='Day', sex='M', died=dict(date='1929'))
p('minnie-keye-manchester', 'Minnie', 'Keye', married='Manchester', sex='F', died=dict(date='1964'))
p('kristen-schmidt-brady', 'Kristen', 'Schmidt', married='Brady', sex='F')
p('gregory-schmidt', 'Gregory', 'Schmidt', sex='M', nick=['Greg'])
p('john-j-schmidt', 'John', 'Schmidt', middle='J.', sex='M', born=dict(date='1960-11-25'))
p('steve-schmidt', 'Steve', 'Schmidt', sex='M')
p('arthur-schoettinger', 'Arthur', 'Schoettinger', sex='M')
p('marie-schoenberger-schoettinger', 'Marie', 'Schoenberger', married='Schoettinger', sex='F', aka=['Marie Schoettinger-Johnson'],
  died=dict(date='1979', approx=True))
p('lisa-schoettinger-habel', 'Lisa', 'Schoettinger', middle='Marie', married='Habel', sex='F', born=dict(date='1957'))
p('laura-schoettinger-randall-tepe', 'Laura', 'Schoettinger', married='Randall-Tepe', sex='F', born=dict(date='1959'))
p('julie-schoettinger-chimenti', 'Julie', 'Schoettinger', married='Chimenti', sex='F', born=dict(date='1961'))
p('paul-schoettinger', 'Paul', 'Schoettinger', sex='M', born=dict(date='1962', approx=True))
p('tressa-schoettinger-leahy', 'Tressa', 'Schoettinger', middle='Mary', married='Leahy', sex='F', born=dict(date='1964'))
p('ted-schoettinger', 'Ted', 'Schoettinger', middle='J.', sex='M', born=dict(date='1966'))
p('anthony-meyer', 'Anthony', 'Meyer', sex='M')
p('bernadina-naber-meyer', 'Bernadina', 'Naber', married='Meyer', sex='F')
p('william-anthony-meyer-jr', 'William', 'Meyer', middle='Anthony', suffix='Jr.', sex='M', born=dict(date='1912'),
  died=dict(date='1916-05', approx=True, place='Christ Hospital, Cincinnati, OH'))
p('paul-gerald-meyer', 'Paul', 'Meyer', middle='Gerald', sex='M', born=dict(date='1913'), died=dict(date='1978'))
p('mary-virginia-meyer', 'Mary Virginia', 'Meyer', sex='F', born=dict(date='1918'))
p('richard-john-meyer', 'Richard', 'Meyer', middle='John', sex='M', born=dict(date='1918'), died=dict(date='1928-07', approx=True, place=H))
p('peter-kiefer', 'Peter', 'Kiefer', sex='M')
p('catherine-vogel-kiefer', 'Catherine', 'Vogel', married='Kiefer', sex='F')
p('joseph-j-kiefer', 'Joseph', 'Kiefer', middle='J.', sex='M', nick=['Joe Jr'], born=dict(date='1912'), died=dict(date='1981'))
p('edward-gerard-kiefer', 'Edward', 'Kiefer', middle='Gerard', sex='M', nick=['Ed'], born=dict(date='1914'), died=dict(date='1992'))
p('rosemary-agnes-kiefer', 'Rosemary', 'Kiefer', middle='Agnes', sex='F', born=dict(date='1915-06-16'), died=dict(date='1991'))
p('helen-kiefer-kruse', 'Helen', 'Kiefer', middle='Marcia', married='Kruse', sex='F', born=dict(date='1922'), died=dict(date='1952'))
p('john-tobin', 'John', 'Tobin', sex='M')
p('ellen-haslam-tobin', 'Ellen', 'Haslam', married='Tobin', sex='F')
p('eleanore-tobin-bender', 'Eleanore', 'Tobin', middle='Angela', married='Bender', sex='F', aka=['Elenora'],
  born=dict(date='1916'), died=dict(date='1997'))
p('arthur-c-bender', 'Arthur', 'Bender', middle='C.', sex='M')
p('joan-vester', 'Joan', 'Vester', sex='F')
p('michael-james-habel', 'Michael', 'Habel', middle='James', sex='M')
p('judith-ann-spraul', 'Judith', 'Spraul', middle='Ann', sex='F')
# Mike's children, from his March 2025 obituary (Jim OK'd adding them 2026-12-24)
p('stephen-schmidt', 'Stephen', 'Schmidt', sex='M', note='Named in his father Mike\'s obituary, March 2025.')
p('julia-schmidt', 'Julia', 'Schmidt', sex='F',
  note='Died before her father, Mike. His March 2025 obituary asks for gifts to the scholarship fund in her name at St. Ursula Academy.')
p('jennifer-mary-burke', 'Jennifer', 'Burke', middle='Mary', sex='F')

# --------------------------- O'Shaughnessy --------------------------------
O = "O'Shaughnessy"
p('peter-oshaughnessy', 'Peter', O, sex='M', born=dict(place="Tullamore, King's County, Ireland"))
p('emma-daly-oshaughnessy', 'Emma', 'Daly', married=O, sex='F', died=dict(place='Newport, KY'))
p('victor-oshaughnessy', 'Victor', O, middle='Michael', sex='M', born=dict(place='Newport, KY'), died=dict(place=H))
p('agnes-haverscek-oshaughnessy', 'Agnes', 'Haversiek', middle='L.', married=O, sex='F', aka=['Agnes Haverscek'],
  born=dict(place='Lawrenceburg, IN'), died=dict(place='At home'))
p('mary-oshaughnessy-tocher', 'Mary', O, middle='Eleanor', married='Tocher', sex='F', born=dict(place='Newport, KY'),
  died=dict(place='Cook County, IL'))
p('james-p-tocher', 'James', 'Tocher', middle='P.', sex='M', born=dict(place='Lexington, KY'))
p('rita-oshaughnessy', 'Rita', O, middle='Emma', sex='F', died=dict(place=H))
p('mother-celeste-oshaughnessy', 'Celeste', O, middle='Marie', sex='F', prefix='Mother', suffix='SDP',
  nick=['Mother Celeste'], born=dict(place='Newport, KY'), died=dict(place="St. Luke Hospital, KY"),
  religious='Sister of Divine Providence; entered 1906; Provincial of St. Ann\'s 1937-1965',
  note="Not the same person as her niece Marie Celeste O'Shaughnessy (1915-1968).")
p('rosalia-oshaughnessy-bates', 'Rosalia', O, married='Bates', sex='F', aka=['Rosalie'], born=dict(place='Newport, KY'))
p('samuel-ogden-bates', 'Samuel', 'Bates', middle='Ogden', sex='M', born=dict(place='Ogden, AR'),
  died=dict(place='Baptist Memorial Hospital, Memphis, TN'))
p('john-oshaughnessy', 'John', O, sex='M', born=dict(date='1882', source=TREE))
p('william-peter-oshaughnessy', 'William', O, middle='Peter', sex='M', born=dict(place='Newport, KY'),
  died=dict(place='Lawrenceburg, IN'))
p('marie-agatha-uihlein-oshaughnessy', 'Marie', 'Uihlein', middle='Agatha', married=O, sex='F', aka=['Maria'],
  born=dict(date='1891', source=TREE), died=dict(date='1971', source=TREE))
p('eugene-oshaughnessy', 'Eugene', O, middle='Aloysius', sex='M', born=dict(place='Newport, KY'), died=dict(place=H))
p('florence-semrad-oshaughnessy', 'Florence', 'Semrad', middle='Emily', married=O, sex='F', aka=['Florence Simrad'],
  born=dict(place='Chicago, IL'))
p('marie-celeste-oshaughnessy', 'Marie Celeste', O, sex='F', nick=['Celeste'], born=dict(place='Indiana'), died=dict(place=H),
  note="Not the same person as her aunt Mother Celeste (1882-1971).")
p('rosemary-oshaughnessy-schmidt', 'Rosemary', O, married='Schmidt', sex='F', nick=["Dad's mother"],
  aka=["Rita Rose Marie O'Shaughnessy"], born=dict(date='1917-02-11'), died=dict(place='At home'),
  note='Her birth row and her mother\'s tab name her "Rita Rose Marie" at birth.')
p('william-peter-oshaughnessy-ii', 'William', O, middle='Peter', suffix='II', sex='M', nick=['Billie', 'W.P. Jr'])
p('ruth-klein-oshaughnessy', 'Ruth', 'Klein', middle='Hilda', married=O, sex='F')
p('lawrence-oshaughnessy', 'Lawrence', O, middle='Victor', sex='M', nick=['Larry'], born=dict(place='Indiana'))
p('charlotte-bracke-oshaughnessy', 'Charlotte', 'Bracke', married=O, sex='F')
p('donald-oshaughnessy', 'Donald', O, middle='Julius', sex='M', prefix='Rev.', nick=['Don', 'Julius'], died=dict(date='2013', source=TREE),
  note='Middle name Julius (confirmed by Jim). His parents\' tabs record his birth as "Julius is born".')
# no page
p('baby-oshaughnessy-1925', 'Baby', O, born=dict(date='1925-01-30', place=H), died=dict(date='1925-01-30', place=H),
  note='Died 5 hours after birth (prematurity). Death certificate, on Marie Agatha\'s tab.')
p('hugh-oshaughnessy', 'Hugh', O, sex='M', aka=['Hugh Shaughnessy'], died=dict(date='1875-12-03'))
p('bridgett-mcdermott', 'Bridgett', 'McDermott', married=O, sex='F')
p('esther-spain', 'Esther', O, married='Spain', sex='F', note='Remained in Ireland.')
p('michael-v-daly', 'Michael', 'Daly', middle='Victor', sex='M', aka=['M. V. Daly'], born=dict(date='1821'), died=dict(date='1898'))
p('mary-a-sullivan-daly', 'Mary', 'Sullivan', middle='A.', married='Daly', sex='F', aka=['Maria Agnes Sullivan'], born=dict(date='1835'), died=dict(date='1887'))
p('dorothy-tocher', 'Dorothy', 'Tocher', middle='Rose Mary', married='McFaul', sex='F', aka=['Dorothy Schulz'],
  born=dict(date='1907'), died=dict(date='2001'))
p('marilee-mcfaul', 'Marilee', 'McFaul', sex='F')
p('robert-mcfaul', 'Robert', 'McFaul', sex='M')
p('james-mcfaul', 'James', 'McFaul', sex='M')
p('martin-william-bates', 'Martin', 'Bates', middle='William', sex='M')
p('matilda-ogden-bates', 'Matilda', 'Ogden', married='Bates', sex='F')
p('winona-bates-tripp', 'Winona', 'Bates', middle='Miriam', married='Tripp', sex='F', born=dict(date='1911-05-18'), died=dict(date='1985'))
p('robert-paul-oshaughnessy', 'Robert', O, middle='Paul', prefix='Capt.', suffix='MD', sex='M',
  born=dict(date='1918-11-20', place='Chicago, IL'), died=dict(date='1987'))
p('marion-green', 'Marion', 'Green', sex='F', note='Of Aldershot, Hants, England.')
p('jacob-klein', 'Jacob', 'Klein', sex='M', born=dict(date='1883'), died=dict(date='1927'))
p('mary-barbara-mendel-klein', 'Mary', 'Mendel', middle='Barbara', married='Klein', sex='F', born=dict(date='1884'), died=dict(date='1966'))
p('mark-david-oshaughnessy', 'Mark', O, middle='David', sex='M', born=dict(date='1959'))
p('patricia-ann-oshaughnessy', 'Patricia', O, middle='Ann', sex='F', born=dict(date='1963'))
p('kathryn-ann-oshaughnessy', 'Kathryn', O, middle='Ann', sex='F', born=dict(date='1965'))
p('w-peter-oshaughnessy-iii', 'W. Peter', O, suffix='III', sex='M')
p('john-c-oshaughnessy', 'John', O, middle='C.', sex='M')
p('michael-d-oshaughnessy', 'Michael', O, middle='D.', sex='M')
p('daniel-joseph-oshaughnessy', 'Daniel', O, middle='Joseph', sex='M', born=dict(date='1950-09-13'))
p('michael-lawrence-oshaughnessy', 'Michael', O, middle='Lawrence', sex='M', born=dict(date='1949'), died=dict(date='2022'),
  note='Papa was his godfather (The Lawrenceburg Register 4/27/1950).')
p('meg-oshaughnessy-reid', 'Margaret', O, middle='Ann', married='Reid', sex='F', nick=['Meg'])
p('carolyn-oshaughnessy-waters', 'Carolyn', O, middle='Frances', married='Waters', sex='F', born=dict(date='1958'))
p('maureen-oshaughnessy-rowan', 'Maureen', O, middle='Elizabeth', married='Rowan', sex='F', born=dict(date='1952'))

# ------------------------------- Uihlein -----------------------------------
p('julius-uihlein-i', 'Julius', 'Uihlein', suffix='I', sex='M', aka=['Julius Uihlein Sr'], born=dict(date='1858', source=TREE))
p('euphronia-rose-uihlein', 'Euphronia', 'Wetterer', middle='Rose', married='Uihlein', sex='F', born=dict(date='1863', source=TREE))
p('julius-uihlein-ii', 'Julius', 'Uihlein', suffix='II', sex='M', nick=['Julius Jr'],
  born=dict(date='1888', source=TREE), died=dict(place='Richmond, IN'))
p('h-calmer-uihlein', 'Henry', 'Uihlein', middle='Calmer', call='Calmer', sex='M', nick=['Calmer'], aka=['H. Calmer Uihlein', 'Henry C Uihlein'],
  born=dict(date='1892', source=TREE))
p('robert-f-uihlein', 'Robert', 'Uihlein', middle='F.', sex='M', born=dict(date='1894', source=TREE), died=dict(date='1958', source=TREE))
p('rose-uihlein-eckert', 'Rose', 'Uihlein', middle='M.', married='Eckert', sex='F', born=dict(date='1897', source=TREE), died=dict(date='1970', place='Jewish Hospital', source=TREE))
p('julius-p-uihlein-iii', 'Julius', 'Uihlein', middle='P.', suffix='III', sex='M',
  born=dict(date='1920', approx=True, guess='From age 81 at death in 2002'))
p('capt-leo-uihlein', 'Leo', 'Uihlein', prefix='Capt.', sex='M',
  note='Older brother of Julius Uihlein I (Find a Grave; the notes and tree do not say). Born in Dromersheim, near Bingen, Germany. A fire company captain by 1892.')
p('marie-thoman-uihlein', 'Marie', 'Thoman', married='Uihlein', sex='F', born=dict(date='1891', source=TREE), died=dict(date='1975'))
p('paul-uihlein', 'Paul', 'Uihlein', sex='M')
p('horace-stephen-uihlein', 'Horace', 'Uihlein', middle='Stephen', sex='M')
p('margaret-ott-uihlein', 'Margaret', 'Ott', married='Uihlein', sex='F', born=dict(date='1906', source=TREE), died=dict(date='1997'))
p('elizabeth-longland-uihlein', 'Elizabeth', 'Longland', married='Uihlein', sex='F', born=dict(date='1896', source=TREE), died=dict(date='1962'))
p('howard-v-eckert', 'Howard', 'Eckert', middle='V.', suffix='Sr.', sex='M')
p('mary-eckert-jutze', 'Mary', 'Eckert', married='Jutze', sex='F')
p('howard-v-eckert-jr', 'Howard', 'Eckert', middle='V.', suffix='Jr.', sex='M')
p('elizabeth-b-schuch-uihlein', 'Elizabeth', 'Schuch', middle='B.', married='Uihlein', sex='F')
p('james-p-uihlein', 'James', 'Uihlein', middle='P.', sex='M', note='Of Fallbrook, CA.')
p('thomas-uihlein', 'Thomas', 'Uihlein', prefix='Dr.', sex='M')
p('agnes-uihlein', 'Agnes', 'Lister', married='Uihlein', sex='F', born=dict(place='England'), died=dict(date='1915'),
  note='Maiden name Lister and English birth from her children\'s Cincinnati birth records (1883, 1892) and Find a Grave.')
p('fred-uihlein', 'Fred', 'Uihlein', sex='M', note='Lieutenant in the Fire Department.')
p('daisy-uihlein', 'Daisy', 'Uihlein', sex='F')
p('catherine-uihlein-griffith', 'Catherine', 'Uihlein', married='Griffith', sex='F')
p('rose-uihlein-goodman', 'Rose', 'Uihlein', married='Goodman', sex='F', note='Of Cleveland. Written "Goodmand" in the notes.')
p('agnes-uihlein-timmerding', 'Agnes', 'Uihlein', married='Timmerding', sex='F', note='Of Covington.')

p('philippus-uihlein', 'Philippus', 'Uihlein', sex='M', aka=['Philip'], born=dict(date='1814', source=TREE), died=dict(date='1883', source=TREE))
p('mariae-c-thoully-uihlein', 'Mariae C.', 'Thoully', married='Uihlein', sex='F', born=dict(date='1818', source=TREE), died=dict(date='1897', source=TREE),
  guess='Possibly the "Kate" tab in Uihlein.xlsx (Maria Catharina); not confirmed')
p('john-wetterer', 'John', 'Wetterer', sex='M', born=dict(date='1834', source=TREE), died=dict(date='1911', source=TREE))
p('agatha-reiser-wetterer', 'Agatha', 'Reiser', married='Wetterer', sex='F', born=dict(date='1836', source=TREE), died=dict(date='1917', source=TREE))

# ------------------------------- Wenning -----------------------------------
p('wilhelm-wenning', 'Wilhelm', 'Wenning', sex='M', aka=['William Wenning'], born=dict(place='Westfalen, Prussia'),
  note='Baptised 1822-06-06 at Sankt Johannes, Altenberge, Westfalen.')
p('elizabeth-goas-wenning', 'Elizabeth', 'Goas', married='Wenning', sex='F', nick=['Lizzy'], aka=['Elizett', 'Lizette', 'Lizetta Goos'],
  born=dict(place='Hannover, Germany'), died=dict(place="St. Mary's Hospital, Cincinnati, OH"))
p('william-h-wenning', 'William', 'Wenning', middle='Henry', sex='M', prefix='Dr.', suffix='Sr.', aka=['Wilhelm Heinrich Wenning'],
  born=dict(date='1851', source=TREE))
p('fannie-bruhl-wenning', 'Francisca', 'Bruhl', middle='Xavier', married='Wenning', sex='F', nick=['Fannie'], aka=['Francis Xavier Bruhl', 'Frances X Bruehl'])
p('sylvia-wenning', 'Sylvia', 'Wenning', middle='Maria Magdalina', sex='F', born=dict(date='1876', source=TREE))
p('gustav-bruno-wenning', 'Gustav', 'Wenning', middle='Bruno', sex='M', aka=['Gustave'])
p('myra-wenning', 'Myra', 'Wenning', middle='Henrietta Charlotte', sex='F')
p('dr-theodore-wenning', 'Theodore', 'Wenning', middle='Heinrich', prefix='Dr.', sex='M', aka=['Theodore Henry', 'Theo'],
  note='The family tree calls him "Theodore H Wenning Jr", but his father was William H.; the "Jr" looks like a quirk of the tree.',
  born=dict(place='Cincinnati, OH'))
p('alma-wenning', 'Alma', 'Wenning', middle='Maria', sex='F', born=dict(date='1888', source=TREE), died=dict(place='St. Petersburg, FL'))
p('laura-wenning', 'Laura', 'Wenning', middle='Lizette', sex='F', aka=['Laura Elizabeth'])
p('margarette-wenning', 'Margarette', 'Wenning', middle='Bernardina', sex='F')
p('eleanor-wenning-davies', 'Eleanora', 'Wenning', middle='Maria', married='Davies', sex='F', nick=['Eleanor'], aka=['Elenor'], call='Eleanor',
  born=dict(date='1893', source=TREE))
p('edward-i-davies', 'Edward', 'Davies', middle='I.', sex='M', note='Of Clay Center, Kansas.')
# no page
p('nicolaus-wenning', 'Nicolaus', 'Wenning', middle='Joann', sex='M')
p('gertrudis-hillebrand-wenning', 'Gertrudis', 'Hillebrand', middle='Anna', married='Wenning', sex='F')
p('johann-heinrich-goas', 'Johann Heinrich', 'Goas', sex='M')
p('margaret-kohrs-goas', 'Margaret', 'Kohrs', middle='Anna', married='Goas', sex='F')
p('henriette-wenning-allard', 'Henriette', 'Wenning', married='Allard', sex='F', aka=['Henrietta'], born=dict(date='1852-01-22'), died=dict(date='1927'))
p('charles-c-wenning', 'Charles', 'Wenning', middle='C.', sex='M', born=dict(date='1855-11-26'), died=dict(date='1941'),
  note='Jeweler, Pennsylvania; arrested 1895 for receiving stolen jewelry.')
p('gustave-h-wenning', 'Gustave', 'Wenning', middle='H.', sex='M', aka=['August'], born=dict(date='1858'), died=dict(date='1893'))
p('emma-wenning', 'Emma', 'Wenning', sex='F', born=dict(date='1860'), died=dict(date='1877'))
p('louis-wenning', 'Louis', 'Wenning', sex='M', born=dict(date='1868'), died=dict(date='1942'), note='Printer, Covington, KY.')

# -------------------------------- Bruhl ------------------------------------
p('gustavus-bruhl', 'Gustavus', 'Bruhl', middle='A.', prefix='Dr.', sex='M', aka=['Gustav'], born=dict(place='Herdorf, Prussia'),
  died=dict(place="Theodore's house, 1301 John Street, Cincinnati, OH"))
p('magdalena-reis-bruhl', 'Magdalena', 'Reis', married='Bruhl', sex='F', nick=['Maggie'], born=dict(place='Ohio'))
p('leo-p-bruhl', 'Leo', 'Bruhl', middle='P.', sex='M')
p('charles-w-bruhl', 'Charles', 'Bruhl', middle='W.', sex='M')
p('kittie-deepe-bruhl', 'Catherine', 'Deepe', middle='Elizabeth', married='Bruhl', sex='F', nick=['Kittie'], aka=['Kittie Deppe'])
# Kittie's parents, from Kristen's Bruhl document, December 2026
p('henrich-anton-deepe', 'Henrich Anton', 'Deepe', sex='M')
p('catherine-thieman-deepe', 'Catherine', 'Thieman', married='Deepe', sex='F')
p('theodore-a-bruhl', 'Theodore', 'Bruhl', middle='Anthony', sex='M', nick=['Theo'], died=dict(place=H))
p('oscar-bruhl', 'Oscar', 'Bruhl', middle='Frederic', sex='M')
# no page
p('johann-peter-bruhl', 'Johann Peter', 'Bruhl', sex='M', aka=['Johanni Petro Bruhl', 'Johann P Brühl'], born=dict(date='1793', source=TREE), died=dict(date='1861', source=TREE))
p('peter-r-bruehl-sr', 'Peter Regulatus', 'Bruhl', sex='M', aka=['Peter R. Bruehl Sr.', 'Peter Regulatus Brühl'], born=dict(date='1765', source=TREE), died=dict(date='1853', source=TREE))
p('maria-m-roeder', 'Maria Margarete', 'Roeder', married='Bruhl', sex='F', aka=['Maria M. Roeder', 'Maria Marg. Röder', 'Röderin'], born=dict(date='1771', source=TREE), died=dict(date='1807', source=TREE))
p('johann-peter-bruhl-1727', 'Johann Peter', 'Bruhl', sex='M', aka=['Johann Peter Brühl'], born=dict(date='1727-11-16', place='Kirchen (Sieg), Germany', source=CHART),
  died=dict(date='1778-03-26', place='Herdorf, Germany', source=CHART))
p('anna-maria-assmann-bruhl', 'Anna Maria', 'Assmann', married='Bruhl', sex='F', born=dict(date='1741-08-06', place='Herdorf, Germany', source=CHART),
  died=dict(date='1796-09-10', place='Herdorf, Germany', source=CHART))
p('johann-bruhl-bruhlhof', 'Johann', 'Bruhl', sex='M', aka=['Johann Brühl'])
p('maria-stahl-bruhl', 'Maria', 'Stahl', married='Bruhl', sex='F')
p('johannes-h-bender', 'Johannes H.', 'Bender', sex='M', born=dict(date='1769', source=TREE), guess='Marked "Potential" (unconfirmed match) in the tree')
p('anna-maria-strueder', 'Anna Maria', 'Strueder', married='Bender', sex='F', born=dict(date='1778', source=TREE), died=dict(date='1817', source=TREE), guess='Marked "Potential" (unconfirmed match) in the tree')
p('maria-bender-bruhl', 'Maria Margareta Catharina', 'Bender', married='Bruhl', sex='F', born=dict(date='1802', source=TREE), died=dict(date='1836', source=TREE))
p('johann-georg-reis', 'Johann Georg', 'Reis', sex='M', aka=['Reiss'])
p('katharina-fussel-reis', 'Katharina', 'Fussel', married='Reis', sex='F')
p('alma-bour-bruhl', 'Anna', 'Bour', middle='C. L.', married='Bruhl', sex='F', aka=['Alma C.L. Bour'],
  note='The tree says Anna C L Bour; the marriage row on Leo\'s tab says Alma.')
p('phillie-feldman-bruhl', 'Phillie', 'Feldman', married='Bruhl', sex='F', aka=['Philomena Feldman'], died=dict(date='1884', note='Age 26'))
p('arthur-gustav-bruhl', 'Arthur', 'Bruhl', middle='Gustav', sex='M', born=dict(date='1880'), died=dict(date='1958'))
p('clara-bruhl-dowling', 'Clara', 'Bruhl', middle='Marie', married='Dowling', sex='F', aka=['Mrs. E.A. Dowling'],
  born=dict(date='1887'), died=dict(date='1938'))
p('ida-bruhl-fanger', 'Ida', 'Bruhl', middle='T.', married='Fanger', sex='F', aka=['Ida Farger'], born=dict(date='1889', source=TREE))
p('john-fanger-jr', 'John', 'Fanger', middle='C.', sex='M', aka=['John Farger, Jr', 'John Fanger Jr.'],
  note='"John C. Fanger" on his son\'s 1911 birth record.')
p('regina-bruhl-stertsman', 'Regina', 'Bruhl', middle='H.', married='Stertsman', sex='F', born=dict(date='1895', source=TREE), died=dict(date='1935'))
p('ruth-bruhl', 'Ruth', 'Bruhl', middle='C.', sex='F', born=dict(date='1891', source=TREE), died=dict(date='1926'))

# ---------------------------------------------------------------------------
# Unions (couples) and their children. Parents are derived from these.
# partners: 1 or 2 ids. children: ids, or (id, guess-reason) for uncertain links.
# ---------------------------------------------------------------------------
U = []


def u(a, b, children=(), married=None, place=None, source=None, order=None, ended=None, note=None, guess=None):
    U.append({k: v for k, v in dict(partners=[x for x in (a, b) if x], children=list(children), married=married,
                                    place=place, source=source, order=order, ended=ended, note=note, guess=guess).items()
              if v not in (None, [])})


# Schmidt
u('john-schmidt-father-of-gerhardt', None, ['gerhardt-schmidt'], source='Gerhardt\'s death certificate, 1923',
  note='The certificate says "Unknown" for his mother\'s maiden name.')
u('heinrich-nadermann', 'mary-dames-nadermann', ['angela-nadermann-schmidt'])
u('gerhardt-schmidt', 'angela-nadermann-schmidt',
  ['jj-schmidt', 'lillian-schmidt', 'mayme-schmidt-meyer', 'clara-schmidt-kiefer', 'cecilia-schmidt-tobin',
   ('schmidt-child-unknown', '1900 census: 6 births, 5 living; only 5 children are named')],
  married='1874')
u('jj-schmidt', 'elsa-wenning-schmidt',
  ['ted-schmidt', 'fr-robert-schmidt-sj', 'fr-william-schmidt-sj', 'thomas-j-schmidt', 'dr-richard-schmidt',
   'betty-schmidt-schoettinger'], married='1906-08-11', source='Marriage certificate')
u('anthony-meyer', 'bernadina-naber-meyer', ['william-anthony-meyer'])
u('william-anthony-meyer', 'mayme-schmidt-meyer',
  ['william-anthony-meyer-jr', 'paul-gerald-meyer', 'mary-virginia-meyer', 'richard-john-meyer'],
  married='1909-07-12', source='Marriage licence')
u('peter-kiefer', 'catherine-vogel-kiefer', ['joseph-peter-kiefer'])
u('joseph-peter-kiefer', 'clara-schmidt-kiefer',
  ['joseph-j-kiefer', 'edward-gerard-kiefer', 'rosemary-agnes-kiefer', 'helen-kiefer-kruse'],
  married='1911-06-06', source='Marriage certificate')
u('john-tobin', 'ellen-haslam-tobin', ['george-joseph-tobin'])
u('george-joseph-tobin', 'cecilia-schmidt-tobin', ['eleanore-tobin-bender'], married='1915-10-25', ended='1922-02-23 (his death)')
u('eleanore-tobin-bender', 'arthur-c-bender', married='1940-04-24', place='Church of the Annunciation, Cincinnati, OH',
  source='Cincinnati Enquirer 5/26/1940')
u('joseph-j-schrand', 'mary-tillan-schrand', ['clara-schrand-schmidt'])
u('ted-schmidt', 'clara-schrand-schmidt', ['michael-richard-schmidt', 'marcie-schmidt'],
  married='1942', note="Ted's tab marks the year as approximate.")
u('michael-richard-schmidt', 'judith-ann-spraul', ['stephen-schmidt', 'julia-schmidt'], married='1976', source='The Cincinnati Enquirer 6/19/1976')
u('raymond-manchester', 'minnie-keye-manchester', ['peg-manchester-schmidt'])
u('dr-richard-schmidt', 'peg-manchester-schmidt',
  ['kristen-schmidt-brady', 'gregory-schmidt', 'john-j-schmidt', 'steve-schmidt'],
  married='1948-06-03', place='Bellarmine Chapel, Xavier University, Cincinnati, OH', source='Cincinnati Enquirer 6/6/1948')
u('gregory-schmidt', 'jennifer-mary-burke', married='1970', place="Our Lady of Lourdes Church", source='The Cincinnati Enquirer 12/1/1970')
u('arthur-schoettinger', 'marie-schoenberger-schoettinger', ['robert-schoettinger'])
u('robert-schoettinger', 'betty-schmidt-schoettinger',
  ['lisa-schoettinger-habel', 'laura-schoettinger-randall-tepe', 'julie-schoettinger-chimenti', 'paul-schoettinger',
   'tressa-schoettinger-leahy', 'ted-schoettinger'], married='1955-11-27', order=1, ended='2004-01-21 (her death)')
u('robert-schoettinger', 'joan-vester', married='2006/2012', order=2, source='The Cincinnati Enquirer 11/4/2006',
  note='Tab gives a range, 2006-2012.')
u('lisa-schoettinger-habel', 'michael-james-habel', married='1979')
u('tom-schmidt', 'linda-diane-crider', source=TREE)
u('thomas-j-schmidt', 'rosemary-oshaughnessy-schmidt', ['tom-schmidt', 'william-j-schmidt-ii', 'mary-ann-schmidt-benedict'],
  married='1943-03-20', source='Newspaper clip; The Lawrenceburg Press 3/19/1943', ended='1978-03-12 (her death)')
u('mary-ann-schmidt-benedict', 'paul-benedict', married='1971-05-28', place="Mater Dei Chapel, College of Mount St. Joseph, Cincinnati, OH")
u('william-j-schmidt-ii', 'mary-beth-braeuning-schmidt', ['laura-schmidt', 'kristen-schmidt', 'juliane-schmidt'],
  married='1980-07-12', place="Mater Dei Chapel, College of Mount St. Joseph, Cincinnati, OH")
u('laura-schmidt', 'jim-landers', ['jack-landers', 'quincy-landers'], married='2008-07-12', source=JIM,
  note='Date confirmed by Jim.')
u('kristen-schmidt', 'patrick-oelrich', married='2007-08-11', source=JIM, note='No children (Jim, 2026-12-22).')
u('juliane-schmidt', 'larry-brown', ['connor-brown', 'hannah-brown', 'elliot-brown'], married='2009-06-20')

# O'Shaughnessy
u('hugh-oshaughnessy', 'bridgett-mcdermott', ['peter-oshaughnessy', 'esther-spain'])
u('michael-v-daly', 'mary-a-sullivan-daly', ['emma-daly-oshaughnessy'], married='1850-09-12', place='Corpus Christi Church, Newport, KY',
  source='Corpus Christi, Newport, marriage register (KYGenWeb transcription)', note='Probably this couple: the names are common, but the town and years fit.')
u('peter-oshaughnessy', 'emma-daly-oshaughnessy',
  ['victor-oshaughnessy', 'mary-oshaughnessy-tocher', 'rita-oshaughnessy', 'mother-celeste-oshaughnessy',
   'john-oshaughnessy',
   'rosalia-oshaughnessy-bates', 'william-peter-oshaughnessy', 'eugene-oshaughnessy'],
  married='1874-07-30', place='Campbell County, KY',
  source='Newport courthouse marriage register, 30 July 1874 (KYGenWeb Campbell County transcription); the 2006 Cincinnati Post article agrees',
  note='The notes say 6/30/1874 (Campbell Co Marriage Records), which looks like a month slip; the church register transcription says July 20, probably a misread 30. Research finding E1.')
u('victor-oshaughnessy', 'agnes-haverscek-oshaughnessy', married='1921-08-16', note='No children.')
u('james-p-tocher', 'mary-oshaughnessy-tocher', ['dorothy-tocher'], married='1905-10-10',
  place='Immaculate Conception Church, Newport, KY', source='Marriage certificate')
u('dorothy-tocher', None, ['marilee-mcfaul', 'robert-mcfaul', 'james-mcfaul'],
  note='McFaul husband not named. Listed as grandchildren on Mary Tocher\'s tab.')
u('martin-william-bates', 'matilda-ogden-bates', ['samuel-ogden-bates'])
u('samuel-ogden-bates', 'rosalia-oshaughnessy-bates', ['winona-bates-tripp'], married='1909-09-22',
  place='Immaculate Conception Church, Newport, KY', source='Marriage Certificate')
u('william-peter-oshaughnessy', 'marie-agatha-uihlein-oshaughnessy',
  ['marie-celeste-oshaughnessy', 'rosemary-oshaughnessy-schmidt', 'william-peter-oshaughnessy-ii',
   'lawrence-oshaughnessy', 'donald-oshaughnessy', 'baby-oshaughnessy-1925'],
  married='1914-06-02', place='St. Francis de Sales Church', source='The Kentucky Post 6/3/1914')
u('eugene-oshaughnessy', 'florence-semrad-oshaughnessy', ['robert-paul-oshaughnessy'], married='1917-12-22',
  place='Cook County, IL', source='Cook Co marriage index')
u('william-peter-oshaughnessy-ii', 'marion-green', married='1945-04-08', order=1, source='The Lawrenceberg Press 5/17/1945',
  note='How this marriage ended is not in the notes.')
u('jacob-klein', 'mary-barbara-mendel-klein', ['ruth-klein-oshaughnessy'])
u('william-peter-oshaughnessy-ii', 'ruth-klein-oshaughnessy',
  ['mark-david-oshaughnessy', 'patricia-ann-oshaughnessy', 'kathryn-ann-oshaughnessy',
   ('w-peter-oshaughnessy-iii', "Listed as W.P. II's child; mother not stated"),
   ('john-c-oshaughnessy', "Listed as W.P. II's child; mother not stated"),
   ('michael-d-oshaughnessy', "Listed as W.P. II's child; mother not stated")],
  married='1949-06-18', place='St. Monica Cathedral, Cincinnati, OH', order=2, source='The Lawrenceburg Press 6/2/1949')
u('lawrence-oshaughnessy', 'charlotte-bracke-oshaughnessy',
  ['michael-lawrence-oshaughnessy', 'daniel-joseph-oshaughnessy', 'maureen-oshaughnessy-rowan',
   'carolyn-oshaughnessy-waters', 'meg-oshaughnessy-reid'],
  married='1947-10', place='Blessed Sacrament Catholic Church', source='Lawrenceburg Press 10/2/1947')

# Uihlein
u('philippus-uihlein', 'mariae-c-thoully-uihlein',
  ['julius-uihlein-i', ('capt-leo-uihlein', 'Not in the family tree. Find a Grave (memorial 129228123) names his parents Philip and Catharine Toully Uihlein, and he lies in the same family lot; research finding H1')],
  married='1850-05-16', place='Dromersheim, Germany', source='Marriage record, Dromersheim')
u('john-wetterer', 'agatha-reiser-wetterer', ['euphronia-rose-uihlein'], source=TREE)
u('julius-uihlein-i', 'euphronia-rose-uihlein',
  ['marie-agatha-uihlein-oshaughnessy', 'julius-uihlein-ii', 'h-calmer-uihlein', 'robert-f-uihlein', 'rose-uihlein-eckert'],
  source=TREE)
u('julius-uihlein-ii', 'marie-thoman-uihlein', ['julius-p-uihlein-iii', 'paul-uihlein', 'horace-stephen-uihlein'])
u('h-calmer-uihlein', 'margaret-ott-uihlein')
u('robert-f-uihlein', 'elizabeth-longland-uihlein')
u('howard-v-eckert', 'rose-uihlein-eckert', ['mary-eckert-jutze', 'howard-v-eckert-jr'])
u('julius-p-uihlein-iii', 'elizabeth-b-schuch-uihlein', ['james-p-uihlein', 'thomas-uihlein'])
u('capt-leo-uihlein', 'agnes-uihlein',
  ['fred-uihlein', 'daisy-uihlein', 'catherine-uihlein-griffith', 'rose-uihlein-goodman', 'agnes-uihlein-timmerding'],
  married='1881', source='Find a Grave (memorial 129228123)', ended='1915 (her death)')

# Wenning
u('nicolaus-wenning', 'gertrudis-hillebrand-wenning', ['wilhelm-wenning'],
  married='1806', place='St. Johannes Church, Altenberge, Westfalen', source='Marriage record, Altenberge')
u('johann-heinrich-goas', 'margaret-kohrs-goas', ['elizabeth-goas-wenning'])
u('wilhelm-wenning', 'elizabeth-goas-wenning',
  ['william-h-wenning', 'henriette-wenning-allard', 'charles-c-wenning', 'gustave-h-wenning', 'emma-wenning', 'louis-wenning'],
  married='1849', source='Find a Grave (memorial 131468961)', ended='1907-02-24 (his death)',
  note='The 1850 and 1900 censuses suggest 1850; Find a Grave gives 1849, which fits their son\'s birth in June 1850.')
u('william-h-wenning', 'fannie-bruhl-wenning',
  ['sylvia-wenning', 'gustav-bruno-wenning', 'elsa-wenning-schmidt', 'myra-wenning', 'dr-theodore-wenning',
   'alma-wenning', 'laura-wenning', 'margarette-wenning', 'eleanor-wenning-davies'],
  married='1876-01-20', source='The Catholic Telegraph', ended='1929-01-11 (her death)',
  note='Date from Kristen, Dec 2026 (Q14). The 1910 census says married 34 years, which fits.')
u('eleanor-wenning-davies', 'edward-i-davies', married='1941-05', place='Christ the King Church, Cincinnati, OH',
  source='Cincinnati Post 5/29/1941')

# Bruhl
u('peter-r-bruehl-sr', 'maria-m-roeder', ['johann-peter-bruhl'], married='1791-09-21', source=CHART)
u('johann-peter-bruhl-1727', 'anna-maria-assmann-bruhl', ['peter-r-bruehl-sr'], married='1764-02-20', source=CHART)
u('johann-bruhl-bruhlhof', 'maria-stahl-bruhl', ['johann-peter-bruhl-1727'], source=CHART)
u('johannes-h-bender', 'anna-maria-strueder', ['maria-bender-bruhl'], source=TREE, guess='Marked "Potential" in the tree')
u('johann-peter-bruhl', 'maria-bender-bruhl', ['gustavus-bruhl'], source=TREE)
u('johann-georg-reis', 'katharina-fussel-reis', ['magdalena-reis-bruhl'])
u('gustavus-bruhl', 'magdalena-reis-bruhl',
  ['leo-p-bruhl', 'fannie-bruhl-wenning', 'charles-w-bruhl', 'theodore-a-bruhl', 'oscar-bruhl'],
  married='1850-01-31', source='Marriage Record', ended='1891 (her death)')
u('leo-p-bruhl', 'alma-bour-bruhl', married='1887-08-02', place='Cuyahoga County, OH', source='Marriage Record')
u('henrich-anton-deepe', 'catherine-thieman-deepe', ['kittie-deepe-bruhl'])
# Arthur is Phillie's son (Kristen, December 2026, Q39): his birth record names her, and Kittie told the 1900 census she had 4 children, not 5
u('charles-w-bruhl', 'phillie-feldman-bruhl', ['arthur-gustav-bruhl'],
  married='1879-11-19', place="St. John's Church", order=1, source='The Cincinnati Daily Star 11/3/1879', ended='1884 (her death)')
u('charles-w-bruhl', 'kittie-deepe-bruhl',
  ['clara-bruhl-dowling', 'ida-bruhl-fanger', 'ruth-bruhl', 'regina-bruhl-stertsman'],
  married='1885-04-16', place='Hamilton County, OH', order=2, source='Marriage Certificate', ended='1925-05-27 (his death)')
u('ida-bruhl-fanger', 'john-fanger-jr', married='1909')

# Pages folded into another person (alias page -> person id)
ALIAS_PAGES = {'maria-elizabeth-wenning': 'elsa-wenning-schmidt'}

# Birth/death values on a page that are wrong or ambiguous and must not be auto-read.
SKIP_AUTO = {
    ('marie-agatha-uihlein-oshaughnessy', 'death'): False,
}


# ---------------------------------------------------------------------------
# DATE DECISIONS (Jim, 2026-12-22): the family trees are the source of truth for
# RELATIONSHIPS; their birth/death years may be slightly off. Where the tree, the
# notes and outside records disagree, the best-supported date wins. Each entry
# gives the date used, its source, the reason, and the other values seen
# (`others`). Applied by build_family.py after everything else.
# Research letters (A1, B1...) refer to research/findings.md.
# ---------------------------------------------------------------------------
UC = 'Cincinnati Birth and Death Records, 1865-1912 (Univ. of Cincinnati)'
FAG = 'Find a Grave'
DATES = {
    # --- tree years set aside (were Q36 / Q37) ---
    'jj-schmidt': dict(born=dict(
        date='1876-08-11', source='His own tab (8/11/1876)',
        basis='The 1956 clippings say his 80th birthday fell on the day of his 50th wedding anniversary (11 Aug 1956), '
              'and his census ages (34 in 1910, 54 in 1930) fit 1876. The tree\'s 1877 is a year off.',
        others=[('1877', 'Family tree')])),
    'elsa-wenning-schmidt': dict(born=dict(
        date='1880-11-13', source='City birth record ("Mary E. Wenning") and her tab; research B1',
        basis='The civil birth record matches the notes to the day; her census ages (29 in 1910, 40 in 1920) fit too.',
        others=[('1881', 'Family tree')])),
    'william-h-wenning': dict(born=dict(
        date='1850-06-27', source='Family bible (his tab)',
        basis='The family bible date fits every census age (10 in 1860, 30 in 1880, 50 in 1900); 1851 fits none.',
        others=[('1851', 'Family tree')])),
    'alma-wenning': dict(born=dict(
        date='1887-04-27', source='City birth record and her tab; research B1',
        basis='The civil birth record matches the notes to the day.', others=[('1888', 'Family tree')])),
    'eleanor-wenning-davies': dict(born=dict(
        date='1892-07-15', source='City birth record ("Eleanor Maria") and her tab; research B1',
        basis='The civil birth record matches the notes to the day.', others=[('1893', 'Family tree')])),
    'sylvia-wenning': dict(born=dict(
        date='1877-01-20', source='Family bible (her tab); city birth record; research B1',
        basis='The civil birth record gives 20 Jan 1877, and her 1892 death record says aged 15 years 2 months. '
              'Her parents\' tabs and the tree say 1876 (from the 1880 census).',
        others=[('1876', 'Family tree; her parents\' tabs')])),
    'mary-beth-braeuning-schmidt': dict(born=dict(
        date='1954-12-22', source='Dad\'s tab (12/22/1954)',
        basis='An exact date in the notes, and it fits her Summit Country Day class of 1973; born in 1956 she would have '
              'graduated at 16.', others=[('1956', 'Family tree')])),
    'rita-oshaughnessy': dict(born=dict(
        date='1880-07-29', source='Immaculate Conception, Newport, baptism register (baptized 1 Aug 1880); research E5',
        basis='The baptism is entered among the 1880 baptisms, and every census age fits 1880 (19 in 1900, 29 in 1910, '
              '39 in 1920, 49 in 1930, 69 in 1950). Same day and month as her tab.',
        others=[('1881-07-29', 'Her tab'), ('1881', 'Family tree; Find a Grave')])),
    'mary-a-sullivan-daly': dict(born=dict(
        date='1830', approx=True, source='Find a Grave (memorial 51511692); research E3, H5',
        basis='Her 1887 burial record says aged 59 (born about 1828) and Find a Grave says 1830. The tree\'s 1835 would '
              'make her 15 at her 1850 marriage.', others=[('1835', 'Family tree'), ('1828', 'age 59 at burial, 1887')])),
    # --- notes dates corrected by records ---
    'gustavus-bruhl': dict(died=dict(
        date='1903-02-16', source='City death record; Wikipedia; Max Kade Institute; Find a Grave; research A1',
        basis='The death record says 16 Feb 1903, and his obituary (Post 2/17) and funeral notice (2/18) only fit the 16th.',
        others=[('1903-02-06', 'Directory of Deceased American Physicians (his tab)')])),
    'julius-uihlein-ii': dict(born=dict(date='1888-03-18', source=FAG + ' (memorial 129228139); research M6'),
                              died=dict(date='1957-01-09', source=FAG + ' (memorial 129228139); research M6',
                                        basis='His tab gives 1/10/1957, the date of the Enquirer story about his death.',
                                        others=[('1957-01-10', 'His tab (date of the newspaper story)')])),
    # --- exact days added where the notes or tree have only a year ---
    'peter-oshaughnessy': dict(died=dict(date='1926-08-01', source='Catholic Telegraph obituary, 5 Aug 1926; death certificate; Find a Grave')),
    'magdalena-reis-bruhl': dict(died=dict(date='1891-04-06', source=UC + '; research A2')),
    'phillie-feldman-bruhl': dict(died=dict(date='1884-06-14', source=UC + ' (aged 26); research A6')),
    'arthur-gustav-bruhl': dict(born=dict(date='1880-09-05', source=UC + ' (birth record names his mother Philomena Feldman); research A5')),
    'ida-bruhl-fanger': dict(born=dict(date='1889-09-04', source=UC + '; research A7')),
    'theodore-a-bruhl': dict(born=dict(date='1858-11-12', source=FAG + ' (memorial 104597870); research H3')),
    'gustave-h-wenning': dict(died=dict(date='1893-10-02', source=UC + '; research B3')),
    'henriette-wenning-allard': dict(died=dict(date='1927-06-19', source=FAG + ' (memorial 99894626); research K2')),
    'joseph-j-kiefer': dict(born=dict(date='1912-09-29', source=UC + ' (Joseph Jacob John Kiefer); research C3')),
    'marie-agatha-uihlein-oshaughnessy': dict(born=dict(date='1891-01-14', source=UC + ' (at 425 Vine St.); research D1')),
    'julius-uihlein-i': dict(born=dict(date='1858-03-12', source=FAG + ' (memorial 129228128); research H1'),
                             died=dict(date='1944-06-19', source=FAG + ' (memorial 129228128); research H1')),
    'euphronia-rose-uihlein': dict(born=dict(date='1863-06-17', source=FAG + ' (memorial 129228116); research H1'),
                                   died=dict(date='1934-03-09', source=FAG + ' (memorial 129228116); research H1')),
    'philippus-uihlein': dict(born=dict(date='1814-09-12', source=FAG + ' (memorial 129228191); research H1'),
                              died=dict(date='1883-12-02', source=FAG + ' (memorial 129228191); research H1')),
    'mariae-c-thoully-uihlein': dict(born=dict(date='1818-11-22', source=FAG + ' (memorial 129228190); research H1'),
                                     died=dict(date='1897-07-04', source=UC + ' (born Belgium); ' + FAG + '; research D2, H1')),
    'capt-leo-uihlein': dict(born=dict(date='1853-02-22', place='Dromersheim, Germany', source=FAG + ' (memorial 129228123); research H1'),
                             died=dict(date='1938-05-05', place='Price Hill, Cincinnati, OH', source=FAG + '; Cincinnati Enquirer obituary 8 May 1938')),
    'agnes-uihlein': dict(born=dict(date='1856', source=FAG + '; research H1')),
    'agnes-uihlein-timmerding': dict(born=dict(date='1883-04-05', source=UC + '; research D3')),
    'fred-uihlein': dict(born=dict(date='1892-11-30', source=UC + ' (at 565 Gest St.); research D3')),
    'h-calmer-uihlein': dict(born=dict(date='1892-12-08', source=FAG + ' (memorial 129228209); research M6')),
    'robert-f-uihlein': dict(born=dict(date='1894-10-04', source=FAG + ' (memorial 129228141); research M6'),
                             died=dict(date='1958-02-12', source=FAG + ' (memorial 129228141); research M6')),
    'rose-uihlein-eckert': dict(born=dict(date='1897-04-30', source=FAG + ' (memorial 116276108); research M6'),
                                died=dict(date='1970-11-29', place='Jewish Hospital', source=FAG + ' (memorial 116276108); research M6')),
}

# Burial places settled by research (raw place text, mapped through the gazetteer).
BURIALS = {
    'theodore-a-bruhl': dict(place='St. Mary Cemetery, St. Bernard, OH', source=FAG + ' (Section 1, Lot 102, the Bruhl/Wenning lot); research H3'),
    'gustavus-bruhl': dict(place='St. Mary Cemetery, St. Bernard, OH', source=UC + '; ' + FAG + ' (Section 1, Lot 102); research A1, H4'),
}


# Source links for the DATES decisions above (uc: city record id prefix, fag: Find a Grave memorial,
# cna: Catholic News Archive article id, or a full URL). build_family.py turns them into links[].
DATE_REFS = {
    ('elsa-wenning-schmidt', 'born'): ['uc:65abd6da', 'uc:0d19676d'],
    ('alma-wenning', 'born'): ['uc:16890b83'],
    ('eleanor-wenning-davies', 'born'): ['uc:5bf92f7b'],
    ('sylvia-wenning', 'born'): ['uc:68ae094d', 'uc:433fbd15'],
    ('rita-oshaughnessy', 'born'): ['https://www.usgenwebsites.org/KYCampbell/immaculate1880baptisms.htm'],
    ('mary-a-sullivan-daly', 'born'): ['fag:51511692', 'https://www.usgenwebsites.org/KYCampbell/immaculate1886deaths.htm'],
    ('gustavus-bruhl', 'died'): ['uc:aa98eac1', 'fag:104597860', 'https://en.wikipedia.org/wiki/Gustav_Br%C3%BChl_(author)'],
    ('julius-uihlein-ii', 'born'): ['fag:129228139'], ('julius-uihlein-ii', 'died'): ['fag:129228139'],
    ('peter-oshaughnessy', 'died'): ['cna:TCT19260805-01.2.49', 'fag:92446116'],
    ('magdalena-reis-bruhl', 'died'): ['uc:08a32aa6'],
    ('phillie-feldman-bruhl', 'died'): ['uc:18c3f1a7'],
    ('arthur-gustav-bruhl', 'born'): ['uc:aee2dd1e'],
    ('ida-bruhl-fanger', 'born'): ['uc:5b0348ab'],
    ('theodore-a-bruhl', 'born'): ['fag:104597870'],
    ('gustave-h-wenning', 'died'): ['uc:a8e77459'],
    ('henriette-wenning-allard', 'died'): ['fag:99894626'],
    ('joseph-j-kiefer', 'born'): ['uc:d5b2142d'],
    ('marie-agatha-uihlein-oshaughnessy', 'born'): ['uc:a0b94255'],
    ('julius-uihlein-i', 'born'): ['fag:129228128'], ('julius-uihlein-i', 'died'): ['fag:129228128'],
    ('euphronia-rose-uihlein', 'born'): ['fag:129228116'], ('euphronia-rose-uihlein', 'died'): ['fag:129228116'],
    ('philippus-uihlein', 'born'): ['fag:129228191'], ('philippus-uihlein', 'died'): ['fag:129228191'],
    ('mariae-c-thoully-uihlein', 'born'): ['fag:129228190'], ('mariae-c-thoully-uihlein', 'died'): ['uc:35e5e4a8', 'fag:129228190'],
    ('capt-leo-uihlein', 'born'): ['fag:129228123'], ('capt-leo-uihlein', 'died'): ['fag:129228123'],
    ('agnes-uihlein', 'born'): ['fag:129228123'],
    ('agnes-uihlein-timmerding', 'born'): ['uc:621f6c2d'],
    ('fred-uihlein', 'born'): ['uc:fe1ad0b1'],
    ('h-calmer-uihlein', 'born'): ['fag:129228209'],
    ('robert-f-uihlein', 'born'): ['fag:129228141'], ('robert-f-uihlein', 'died'): ['fag:129228141'],
    ('rose-uihlein-eckert', 'born'): ['fag:116276108'], ('rose-uihlein-eckert', 'died'): ['fag:116276108'],
}
BURIAL_REFS = {'theodore-a-bruhl': ['fag:104597870'], 'gustavus-bruhl': ['uc:aa98eac1', 'fag:104597860']}
FAMILY_REFS = {
    'f-peter-oshaughnessy+emma-daly-oshaughnessy': ['https://www.usgenwebsites.org/KYCampbell/newport1874marriages.htm'],
    'f-philippus-uihlein+mariae-c-thoully-uihlein': ['fag:129228123'],
    'f-capt-leo-uihlein+agnes-uihlein': ['fag:129228123'],
}

# ---------------------------------------------------------------------------
# Mary Beth's family (Jim approved, 2026-12-22: research N1-N4; Braeuning grandparents "probably").
# ---------------------------------------------------------------------------
FGM = 'Find a Grave'
p('john-a-braeuning', 'John', 'Braeuning', middle='A.', sex='M', nick=['Jack'], call='Jack',
  born=dict(date='1922-05-26', source=FGM, refs=['fag:171453159']),
  died=dict(date='2008-11-13', source=FGM + '; Cincinnati Enquirer obituary, 15 Nov 2008', refs=['fag:171453159']),
  note='Past president and owner of Arsco Manufacturing Company. Served in Patton\'s Third Army in the invasion of Europe '
       '(his 2008 obituary). Buried at St. James Cemetery, White Oak.')
p('mary-ann-matuska-braeuning', 'Mary Ann', 'Matuska', married='Braeuning', sex='F',
  born=dict(date='1927-06-18', place='Cincinnati, OH', source=FGM, refs=['fag:276556871']),
  died=dict(date='2020-07-16', place='Cincinnati, OH', source=FGM + '; Cincinnati Enquirer obituary, July 2020',
            refs=['fag:276556871', 'https://www.legacy.com/obituaries/name/braeuning']),
  note='Her 2020 obituary lists her daughters Kay (Ken), Lynn (Charlie), Beth (Bill), Patty (Suhas) and Marylee (Jim).')
p('anthony-matuska', 'Anthony', 'Matuska', middle='Joseph', prefix='Dr.', sex='M',
  born=dict(date='1892-12-18', place='Cincinnati, OH', source=FGM, refs=['fag:276426725']),
  died=dict(date='1974-06-13', place='Cincinnati, OH', source=FGM, refs=['fag:276426725']))
p('gertrude-albers-matuska', 'Gertrude', 'Albers', middle='Marian', married='Matuska', sex='F', nick=['Gert'],
  born=dict(date='1900-06-04', place='Cincinnati, OH', source=FGM, refs=['fag:276554688']),
  died=dict(date='1974-05-10', place='Cincinnati, OH', source=FGM, refs=['fag:276554688']))
p('john-ambrose-braeuning-sr', 'John', 'Braeuning', middle='Ambrose', suffix='Sr.', sex='M',
  born=dict(date='1880-06-26', place='Sandusky, OH', source=FGM, refs=['fag:171304254']),
  died=dict(date='1953-10-19', source=FGM, refs=['fag:171304254']),
  note='Find a Grave says "son of Philip Braeuning and Barbara Vettel".')
p('helen-runser-braeuning', 'Helen', 'Runser', middle='Elizabeth', married='Braeuning', sex='F',
  born=dict(date='1888-11-12', place='Erie, PA', source=FGM, refs=['fag:171304134']),
  died=dict(date='1970-02-08', source=FGM, refs=['fag:171304134']))
p('angela-braeuning', 'Angela', 'Braeuning', sex='F',
  born=dict(date='1950-11-23', place='Cincinnati, OH', source=FGM, refs=['fag:193768200']),
  died=dict(date='1950-11-23', place='Cincinnati, OH', source=FGM, refs=['fag:193768200']))
p('infant-girl-braeuning-1952', 'Infant girl', 'Braeuning', sex='F',
  born=dict(date='1952-02-11', place='Cincinnati, OH', source=FGM, refs=['fag:193768289']),
  died=dict(date='1952-02-12', place='Cincinnati, OH', source=FGM, refs=['fag:193768289']))
p('mary-jo-braeuning', 'Mary Jo', 'Braeuning', sex='F', nick=['Jody'], call='Jody',
  born=dict(date='1958-11-11', source=FGM, refs=['fag:171453212']),
  died=dict(date='1960-02-17', place='Cincinnati, OH', source=FGM, refs=['fag:171453212']))
p('infant-boy-braeuning-1968', 'Infant boy', 'Braeuning', sex='M',
  born=dict(date='1968-11-15', source=FGM, refs=['fag:193768338']),
  died=dict(date='1968-11-15', place='Cincinnati, OH', source=FGM, refs=['fag:193768338']))
# Mary Beth's living sisters (Jim, 2026-12-22). Married names from their father's obituary (Jim, 2026-12-24);
# it lists Dr. M. Patricia Braeuning under her own name, with no husband.
SIS_SRC = 'Mary Ann Braeuning\'s obituary, Cincinnati Enquirer, 17-19 Jul 2020 (Frederick Funeral Home)'
DAD_SRC = 'John A. Braeuning\'s obituary, Cincinnati Enquirer, 15 Nov 2008, page 30'
# Full names from Jim, 2026-12-24; "call" is the name each one goes by.
for _id, _g, _c, _h, _m in [('kay-braeuning', 'Mary Kay', 'Kay', 'Ken', 'Flanigan'), ('lynn-braeuning', 'Mary Lynn', 'Lynn', 'Charles', 'Wolff'),
                        ('patty-braeuning', 'Mary Patricia', 'Patty', 'Suhas', None), ('marylee-braeuning', 'Marylee', 'Missy', 'Jim', 'Vennemeyer')]:
    p(_id, _g, 'Braeuning', married=_m, sex='F', call=_c, nick=[_c],
      note=f'Marybeth\'s sister, named in their mother\'s 2020 obituary with her husband {_h}.')
    FACTS_SIS = globals().setdefault('FACTS_SIS', {})
    FACTS_SIS[_id] = [dict(text=f'Named as a daughter, with her husband {_h}, in her mother Mary Ann Braeuning\'s obituary.',
                           source=SIS_SRC, refs=['https://www.legacy.com/obituaries/name/braeuning'])]
    FACTS_SIS[_id].insert(0, dict(text=f'Married {_h} {_m}.' if _m else 'Named as Dr. M. Patricia Braeuning in her father\'s obituary.', source=DAD_SRC))
PROB = ('Probably Jack\'s parents: they are buried at St. James, White Oak, with Jack, and Jack\'s late brother Philip '
        '(1925-1976) is there too, but Find a Grave does not link them (research N4)')
# Jack's sister (Jim, 2026-12-24, finding MB4): sister per her obituary, so her parents are Jack's, with the same "probably"
BOBBI = 'Barbara Moore\'s obituary, 2013 (Legacy.com)'
p('barbara-braeuning-moore', 'Barbara', 'Braeuning', married='Moore', sex='F', nick=['Bobbi'], call='Bobbi',
  born=dict(date='1923', source=BOBBI, refs=['https://legacy.com/obituaries/cincinnati/obituary.aspx?pid=163472026']),
  died=dict(date='2013-03-03', age='89', source=BOBBI, refs=['https://legacy.com/obituaries/cincinnati/obituary.aspx?pid=163472026']))
p('john-f-moore', 'John', 'Moore', middle='F.', sex='M')
u('john-f-moore', 'barbara-braeuning-moore', source=BOBBI)
u('john-ambrose-braeuning-sr', 'helen-runser-braeuning', [('john-a-braeuning', PROB), ('barbara-braeuning-moore', 'Jack\'s sister, so the same parents as his: ' + PROB)], guess=PROB)
u('anthony-matuska', 'gertrude-albers-matuska', ['mary-ann-matuska-braeuning'], source=FGM)
u('john-a-braeuning', 'mary-ann-matuska-braeuning',
  ['kay-braeuning', 'lynn-braeuning', 'mary-beth-braeuning-schmidt', 'patty-braeuning', 'marylee-braeuning',
   'angela-braeuning', 'infant-girl-braeuning-1952', 'mary-jo-braeuning', 'infant-boy-braeuning-1968'],
  married='1948-09-08', source='Their shared gravestone ("Wed Sept 8, 1948"), Find a Grave',
  note='The four living sisters are listed in the order of their mother\'s obituary; their birth years are not in our sources.')
FAMILY_REFS['f-john-a-braeuning+mary-ann-matuska-braeuning'] = ['fag:171453159', 'fag:276556871']
FAMILY_REFS['f-anthony-matuska+gertrude-albers-matuska'] = ['fag:276556871']

# ---------------------------------------------------------------------------
# Story details (Jim approved the Q82 findings, 2026-12-22). Shown as facts on person pages.
# ---------------------------------------------------------------------------
FACTS = {
    'michael-v-daly': [
        dict(date='1888/1889', text='Mayor of Newport, Kentucky. (A 1925 article says 1874, probably confusing it with his daughter\'s wedding year.)',
             source='The Political Graveyard, Newport mayors; Catholic Telegraph, 26 Jul 1923 and 12 Nov 1925',
             refs=['https://politicalgraveyard.com/geo/KY/ofc/newport.html', 'cna:TCT19230726-01.2.64', 'cna:TCT19251112-01.2.82']),
    ],
    'mother-celeste-oshaughnessy': [
        dict(date='1907-02', text='Received the habit of the Sisters of Divine Providence.',
             source='The Catholic Columbian, 9 Feb 1907, "A Beautiful Ceremony"', refs=['cna:CC19070209-01.2.50']),
        dict(date='1909-03', text='Made her vows with six other novices at the convent chapel, Bishop Maes presiding.',
             source='The Catholic Telegraph, 18 Mar 1909', refs=['cna:TCT19090318-01.2.48']),
        dict(date='1937/1965', text='Provincial Superior of the Sisters of Divine Providence (St. Anne Convent, Melbourne, KY).',
             source=FAG, refs=['fag:92448613']),
    ],
    'fr-william-schmidt-sj': [
        dict(date='1954-06', text='Named the first Provincial of the new Chicago Province of the Jesuits; he had been treasurer of John Carroll University.',
             source='NC News Service, 28 Jun 1954'),
        dict(date='1956/1957', text='Secretary, then vice-president, of the new Conference of Major Superiors of Men.',
             source='St. Louis Review, 12 Oct 1956; Catholic Advocate, 21 Sep 1957'),
        dict(date='1960-07-31', text='Ended his term as Provincial and was assigned to build a new Jesuit high school in Indianapolis, Brebeuf Preparatory, due to open in 1962.',
             source='Catholic Standard and Times, 5 Aug 1960; Jesuit Educational Quarterly, Oct 1960',
             refs=['cna:cst19600805-01.2.70', 'https://web.bc.edu/jsdc/jsl/jeq_19601001.pdf']),
    ],
    'peter-oshaughnessy': [
        dict(date='1893-03-18', text='The James Walsh & Co. distillery at Covington was destroyed by fire that night, a loss of about $250,000.',
             source='Daily Morning Astorian, 19 Mar 1893 (wire report from Cincinnati)',
             refs=['https://www.loc.gov/resource/sn96061150/1893-03-19/ed-1/?sp=4']),
        dict(date='1864', approx=True, text='Came to America at about 21. He stayed first with relatives at Stony Point, near Maysville, Kentucky, then settled in Newport, where his first job was teaching boys at the Immaculate Conception parish school.',
             source='Catholic Telegraph obituary, 5 Aug 1926', refs=['cna:TCT19260805-01.2.49']),
        dict(text='James Walsh, a fellow parishioner, hired him as a clerk and later put him in charge of the plant. He became a partner (1883) and finally sole owner, and retired after the move to Lawrenceburg, leaving the business to his three sons.',
             source='Catholic Telegraph obituary, 5 Aug 1926', refs=['cna:TCT19260805-01.2.49']),
        dict(text='Church warden at Immaculate Conception for years. He paid for its school and rectory, gave the lot at Fifth and Central and a marble altar, and was called "the father of the church". Bishop Maes called him his "right hand" in building St. Mary Cathedral, Covington, and left him paintings and books in his will.',
             source='Catholic Telegraph obituary, 5 Aug 1926', refs=['cna:TCT19260805-01.2.49']),
        dict(date='1926-08-01', text='Died at home, 835 York Street, Newport, months after a fall down the stairs. Bishop Francis W. Howard led the Requiem Mass at Immaculate Conception. His older sister, Mrs. Esther Spain, still lived in the old home in Ireland.',
             source='Catholic Telegraph obituary, 5 Aug 1926; Catholic Telegraph, 12 Nov 1925', refs=['cna:TCT19260805-01.2.49', 'cna:TCT19251112-01.2.82']),
    ],
    'emma-daly-oshaughnessy': [
        dict(text='Gave the family\'s second house on Fifth Street to the Sisters of Charity for a convent and academy.',
             source='Catholic Telegraph obituary of Peter O\'Shaughnessy, 5 Aug 1926', refs=['cna:TCT19260805-01.2.49']),
    ],
    'jj-schmidt': [
        dict(date='1907-06-20', text='Manager of a bakery and confectionery, living at 449 Riddle Road (on his son Ted\'s birth record).',
             source=UC, refs=['uc:02469c04']),
    ],
    'wilhelm-wenning': [
        dict(text='A jeweler by trade.', source=FAG, refs=['fag:131468961']),
    ],
}


# ===========================================================================
# Jim's three rules (2026-12-22): 1) conflicting dates/spellings: best-supported, show the source;
# 2) research findings: 85%+ go on the site, 60-84% go on marked "probably" (probably=True), lower stay off;
#    new relatives still need Jim; 3) captions and undated homes: fix the clear ones, mark the rest
#    as estimates. Applied here for everything in research/findings.md that qualifies.
# ===========================================================================
FAMILY_REFS['f-michael-v-daly+mary-a-sullivan-daly'] = ['https://www.usgenwebsites.org/KYCampbell/corpus1845marriages.htm']
FAMILY_REFS['f-wilhelm-wenning+elizabeth-goas-wenning'] = ['fag:131468961']
PROBABLY_FAMILIES = {'f-michael-v-daly+mary-a-sullivan-daly'}

LAUREL = dict(place='Laurel Street, Cincinnati, OH', place_source='City birth record (the family lived at 146, later 126, Laurel St.)')
DATES.update({
    'john-wetterer': dict(died=dict(date='1911-11-07', place='835 Dayton St., Cincinnati, OH', probably=True,
                                    source='Cincinnati death record', refs=['uc:f6ac1361'], others=[('1911', 'Family tree')])),
    'clara-bruhl-dowling': dict(born=dict(date='1887-08-24', probably=True, source='Cincinnati birth record, mis-indexed under "Claas"',
                                          basis='Same street and trade as her sister Ida\'s record, mother Katie, and her uncle Dr. W. H. Wenning attending.',
                                          refs=['uc:8148cc56'], others=[('1887', 'Family tree')])),
})
# birth/death places from records (merged into the existing dates)
PLACE_FIX = {
    ('ted-schmidt', 'born'): dict(place='449 Riddle Road, Cincinnati, OH', refs=['uc:02469c04']),
    ('fr-william-schmidt-sj', 'born'): dict(place='449 Riddle Road, Cincinnati, OH', refs=['uc:0d19676d']),
    ('joseph-j-kiefer', 'born'): dict(place='646 Riddle Road, Cincinnati, OH'),
    ('marie-agatha-uihlein-oshaughnessy', 'born'): dict(place='425 Vine St., Cincinnati, OH'),
    ('sylvia-wenning', 'born'): LAUREL, ('gustav-bruno-wenning', 'born'): dict(LAUREL, refs=['uc:50e270cc']),
    ('elsa-wenning-schmidt', 'born'): LAUREL, ('dr-theodore-wenning', 'born'): dict(LAUREL, refs=['uc:7c3ea3b4']),
    ('alma-wenning', 'born'): LAUREL, ('laura-wenning', 'born'): dict(LAUREL, refs=['uc:f08bf94f']),
    ('margarette-wenning', 'born'): dict(LAUREL, refs=['uc:5c89c4c5']), ('eleanor-wenning-davies', 'born'): LAUREL,
    ('mariae-c-thoully-uihlein', 'born'): dict(place='Belgium', probably=True, place_source='Her 1897 death record says born in Belgium'),
    ('capt-leo-uihlein', 'born'): dict(place='Dromersheim, Germany'),
    ('emma-daly-oshaughnessy', 'died'): dict(place='835 York Street, Newport, KY', refs=['cna:TCT19230726-01.2.64']),
    ('wilhelm-wenning', 'died'): dict(place='1329 Linn St., Cincinnati, OH', refs=['uc:38bef030']),
}
STJ_NEW = 'St. Joseph Cemetery, Price Hill'
STJ_OLD = 'St. Joseph Old Cemetery'
STM = 'St. Mary Cemetery, St. Bernard, OH'
_NEW_BURIALS = {
    'magdalena-reis-bruhl': dict(place=STM, source='Cincinnati death record', refs=['uc:08a32aa6']),
    'phillie-feldman-bruhl': dict(place=STM, source='Cincinnati death record', refs=['uc:18c3f1a7']),
    'oscar-bruhl': dict(refs=['uc:a0fd7d43']),
    'michael-v-daly': dict(place=STJ_NEW, source='Find a Grave; Immaculate Conception, Newport, burial list', refs=['fag:51511762', 'https://www.usgenwebsites.org/KYCampbell/immaculate1886deaths.htm']),
    'mary-a-sullivan-daly': dict(place=STJ_NEW, source='Find a Grave; Immaculate Conception, Newport, burial list', refs=['fag:51511692', 'https://www.usgenwebsites.org/KYCampbell/immaculate1886deaths.htm']),
    'rosalia-oshaughnessy-bates': dict(place='Calvary Cemetery, Memphis, TN', source='Find a Grave', refs=['fag:155571955']),
    'marie-celeste-oshaughnessy': dict(place='Greendale Cemetery, IN', source='Find a Grave (lot L-56, with her father)', refs=['fag:68786459']),
    'william-peter-oshaughnessy': dict(refs=['fag:68786543']),
    'peter-oshaughnessy': dict(refs=['fag:92446116']), 'emma-daly-oshaughnessy': dict(refs=['fag:92446136']),
    'mother-celeste-oshaughnessy': dict(refs=['fag:92448613']), 'rita-oshaughnessy': dict(refs=['fag:92446145']),
    'mary-oshaughnessy-tocher': dict(refs=['fag:202748829']),
    'thomas-j-schmidt': dict(place=STM, probably=True, source='Find a Grave', refs=['fag:257288080']),
    'elsa-wenning-schmidt': dict(place=STM, probably=True, source='Find a Grave', refs=['fag:257288059']),
    'dr-theodore-wenning': dict(place=STM, probably=True, source='Find a Grave', refs=['fag:181855665']),
    'rosemary-oshaughnessy-schmidt': dict(refs=['fag:257288042']), 'ted-schmidt': dict(refs=['fag:257288096']),
    'dr-richard-schmidt': dict(refs=['fag:257288033']),
    'gerhardt-schmidt': dict(refs=['fag:290756912']), 'lillian-schmidt': dict(refs=['fag:290756523']),
    'clara-schmidt-kiefer': dict(refs=['fag:168671111']),
    'george-joseph-tobin': dict(refs=['fag:61305091']), 'cecilia-schmidt-tobin': dict(refs=['fag:61305091']),
    'julius-uihlein-i': dict(place=STJ_NEW, source='Find a Grave (Section 1, Lot 10, the Uihlein family lot)', refs=['fag:129228128']),
    'euphronia-rose-uihlein': dict(place=STJ_NEW, source='Find a Grave (Uihlein family lot)', refs=['fag:129228116']),
    'philippus-uihlein': dict(place=STJ_NEW, source='Find a Grave (Uihlein family lot)', refs=['fag:129228191']),
    'mariae-c-thoully-uihlein': dict(place=STJ_NEW, source='Cincinnati death record; Find a Grave', refs=['uc:35e5e4a8', 'fag:129228190']),
    'julius-uihlein-ii': dict(place=STJ_NEW, source='Find a Grave (Uihlein family lot)', refs=['fag:129228139']),
    'h-calmer-uihlein': dict(place=STJ_NEW, source='Find a Grave (Uihlein family lot)', refs=['fag:129228209']),
    'robert-f-uihlein': dict(place=STJ_NEW, source='Find a Grave (Uihlein family lot)', refs=['fag:129228141']),
    'capt-leo-uihlein': dict(place=STJ_NEW, source='Find a Grave (Section 8, Lot 32)', refs=['fag:129228123']),
    'rose-uihlein-eckert': dict(place=STM, probably=True, source='Find a Grave (Section 14, Lot 7)', refs=['fag:116276108']),
    'hugh-oshaughnessy': dict(place=STJ_NEW, probably=True, source='Find a Grave (the death date matches; no family links)', refs=['fag:129306020']),
    'wilhelm-wenning': dict(place=STJ_OLD, source='Cincinnati death record; Find a Grave (Sect. 5, Lot 54)', refs=['uc:38bef030', 'fag:131468961']),
    'elizabeth-goas-wenning': dict(place=STJ_OLD, probably=True, source='Find a Grave (Sect. 5, Lot 54, beside Wilhelm)', refs=['fag:131469250']),
    'gustave-h-wenning': dict(place=STJ_OLD, source='Cincinnati death record', refs=['uc:a8e77459']),
    'henriette-wenning-allard': dict(refs=['fag:99894626'], place='Mount Calvary Cemetery (Holy Cross section)', source='Find a Grave', probably=True),
    'theodore-a-bruhl': dict(refs=['fag:104597870']), 'charles-w-bruhl': dict(refs=['fag:104597857']),
}
for _k, _v in _NEW_BURIALS.items():
    BURIALS[_k] = dict(BURIALS.get(_k, {}), **_v)
FUNERALS = {
    'betty-schmidt-schoettinger': dict(place="St. Mary's Church, Hyde Park", source='Her 2004 obituary (Legacy.com)',
                                       refs=['https://www.legacy.com/us/obituaries/cincinnati/name/mary-schoettinger-obituary?id=48053027']),
    'lawrence-oshaughnessy': dict(place='St. Louis Catholic Church, Memphis', source='His 2011 obituary (Legacy.com)',
                                  refs=['https://www.legacy.com/us/obituaries/commercialappeal/name/lawrence-o-shaughnessy-obituary?id=13717375']),
    'ruth-klein-oshaughnessy': dict(place='St. James of the Valley, Wyoming, OH', source='Her 2011 obituary (Legacy.com)',
                                    refs=['https://www.legacy.com/us/obituaries/cincinnati/name/ruth-o-shaughnessy-obituary?id=24599427']),
    'peter-oshaughnessy': dict(place='Immaculate Conception Church, Newport, KY', source='Catholic Telegraph obituary, 5 Aug 1926', refs=['cna:TCT19260805-01.2.49']),
    'fr-robert-schmidt-sj': dict(place='Bellarmine Chapel, Xavier University', source='His 1999 death notice (GenLookups transcription)', refs=['https://genlookups.com/oh/webbbs_config.pl/read/681']),
}
# Undated homes (Q66): estimated periods; when_estimated=True.
RESIDENCE_WHEN = {
    ('h-calmer-uihlein', 'earlsview-court-3845'): ('1974', 'address in his 1974 obituary'),
    ('capt-leo-uihlein', 'winfield-place-1130'): ('1890/1915', 'before his wife\'s death in 1915'),
    ('capt-leo-uihlein', 'west-eighth-street-3514'): ('1890/1915', 'before his wife\'s death in 1915'),
    ('dr-theodore-wenning', 'madison-road-1960'): ('1960/1977', 'his last years'),
    ('euphronia-rose-uihlein', 'wakefield-dr-704'): ('1930/1934', 'her last years'),
    ('julius-uihlein-ii', 'harrison-lane-8953'): ('1950/1957', 'his last years'),
    ('julius-p-uihlein-iii', 'meriweather-ave-1212'): ('2002', 'address in his 2002 obituary'),
    ('lawrence-oshaughnessy', 'mason-road-5100'): ('1975/2011', 'after his 1975 address on Gwynne'),
    ('rita-oshaughnessy', 'netherland-plaza'): ('1949/1956', 'between the Phelps (1949) and her death'),
    ('rita-oshaughnessy', 'york-street-newport'): ('1880/1920', 'the family home; she is listed there 1900-1920'),
    ('robert-f-uihlein', 'grandin-road-3640'): ('1950/1958', 'his last years'),
    ('rose-uihlein-eckert', 'rogers-park-place-6265'): ('1960/1970', 'her last years'),
    ('theodore-a-bruhl', 'john-street-1301'): ('1900', 'same house as his 1900 census row'),
}

LG = 'https://www.legacy.com/us/obituaries/cincinnati/name/robert-schoettinger-obituary?id=8548669'
RS_OBIT = 'https://genlookups.com/oh/webbbs_config.pl/read/681'
CT = 'Catholic Telegraph obituary, 5 Aug 1926'
KY = 'https://www.usgenwebsites.org/KYCampbell/'
def bap(date, who, godparents, page):
    return dict(date=date, text='Baptized at Immaculate Conception, Newport. Godparents: %s.' % godparents,
                source='Immaculate Conception, Newport, baptism register (KYGenWeb transcription)', refs=[KY + page])
MORE_FACTS = {
    'gustavus-bruhl': [
        dict(text='Physician, author and poet. He has entries in Wikipedia, the Max Kade Institute\'s biographies and the Neue Deutsche Biographie.',
             source='Wikipedia; Max Kade Institute; Neue Deutsche Biographie',
             refs=['https://en.wikipedia.org/wiki/Gustav_Br%C3%BChl_(author)', 'https://mki.wisc.edu/gustav-bruhl-1826-1903-published-also-as-kara-giorg/',
                   'https://www.deutsche-biographie.de/search?name=Br%C3%BChl']),
    ],
    'magdalena-reis-bruhl': [dict(date='1891-04-06', text='Died of chronic Bright\'s disease at the family home, Hopkins and John Streets, aged 57.',
                                  source='Cincinnati death record', refs=['uc:08a32aa6'])],
    'oscar-bruhl': [dict(date='1880-08-18', text='Died of typhoid fever at 32 Hopkins St., aged 6; his father attended him.',
                         source='Cincinnati death record', refs=['uc:a0fd7d43'])],
    'phillie-feldman-bruhl': [dict(date='1884-06-14', text='Died at the Bruhl family home, Hopkins and John Streets, aged 26, of an infection after childbirth.',
                                   source='Cincinnati death record', refs=['uc:18c3f1a7'])],
    'arthur-gustav-bruhl': [dict(date='1880-09-05', text='Born at Elder and Pleasant Streets; his grandfather Dr. Bruhl attended. The record names his mother as Philomena Feldman.',
                                 source='Cincinnati birth record', refs=['uc:aee2dd1e'])],
    'ida-bruhl-fanger': [dict(date='1889-09-04', text='Born on Fifth Street; her uncle Dr. W. H. Wenning attended.', source='Cincinnati birth record', refs=['uc:5b0348ab'])],
    'wilhelm-wenning': [dict(date='1907-02-24', text='Died at home, 1329 Linn St., aged 84; his son Dr. W. H. Wenning attended.', source='Cincinnati death record', refs=['uc:38bef030'])],
    'gustave-h-wenning': [dict(date='1893-10-02', text='Died at 221 Linn St., aged 35, unmarried; his brother Dr. W. H. Wenning attended.', source='Cincinnati death record', refs=['uc:a8e77459'])],
    'george-joseph-tobin': [dict(date='1888-05-24', text='Born at Plum and McFarland Streets, son of John Joseph Tobin, a clerk, and Ella (Haslam). He is named on the Haslam family monument at St. Joseph Cemetery with his mother and his wife Cecilia.',
                                 source='Cincinnati birth record; Find a Grave', refs=['uc:02267a38', 'fag:61305091'])],
    'mariae-c-thoully-uihlein': [dict(date='1897-07-04', text='Died at 2709 "Kleine" Ave., aged 79, a widow, born in Belgium. That fits 2709 Cleinview Avenue, where her son Julius and his family were living in the 1900 census.', probably=True,
                                      source='Cincinnati death record', refs=['uc:35e5e4a8'])],
    'capt-leo-uihlein': [
        dict(date='1883', text='A driver, living on Harrison Avenue, when his daughter Agnes was born.', source='Cincinnati birth record', refs=['uc:621f6c2d']),
        dict(date='1892', text='Captain of a Cincinnati fire company, living at 565 Gest St.', source='Cincinnati birth record of his son Frederick', refs=['uc:fe1ad0b1']),
    ],
    'michael-v-daly': [dict(date='1898', text='Remembered in the Newport church burial list as "M. V. Daly", aged 76, buried at St. Joseph, Cincinnati. He married again after Mary\'s death.',
                            source='Immaculate Conception, Newport, burial list (KYGenWeb transcription)', refs=[KY + 'immaculate1886deaths.htm'])],
    'emma-daly-oshaughnessy': [dict(date='1923-07-25', text='Died at home, 835 York St., Newport, aged 67, of cancer after a long illness. She had been baptized, married and a lifelong member at Immaculate Conception.',
                                    source='Catholic Telegraph, 26 Jul 1923; Immaculate Conception burial list', refs=['cna:TCT19230726-01.2.64', KY + 'immaculate1922deaths.htm'])],
    'victor-oshaughnessy': [
        bap('1875-07-25', 'victor', 'James Walsh and another', 'immaculatebaptisms.htm'),
        dict(date='1912', text='Listed with his father as a partner of James Walsh & Co., at Lawrenceburg, Indiana.', source='Cincinnati Chamber of Commerce listing, 1912 (via pre-pro.com)', refs=['https://pre-pro.com/midacore/view_glass.php?sid=KWS809']),
    ],
    'mary-oshaughnessy-tocher': [dict(date='1877-12-16', text='Baptized at Immaculate Conception, Newport. Her godparents were James Walsh, the distillery\'s founder, and his wife Margaret.',
                                      source='Immaculate Conception, Newport, baptism register (KYGenWeb transcription)', refs=[KY + 'immaculatebaptisms.htm'])],
    'rita-oshaughnessy': [bap('1880-08-01', 'rita', 'M. V. Daly (her grandfather) and Elizabeth Masset', 'immaculate1880baptisms.htm')],
    'mother-celeste-oshaughnessy': [bap('1882-12-03', 'celeste', 'her aunt and uncle Esther and James Spain of Ireland, by proxy', 'immaculate1880baptisms.htm')],
    'william-peter-oshaughnessy': [bap('1887-11-20', 'william', 'John Daly and Bell Daly', 'immaculate1886baptisms.htm')],
    'eugene-oshaughnessy': [bap('1894-05-13', 'eugene', 'Jacob McNerney and his sister Rita O\'Shaughnessy', 'immaculate1890baptisms.htm')],
    'esther-spain': [dict(text='Married James Spain. She was Peter\'s older sister and still lived in the old home in Ireland in 1926.', source=CT, refs=['cna:TCT19260805-01.2.49'])],
    'robert-schoettinger': [
        dict(text='Went to St. Xavier High School and joined the Jesuits (vows 1943). He earned an MA in philosophy at Saint Louis University in 1949, then left the order.', source='His 2021 obituary (Legacy.com)', refs=[LG]),
        dict(date='2006', text='Married Joan (Cline) Vester, after Betty\'s death.', source='His 2021 obituary (Legacy.com)', refs=[LG]),
    ],
    'lawrence-oshaughnessy': [
        dict(date='1941/1945', text='Served in the Navy in World War II, on a destroyer in the Pacific.', source='His 2011 obituary (Legacy.com)',
             refs=['https://www.legacy.com/us/obituaries/commercialappeal/name/lawrence-o-shaughnessy-obituary?id=13717375']),
        dict(date='1979', text='Retired from National Distillers. He was active in Kiwanis.', source='His 2011 obituary (Legacy.com)',
             refs=['https://www.legacy.com/us/obituaries/commercialappeal/name/lawrence-o-shaughnessy-obituary?id=13717375']),
    ],
    'julius-p-uihlein-iii': [dict(date='2002-02-13', text='Died aged 81. His obituary names his wife Elizabeth S. (Schuch), sons James P. and Dr. Thomas W., and brothers Paul and the late H. Stephen.',
                                  probably=True, source='His 2002 obituary (Legacy.com)', refs=['https://www.legacy.com/us/obituaries/cincinnati/name/julius-uihlein-obituary?id=48013003'])],
    'ruth-klein-oshaughnessy': [dict(date='2011-10-23', text='Died aged 86. Her obituary names all six children as hers.', source='Her 2011 obituary (Legacy.com)',
                                     refs=['https://www.legacy.com/us/obituaries/cincinnati/name/ruth-o-shaughnessy-obituary?id=24599427'])],
    'betty-schmidt-schoettinger': [dict(date='2004-01-21', text='Died. Her obituary names her brother Dr. Richard T. F. Schmidt and her late brothers Ted, Fr. Robert, Fr. William and Thomas.',
                                        source='Her 2004 obituary (Legacy.com)', refs=['https://www.legacy.com/us/obituaries/cincinnati/name/mary-schoettinger-obituary?id=48053027'])],
    'fr-robert-schmidt-sj': [
        dict(date='1928-10', text='As a sophomore at St. Xavier College, led a corps of sophomores in a student "vigilance committee".', probably=True,
             source='Catholic Telegraph, 4 Oct 1928', refs=['cna:TCT19281004-01.2.53']),
        dict(date='1929', text='Entered the Jesuits after two years at Xavier. He earned a BA in Latin (1932) and an MA in Latin (1934) from Xavier, was ordained in 1942, and took a PhD in philosophy at the University of Toronto in 1947. He taught at West Baden College, Indiana.',
             source='His 1999 death notice (GenLookups transcription)', refs=[RS_OBIT]),
        dict(date='1960-08', text='Published "L\'emploi de la séparation en métaphysique" in the Revue Philosophique de Louvain.', source='Jesuit Educational Quarterly, Jan 1962',
             refs=['https://web.bc.edu/jsdc/jsl/jeq_19620101.pdf']),
        dict(date='1964/1980', text='Taught philosophy at Xavier University from 1964, chaired the department 1967-74 and became professor emeritus in 1980; then worked in Xavier\'s community relations. Active in Victory Neighborhood Services, the Walnut Hills Area Council and Jobs for People.',
             source='His 1999 death notice (GenLookups transcription)', refs=[RS_OBIT]),
        dict(date='1997-12', text='Moved to the Colombiere Center for senior Jesuits in Clarkston, Michigan.', source='His 1999 death notice (GenLookups transcription)', refs=[RS_OBIT]),
    ],
    'thomas-j-schmidt': [
        dict(date='1932', text='Freshman class secretary at Xavier.', probably=True, source='Xavier Musketeer yearbook, 1932'),  # link removed: Kristen found it dead (Dec 2026)
        dict(text='His family created the Thomas J. Schmidt \'35 Memorial Scholarship at Xavier University, for students with financial need, in memory of "a fine athlete and student leader".',
             source='Xavier University scholarships (AcademicWorks)', refs=['https://xavier.academicworks.com/opportunities/12699']),
    ],
}
MORE_FACTS.update(FACTS_SIS)
for k, v in MORE_FACTS.items():
    FACTS.setdefault(k, []).extend(v)
FACTS['peter-oshaughnessy'].insert(2, dict(date='1883', text='Became a named partner in James Walsh & Co., with James, Nicholas J. and Denis F. Walsh. The firm\'s offices were in the Pike\'s Opera House building (1879-1902), then the Union Trust Building (1903-1917).',
                                          source='pre-pro.com distillery database', refs=['https://pre-pro.com/midacore/view_glass.php?sid=KWS809']))
FACTS['peter-oshaughnessy'][3]['text'] = FACTS['peter-oshaughnessy'][3]['text'].replace(' He became a partner (1883) and finally sole owner', ' He became a partner and finally sole owner')

# Fr. Don's death date (Jim, 2026-12-22, Q12/Q75).
DATES['donald-oshaughnessy'] = dict(died=dict(date='2013-07-08', source='Online research, 2026',
                                              others=[('2013', 'Family tree')]))
# Not used on the site for now (Jim, 2026-12-22).
_HELD_DON_FACTS = ([
    dict(date='1955-06-15', text='Ordained a Jesuit priest by Archbishop Paul C. Schulte at West Baden College, Indiana, with 22 other Jesuits. '
         'He said his first Solemn High Mass at St. Lawrence Church, Lawrenceburg, on Sunday 19 June, the first member of that parish to become a priest.',
         source='The Dearborn County Register, 9 Jun 1955 ("ordained ... next Wednesday")'),
])

# ---------------------------------------------------------------------------
# Kristen's December 2026 research (raw inputs/23.docx; images under converted/images/kristen-2026-12).
# Her unconfirmed Vietnam record for Bill is NOT here: Jim sees anything about his service first.
# ---------------------------------------------------------------------------
KRIS = 'Kristen Oelrich, December 2026'
OBIT02 = 'The Cincinnati Enquirer 10/15/2002'
DATES['thomas-j-schmidt'] = dict(died=dict(date='2002-10-06', place=H, source=OBIT02,
    basis='The Enquirer obituary says he "died Oct. 6 of acute renal failure at Good Samaritan Hospital".',
    others=[('2002-10-07', 'His own tab')]))
FUNERALS['michael-richard-schmidt'] = dict(place='St. Xavier Church, Cincinnati', date='2025-04-05', source='Obituary, March 2025')
BURIALS['michael-richard-schmidt'] = dict(place='Spring Grove Cemetery, Cincinnati', source='Obituary, March 2025')
KRISTEN_FACTS = {
    'gerhardt-schmidt': [
        dict(text='His death certificate names his father as John Schmidt, born in Germany. It gives his mother\'s maiden name as "Unknown". His widow, Angela, supplied the details.',
             source='Death certificate, 1923'),
    ],
    'jj-schmidt': [
        dict(date='1906-08-10', text='Took out the marriage license: 29, a secretary, living at 650 Riddle Road. Elsa was 25, of 722 Laurel Street. They married the next day.',
             source='Marriage license and return, Hamilton County'),
        dict(date='1918-09-12', text='Registered for the WWI draft at 42: manager and president of Merchants Ice and Cold Storage at Freeman and Bank, living at 449 Riddle Road.', source='WWI draft card'),
        dict(date='1939-02-05', text='Announced a new ice cream plant: J.J. Schmidt, Inc. leased the one-story building at 2140-44 Freeman Avenue, with production to start about May 1.',
             source='The Cincinnati Enquirer 2/5/1939'),
        dict(date='1953-05-01', text='Vice president and a director of the Hamilton County Mutual Insurance Company.', source='The Cincinnati Enquirer 5/1/1953'),
    ],
    'thomas-j-schmidt': [
        dict(date='1940-10-16', text='Registered for the draft at 26, giving the ice cream company at 2140 Freeman Avenue as his employer. The card says 6 feet, 175 pounds, brown eyes, brown hair.', source='WWII draft card'),
        dict(date='1956-12-13', text='He and Ted offered 3,000 chocolate-covered ice cream sticks to orphans going to a free show at the Capitol Theater.', source='The Cincinnati Enquirer 12/13/1956'),
        dict(date='1998', text='Moved from Price Hill to the Scarlet Oaks Retirement Community in Clifton.', source=OBIT02),
    ],
    'ted-schmidt': [
        dict(date='1925', text='Athens High School yearbook, "The sunshine of our High School": class president, Megaphone business manager, debate, operetta, football, basketball, student council and honor society.',
             source='Athens High School yearbook, 1925'),
        dict(date='1940-10-16', text='Registered for the draft at 33 in Scranton, Pennsylvania, while working for G.P. Gundlach of Norwood. The card says 5 feet 9, 165 pounds, blue eyes, brown hair.', source='WWII draft card'),
        dict(date='1956-12-13', text='He and Papa offered 3,000 chocolate-covered ice cream sticks to orphans going to a free show at the Capitol Theater.', source='The Cincinnati Enquirer 12/13/1956'),
    ],
    'fr-robert-schmidt-sj': [
        dict(date='1925', text='Played clarinet in the Athens High School orchestra.', source='Athens High School yearbook, 1925, page 83'),
    ],
    'clara-schmidt-kiefer': [
        dict(date='1937-08', text='Her parents\' house at 650 Riddle Road, held by J.J. and others in quarter shares, was put in her name on August 24. Six days later it went to a construction company.',
             source='Hamilton County property card'),
    ],
    'joseph-peter-kiefer': [
        dict(text='His death notice says he was associated with J.J. Schmidt, Inc., the makers of Sterling ice cream. Some 30 years earlier he had been general manager of the Vogel Meat Packing Company and president of the Meat Packers Association.',
             source='The Cincinnati Post 8/7/1958'),
    ],
    'michael-richard-schmidt': [
        dict(text='Graduated from St. Xavier High School, Xavier University and the Salmon P. Chase College of Law, and practiced law in downtown Cincinnati for more than four decades.', source='Obituary, March 2025'),
        dict(text='Grew up working at his dad\'s business, the J.J. Schmidt Ice Cream Co. near old Crosley Field. He met his wife, Judith Spraul, when both were teenage counselors at Fort Scott Camp.', source='Obituary, March 2025'),
        dict(text='Gave his time to Legal Aid, Volunteer Lawyers for the Poor, St. Vincent de Paul and reading for the blind.', source='Obituary, March 2025'),
    ],
    'william-j-schmidt-ii': [dict(text='Named after his uncle, Fr. William J. Schmidt, SJ.', source=KRIS)],
    'kristen-schmidt': [dict(date='2007', text='Graduated from the College of Mount St. Joseph.', source=KRIS)],
    'patrick-oelrich': [
        dict(date='2007', text='Graduated from the University of Cincinnati.', source=KRIS),
        dict(date='2015', text='Graduated from the University of Cincinnati law school.', source=KRIS),
    ],
}
for k, v in KRISTEN_FACTS.items():
    FACTS.setdefault(k, []).extend(v)

# ---------------------------------------------------------------------------
# Jim's corrections, 2026-12-24. No source is given where the only source is Jim: people and
# note documents are never shown as sources on the site.
# Bill's Air Force service: 1969, after his June graduation, to 1972. In Vietnam from August 1971 to July 1972,
# from his medal citation (Jim, 2026-12-28). The 1969 start is a row on his people page.
# ---------------------------------------------------------------------------
JIM_FACTS = {
    'william-j-schmidt-ii': [
        dict(date='1971-08', text='Served in Vietnam until July 1972. He was officer in charge of an air cargo detachment at Phan Rang Air Base, then chief of the line loading section at Cam Ranh Bay. He also advised the Vietnamese Air Force, and led the division that shipped the baggage of Americans stationed around Saigon.',
             source='Joint Service Commendation Medal certificate and citation, 1972'),
        dict(date='1972-08-03', text='Awarded the Joint Service Commendation Medal for meritorious service in Vietnam.', source='Joint Service Commendation Medal certificate and citation, 1972'),
    ],
    'mary-beth-braeuning-schmidt': [
        dict(date='1972-06-14', text='On the Enquirer\'s list of "Straight A" students, at Summit Country Day.',
             source='Cincinnati Enquirer, 14 Jun 1972, "Straight A" supplement, page 14'),
        dict(date='1976/1977', text='A nursing major at the College of Mount St. Joseph, listed with the seniors in the 1976-77 yearbook.',
             source='Esprit, College of Mount St. Joseph yearbook, 1976-77, page 36', refs=['https://ohiomemory.org/digital/collection/p16007coll85/id/5452']),
        dict(date='1980-07-12', text='Married Bill Schmidt in the Mater Dei Chapel at the College of Mount St. Joseph'),
        dict(date='1982-06-05', text='Laura born'),
        dict(date='1984-11-30', text='Kristen born'),
        dict(date='1986-02-12', text='Juliane born'),
        # finding MB11, confirmed by Jim from the page itself
        dict(date='1991-05-08', text='A nurse at Jewish Hospital, listed when the hospital thanked its nurses on National Nurses\' Day.',
             source='Cincinnati Enquirer, 8 May 1991, page A-7'),
        dict(date='2007-08-11', text='Kristen marries'),
        dict(date='2008-07-12', text='Laura marries'),
        dict(date='2009-06-20', text='Juliane marries'),
    ],
    'thomas-j-schmidt': [dict(date='1980-07-12', text='Bill married Marybeth Braeuning')],
    # from the alumnae magazine (Mountings 1971, "Mary Ann Schmidt Benedict '70") and the wedding story
    'mary-ann-schmidt-benedict': [
        dict(date='1970', text='Graduated from the College of Mount St. Joseph with a degree in art.', source='Mountings 1971; Cincinnati Enquirer 5/29/1971'),
        dict(date='1971-05-28', text='Married Paul Benedict in the Mater Dei Chapel at the College of Mount St. Joseph.', source='Cincinnati Enquirer 5/29/1971'),
    ],
    # findings MB2 to MB4, approved by Jim 2026-12-24
    **{k: [dict(date='1974', text='Mr. and Mrs. Jack Braeuning are listed as patrons of the 1974 College of Mount St. Joseph yearbook.',
                source='Those Were The Days, College of Mount St. Joseph yearbook, 1974, page 104',
                refs=['https://ohiomemory.org/digital/collection/p16007coll85/id/6512'])]
       for k in ('john-a-braeuning', 'mary-ann-matuska-braeuning')},
    'patty-braeuning': [dict(date='1988', text='Graduated from the University of Cincinnati College of Medicine. She is Dr. Mary Patricia Braeuning, a radiologist.',
                             source='Doctor.com', refs=['https://www.doctor.com/Dr-Mary-Braeuning'])],
    'barbara-braeuning-moore': [dict(text='Jack Braeuning\'s sister, and the wife of a veterinarian, Dr. John F. Moore.',
                                     source=BOBBI, refs=['https://legacy.com/obituaries/cincinnati/obituary.aspx?pid=163472026'])],
    'jim-landers': [
        dict(date='1995-03-19', text='On the eighth-grade honor roll at Anderson High School, with an "A" average.', source='Cincinnati Enquirer, 19 Mar 1995, page E4'),
        dict(date='1998-09-24', text='Played tight end for the Anderson High School football team.', source='Cincinnati Post, 24 Sep 1998, page 3C'),
        dict(date='1999-06-11', text='Honorable mention in the discus, for Anderson High School, on the Enquirer\'s All-Star track and field teams.', source='Cincinnati Enquirer, 11 Jun 1999, page B4'),
        dict(date='2004-06', text='Graduated from the University of Cincinnati with a BS in Biomedical Engineering.')],
    # Laura's degrees, from Jim 2026-12-27
    'laura-schmidt': [
        dict(date='2004', text='Graduated from Xavier University with a BA in Music and a BS in Early Childhood Education.'),
        dict(date='2008', text='Graduated from Harvard University with an M.Ed. in Mind, Brain, and Education.'),
        dict(date='2012', text='Graduated from the University of Wisconsin–Madison with an MS in Education Policy and Leadership Analysis.'),
    ],
}
for k, v in JIM_FACTS.items():
    FACTS.setdefault(k, []).extend(v)

# ---------------------------------------------------------------------------
# Kristen's updated Dr. Theodore Wenning document, 24 Dec 2026 (images: converted/images/wenning-2026-12).
# His own timeline is on his person page; these are the dates it settles and facts for his relatives.
# Not used: her 5/29/1918 enlistment date (the roster says 27 July 1918; Q97) and house number 3468 (it was 3466).
# ---------------------------------------------------------------------------
POST77 = 'The Cincinnati Post 2/14/1977'
DATES['dr-theodore-wenning'] = dict(died=dict(date='1977-02-12', place='1960 Madison Road, Cincinnati, OH', source=POST77,
    basis='The Post of Monday, February 14 says he "died Saturday at home".', others=[('1977', 'Family tree')]))
FUNERALS['dr-theodore-wenning'] = dict(place='Bellarmine Chapel', date='1977-02-16', date_estimated=None, source=POST77)
BURIALS['dr-theodore-wenning'] = dict(place=STM, source='Headstone application, 1977', refs=['fag:181855665'])
WENNING_FACTS = {
    'dr-theodore-wenning': [  # here and not on his page, where "Academy" and "college" would read as schools
        dict(date='1960-11-16', text='Honored by the Cincinnati Academy of Medicine and the Ohio State Medical Association for 50 years as a doctor.', source='The Cincinnati Enquirer 11/17/1960'),
        dict(text='Member of several college alumni associations, the Knights of Columbus, the Catholic Knights of Ohio, the Academy of Medicine and the American Medical Association.',
             source='The Catholic Telegraph 10/28/1926, page 16', refs=['cna:TCT19261028-01.1.48']),
    ],
    'william-h-wenning': [
        dict(date='1921-04-21', text='St. Mary\'s Hospital gave a surprise banquet for his 50 years on its staff. The sisters presented a bronze tablet with his picture, and the staff doctors a silver loving cup. The Post reported that he was the only physician in the country to serve 50 years on a hospital staff, according to the hospital\'s doctors.',
             source='The Cincinnati Post 4/22/1921'),
    ],
    'laura-wenning': [dict(date='1940-11-07', text='She, Theodore and Eleanor sold the family house at 3466 Cornell Place.', source='Hamilton County property card')],
    'eleanor-wenning-davies': [dict(date='1940-11-07', text='She, Theodore and Laura sold the family house at 3466 Cornell Place.', source='Hamilton County property card')],
    'edward-i-davies': [dict(text='He died before Eleanor, who died in 1981.')],
    'ted-schmidt': [dict(date='1977-02-15', text='Applied for the veteran\'s gravestone of his uncle, Dr. Theodore Wenning.', source='Headstone application, 1977')],
}
for k, v in WENNING_FACTS.items():
    FACTS.setdefault(k, []).extend(v)

# ---------------------------------------------------------------------------
# Juliane and Larry's own document, December 2026. Jim: it wins over anything we had.
# ---------------------------------------------------------------------------
BROWN_FACTS = {
    'juliane-schmidt': [dict(date='2008', text='Graduated from Xavier University.')],
    'larry-brown': [dict(date='2004', text='Graduated from the University of Kentucky.')],
}
for k, v in BROWN_FACTS.items():
    FACTS.setdefault(k, []).extend(v)

# ---------------------------------------------------------------------------
# Kristen's Bruhl document, 27 Dec 2026 (images: converted/images/bruhl-2026-12).
# Theodore's own timeline is on his person page (converted/_tools/add_bruhl_2026_12.py says what was left out of it and why).
# The thesis calls Gustav's mother Marianne Weitz, his father's second wife. His baptism record names Maria Bender, so she stays (Q103).
# Its "1869-1970" for Der Deutsche Pionier is a slip for the 1869 to 1871 in the printed biographies.
# ---------------------------------------------------------------------------
THESIS = "C. Alexander v. Volborth, master's thesis on Gustav Bruehl, M.D., July 1977"
BRUHL_FACTS = {
    'gustavus-bruhl': [
        dict(date='1849', text='Opened his office at Laurel and Linn Streets in the West End, and lived there too. It was the worst year of the cholera epidemic, which killed about 5% of the city\'s 115,000 people.', source=THESIS),
        dict(date='1870', text='Moved to a "spacious house on John and Hopkins streets" in the West End, his home for the rest of his life.', source=THESIS),
        dict(date='1873', text='Joined the Literary Club of Cincinnati. He was its vice president in 1874 and 1875.', source=THESIS),
        dict(date='1877', text='Founded the Deutsche Literarische Klub, to keep German writing alive in Cincinnati.', source=THESIS + '; The Cincinnati Lancet - Clinic'),
        dict(date='1881', text='Elected president of the Cincinnati Medical Society.', source=THESIS),
        dict(date='1904-11-02', text='His son Theodore gave his library to the University of Cincinnati: 1,330 volumes and 1,136 pamphlets.', source=THESIS),
        dict(date='1906-03-14', text='The Enquirer valued the collection at $30,000 and ranked it third of its kind in America.', source='The Cincinnati Enquirer 3/14/1906'),
        dict(date='1943-03-17', text='The university put pieces from his collection on display.', source='The Cincinnati Post 3/17/1943'),
        dict(text='Wrote his first poem at the age of nine.', source=THESIS),
        dict(text='Took his pen name from a drama he had written about Kara Giorg, the first Serbian prince, and used it for his poetry for the rest of his life.', source=THESIS),
        dict(text='Left Germany because it had too many doctors. He was on his way to Missouri, where his uncle Johann Gerlach Bruhl had settled, when low water on the Ohio stopped him in Cincinnati.', source=THESIS),
        dict(text='At first the only doctor at St. Mary\'s Hospital on Betts Street, founded by the Sisters of the Poor of St. Francis, whom Archbishop Purcell had brought to the city.', source=THESIS),
        dict(text='Wrote 20 articles and poems and many editorials for Der Deutsche Pionier while he was its editor.', source=THESIS),
        dict(text='Family lore says many of his travels had a second purpose: to find his son Leo.', source=THESIS),
    ],
    'magdalena-reis-bruhl': [
        dict(text='She was the girl next door, and 15 when Gustav fell in love with her, according to their granddaughter Eleanor Davies.', source=THESIS),
    ],
    'leo-p-bruhl': [
        dict(text='Remembered as the "black sheep" of the family. He joined the merchant marine and was never heard of again. Family lore says his father looked for him on his travels.', source=THESIS),
    ],
    'johann-peter-bruhl': [
        dict(text='Owned a mining and smelting business.', source=THESIS),
        dict(text='A 1977 thesis says he married twice and names his second wife as Marianne Weitz. It calls her Gustav\'s mother, but his baptism record names Maria Margareta Catharina Bender.', source=THESIS + '; Baptism record'),
    ],
    'arthur-gustav-bruhl': [
        dict(text='His mother, Phillie, died when he was three. His father\'s second wife, Kittie, raised him with his four half-sisters, Clara, Ida, Ruth and Regina.', source='Cincinnati birth and death records; 1900 Census'),
    ],
    'phillie-feldman-bruhl': [
        dict(date='1880-09-05', text='Her son Arthur was born.', source='Cincinnati birth record', refs=['uc:aee2dd1e']),
    ],
    'kittie-deepe-bruhl': [
        dict(text='Raised her husband\'s son Arthur, whose mother died when he was three, along with her own four daughters.', source='1900 Census; Cincinnati birth and death records'),
    ],
    'theodore-a-bruhl': [
        dict(date='1904-11-02', text='Gave his father\'s library on the early Americas to the University of Cincinnati.', source=THESIS + '; The Cincinnati Enquirer 3/14/1906'),
        dict(text='Never married.'),
    ],
    'eleanor-wenning-davies': [
        dict(date='1977', text='Shared her memories of her grandfather, Dr. Gustav Bruhl, for a thesis about him.', source=THESIS),
    ],
    'betty-schmidt-schoettinger': [
        dict(date='1977', text='Interviewed for a thesis about her great-grandfather, Dr. Gustav Bruhl.', source=THESIS),
    ],
}
# The German family chart. Its full dates replace the tree's bare years; where the two disagree the page says so.
DATES['peter-r-bruehl-sr'] = dict(born=dict(date='1765-02-10', place='Kirchen (Sieg), Germany', source=CHART, basis='Same year as the family tree.'),
    died=dict(date='1858-10-20', source=CHART, basis='The chart gives a full date; the tree only a year, on a couple it marked "Potential".', others=[('1853', 'Family tree')]))
DATES['maria-m-roeder'] = dict(born=dict(date='1771-03-05', place='Herdorf, Germany', source=CHART, basis='Same year as the family tree.'),
    died=dict(date='1807-10-24', place='Herdorf, Germany', source=CHART, basis='Same year as the family tree.'))
DATES['johann-peter-bruhl'] = dict(died=dict(date='1861-07-10', place='Herdorf, Germany', source=CHART, basis='Same year as the family tree.'))
BRUHL_FACTS['johann-peter-bruhl'][1:] = [
    dict(text='Married twice: first to Maria Margareta Catharina Bender, then to Marianne Weitz. A 1977 thesis calls Marianne Gustav\'s mother, but his baptism record names Maria Bender.',
         source=CHART + '; Baptism record; ' + THESIS),
    dict(text='His birth year isn\'t certain. The family tree has 1793 and the German chart has 1795.', source=CHART),
    dict(text='The chart gives him a half-brother, Dr. Peter Brühl (1812-1906) of Siegburg, and a daughter, Helene (1842-1906), who was probably born to his second wife.', source=CHART)]
BRUHL_FACTS['peter-r-bruehl-sr'] = [
    dict(date='1791-09-21', text='Married Maria Margarete Röder.', source=CHART),
    dict(text='Married a second time, to Veronika Adams.', source=CHART),
    dict(text='The year he died isn\'t certain. The German chart has 20 October 1858 and the family tree has 1853.', source=CHART)]
BRUHL_FACTS['maria-m-roeder'] = [
    dict(date='1791-09-21', text='Married Peter Regulatus Brühl.', source=CHART),
    dict(text='The chart writes her name "Röderin", an old way of writing a woman\'s surname. The family name is Röder, or Roeder.', source=CHART)]
BRUHL_FACTS['johann-peter-bruhl-1727'] = [
    dict(date='1764-02-20', text='Married Anna Maria Assmann.', source=CHART),
    dict(text='The chart lists three children: Peter Regulatus, Johann Peter (born 1771) and Margarete.', source=CHART)]
BRUHL_FACTS['anna-maria-assmann-bruhl'] = [dict(date='1764-02-20', text='Married Johann Peter Brühl.', source=CHART)]
BRUHL_FACTS['johann-bruhl-bruhlhof'] = [
    dict(text='Lived at the Brühlhof, or Brühl farm, near Kirchen on the Sieg river. He and Maria are the oldest Brühls we know of. The chart gives no dates for them, but their son was born in 1727.', source=CHART)]
BRUHL_FACTS['maria-stahl-bruhl'] = [
    dict(text='Known only from the chart, which names her as the wife of Johann Brühl of the Brühlhof, near Kirchen.', source=CHART)]
for k, v in BRUHL_FACTS.items():
    FACTS.setdefault(k, []).extend(v)

# ---------------------------------------------------------------------------
# Kristen's census and records document, "Updates 12_28.docx" (28 Dec 2026). Images: converted/images/updates-2026-12/.
# ---------------------------------------------------------------------------
PASS22 = 'Passport application of Celeste O\'Shaughnessy, 1922'
HEAD61 = 'Headstone application, 1961'
def cen(year, text, age=None):
    return dict(date=str(year), text=text, source='%s Census' % year, **({'age': str(age)} if age else {}))
C1900, C1910, C1920 = ('Living at 2709 Cleinview Avenue, Cincinnati', 'Living at 2531 Moorman Avenue, Cincinnati', 'Living at 2706 Cleinview Avenue, Cincinnati')
WAKE = 'Living at 704 Wakefield Drive, Cincinnati'
UPDATES_FACTS = {
    'nicolaus-wenning': [
        dict(text='The marriage index spells his wife\'s last name Willebrand. Their son Wilhelm\'s 1822 birth record has it as Hillebrand.', source='Marriage record, Altenberge, 1806; German, Select Births & Baptisms, 1558-1898')],
    'gertrudis-hillebrand-wenning': [
        dict(text='Her last name is Hillebrand in her son Wilhelm\'s 1822 birth record and Willebrand in the index of her 1806 marriage.', source='Marriage record, Altenberge, 1806; German, Select Births & Baptisms, 1558-1898')],
    'peter-oshaughnessy': [
        dict(date='1868', text='Became a citizen in the Probate Court at Newport, according to his daughter Celeste. She said a flood had destroyed his certificate. The 1920 census gives the year as 1871.', source=PASS22 + '; 1920 census')],
    'mother-celeste-oshaughnessy': [
        dict(date='1922-04-26', text='Swore her passport application as "Celeste Marie O\'Shaughnessy, known as Sister Celeste Marie", a teacher at Melbourne. She was going to France on the steamer France. The form gives her birthday as November 29, not November 22.', source=PASS22)],
    'eugene-oshaughnessy': [
        dict(date='1917-06-05', text='Registered for the draft at 23. He was single and living at 134 Mary Street, Lawrenceburg, and managed an industrial alcohol distillery for James Walsh & Co. The card describes him as tall, of medium build, with blue eyes and dark brown hair. He asked for an exemption for work in an essential industry ("Industrial Reserve").', source='WWI draft registration'),
        dict(date='1917-12-11', text='Enlisted in the Army.', source=HEAD61),
        dict(date='1919-04-08', text='Honorably discharged as a corporal in Company A, 310th Field Signal Battalion, 85th Division. He was later a second lieutenant in the Signal Corps Reserve.', source=HEAD61),
        dict(date='1961-10-09', text='Florence applied for a military marker for his grave: a flat marble one, for Greendale Cemetery. It was ordered in February 1962.', source=HEAD61)],
    'marie-celeste-oshaughnessy': [
        dict(text='Her birth certificate lists her father as a chemist, 28, and her mother as a housewife. She was their first child.', source='Birth certificate')],
    'philippus-uihlein': [
        dict(date='1862', text='Served one month as a private in Company K, 6th Regiment, Ohio Infantry (Militia). The index spells the name Philipp Uehlein.', probably=True, source='Civil War militia index'),
        dict(text='His marriage record names his parents as Paul Uihlein and Anna Maria Scholl.', source='Marriage record, Dromersheim, 1850'),
        cen(1880, 'Living in Cincinnati with his wife, Kate, and their son Julius')],
    'mariae-c-thoully-uihlein': [
        dict(text='Her marriage record gives her name as Maria Catharina Thully. The 1880 census calls her Kate.', source='Marriage record, Dromersheim, 1850; 1880 census'),
        cen(1880, 'Living in Cincinnati with her husband, Philip, and their son Julius')],
    'julius-uihlein-i': [
        cen(1880, 'Living in Cincinnati with his parents; clerk', 22),
        cen(1900, C1900 + '; rents; agent, steel and iron', 42),
        cen(1910, C1910 + '; rents; merchant, steel and machinery', 52),
        cen(1920, C1920 + '; rents; owner of a steel concern', 61),
        cen(1930, WAKE + '; owns home, home value $35,000, has radio set; steel tools, his own business', 72),
        cen(1940, WAKE + ', widowed, with his sons Calmer and Robert', 82)],
    'euphronia-rose-uihlein': [
        cen(1870, 'Living in Cincinnati with her parents, in school. Listed as "Euphrosina"', 7),
        cen(1880, 'Living in Cincinnati with her parents. Listed as "Rosa"', 17),
        cen(1900, C1900 + '; 5 children born, 5 living', 36), cen(1910, C1910, 46), cen(1920, C1920, 56), cen(1930, WAKE, 66)],
    'julius-uihlein-ii': [cen(1900, C1900 + '', 12), cen(1910, C1910 + '; salesman', 22)],
    'marie-agatha-uihlein-oshaughnessy': [cen(1900, C1900 + ', with her parents', 9), cen(1910, C1910 + ', with her parents', 19)],
    'h-calmer-uihlein': [
        cen(1900, C1900 + '. Listed as "Henry"', 7), cen(1910, C1910 + '', 17),
        cen(1920, C1920 + ', with his parents; mechanical engineer, milling machines', 27),
        cen(1930, WAKE + ', with his parents; secretary and treasurer, machine tools; veteran of the World War', 37),
        cen(1940, WAKE + ', with his father; manager of a steel agency', 46)],
    'robert-f-uihlein': [
        cen(1900, C1900 + '', 5), cen(1910, C1910 + '', 15),
        cen(1920, C1920 + ', with his parents; bookkeeper, steel', 25),
        cen(1930, WAKE + ', with his parents; sells tool steel', 35),
        cen(1940, WAKE + ', with his father; assistant manager of a steel agency', 44)],
    'rose-uihlein-eckert': [cen(1900, C1900 + '', 3), cen(1910, C1910 + '', 12), cen(1920, C1920 + ', with her parents', 22)],
    'john-wetterer': [
        cen(1870, 'Kept a malt house in Cincinnati; real estate $10,000, belongings $1,500, born in Ohio', 36),
        cen(1880, 'Living in Cincinnati with Agatha and eight children; maltster')],
    'agatha-reiser-wetterer': [
        cen(1870, 'Living in Cincinnati with John and five children, born in Wurttemberg, Germany. A shoemaker in the same building, Seraphin Reiser, 47, shared her maiden name and birthplace', 34),
        cen(1880, 'Living in Cincinnati with John and eight children')],
}
for k, v in UPDATES_FACTS.items():
    FACTS.setdefault(k, []).extend(v)

# ---------------------------------------------------------------------------
# From Kristen's updated Schmidt spreadsheet in Drive, compared 28 Dec 2026.
# ---------------------------------------------------------------------------
FACTS.setdefault('ted-schmidt', []).append(dict(date='1925', text='Graduated from Athens High School.'))
# Grandchildren on Marybeth's timeline, years only (28 Dec 2026).
FACTS.setdefault('mary-beth-braeuning-schmidt', []).extend(dict(date=y, text=t) for y, t in [
    ('2009', 'Jack is born'), ('2012', 'Quincy is born'), ('2013', 'Connor is born'), ('2015', 'Hannah is born'), ('2017', 'Elliot William is born')])
