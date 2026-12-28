"""Add Kristen's census and records document (28 Dec 2026) to the converted data.

Usage: python3 -I add_updates_2026_12.py <Updates 12_28.docx> <converted dir>

Runs on top of the finished conversion, after the other add_*.py scripts and tidy_text_2026_12.py, and can be re-run.
 - 50 of the document's images go to images/updates-2026-12/, numbered in document order, with manifest and index rows.
 - Census rows and home lists on the person pages are corrected where the page itself shows better.
Every image was read by hand; each has a short hand transcript. The document has almost no text of its own.

Where the pages differ from the notes, the person pages now follow the census pages:
 - Eugene's 1920 street is Ridge Ave ("Dedge" in the notes); William Peter's 1920 job is yeast maker ("castmaker").
 - the Bates family was at 1569 Carr Ave in 1950. The notes' 136 Vinton Ave stays in the list of homes, without a year.
 - Eugene's troop ship left New York on 21 July 1918; the document's heading says October 1918.
"""
import csv, hashlib, io, json, re, sys, zipfile
from pathlib import Path
from PIL import Image

DOCX, CONV = sys.argv[1], Path(sys.argv[2])
SLUG, DOC = 'updates-2026-12', 'Updates 12_28.docx'
REC, PHOTO = 'record', 'photo or image (little or no text)'
WHY = "from Kristen's December 28, 2026 document; read from the image"
WW, EW = 'wilhelm-wenning', 'elizabeth-goas-wenning'
PETER, EMMA, VIC, MARY, RITA, CEL, ROSALIA, JOHN, WP, GENE = ('peter-oshaughnessy', 'emma-daly-oshaughnessy', 'victor-oshaughnessy',
    'mary-oshaughnessy-tocher', 'rita-oshaughnessy', 'mother-celeste-oshaughnessy', 'rosalia-oshaughnessy-bates', 'john-oshaughnessy',
    'william-peter-oshaughnessy', 'eugene-oshaughnessy')
AGNES, FLO, BOB = 'agnes-haverscek-oshaughnessy', 'florence-semrad-oshaughnessy', 'robert-paul-oshaughnessy'
JT, DT, SB, WIN = 'james-p-tocher', 'dorothy-tocher', 'samuel-ogden-bates', 'winona-bates-tripp'
MARIE, MC, ROSEM, WP2, LARRY = ('marie-agatha-uihlein-oshaughnessy', 'marie-celeste-oshaughnessy', 'rosemary-oshaughnessy-schmidt',
    'william-peter-oshaughnessy-ii', 'lawrence-oshaughnessy')
PHIL, KATE, JU, RU, JU2, CAL, ROB, ROSE = ('philippus-uihlein', 'mariae-c-thoully-uihlein', 'julius-uihlein-i', 'euphronia-rose-uihlein',
    'julius-uihlein-ii', 'h-calmer-uihlein', 'robert-f-uihlein', 'rose-uihlein-eckert')
JW, AW = 'john-wetterer', 'agatha-reiser-wetterer'

