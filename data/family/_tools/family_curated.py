"""Hand-curated facts for family.json, read from the 74 person pages (2026-12-19).

Dates and places here override what the builder reads from the timeline rows.
Anything marked guess=... is an inference, not a fact stated in the sources.
The two family-tree PDFs (sources/family-trees.md) are the source of truth (Jim, 2026-12-19):
where a tree year differs from the notes, the tree wins and the notes value is kept as page_says.
"""
TREE = 'Family tree (raw inputs, 2026-12-19)'
JIM = 'Jim Landers, 2026-12-19'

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
p('mary-beth-braeuning-schmidt', 'Mary Beth', 'Braeuning', married='Schmidt', sex='F', nick=['Mom'], aka=['Marybeth Braeuning'],
  born=dict(date='1956', source=TREE))
p('mary-ann-schmidt-benedict', 'Mary Anne', 'Schmidt', aka=['Mary Ann'], married='Benedict', sex='F', nick=['Sam'],
  born=dict(date='1948-02-07', source='Rosemary\'s tab ("Sam was born", Cincinnati Post 2/12/1948)'))
# no page
p('tom-schmidt', 'Thomas', 'Schmidt', middle='J.', suffix='II', call='Tom', sex='M', nick=['Tom'], born=dict(date='1945-01-16', place='Connecticut',
  source="Rosemary's tab; Papa's tab has 1945 \"Connecticut\" citing Tom's birth certificate"),
  note="Dad's older brother. The Schmidt tree names him Thomas J Schmidt, II.")
p('linda-diane-crider', 'Linda', 'Crider', middle='Diane', married='Schmidt', sex='F', born=dict(date='1950', source=TREE))
p('paul-benedict', 'Paul', 'Benedict', middle='C.', sex='M', born=dict(date='1949', source=TREE), died=dict(date='2017', source=TREE))
p('laura-schmidt', 'Laura', 'Schmidt', married='Landers', sex='F', born=dict(date='1981-06-05'))
p('jim-landers', 'James', 'Landers', middle='David', call='Jim', sex='M', nick=['Jim'], born=dict(date='1981-04-22', source=JIM))
p('jack-landers', 'Jackson', 'Landers', middle='Robert', call='Jack', sex='M', nick=['Jack'], born=dict(date='2009', source=JIM))
p('quincy-landers', 'Quincy', 'Landers', middle='James', sex='M', born=dict(date='2012', source=JIM))
p('kristen-schmidt', 'Kristen', 'Schmidt', married='Oelrich', sex='F', born=dict(date='1984-11-30'))
p('patrick-oelrich', 'Patrick', 'Oelrich', sex='M')
p('juliane-schmidt', 'Juliane', 'Schmidt', married='Brown', sex='F', born=dict(date='1986-02-12'))
p('larry-brown', 'Lawrence', 'Brown', call='Larry', sex='M', nick=['Larry'])
p('connor-brown', 'Connor', 'Brown', sex='M')
p('hannah-brown', 'Hannah', 'Brown', sex='F')
p('elliot-brown', 'Elliot', 'Brown', middle='William', sex='M')
p('heinrich-nadermann', 'Heinrich', 'Nadermann', sex='M')
p('mary-dames-nadermann', 'Mary', 'Dames', married='Nadermann', sex='F')
p('schmidt-child-unknown', '(unknown)', 'Schmidt', note='Sixth child implied by the 1900 census (6 births, 5 living) for Angela.',
  guess='Implied by the 1900 census only')
p('joseph-j-schrand', 'Joseph', 'Schrand', middle='J.', sex='M')
p('mary-tillan-schrand', 'Mary', 'Tillan', married='Schrand', sex='F')
p('michael-richard-schmidt', 'Michael', 'Schmidt', middle='Richard', sex='M', born=dict(date='1951'), died=dict(date='2025'))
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
p('michael-v-daly', 'Michael', 'Daly', middle='V.', sex='M', born=dict(date='1821'), died=dict(date='1898'))
p('mary-a-sullivan-daly', 'Mary', 'Sullivan', middle='A.', married='Daly', sex='F', born=dict(date='1835'), died=dict(date='1887'))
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
p('elizabeth-goas-wenning', 'Elizabeth', 'Goas', married='Wenning', sex='F', nick=['Lizzy'], aka=['Elizett'],
  born=dict(place='Hannover, Germany'), died=dict(place="St. Mary's Hospital, Cincinnati, OH"))
