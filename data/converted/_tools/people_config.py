"""Hand-written map of spreadsheet tabs to people.

Each entry: (workbook, tab) -> dict(
    id, name, family, nickname?, spouse?: dict(id, name) , spouse_col? (1-based column
    where the spouse block starts, when the tab has no spouse heading), skip? (reason),
    split? (list of (start_row, id, name)) for tabs holding several people,
    title_name? (override when the tab has no heading row)).
"""

TABS = {
    # ---------------- Bruhl ----------------
    ('Bruhl.xlsx', 'Gustavus'): dict(id='gustavus-bruhl', name='Dr. Gustavus A. Bruhl', family='Bruhl',
                                     spouse=dict(id='magdalena-reis-bruhl', name='Magdalena Reis Bruhl')),
    ('Bruhl.xlsx', 'Leo'): dict(id='leo-p-bruhl', name='Leo P. Bruhl', family='Bruhl'),
    ('Bruhl.xlsx', 'Francis'): dict(pointer='fannie-bruhl-wenning',
                                    skip='Pointer only ("See William Wenning"); Fannie is on the Wenning.xlsx "William H" tab'),
    ('Bruhl.xlsx', 'Charles W'): dict(id='charles-w-bruhl', name='Charles W. Bruhl', family='Bruhl',
                                      spouse=dict(id='kittie-deepe-bruhl', name='Catherine "Kittie" Elizabeth Deepe Bruhl')),
    ('Bruhl.xlsx', 'Theodore A'): dict(id='theodore-a-bruhl', name='Theodore "Theo" Anthony Bruhl', family='Bruhl'),
    ('Bruhl.xlsx', 'Oscar'): dict(id='oscar-bruhl', name='Oscar Frederic Bruhl', family='Bruhl'),
    # ---------------- O'Shaughnessy ----------------
    ('O_Shaughnessy.xlsx', 'Peter + Emma'): dict(id='peter-oshaughnessy', name="Peter O'Shaughnessy", family="O'Shaughnessy",
                                                 spouse=dict(id='emma-daly-oshaughnessy', name="Emma Daly O'Shaughnessy")),
    ('O_Shaughnessy.xlsx', 'Victor'): dict(id='victor-oshaughnessy', name="Victor Michael O'Shaughnessy", family="O'Shaughnessy",
                                           spouse=dict(id='agnes-haverscek-oshaughnessy', name="Agnes L. Haverscek O'Shaughnessy")),
    ('O_Shaughnessy.xlsx', 'Mary'): dict(id='mary-oshaughnessy-tocher', name="Mary Eleanor O'Shaughnessy Tocher", family="O'Shaughnessy",
                                         spouse=dict(id='james-p-tocher', name='James P. Tocher')),
    ('O_Shaughnessy.xlsx', 'Rita'): dict(id='rita-oshaughnessy', name="Rita Emma O'Shaughnessy", family="O'Shaughnessy"),
    ('O_Shaughnessy.xlsx', 'Celeste'): dict(id='mother-celeste-oshaughnessy', name="Celeste Marie O'Shaughnessy (Mother Celeste, SDP)",
                                            family="O'Shaughnessy", nickname='Mother Celeste'),
    ('O_Shaughnessy.xlsx', 'Rosalia'): dict(id='rosalia-oshaughnessy-bates', name="Rosalia O'Shaughnessy Bates", family="O'Shaughnessy",
                                            spouse=dict(id='samuel-ogden-bates', name='Samuel Ogden Bates')),
    ('O_Shaughnessy.xlsx', 'John'): dict(id='john-oshaughnessy', name="John O'Shaughnessy", family="O'Shaughnessy"),
    ('O_Shaughnessy.xlsx', 'William Peter'): dict(id='william-peter-oshaughnessy', name="William Peter O'Shaughnessy", family="O'Shaughnessy",
                                                  spouse=dict(id='marie-agatha-uihlein-oshaughnessy', name="Marie Agatha Uihlein O'Shaughnessy")),
    ('O_Shaughnessy.xlsx', 'Eugene'): dict(id='eugene-oshaughnessy', name="Eugene Aloysius O'Shaughnessy", family="O'Shaughnessy",
                                           spouse=dict(id='florence-semrad-oshaughnessy', name="Florence Emily Semrad O'Shaughnessy")),
    ('O_Shaughnessy.xlsx', 'Marie Celeste'): dict(id='marie-celeste-oshaughnessy', name="Marie Celeste O'Shaughnessy", family="O'Shaughnessy"),
    ('O_Shaughnessy.xlsx', 'Rosemary'): dict(id='rosemary-oshaughnessy-schmidt', name="Rosemary O'Shaughnessy Schmidt",
                                             family="O'Shaughnessy / Schmidt", nickname="Dad's mother"),
    ('O_Shaughnessy.xlsx', 'William '): dict(id='william-peter-oshaughnessy-ii', name="William Peter O'Shaughnessy II", family="O'Shaughnessy",
                                             spouse=dict(id='ruth-klein-oshaughnessy', name="Ruth Klein O'Shaughnessy")),
    ('O_Shaughnessy.xlsx', 'Larry'): dict(id='lawrence-oshaughnessy', name="Lawrence Victor \"Larry\" O'Shaughnessy", family="O'Shaughnessy",
                                          spouse=dict(id='charlotte-bracke-oshaughnessy', name="Charlotte Bracke O'Shaughnessy")),
    ('O_Shaughnessy.xlsx', 'Don'): dict(id='donald-oshaughnessy', name="Rev. Donald Julius O'Shaughnessy", family="O'Shaughnessy",
                                        note='Middle name Julius (confirmed by Jim, 2026-12-19). The William Peter tab records his birth on 1923-11-06 as "Julius is born".'),
    # ---------------- Schmidt ----------------
    ('Schmidt.xlsx', 'Gerhardt'): dict(id='gerhardt-schmidt', name='Gerhardt Schmidt', family='Schmidt',
                                       spouse=dict(id='angela-nadermann-schmidt', name='Angela (Eugel) Nadermann Schmidt')),
    ('Schmidt.xlsx', 'John'): dict(id='jj-schmidt', name='John Joseph "J.J." Schmidt', family='Schmidt',
                                   spouse=dict(id='elsa-wenning-schmidt', name='Elsa Wenning Schmidt')),
    ('Schmidt.xlsx', 'Lillian'): dict(id='lillian-schmidt', name='Lillian (Elizabeth) Schmidt', family='Schmidt'),
    ('Schmidt.xlsx', 'Mary'): dict(id='mayme-schmidt-meyer', name='Mary "Mayme" Schmidt Meyer', family='Schmidt',
                                   spouse=dict(id='william-anthony-meyer', name='William Anthony Meyer')),
    ('Schmidt.xlsx', 'Clara'): dict(id='clara-schmidt-kiefer', name='Clara R. Schmidt Kiefer', family='Schmidt',
                                    spouse=dict(id='joseph-peter-kiefer', name='Joseph Peter Kiefer')),
    ('Schmidt.xlsx', 'Cecilia'): dict(id='cecilia-schmidt-tobin', name='Cecilia E. Schmidt Tobin', family='Schmidt',
                                      spouse=dict(id='george-joseph-tobin', name='George Joseph Tobin')),
    ('Schmidt.xlsx', 'Ted'): dict(id='ted-schmidt', name='Theodore Gerard "Ted" Schmidt', family='Schmidt',
                                  spouse=dict(id='clara-schrand-schmidt', name='Clara Phyllis Schrand Schmidt')),
    ('Schmidt.xlsx', 'Bob'): dict(id='fr-robert-schmidt-sj', name='Fr. Robert William Schmidt, SJ', family='Schmidt', nickname='Bob'),
    ('Schmidt.xlsx', 'Bill'): dict(id='fr-william-schmidt-sj', name='Fr. William John Schmidt, SJ', family='Schmidt', nickname='Bill'),
    ('Schmidt.xlsx', 'Papa'): dict(id='thomas-j-schmidt', name='Thomas Joseph Schmidt', family='Schmidt', nickname='Papa'),
    ('Schmidt.xlsx', 'Dick'): dict(id='dr-richard-schmidt', name='Dr. Richard Thomas Francis "Dick" Schmidt', family='Schmidt',
                                   spouse=dict(id='peg-manchester-schmidt', name='Margaret "Peg" Manchester Schmidt')),
    ('Schmidt.xlsx', 'Betty'): dict(id='betty-schmidt-schoettinger', name='Mary Elizabeth "Betty" Schmidt Schoettinger', family='Schmidt',
                                    spouse=dict(id='robert-schoettinger', name='Robert Anthony Schoettinger')),
    ('Schmidt.xlsx', 'Dad'): dict(id='william-j-schmidt-ii', name='William John Schmidt II', family='Schmidt', nickname='Dad',
                                  spouse_col=6,
                                  spouse=dict(id='mary-beth-braeuning-schmidt', name='Mary Beth Schmidt (née Braeuning)',
                                              nickname='Mom')),
    # ---------------- Uihlein ----------------
    ('Uihlein.xlsx', 'Philip'): dict(skip='Empty tab'),
    ('Uihlein.xlsx', 'Kate'): dict(skip='Empty tab'),
    ('Uihlein.xlsx', 'Juilius I'): dict(id='julius-uihlein-i', name='Julius Uihlein I', family='Uihlein', title_name=True),
    ('Uihlein.xlsx', 'Leo'): dict(id='capt-leo-uihlein', name='Capt. Leo Uihlein', family='Uihlein'),
    ('Uihlein.xlsx', 'Maria '): dict(skip='Empty tab'),
    ('Uihlein.xlsx', 'Euphronia Rose'): dict(id='euphronia-rose-uihlein', name='Euphronia Rose Uihlein', family='Uihlein'),
    ('Uihlein.xlsx', 'Calmer'): dict(id='h-calmer-uihlein', name='H. Calmer Uihlein', family='Uihlein'),
    ('Uihlein.xlsx', 'Robert F'): dict(id='robert-f-uihlein', name='Robert F. Uihlein', family='Uihlein', title_name=True),
    ('Uihlein.xlsx', 'Rose M'): dict(id='rose-uihlein-eckert', name='Rose M. Uihlein Eckert', family='Uihlein'),
    ('Uihlein.xlsx', 'Julius II'): dict(id='julius-uihlein-ii', name='Julius Uihlein II', family='Uihlein'),
    ('Uihlein.xlsx', 'Marie Agatha'): dict(pointer='marie-agatha-uihlein-oshaughnessy',
                                           skip='Stub: only the fragment "Mai"; her notes are on the O_Shaughnessy.xlsx "William Peter" tab'),
    ('Uihlein.xlsx', 'Julius P III'): dict(id='julius-p-uihlein-iii', name='Julius P. Uihlein III', family='Uihlein'),
    ('Uihlein.xlsx', 'Julius H'): dict(skip='Empty tab'),
    ('Uihlein.xlsx', 'Paul '): dict(skip='Empty tab'),
    # ---------------- Wenning ----------------
    ('Wenning.xlsx', 'Wilhelm'): dict(id='wilhelm-wenning', name='Wilhelm (William) Wenning', family='Wenning',
                                      spouse=dict(id='elizabeth-goas-wenning', name='Elizabeth "Lizzy" Goas Wenning')),
    ('Wenning.xlsx', 'William H'): dict(id='william-h-wenning', name='William Henry (Wilhelm Heinrich) Wenning', family='Wenning',
                                        spouse=dict(id='fannie-bruhl-wenning', name='Francisca "Fannie" Xavier Bruhl Wenning')),
    ('Wenning.xlsx', 'Other kids'): dict(family='Wenning', split=[
        (1, 'sylvia-wenning', 'Sylvia Maria Magdalina Wenning'),
        (8, 'gustav-bruno-wenning', 'Gustav Bruno Wenning'),
        (15, 'maria-elizabeth-wenning', 'Maria Elizabeth Wenning'),
        (21, 'myra-wenning', 'Myra Henrietta Charlotte Wenning'),
        (27, 'margarette-wenning', 'Margarette Bernardina Wenning'),
    ]),
    ('Wenning.xlsx', 'Elsa Schmidt'): dict(pointer='elsa-wenning-schmidt',
                                           skip='Pointer only ("See JJSchmidt") plus one cell "449 Riddle Road"; Elsa is on the Schmidt.xlsx "John" tab'),
    ('Wenning.xlsx', 'Theodore'): dict(id='dr-theodore-wenning', name='Dr. Theodore Heinrich Wenning', family='Wenning'),
    ('Wenning.xlsx', 'Alma'): dict(id='alma-wenning', name='Alma Maria Wenning', family='Wenning'),
    ('Wenning.xlsx', 'Laura'): dict(id='laura-wenning', name='Laura Lizette Wenning', family='Wenning'),
    ('Wenning.xlsx', 'Eleanor'): dict(id='eleanor-wenning-davies', name='Eleanora Maria Wenning Davies', family='Wenning',
                                      spouse=dict(id='edward-i-davies', name='Edward I. Davies')),
}