# (Word image number, caption, kind, people, transcript)
NEW = [
 (49, '1850 census page, Wilhelm and Elizabeth Wenning, 8th Ward, Cincinnati', REC, [WW, EW],
  '1850 census, 8th Ward, Cincinnati. Wm. Wenning, 28, watchmaker, real estate $1,500, born Germany; Elizabeth, 24, born Germany.'),
 (18, '1880 census page, Wilhelm and Elizabeth Wenning, 221 Trim Street, Cincinnati', REC, [WW, EW, 'charles-c-wenning', 'gustave-h-wenning', 'louis-wenning'],
  '1880 census, Cincinnati. 221 Trim Street: Wilhelm Wenning, jeweler; Elizabeth, wife; Charles C., 24, son, jeweler; Gustave, 22, son, druggist; Louis, 12, son, at school; Frank (last name unclear), 18, boarder, apprentice, born Prussia.'),
 (3, '1900 census page, Wilhelm and Elizabeth Wenning, 1329 Linn Street, Cincinnati', REC, [WW, EW, 'louis-wenning'],
  '1900 census, Cincinnati. 1329 Linn Street: Wilhelm Wenning, born June 1822, married 50 years, owns the house free of mortgage; Lizzie, wife, born September 1826, 7 children born, 4 living. In the same house, renting, as a second household: Louis Wenning, born July 1868, printer, with his wife and children.'),
 (2, 'Civil War draft enrollment, William (Wilhelm) Wenning, Cincinnati, 25 June 1863', REC, [WW],
  'Consolidated list of persons subject to military duty, 2nd Congressional District of Ohio, Class II, 25 June 1863. Wenning, William, Laurel Street, 42, soap maker, married, born in Germany.'),
 (13, 'Marriage record of Nicolaus Wenning and Gertrudis Willebrand, Altenberge, 1806 (index)', REC, ['nicolaus-wenning', 'gertrudis-hillebrand-wenning'],
  'Nicolaus Wenning. Spouse Gertrudis Willebrand. Marriage 1806, Sankt Johannes, Catholic, Altenberge, Westfalen, Prussia. FHL film number 842584.'),
 (27, "1880 census page, Peter and Emma O'Shaughnessy, 225 York Street, Newport", REC, [PETER, EMMA, VIC, MARY],
  "1880 census, Newport, Kentucky. 225 York Street: Peter O'Shaughnessy, 35, compounder at distillery, born Ireland; Emma, 24, wife, keeping house; Victor, 5, son; Mary, daughter; Emma Theis, servant, family cook; and a nurse girl."),
 (8, "1900 census page, Peter and Emma O'Shaughnessy, 835 York Street, Newport", REC, [PETER, EMMA, VIC, MARY, RITA, CEL, ROSALIA, WP, GENE],
  "1900 census, Newport, Kentucky. 835 York Street: Peter O'Shaughnessy, distiller, immigrated 1860, naturalized; Emma, wife; Victor, compounder; Mary; Rita; Celeste; Rosalia; William; Eugene."),
 (17, "1910 census page, Peter and Emma O'Shaughnessy, 835 York Street, Newport", REC, [PETER, EMMA, JOHN, RITA, WP, GENE],
  "1910 census, Newport, Kentucky. 835 York Street: Peter O'Shaughnessy, 62, immigrated 1858, distiller, employer, owns the house free of mortgage; Emma, 57, wife, 7 children born, 7 living; John, 28; Rita; William, chemist; Eugene; Christine Zeigler, 21, and Rose Zeigler, 19, servants."),
 (44, "1920 census page, Peter and Emma O'Shaughnessy, 835 York Street, Newport", REC, [PETER, EMMA, RITA],
  "1920 census, Newport, Kentucky. 835 York Street: Peter O'Shaughnessy, 73, owns the house free of mortgage, immigrated 1870, naturalized 1871; Emma, 61, wife; Rita, daughter; Dena Ziegler, 29, cook; Lena B. Seibert, 27, maid."),
 (48, "1910 census page, Victor O'Shaughnessy, 132 Elm Street, Lawrenceburg", REC, [VIC],
  "1910 census, Lawrenceburg, Indiana. 132 Elm Street, the house of Kate H. Roberts: Victor O'Shaughnessy, 34, lodger, single, manager, distillery."),
 (43, "1930 census page, Victor and Agnes O'Shaughnessy, 545 Ridge Avenue, Greendale", REC, [VIC, AGNES],
  "1930 census, Greendale, Indiana. 545 Ridge Avenue: Victor O'Shaughnessy, 54, owns home worth $60,000, radio set, president, alcohol distillery; Agnes, 33, wife."),
 (42, "1940 census page, Victor and Agnes O'Shaughnessy, 545 Ridge Avenue, Greendale", REC, [VIC, AGNES],
  "1940 census, Greendale, Indiana. 545 Ridge Avenue: Victor O'Shaughnessy, 64, owns home worth $16,000, co-owner, whiskey distilling; Agnes, 43, wife."),
 (12, "1950 census page, Victor O'Shaughnessy, 545 Ridge Avenue, Greendale", REC, [VIC],
  "1950 census, Greendale, Indiana. 545 Ridge Avenue: Victor O'Shaughnessy, 74, widowed, administrative work, distilled spirits, 48 hours."),
 (4, '1910 census page, James and Mary Tocher, 207 East 5th Street, Lexington', REC, [JT, MARY, DT],
  '1910 census, Lexington, Kentucky. 207 5th Street: James P. Tocher, 35, railroad agent, owns the house free of mortgage; Mary, wife; Dorothy, 3, daughter.'),
 (7, '1920 census page, James and Mary Tocher, 207 East 5th Street, Lexington', REC, [JT, MARY, DT],
  '1920 census, Lexington, Kentucky. 207 East 5th Street: James P. Tocher, freight agent, railroad, owns the house free of mortgage; Mary, wife; Dorothy, 13, daughter.'),
 (15, '1930 census page, James and Mary Tocher, Oak Crest Apartment Hotel, Evanston', REC, [JT, MARY, DT],
  '1930 census, Evanston, Illinois. Oak Crest Apartment Hotel: James P. Tocher, rent $175 a month, radio set, general freight representative, steam railroad; Mary, wife; Dorothy, 21, daughter.'),
 (22, '1950 census page, James and Mary Tocher, Oak Crest hotel apartments, Evanston', REC, [JT, MARY],
  '1950 census, Evanston, Illinois. Oak Crest hotel apartments, apartment 307: James P. Tocher, 75, born Kentucky, not working; Mary E., 70, wife, born Kentucky.'),
 (39, "1950 census page, Rita O'Shaughnessy, Phelps Apartments, Cincinnati", REC, [RITA],
  "1950 census, Cincinnati. Phelps Apartments: Rita O'Shaughnessy, 68, never married, born Kentucky, keeping house."),
 (37, "1920 census page, Sister Celeste O'Shaughnessy, Melbourne, Kentucky", REC, [CEL],
  "1920 census, Melbourne, Campbell County, Kentucky. Convent of the Sisters of Divine Providence: Celeste O'Shaughnessy, 36, nun."),
 (28, "1930 census page, Mother Celeste O'Shaughnessy, St. Anne Convent, Melbourne", REC, [CEL],
  "1930 census, Melbourne, Kentucky. St. Anne Convent: Celeste O'Shaughnessy, 47, assistant head, occupation religious, industry consecrated service."),
 (1, "1950 census page, Mother Celeste O'Shaughnessy, St. Anne Convent, Melbourne", REC, [CEL],
  "1950 census, Melbourne, Kentucky. St. Anne Convent: Mother Celeste O'Shaughnessy, 67, head, 48 hours, 4 years of college."),
 (5, "Passport application of Celeste Marie O'Shaughnessy (Sister Celeste Marie), 26 April 1922", REC, [CEL],
  "United States of America, Commonwealth of Kentucky, County of Campbell. I, Celeste Marie O'Shaughnessy, known as Sister Celeste Marie. Born at Newport, Kentucky, 29 November 1882. Father Peter O'Shaughnessy, born at Tullamore, King's County, Ireland, emigrated from Queenstown in April 1865, resided 57 years in the United States, naturalized before the Probate Court at Newport, Kentucky, in 1868; the certificate was lost in a flood. Residence Melbourne, Kentucky; occupation teacher. To visit France, leaving New York on the steamer France on 10 May 1922. Sworn 26 April 1922. (The page on the left belongs to another application.)"),
 (29, '1910 census page, Samuel and Rosalia Bates, 179 Cox Avenue, Memphis', REC, [SB, ROSALIA],
  '1910 census, Memphis, Tennessee. 179 Cox Avenue: Samuel O. Bates, 26, lawyer, general practice, rents; Rosalia, 24, wife, married less than a year, no children.'),
 (47, '1920 census page, the Bates family, Hotel Chisca, Memphis', REC, [SB, ROSALIA, WIN],
  '1920 census, Memphis, Tennessee, January 1920. Hotel Chisca, 270 South Main Street: Samuel O. Bates, 36, lawyer, prosecuting attorney; Rosalia, 34; Winona M., 8, in school.'),
 (26, '1930 census page, Samuel and Rosalia Bates, 1569 Carr Avenue, Memphis', REC, [SB, ROSALIA],
  '1930 census, Memphis, Tennessee. 1569 Carr Avenue: Samuel O. Bates, 46, lawyer; Rosalia, 42, wife; Sylvia Marshall, 25, servant.'),
 (38, '1940 census page, Judge Samuel and Rosalia Bates, 1569 Carr Avenue, Memphis', REC, [SB, ROSALIA],
  '1940 census, Memphis, Tennessee. House 1569: Samuel O. Bates, 56, owns home worth $10,000, judge, probate court, $5,000; Rosalia, 52, wife.'),
 (50, '1950 census page, Samuel and Rosalia Bates, 1569 Carr Avenue, Memphis', REC, [SB, ROSALIA],
  '1950 census, Memphis, Tennessee. 1569 Carr Avenue: Samuel O. Bates, 65, lawyer, 44 hours; Rosalia, 59, wife, keeping house.'),
 (10, "1920 census page, William Peter and Marie O'Shaughnessy, 55 Oakey Avenue, Greendale", REC, [WP, MARIE, MC, ROSEM, WP2],
  "1920 census, Greendale, Indiana. 55 Oakey Avenue: William P. O'Shaughnessy, 32, yeast maker, distillery, on salary; Marie, 28, wife; M. Celeste, 4; Rose Mary, 2; William Jr., under 1."),
 (33, "1930 census page, William Peter and Marie O'Shaughnessy, 55 Oakey Avenue, Greendale", REC, [WP, MARIE, MC, ROSEM, WP2, LARRY],
  "1930 census, Greendale, Indiana. 55 Oakey Avenue: William P. O'Shaughnessy, 42, owns home worth $5,000, general manager, alcohol distillery; Marie, wife; Celeste; Rosemary; Billie; Lawrence; Donald; Norma Dickson, 16, servant."),
 (9, "1940 census page, William Peter and Marie O'Shaughnessy, 55 Oakey Avenue, Greendale", REC, [WP, MARIE, MC, ROSEM, WP2, LARRY],
  "1940 census, Greendale, Indiana. 55 Oakey Avenue: W. P. O'Shaughnessy, owns home worth $5,000, distiller, $5,000; Marie, wife; Celeste, French and art teacher; Rosemary; W. P. Jr.; Lawrence; Donald."),
 (34, "1950 census page, Marie O'Shaughnessy and her daughter Marie Celeste, 555 Oakey Avenue, Greendale", REC, [MARIE, MC],
  "1950 census, Greendale, Indiana, April 1950. 555 Oakey Avenue: Marie O'Shaughnessy, 59, head, widowed, keeping house; Marie Celeste, 34, daughter, never married, keeping house."),
 (45, "Birth certificate of Marie Celeste O'Shaughnessy, Greendale, 25 November 1915", REC, [MC, WP, MARIE],
  "Indiana State Board of Health, certificate of birth. Marie Celeste O'Shaughnessy, female, born 25 November 1915 at Greendale, Dearborn County. Father William P. O'Shaughnessy, 28, chemist, born Newport, Kentucky. Mother Marie Uihlein, housewife, born Cincinnati. First child."),
 (16, "1920 census page, Eugene and Florence O'Shaughnessy, 663 Ridge Avenue, Greendale", REC, [GENE, FLO, BOB],
  "1920 census, Greendale, Indiana, 4 March 1920. 663 Ridge Avenue: Eugene O'Shaughnessy, 25, owns the house free of mortgage, manufacturer, distilling and chemicals, on his own account; Florence, 24, wife; Robert, 1, son."),
 (46, "1930 census page, Eugene and Florence O'Shaughnessy, 141 Ridge Avenue, Greendale", REC, [GENE, FLO, BOB],
  "1930 census, Greendale, Indiana. 141 Ridge Avenue: Eugene O'Shaughnessy, 35, owns home worth $25,000, radio set, vice president, alcohol distillery, veteran of the World War; Florence, 34, wife; Robert, 11, son; Lois Teller, 24, maid; Judge Brown, 36, servant, also a veteran of the World War."),
 (40, "1940 census page, Eugene and Florence O'Shaughnessy, 141 Ridge Avenue, Greendale", REC, [GENE, FLO, BOB],
  "1940 census, Greendale, Indiana. 141 Ridge Avenue: Eugene O'Shaughnessy, 46, owns home worth $15,000, owner, whiskey distilling; Florence, 45, wife; Robert, 21, son; Geraldine (last name unclear), 29, servant, new worker; Charles Bradshaw, 36, houseman, 35 weeks, $700."),
 (25, "1950 census page, Eugene and Florence O'Shaughnessy, 141 Ridge Avenue, Greendale", REC, [GENE, FLO],
  "1950 census, Greendale, Indiana. 141 Ridge Avenue: Eugene O'Shaughnessy, 55, sales manager, distilling, 40 hours; Florence, 54, wife; Norris Tribble, 55, servant, 56 hours; Emma Tribble, 44, his wife, maid, 56 hours."),
 (36, "Army passenger list, Eugene O'Shaughnessy, New York, 21 July 1918", REC, [GENE],
  "Passenger list, Company A, 310th Field Signal Battalion, 85th Division, sailing from New York, July 21, 1918. O'Shaughnessy, Eugene A., 973185, Private. Wife, Florence O'Shaughnessy, 4642 Malden Street, Chicago, Ill."),
 (35, "Headstone application for Eugene O'Shaughnessy, 9 October 1961", REC, [GENE, FLO],
  "Application for headstone or marker. O'Shaughnessy, Eugene A. Enlisted 11 December 1917; discharged 8 April 1919, honorable. Service number 973185. Corporal, Company A, 310th Field Signal Battalion, 85th Division; Second Lieutenant, Signal Corps Reserve. Born 9 May 1894; died 20 August 1961. Flat marble marker. Greendale Cemetery, Greendale, Indiana. Applicant: Florence O'Shaughnessy, widow, 141 Ridge Avenue, 9 October 1961. Ordered 9 February 1962."),
 (11, "WWI draft registration of Eugene O'Shaughnessy, Lawrenceburg, 5 June 1917", REC, [GENE],
  "Registration card, 5 June 1917. Eugene O'Shaughnessy, 23, 134 Mary Street, Lawrenceburg, Indiana. Born 9 May 1894, Newport, Kentucky. Manager, industrial alcohol distillery, for James Walsh & Co., Lawrenceburg. Single. Claims exemption: Industrial Reserve. Tall, medium build, blue eyes, dark brown hair."),
 (24, '1880 census page, Philip and Kate Uihlein with their son Julius, Cincinnati', REC, [PHIL, KATE, JU],
  '1880 census, Cincinnati. The writing is very faint. Philip Uihlein, about 66; Kate, about 62, wife; Julius, 22, son, clerk.'),
 (20, 'Marriage record of Philippus Uihlein and Maria Catharina Thully, Dromersheim, 16 May 1850 (index)', REC, [PHIL, KATE],
  'Philippus Uihlein. Marriage 16 May 1850, Catholic, Dromersheim, Hesse-Darmstadt. Father Pauli Uihlein; mother Anna Maria Scholl. Spouse Maria Catharina Thully. FHL film number 957828.'),
 (21, 'Civil War militia index, Philipp Uehlein, 6th Regiment, Ohio Infantry (Militia), 1862', REC, [PHIL],
  'Philipp Uehlein, private, Company K, 6th Regiment, Ohio Infantry (Militia), 1 month, 1862. Film M552, roll 111.'),
 (23, '1900 census page, Julius and Rose Uihlein, 2709 Cleinview Avenue, Cincinnati', REC, [JU, RU, JU2, MARIE, CAL, ROB, ROSE],
  '1900 census, Cincinnati. 2709 Cleinview: Julius Uihlein, 42, agent, steel and iron, rents; Rose, 36, wife, 5 children born, 5 living; Julius, 12; Marie, 9; Henry, 7; Robert, 5; Rose, 3; Mary (last name unclear), 20, servant.'),
 (14, '1910 census page, Julius and Rose Uihlein, 2531 Moorman Avenue, Cincinnati', REC, [JU, RU, JU2, MARIE, CAL, ROB, ROSE],
  '1910 census, Cincinnati. 2531 Moorman Avenue: Julius Uihlein, 52, merchant, steel and machinery, rents; Rose W., 46, wife; Julius J., 22, salesman; Marie A., 19; Calmer H., 17; Robert F., 15; Rose Marie, 12.'),
 (19, '1920 census page, Julius and Rose Uihlein, 2706 Cleinview Avenue, Cincinnati', REC, [JU, RU, CAL, ROB, ROSE],
  '1920 census, Cincinnati. 2706 Cleinview Avenue: Julius Uihlein, 61, owner, steel concern, rents; Rose, 56, wife; Henry C., 27, mechanical engineer, milling machines; Robert F., 25, bookkeeper, steel; Rose M., 22; Anna Ilges, 25, servant.'),
 (32, '1930 census page, Julius and Rose Uihlein, 704 Wakefield Drive, Cincinnati', REC, [JU, RU, CAL, ROB],
  '1930 census, Cincinnati. Wakefield Drive: Julius Uihlein, 72, owns home worth $35,000, radio set, steel tools, his own business; Rose, 66, wife; Henry C., 37, secretary and treasurer, machine tools, veteran of the World War; Robert F., 35, commercial sales, tool steel; Clara Bedel, 18, maid.'),
 (30, '1940 census page, Julius Uihlein and his sons, 704 Wakefield Drive, Cincinnati', REC, [JU, CAL, ROB],
  '1940 census, Cincinnati. 704 Wakefield Drive: Julius Uihlein, 82, widowed; H. Calmer, son, manager, steel agency; Robert F., son, assistant manager; Betty Prinzel, 27, servant.'),
 (6, '1870 census page, John and Agatha Wetterer, Cincinnati', REC, [JW, AW, RU],
  '1870 census, Cincinnati, 18 July 1870, page 105. Dwelling 447: John Wetterer, 36, keeping malt house, real estate $10,000, personal estate $1,500, born Ohio; Agatha, 34, keeping house, born Württemberg; Fred, 11; Magdalena, 9; Euphrosina, 7; another daughter, 4 (name unclear); Alphons, 1; Johanna Martzloff, 10; Louise Schaller, 20, domestic servant; George Moss, 24, works in malt house. In the same building: Seraphin Reiser, 47, boot and shoe maker, born Württemberg.'),
 (41, '1880 census page, John and Agatha Wetterer, Cincinnati', REC, [JW, AW, RU],
  '1880 census, Cincinnati, June 1880. The writing is very faint. John Wetterer, maltster; Agatha, wife, keeping house, born Württemberg; a son, at the malt house; and seven more children, among them Magdalena, Rosa and Alphons.'),
 (31, 'Photo of the St. Aloysius Orphanage building, from its historical marker', PHOTO, ['gerhardt-schmidt'],
  'Photo of the main orphanage building, as printed on Ohio historical marker 82-31.'),
]
assert len(NEW) == 50 and len({n[0] for n in NEW}) == 50