p('william-h-wenning', 'William', 'Wenning', middle='Henry', sex='M', prefix='Dr.', suffix='Sr.', aka=['Wilhelm Heinrich Wenning'],
  born=dict(date='1851', source=TREE))
p('fannie-bruhl-wenning', 'Francisca', 'Bruhl', middle='Xavier', married='Wenning', sex='F', nick=['Fannie'], aka=['Francis Xavier Bruhl', 'Frances X Bruehl'])
p('sylvia-wenning', 'Sylvia', 'Wenning', middle='Maria Magdalina', sex='F', born=dict(date='1876', source=TREE))
p('gustav-bruno-wenning', 'Gustav', 'Wenning', middle='Bruno', sex='M', aka=['Gustave'])
p('myra-wenning', 'Myra', 'Wenning', middle='Henrietta Charlotte', sex='F')
p('dr-theodore-wenning', 'Theodore', 'Wenning', middle='Heinrich', prefix='Dr.', sex='M', aka=['Theodore Henry', 'Theo', 'Theodore H Wenning Jr'],
  born=dict(place='Cincinnati, OH'), died=dict(date='1977-02', approx=True, guess='Year from the death row; month from its source, Cincinnati Post 2/14/1977'))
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
p('theodore-a-bruhl', 'Theodore', 'Bruhl', middle='Anthony', sex='M', nick=['Theo'], died=dict(place=H))
p('oscar-bruhl', 'Oscar', 'Bruhl', middle='Frederic', sex='M')
# no page
p('johann-peter-bruhl', 'Johann Peter', 'Bruhl', sex='M', aka=['Johanni Petro Bruhl', 'Johann P Brühl'], born=dict(date='1793', source=TREE), died=dict(date='1861', source=TREE))
p('peter-r-bruehl-sr', 'Peter R.', 'Bruehl', suffix='Sr.', sex='M', born=dict(date='1765', source=TREE), died=dict(date='1853', source=TREE), guess='Marked "Potential" (unconfirmed match) in the tree')
p('maria-m-roeder', 'Maria M.', 'Roeder', married='Bruehl', sex='F', born=dict(date='1771', source=TREE), died=dict(date='1807', source=TREE), guess='Marked "Potential" (unconfirmed match) in the tree')
p('johannes-h-bender', 'Johannes H.', 'Bender', sex='M', born=dict(date='1769', source=TREE), guess='Marked "Potential" (unconfirmed match) in the tree')
p('anna-maria-strueder', 'Anna Maria', 'Strueder', married='Bender', sex='F', born=dict(date='1778', source=TREE), died=dict(date='1817', source=TREE), guess='Marked "Potential" (unconfirmed match) in the tree')
p('maria-bender-bruhl', 'Maria Margareta Catharina', 'Bender', married='Bruhl', sex='F', born=dict(date='1802', source=TREE), died=dict(date='1836', source=TREE))
p('johann-georg-reis', 'Johann Georg', 'Reis', sex='M', aka=['Reiss'])
p('katharina-fussel-reis', 'Katharina', 'Fussel', married='Reis', sex='F')
p('alma-bour-bruhl', 'Anna', 'Bour', middle='C. L.', married='Bruhl', sex='F', aka=['Alma C.L. Bour'],
  note='The tree says Anna C L Bour; the marriage row on Leo\'s tab says Alma.')
p('phillie-feldman-bruhl', 'Phillie', 'Feldman', married='Bruhl', sex='F', died=dict(date='1884', note='Age 26'))
p('arthur-gustav-bruhl', 'Arthur', 'Bruhl', middle='Gustav', sex='M', born=dict(date='1880'), died=dict(date='1958'))
p('clara-bruhl-dowling', 'Clara', 'Bruhl', middle='Marie', married='Dowling', sex='F', aka=['Mrs. E.A. Dowling'],
  born=dict(date='1887'), died=dict(date='1938'))
p('ida-bruhl-fanger', 'Ida', 'Bruhl', middle='T.', married='Fanger', sex='F', aka=['Ida Farger'], born=dict(date='1889', source=TREE))
p('john-fanger-jr', 'John', 'Fanger', suffix='Jr.', sex='M', aka=['John Farger, Jr'])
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
u('michael-richard-schmidt', 'judith-ann-spraul', married='1976', source='The Cincinnati Enquirer 6/19/1976')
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
  married='1980-07-12')
u('laura-schmidt', 'jim-landers', ['jack-landers', 'quincy-landers'], married='2008-07-12', source=JIM,
  note='Date confirmed by Jim.')