# People with no tab of their own, so images have somewhere to land.
STUBS = {
    'mary-ann-schmidt-benedict': dict(name='Mary Ann "Sam" Schmidt Benedict', family='Schmidt', nickname='Sam',
                                      note="Dad's sister. No tab in Schmidt.xlsx; her material is in Sam.docx."),
}

# Word doc -> people it is about. 'likely' = the doc is dedicated to them.
# 'uncertain' = the doc is mostly about them but also holds other people's clippings.
DOC_PEOPLE = {
    'papa': {'thomas-j-schmidt': 'likely'},
    'celeste': {'marie-celeste-oshaughnessy': 'likely'},
    'mom': {'mary-beth-braeuning-schmidt': 'likely'},
    'sam': {'mary-ann-schmidt-benedict': 'likely'},
    'rosemary-schmidt': {'rosemary-oshaughnessy-schmidt': 'likely'},
    'peter-oshaughnessy': {'peter-oshaughnessy': 'likely'},
    'ice-cream-co': {'jj-schmidt': 'likely'},
    'jj-schmidt': {'jj-schmidt': 'likely'},
    'william-p-oshaughnessy-and-marie-uihlein': {'william-peter-oshaughnessy': 'likely',
                                                 'marie-agatha-uihlein-oshaughnessy': 'likely'},
    'wwi': {'eugene-oshaughnessy': 'likely'},
    'eugene-oshaughnessy': {'eugene-oshaughnessy': 'uncertain'},
    'gerhardt-schmidt': {'gerhardt-schmidt': 'uncertain'},
    'wetterer': {'marie-agatha-uihlein-oshaughnessy': 'uncertain'},
}