ROWS = {  # person page -> [(old text, new text)]
 PETER: [('| 1880 |  | 35 | York St; occupation', '| 1880 |  | 35 | 225 York St; occupation'),
         ('| 1900 |  | 57 | York St, owns house;', '| 1900 |  | 57 | 835 York St, owns house;'),
         ('| 1910 |  | 62 | York St, ownes home, no mortgage; Distiller, employeer |', '| 1910 |  | 62 | 835 York St, owns home, no mortgage; Distiller, employer |'),
         ('| 1920 |  | 75 | York St; unemployeed | US Census |', '| 1920 |  | 75 | 835 York St, owns home, no mortgage; not working. The census gives his age as 73 | 1920 Census |')],
 EMMA: [('| 1880 |  | 24 | 2 kids (Victor & Mary), + nurse girl & family cook |  |', '| 1880 |  | 24 | 2 kids (Victor & Mary), + nurse girl & family cook | 1880 Census |')],
 VIC: [('| 1900 |  | 24 | York St, compounder', '| 1900 |  | 24 | 835 York St; compounder'),
       ('Boarding on Elm St, Lawrenceburg; manager', 'Boarding at 132 Elm St, Lawrenceburg, the home of Kate Roberts; manager'),
       ('| 1930 |  | 54 | Living on Ridge Ave; owns home, home valve', '| 1930 |  | 54 | Living at 545 Ridge Ave; owns home, home value'),
       ('| 1940 |  | 64 | Living on Ridge Ave;', '| 1940 |  | 64 | Living at 545 Ridge Ave;'),
       ('| 1950 |  | 74 | Living on Ridge Ave; works 48hr/wk, adminstrator distilled spirits', '| 1950 |  | 74 | Living at 545 Ridge Ave; works 48 hours a week, administrator, distilled spirits'),
       ('| 5 | Living at 225 York St | 1800 Census |', '| 5 | Living at 225 York St | 1880 Census |')],
 GENE: [('Living on Dedge Ave, owns house, no mortgage; manfacturing, chemical distilling', 'Living at 663 Ridge Ave; owns house, no mortgage; manufacturer, distilling and chemicals, working for himself'),
        ('Living on Ridge Ave, owns home, no mortgage, home value $25,000, has radio set; acholol distilling; veteran of WW', 'Living at 141 Ridge Ave; owns home, no mortgage, home value $25,000, has radio set; vice president, alcohol distillery; veteran of the World War'),
        ('Living on Ridge Ave, owns home, home value $15,000;', 'Living at 141 Ridge Ave; owns home, home value $15,000;'),
        ('| 1950 |  | 55 | Ridge Ave; works 40h/wk', '| 1950 |  | 55 | 141 Ridge Ave; works 40h/wk'),
        ('- 1920 · 663 Dedge Ave, Lawrenceburg', '- 1920 · 663 Ridge Ave, Greendale')],
 FLO: [('| 1920 |  | 24 |  |  |', '| 1920 |  | 24 | Living at 663 Ridge Ave; 1 kid at home (Robert, 1) | 1920 Census |'),
       ('man servant $700 for 49 wks', 'man servant $700 for 35 wks')],
 CEL: [('industry - Conservation service', 'industry - consecrated service')],
 WP: [('| 1910 |  | 23 | Living on York St; Chemist', '| 1910 |  | 23 | Living at 835 York St; Chemist'),
      ('Living on Oake Ave, owns house, no mortgage; castmaker distillery, salary employee', 'Living at 55 Oakey Ave; owns house, no mortgage; yeast maker at the distillery, salary employee'),
      ('Living on Oake Ave, owns house, home value $5,000', 'Living at 55 Oakey Ave; owns house, home value $5,000'),
      ('| 1940 |  | 53 | Living on Oake Ave;', '| 1940 |  | 53 | Living at 55 Oakey Ave;')],
 MARIE: [('| 1948-11-16 |  | 57 | Husband died |  |\n', '| 1948-11-16 |  | 57 | Husband died |  |\n| 1950 |  | 59 | Living at 555 Oakey Ave, Greendale; widowed, keeping house with her daughter Marie Celeste | 1950 Census |\n')],
 MC: [('| 1947 |  |  | Girl Scout camp director - 126 campers from Aurora, Dillsboro & Lawrenceberg | The Aurora Journal 6/26/1947 |\n',
       '| 1947 |  |  | Girl Scout camp director - 126 campers from Aurora, Dillsboro & Lawrenceberg | The Aurora Journal 6/26/1947 |\n| 1950 |  | 34 | Living at 555 Oakey Ave, Greendale, with her mother; keeping house | 1950 Census |\n'),
      ('| 1915-11-25 |  | 0 | Born in Indiana | Birth Certificate |', '| 1915-11-25 |  | 0 | Born in Greendale, Indiana | Birth Certificate |')],
 JT: [('Living on 5th St, Lexington; owns house', 'Living at 207 E 5th St, Lexington; owns house'), ('Living on E 5th St, owns home', 'Living at 207 E 5th St, Lexington; owns home')],
 MARY: [('Living on 5th St, Lexington; 1 birth', 'Living at 207 E 5th St, Lexington; 1 birth'), ('Living on E 5th St, Lexington, Ky;', 'Living at 207 E 5th St, Lexington;'),
        ('- 1910 · 207 5th Street, Lexington', '- 1910/1920 · 207 East 5th Street, Lexington')],
 ROSALIA: [('- 1940 · 1569 (No Street listed), Memphis\n- 1950 · 136 Vinton Ave, Memphis', '- 1940 · 1569 Carr Ave, Memphis, TN\n- 1950 · 1569 Carr Ave, Memphis, TN\n- 136 Vinton Ave, Memphis')],
 WW: [('1329 Sinn Street;', '1329 Linn Street;'),
      ('| 1863 |  | 42 | Occupation - soapmaker | Civil War Draft Registration |', '| 1863-06-25 | 1863 | 42 | Enrolled for the Civil War draft. The list has him as a soap maker on Laurel Street, 42, married and born in Germany | Civil War draft enrollment list |')],
 EW: [('+ 1 border from Prussia', '+ 1 boarder from Prussia'), ('3 children living at home +', '3 children living at home (Charles, Gustave, Louis) +')],
}
HOMES = {  # person page -> homes to add
 JU: ['1900 · 2709 Cleinview Avenue, Cincinnati', '1910 · 2531 Moorman Avenue, Cincinnati', '1920 · 2706 Cleinview Avenue, Cincinnati', '1930/1944 · 704 Wakefield Drive, Cincinnati'],
}
for x in (RU, JU2, MARIE, CAL, ROB, ROSE):
    HOMES[x] = HOMES[JU][:2]