u('kristen-schmidt', 'patrick-oelrich', married='2007-08-11', source=JIM)
u('juliane-schmidt', 'larry-brown', ['connor-brown', 'hannah-brown', 'elliot-brown'], source=JIM)

# O'Shaughnessy
u('hugh-oshaughnessy', 'bridgett-mcdermott', ['peter-oshaughnessy', 'esther-spain'])
u('michael-v-daly', 'mary-a-sullivan-daly', ['emma-daly-oshaughnessy'])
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
  married='1850', source=TREE)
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
u('nicolaus-wenning', 'gertrudis-hillebrand-wenning', ['wilhelm-wenning'])
u('johann-heinrich-goas', 'margaret-kohrs-goas', ['elizabeth-goas-wenning'])
u('wilhelm-wenning', 'elizabeth-goas-wenning',
  ['william-h-wenning', 'henriette-wenning-allard', 'charles-c-wenning', 'gustave-h-wenning', 'emma-wenning', 'louis-wenning'],
  married='1850', source='1850, 1900 Census', ended='1907-02-24 (his death)')
u('william-h-wenning', 'fannie-bruhl-wenning',
  ['sylvia-wenning', 'gustav-bruno-wenning', 'elsa-wenning-schmidt', 'myra-wenning', 'dr-theodore-wenning',
   'alma-wenning', 'laura-wenning', 'margarette-wenning', 'eleanor-wenning-davies'],
  note='Marriage date is "?" on the tab; before 1877.', ended='1929-01-11 (her death)')
u('eleanor-wenning-davies', 'edward-i-davies', married='1941-05', place='Christ the King Church, Cincinnati, OH',
  source='Cincinnati Post 5/29/1941')

# Bruhl
u('peter-r-bruehl-sr', 'maria-m-roeder', ['johann-peter-bruhl'], source=TREE, guess='Marked "Potential" in the tree')
u('johannes-h-bender', 'anna-maria-strueder', ['maria-bender-bruhl'], source=TREE, guess='Marked "Potential" in the tree')
u('johann-peter-bruhl', 'maria-bender-bruhl', ['gustavus-bruhl'], source=TREE)
u('johann-georg-reis', 'katharina-fussel-reis', ['magdalena-reis-bruhl'])
u('gustavus-bruhl', 'magdalena-reis-bruhl',
  ['leo-p-bruhl', 'fannie-bruhl-wenning', 'charles-w-bruhl', 'theodore-a-bruhl', 'oscar-bruhl'],
  married='1850-01-31', source='Marriage Record', ended='1891 (her death)')
u('leo-p-bruhl', 'alma-bour-bruhl', married='1887-08-02', place='Cuyahoga County, OH', source='Marriage Record')
u('charles-w-bruhl', 'phillie-feldman-bruhl', [],
  married='1879-11-19', place="St. John's Church", order=1, source='The Cincinnati Daily Star 11/3/1879', ended='1884 (her death)')
u('charles-w-bruhl', 'kittie-deepe-bruhl',
  [('arthur-gustav-bruhl', 'The tree shows him as Kittie\'s son, but he was born in 1880, during Charles\'s first marriage (to Phillie Feldman)'),
   'clara-bruhl-dowling', 'ida-bruhl-fanger', 'ruth-bruhl', 'regina-bruhl-stertsman'],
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
  note='Her 2020 obituary lists her daughters Kay, Lynn, Beth (Bill), Patty and Marylee.')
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
PROB = ('Probably Jack\'s parents: they are buried at St. James, White Oak, with Jack, and Jack\'s late brother Philip '
        '(1925-1976) is there too, but Find a Grave does not link them (research N4)')
u('john-ambrose-braeuning-sr', 'helen-runser-braeuning', [('john-a-braeuning', PROB)], guess=PROB)
u('anthony-matuska', 'gertrude-albers-matuska', ['mary-ann-matuska-braeuning'], source=FGM)
u('john-a-braeuning', 'mary-ann-matuska-braeuning',
  ['mary-beth-braeuning-schmidt', 'angela-braeuning', 'infant-girl-braeuning-1952', 'mary-jo-braeuning', 'infant-boy-braeuning-1968'],
  married='1948-09-08', source='Their shared gravestone ("Wed Sept 8, 1948"), Find a Grave',
  note='Mary Beth\'s living sisters (Kay, Lynn, Patty, Marylee) are named in her mother\'s obituary but not added.')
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
        dict(date='1907-02', text='Received the habit of the Sisters of Divine Providence. (Her timeline in the notes says "Ordained".)',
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