# Which families a doc's clippings could be about (date-only caption matches are only
# trusted within these families).
DOC_FAMILIES = {
    'book-pages': ['Schmidt', "O'Shaughnessy", 'Uihlein', 'Wenning'],
    'bruhl': ['Bruhl', 'Wenning'],
    'celeste': ["O'Shaughnessy"],
    'eugene-oshaughnessy': ["O'Shaughnessy"],
    'gerhardt-schmidt': ['Schmidt', 'Wenning'],
    'ice-cream-co': ['Schmidt'],
    'jj-schmidt': ['Schmidt', 'Wenning'],
    'mom': ['Schmidt'],
    'oshaughnessy-brothers': ["O'Shaughnessy"],
    'oshaughnessy-girls': ["O'Shaughnessy"],
    'papa': ['Schmidt'],
    'peter-oshaughnessy': ["O'Shaughnessy"],
    'photos': [],
    'rosemary-schmidt': ["O'Shaughnessy"],
    'sam': ['Schmidt'],
    'schmidt-uncles-and-aunt': ['Schmidt'],
    'schmidt': ['Schmidt'],
    'uihlein': ['Uihlein', "O'Shaughnessy"],
    'wwi': ["O'Shaughnessy"],
    'wwii': ["O'Shaughnessy"],
    'wenning': ['Wenning', 'Bruhl'],
    'wetterer': ['Uihlein'],
    'william-p-oshaughnessy-and-marie-uihlein': ["O'Shaughnessy", 'Uihlein'],
}