for x in (RU, CAL, ROB, ROSE):
    HOMES[x] = HOMES[JU][:3]
HOMES[CAL] = HOMES[CAL] + ['1930/1940 · 704 Wakefield Drive, Cincinnati']
HOMES[ROB] = HOMES[CAL]
HOMES[GENE] = ['1917 · 134 Mary Street, Lawrenceburg']

def write(path, rs, fs):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=fs)
        w.writeheader()
        w.writerows(rs)

z = zipfile.ZipFile(DOCX)
names = {Path(n).stem: n for n in z.namelist() if n.startswith('word/media/')}
for d in ('images', 'ocr'):
    (CONV / d / SLUG).mkdir(parents=True, exist_ok=True)
mpath = CONV / 'manifests/all-images.csv'
rows = list(csv.DictReader(open(mpath, newline='')))
fields = list(rows[0])
rows = [r for r in rows if r['doc_slug'] != SLUG]
fresh = []
for k, (n, cap, kind, people, text) in enumerate(NEW, 1):
    stem = f'{SLUG}/{SLUG}-{k:02d}'
    data = z.read(names[f'image{n}'])
    img = Image.open(io.BytesIO(data))
    if img.format != 'PNG':
        out = io.BytesIO(); img.convert('RGB').save(out, 'PNG'); data = out.getvalue()
    (CONV / f'images/{stem}.png').write_bytes(data)
    (CONV / f'ocr/{stem}.txt').write_text(text + '\n')
    w, h = img.size
    fresh.append(dict.fromkeys(fields, '') | dict(source_doc=DOC, doc_slug=SLUG, position=k, file=f'images/{stem}.png',
        duplicate_of_earlier='False', caption=cap, caption_basis='read from the image and its heading in the doc', kind=kind,
        ocr_text=f'ocr/{stem}.txt', cropped_in_word='False', width=w, height=h, original_media=names[f'image{n}'],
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
fp += [dict(file=r['file'], caption=r['caption'], kind=r['kind'], source_docs=r['source_doc'], people=r['people'], ocr_text=r['ocr_text']) for r in fresh]
write(fpath, fp, list(fp[0]))

# person pages
for pid, subs in ROWS.items():
    p = CONV / f'people/{pid}.md'
    t = p.read_text()
    for old, new in subs:
        if new in t:
            continue
        if old not in t:
            raise SystemExit(f'{pid}: row not found: {old}')
        t = t.replace(old, new, 1)
    p.write_text(t)
for pid in (MC, ROSEM, WP2, LARRY, 'donald-oshaughnessy'):   # the census pages show number 55, and the street is Oakey
    p = CONV / f'people/{pid}.md'
    p.write_text(re.sub(r'\b(?:on|at) Oake7? Ave\b', 'at 55 Oakey Ave', p.read_text()))
for pid, homes in HOMES.items():
    p = CONV / f'people/{pid}.md'
    t = p.read_text()
    new = ''.join(f'- {h}\n' for h in homes if f'- {h}\n' not in t)
    if new:
        have = re.search(r'\*\*Residences?\*\*\n\n', t)
        if have:
            t = t.replace(have[0], have[0] + new, 1)
        else:
            assert '## Images' in t, pid
            head = '' if '## Other notes from the tab' in t else '## Other notes from the tab\n\n'
            t = t.replace('## Images', head + '**Residences**\n\n' + new + '\n## Images', 1)
        p.write_text(t)

md = ['# Census pages and records, December 2026 (Updates 12_28.docx)', '', 'Images in document order.', '']
for r in fresh:
    md += [f"![{r['caption']}](../{r['file']})", '', r['caption'], '']
(CONV / f'sources/{SLUG}.md').write_text('\n'.join(md))
print(len(fresh), 'new images,', len({r['file'] for r in rows}), 'images in all')