# Docs that are about a place or topic rather than a person.
TOPIC_DOCS = {
    'james-walsh-distillery': 'James Walsh & Co. distillery',
    'st-marys-hospital': "St. Mary's Hospital, Cincinnati",
    'st-x-church-and-college': 'St. Xavier church and college',
    'photos': 'Historic Cincinnati institution photos',
    'ice-cream-co': 'J.J. Schmidt Ice Cream Co.',
    'wwi': 'World War I',
    'wwii': 'World War II',
}

# Labels Jim added in the Word docs that name who an image is about -> person ids.
LABEL_PEOPLE = {
    ('book-pages', 'John J. Schmidt'): ['jj-schmidt'],
    ('book-pages', 'John J Schmidt & Elsa Wenning'): ['jj-schmidt', 'elsa-wenning-schmidt'],
    ('book-pages', 'Gerhard Schmidt\u2019s house'): ['gerhardt-schmidt'],
    ('book-pages', 'Front Page Cincinnati Enquirer on William J Schmidt II\u2019s birthday'): ['william-j-schmidt-ii'],
    ('book-pages', 'Marriage Announcement of Marie Uihelin to William Peter O\u2019Schaughnessy'): [
        'william-peter-oshaughnessy', 'marie-agatha-uihlein-oshaughnessy'],
    ('book-pages', 'William P. O\u2019Shaughnessy'): ['william-peter-oshaughnessy'],
    ('book-pages', 'Rosemary O\u2019Shaughnessy\u2019s birth certificate (Dad\u2019s mom)'): ['rosemary-oshaughnessy-schmidt'],
}
