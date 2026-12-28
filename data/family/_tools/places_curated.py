"""Gazetteer: one entry per real place, with the raw place strings from the notes mapped onto it.

TOWNS: approximate town/neighbourhood centres (precision 'town', 'neighborhood', 'county', 'state', 'region').
PLACES: id -> dict(name, kind, area (a TOWNS key), q (geocoder query, None = no street-level lookup),
        target ('address' | 'street' | 'landmark' | area precision), note)
ALIASES: list of (regex on the lowercased raw place string, place id or None to drop it).
"""

TOWNS = {
    # key: (name, lat, lng, precision)
    'cincinnati': ('Cincinnati, OH', 39.1031, -84.5120, 'town'),
    'cincinnati-ward-8': ("Cincinnati's 8th Ward", 39.1031, -84.5120, 'town'),
    'price-hill': ('Price Hill, Cincinnati, OH', 39.1095, -84.5880, 'neighborhood'),
    'camp-washington': ('Camp Washington, Cincinnati, OH', 39.1340, -84.5390, 'neighborhood'),
    'west-end': ('West End, Cincinnati, OH', 39.1110, -84.5280, 'neighborhood'),
    'westwood': ('Westwood, Cincinnati, OH', 39.1500, -84.6066, 'neighborhood'),
    'mt-lookout': ('Mt. Lookout, Cincinnati, OH', 39.1290, -84.4280, 'neighborhood'),
    'hyde-park': ('Hyde Park, Cincinnati, OH', 39.1376, -84.4425, 'neighborhood'),
    'college-hill': ('College Hill, Cincinnati, OH', 39.2006, -84.5463, 'neighborhood'),
    'pleasant-ridge': ('Pleasant Ridge, Cincinnati, OH', 39.1867, -84.4366, 'neighborhood'),
    'kenwood': ('Kenwood, OH', 39.2048, -84.3760, 'neighborhood'),
    'st-bernard': ('St. Bernard, OH', 39.1673, -84.4985, 'town'),
    'montgomery': ('Montgomery, OH', 39.2281, -84.3541, 'town'),
    'white-oak': ('White Oak, OH', 39.2131, -84.5994, 'town'),
    'mt-carmel': ('Mount Carmel, OH', 39.1028, -84.3050, 'town'),
    'milford': ('Milford, OH', 39.1753, -84.2944, 'town'),
    'terrace-park': ('Terrace Park, OH', 39.1592, -84.3091, 'town'),
    'miami-twp-clermont': ('Miami Township, Clermont County, OH', 39.1800, -84.2500, 'town'),
    'athens-oh': ('Athens, OH', 39.3292, -82.1013, 'town'),
    'zanesville': ('Zanesville, OH', 39.9403, -82.0132, 'town'),
    'shaker-heights': ('Shaker Heights, OH', 41.4739, -81.5370, 'town'),
    'newport-ky': ('Newport, KY', 39.0914, -84.4958, 'town'),
    'covington-ky': ('Covington, KY', 39.0837, -84.5086, 'town'),
    'fort-thomas-ky': ('Fort Thomas, KY', 39.0751, -84.4472, 'town'),
    'fort-mitchell-ky': ('Fort Mitchell, KY', 39.0595, -84.5474, 'town'),
    'melbourne-ky': ('Melbourne, KY', 39.0306, -84.3644, 'town'),
    'lexington-ky': ('Lexington, KY', 38.0406, -84.5037, 'town'),
    'lawrenceburg-in': ('Lawrenceburg, IN', 39.0909, -84.8499, 'town'),
    'greendale-in': ('Greendale, IN', 39.1125, -84.8644, 'town'),
    'richmond-in': ('Richmond, IN', 39.8289, -84.8902, 'town'),
    'west-baden-in': ('West Baden Springs, IN', 38.5667, -86.6189, 'town'),
    'chicago': ('Chicago, IL', 41.8781, -87.6298, 'town'),
    'evanston': ('Evanston, IL', 42.0451, -87.6877, 'town'),
    'oak-park-il': ('Oak Park, IL', 41.8850, -87.7845, 'town'),
    'des-plaines': ('Des Plaines, IL', 42.0334, -87.8834, 'town'),
    'memphis': ('Memphis, TN', 35.1495, -90.0490, 'town'),
    'ogden-ar': ('Ogden, AR', 33.5815, -94.0466, 'town'),
    'les-cheneaux': ('Les Cheneaux, MI', 45.9989, -84.3536, 'town'),
    'st-petersburg-fl': ('St. Petersburg, FL', 27.7676, -82.6403, 'town'),
    'campbell-county-ky': ('Campbell County, KY', 38.9500, -84.3800, 'county'),
    'cook-county-il': ('Cook County, IL', 41.8781, -87.6298, 'county'),
    'cuyahoga-county-oh': ('Cuyahoga County, OH', 41.4993, -81.6944, 'county'),
    'hamilton-county-oh': ('Hamilton County, OH', 39.1031, -84.5120, 'county'),
    'ohio': ('Ohio', 40.4173, -82.9071, 'state'),
    'indiana': ('Indiana', 39.7684, -86.1581, 'state'),
    'connecticut': ('Connecticut', 41.6032, -72.6900, 'state'),
    'tullamore': ("Tullamore, King's County (Co. Offaly), Ireland", 53.2739, -7.4889, 'town'),
    'hannover': ('Hannover, Germany', 52.3759, 9.7320, 'region'),
    'herdorf': ('Herdorf, Germany (then Prussia)', 50.7767, 7.9542, 'town'),
    'kirchen': ('Kirchen (Sieg), Germany', 50.8080, 7.8840, 'town'),
    'altenberge': ('Altenberge, Westphalia, Germany (then Prussia)', 52.0453, 7.4650, 'town'),
    'dromersheim': ('Dromersheim (Bingen am Rhein), Rheinhessen, Germany', 49.9280, 7.9900, 'town'),
    'england': ('England', 52.3555, -1.1743, 'region'),
    'sandusky-oh': ('Sandusky, OH', 41.4489, -82.7080, 'town'),
    'erie-pa': ('Erie, PA', 42.1292, -80.0851, 'town'),
    'belgium': ('Belgium', 50.6403, 4.6667, 'region'),
}

P = {}


def p(id, name, kind, area, q=None, target=None, note=None):
    P[id] = {k: v for k, v in dict(name=name, kind=kind, area=area, q=q, target=target or TOWNS[area][3], note=note).items() if v}


OLD_CIN = ('Cincinnati renumbered its streets in the 1890s, so this pre-1896 house number '
           'may not match today\'s numbering; mapped to the street only.')
# ---------------- Cincinnati homes ----------------
p('elizabeth-place-1577', '1577 Elizabeth Place, Cincinnati', 'residence', 'cincinnati', '1577 Elizabeth Pl, Cincinnati, OH', 'address',
  note='J.J. and Elsa Schmidt\'s home, 1930-1956.')
p('riddle-road', 'Riddle Road, Cincinnati', 'residence', 'cincinnati', 'Riddle Rd, Cincinnati, OH', 'street',
  note='Several Schmidt households lived side by side here (Gerhardt, Kiefer, Meyer, Tobin).')
p('riddle-road-449', '449 Riddle Road, Cincinnati', 'residence', 'cincinnati', '449 Riddle Rd, Cincinnati, OH', 'address')
p('riddle-road-646', '646 Riddle Road, Cincinnati', 'residence', 'cincinnati', '646 Riddle Rd, Cincinnati, OH', 'address')
p('riddle-road-650', '650 Riddle Road, Cincinnati', 'residence', 'cincinnati', '650 Riddle Rd, Cincinnati, OH', 'address')
p('riddle-road-656', '656 Riddle Road, Cincinnati', 'residence', 'cincinnati', '656 Riddle Rd, Cincinnati, OH', 'address')
p('marshall-ave', 'Marshall Avenue, Cincinnati', 'residence', 'cincinnati', 'Marshall Ave, Cincinnati, OH', 'street',
  note='Gerhardt Schmidt\'s dairy farm. 29 Marshall Ave (1880) and 2803 Marshall Ave (1900) are probably the same place before and after renumbering.')
p('laurel-street', 'Laurel Street, Cincinnati', 'residence', 'cincinnati', 'Laurel St, Cincinnati, OH', 'street',
  note='Dr. William H. Wenning\'s home and office: 146 Laurel (1880), 126 Laurel office (1894), 722 Laurel (1900-1908). ' + OLD_CIN)
p('cornell-place-3466', '3466 Cornell Place, Cincinnati', 'residence', 'cincinnati', '3466 Cornell Pl, Cincinnati, OH', 'address',
  note='Evans Place in the 1910 census. "13A" in the older notes was the census sheet number, not the house number.')
p('riddleview-lane-3121', '3121 Riddleview Lane, Cincinnati', 'residence', 'cincinnati', '3121 Riddle View Ln, Cincinnati, OH', 'address')
p('crestwood-ave-1285', '1285 Crestwood Ave, Mt. Lookout', 'residence', 'mt-lookout', '1285 Crestwood Ave, Cincinnati, OH', 'address')
p('garfield-place-5', '5 Garfield Place, Cincinnati (office)', 'office', 'cincinnati', 'Garfield Pl, Cincinnati, OH', 'street')
p('trim-street-221', '221 Trim Street, Cincinnati', 'residence', 'cincinnati', None, 'town',
  note='Trim Street no longer exists. ' + OLD_CIN)
p('linn-street-1329', '1329 Linn Street, Cincinnati', 'residence', 'cincinnati', '1329 Linn St, Cincinnati, OH', 'address',
  note='The 1900 census row spells it "Sinn Street".')
p('john-street-382', '382 John Street, Cincinnati', 'residence', 'cincinnati', 'John St, Cincinnati, OH', 'street', note=OLD_CIN)
p('john-street-1301', '1301 John Street, Cincinnati', 'residence', 'cincinnati', '1301 John St, Cincinnati, OH', 'address',
  note='Theodore Bruhl\'s house at John and Clark Streets, where Gustavus died in 1903.')
p('cincinnati-ward-8', "Cincinnati's 8th Ward", 'residence', 'cincinnati-ward-8', None, 'town',
  note='The 1850-1870 census numbers (1633, 709, 510...) are dwelling numbers in the ward, not street addresses.')
p('hamilton-ave-5449', '5449 Hamilton Avenue, College Hill', 'residence', 'college-hill', '5449 Hamilton Ave, Cincinnati, OH', 'address')
p('north-bend-road-1573', '1573 North Bend Road, College Hill', 'residence', 'college-hill', '1573 North Bend Rd, Cincinnati, OH', 'address')
p('madison-road-1960', '1960 Madison Road, Cincinnati', 'residence', 'cincinnati', '1960 Madison Rd, Cincinnati, OH', 'address')
p('queen-city-ave-2057', '2057 Queen City Ave, Cincinnati', 'residence', 'cincinnati', '2057 Queen City Ave, Cincinnati, OH', 'address')
p('lylebourn-place-3420', '3420 Lylebourn Place, Cincinnati', 'residence', 'cincinnati', '3420 Lylebourn Ave, Cincinnati, OH', 'address')
p('telford-ave-3435', '3435 Telford Ave, Cincinnati', 'residence', 'cincinnati', '3435 Telford St, Cincinnati, OH', 'address')
p('hearne-ave-221', '221 Hearne Ave, Cincinnati', 'residence', 'cincinnati', '221 Hearne Ave, Cincinnati, OH', 'address')
p('observatory-ave-3044', '3044 Observatory Ave, Cincinnati', 'residence', 'hyde-park', '3044 Observatory Ave, Cincinnati, OH', 'address')
p('ferncraft-drive-3401', '3401 Ferncraft Drive, Cincinnati', 'residence', 'cincinnati', '3401 Ferncroft Dr, Cincinnati, OH', 'address')
p('evanswood-place-621', '621 Evanswood Place, Cincinnati', 'residence', 'cincinnati', '621 Evanswood Pl, Cincinnati, OH', 'address')
p('ridge-ave-6201', '6201 Ridge Ave, Cincinnati', 'residence', 'pleasant-ridge', '6201 Ridge Ave, Cincinnati, OH', 'address')
p('montgomery-rd-6441', '6441 Montgomery Rd, Pleasant Ridge', 'residence', 'pleasant-ridge', '6441 Montgomery Rd, Cincinnati, OH', 'address')
p('montgomery-rd-6659', '6659 Montgomery Rd, Apt 1, Cincinnati', 'residence', 'pleasant-ridge', '6659 Montgomery Rd, Cincinnati, OH', 'address')
p('kreis-lane-1047', '1047 Kreis Lane, Cincinnati', 'residence', 'price-hill', '1047 Kreis Ln, Cincinnati, OH', 'address',
  note='Papa and Rosemary\'s home in the 1950 census.')
p('michael-dr-6524', '6524 Michael Drive, Cincinnati', 'residence', 'cincinnati', '6524 Michael Dr, Cincinnati, OH', 'address')
p('grandin-road-3640', '3640 Grandin Road, Cincinnati', 'residence', 'hyde-park', '3640 Grandin Rd, Cincinnati, OH', 'address')
p('earlsview-court-3845', '3845 Earlsview Court, Cincinnati', 'residence', 'cincinnati', '3845 Earlsview Ct, Cincinnati, OH', 'address')
p('cleinview-ave-2709', '2709 Cleinview Avenue, Cincinnati', 'residence', 'cincinnati', '2709 Cleinview Ave, Cincinnati, OH', 'address')
p('cleinview-ave-2706', '2706 Cleinview Avenue, Cincinnati', 'residence', 'cincinnati', '2706 Cleinview Ave, Cincinnati, OH', 'address')
p('moorman-ave-2531', '2531 Moorman Avenue, Cincinnati', 'residence', 'cincinnati', '2531 Moorman Ave, Cincinnati, OH', 'address')
p('wakefield-dr-704', '704 Wakefield Drive, Cincinnati', 'residence', 'cincinnati', '704 Wakefield Dr, Cincinnati, OH', 'address')
p('rogers-park-place-6265', '6265 Rogers Park Place, Cincinnati', 'residence', 'cincinnati', '6265 Rogers Park Pl, Cincinnati, OH', 'address')
p('meriweather-ave-1212', '1212 Meriweather Ave, Mt. Lookout', 'residence', 'mt-lookout', '1212 Meriweather Ave, Cincinnati, OH', 'address')
p('stathem-ave-345', '345 Stathem Ave, Westwood', 'residence', 'westwood', '345 Stathem Ave, Cincinnati, OH', 'address')
p('winfield-place-1130', '1130 Winfield Place, Price Hill', 'residence', 'price-hill', '1130 Winfield Ave, Cincinnati, OH', 'address')
p('west-eighth-street-3514', '3514 West Eighth Street, Cincinnati', 'residence', 'price-hill', '3514 W 8th St, Cincinnati, OH', 'address')
p('harrison-lane-8953', '8953 Harrison Lane, Mt. Carmel', 'residence', 'mt-carmel', '8953 Harrison Ln, Cincinnati, OH', 'address')
p('park-ave-2324', '2324 Park Ave, Cincinnati', 'residence', 'cincinnati', '2324 Park Ave, Cincinnati, OH', 'address')
p('phelps-apartments', 'The Phelps Apartments, East 4th Street, Cincinnati', 'residence', 'cincinnati', 'The Phelps, East 4th Street, Cincinnati, OH', 'landmark')
p('netherland-plaza', 'The Netherland Plaza, Cincinnati', 'residence', 'cincinnati', 'Netherland Plaza, Cincinnati, OH', 'landmark')
p('montgomery-rd-apartment', 'Montgomery Road apartment, Cincinnati', 'residence', 'pleasant-ridge', None, 'neighborhood',
  note='Probably 6659 Montgomery Rd (1950).')
# ---------------- Northern Kentucky / Indiana / elsewhere homes ----------------
p('york-street-newport', 'York Street, Newport, KY', 'residence', 'newport-ky', 'York St, Newport, KY', 'street',
  note="Peter and Emma O'Shaughnessy's home: 225 York St (1880) and 835 York St (1900-1920, built 1874).")
p('york-street-835', '835 York Street, Newport, KY', 'residence', 'newport-ky', '835 York St, Newport, KY', 'address')
p('oakey-ave-555', '555 Oakey Avenue, Greendale, IN', 'residence', 'greendale-in', 'Oakey Ave, Lawrenceburg, IN', 'street')
p('oakey-ave', '55 Oakey Avenue, Greendale, IN', 'residence', 'greendale-in', '55 Oakey Ave, Lawrenceburg, IN', 'address',
  note="William Peter and Marie O'Shaughnessy's home (1920-1940s); Rosemary grew up here. W.P. II lived at 55 Oakey Ave in 1949.")
p('ridge-ave-lawrenceburg', 'Ridge Avenue, Greendale/Lawrenceburg, IN', 'residence', 'greendale-in', 'Ridge Ave, Greendale, IN', 'street',
  note="Victor (545) and Eugene (141, 703) O'Shaughnessy's homes.")
p('ridge-ave-545', '545 Ridge Ave, Greendale, IN', 'residence', 'greendale-in', '545 Ridge Ave, Greendale, IN', 'address')
p('ridge-ave-141', '141 Ridge Ave, Greendale, IN', 'residence', 'greendale-in', '141 Ridge Ave, Greendale, IN', 'address')
p('ridge-ave-663', '663 Ridge Ave, Greendale, IN', 'residence', 'greendale-in', '663 Ridge Ave, Greendale, IN', 'address')
p('ridge-ave-703', '703 Ridge Ave, Lawrenceburg, IN', 'residence', 'greendale-in', '703 Ridge Ave, Greendale, IN', 'address')
p('mary-street-lawrenceburg', 'Mary Street, Lawrenceburg, IN', 'residence', 'lawrenceburg-in', 'Mary St, Lawrenceburg, IN', 'street')
p('elm-street-lawrenceburg', '132 Elm Street, Lawrenceburg, IN', 'residence', 'lawrenceburg-in', '132 Elm St, Lawrenceburg, IN', 'address')
p('tebbs-ave-244', '244 Tebbs Ave, Lawrenceburg, IN', 'residence', 'lawrenceburg-in', '244 Tebbs Ave, Lawrenceburg, IN', 'address')
p('nowlin-ave-168', '168 Nowlin Ave, Greendale, IN', 'residence', 'greendale-in', '168 Nowlin Ave, Greendale, IN', 'address')
p('fifth-street-lexington', '207 East 5th Street, Lexington, KY', 'residence', 'lexington-ky', '207 E 5th St, Lexington, KY', 'address')
p('oak-crest-evanston', 'Oak Crest Apartment Hotel, Evanston, IL', 'residence', 'evanston', 'Oak Crest, Evanston, IL', 'landmark')
p('cox-ave-179', '179 Cox Ave, Memphis, TN', 'residence', 'memphis', '179 Cox St, Memphis, TN', 'address')
p('hotel-chisca', 'Hotel Chisca, 272 S. Main St, Memphis, TN', 'residence', 'memphis', 'Hotel Chisca, Memphis, TN', 'landmark')
p('carr-ave-1569', '1569 Carr Ave, Memphis, TN', 'residence', 'memphis', '1569 Carr Ave, Memphis, TN', 'address')
p('vinton-ave-136', '136 Vinton Ave, Memphis, TN', 'residence', 'memphis', '136 Vinton Ave, Memphis, TN', 'address')
p('poplar-1271', '1271 Poplar Ave, Memphis, TN', 'residence', 'memphis', '1271 Poplar Ave, Memphis, TN', 'address')
p('gwynne-5421', '5421 Gwynne, Memphis, TN', 'residence', 'memphis', '5421 Gwynne Rd, Memphis, TN', 'address')
p('mason-road-5100', '5100 Mason Road, Memphis, TN', 'residence', 'memphis', '5100 Mason Rd, Memphis, TN', 'address')
p('malden-st-4642', '4642 Malden St, Chicago, IL', 'residence', 'chicago', '4642 N Malden St, Chicago, IL', 'address')
p('washington-st-321-zanesville', '321 Washington St, Zanesville, OH', 'residence', 'zanesville', '321 Washington St, Zanesville, OH', 'address')
p('muskingum-ave-41-zanesville', '41 Muskingum Ave, Zanesville, OH', 'residence', 'zanesville', '41 Muskingum Ave, Zanesville, OH', 'address')
p('oxford-ave-110-terrace-park', '110 Oxford Ave, Terrace Park, OH', 'residence', 'terrace-park', '110 Oxford Ave, Terrace Park, OH', 'address')
p('miami-twp-farm', 'Farm in Miami Township, Clermont County, OH', 'residence', 'miami-twp-clermont')
p('south-park-15900', '15900 South Park Blvd, Shaker Heights, OH', 'residence', 'shaker-heights', '15900 S Park Blvd, Shaker Heights, OH', 'address')
p('morris-ave-athens', '66 Morris Ave, Athens, OH', 'residence', 'athens-oh', 'Morris Ave, Athens, OH', 'street')
# ---------------- Religious houses and schools ----------------
p('milford-novitiate', 'Jesuit Novitiate and Cemetery, Milford, OH', 'religious', 'milford', 'Jesuit Spiritual Center, Milford, OH', 'landmark')
p('west-baden-college', 'West Baden College (Jesuit), West Baden Springs, IN', 'religious', 'west-baden-in', 'West Baden Springs Hotel, IN', 'landmark',
  note='The Jesuits ran a seminary in the West Baden Springs Hotel building from 1934 to 1964.')
p('st-annes-convent', "St. Anne's Convent, Melbourne, KY", 'religious', 'melbourne-ky', 'St. Anne Convent, Melbourne, KY', 'landmark',
  note="Motherhouse of the Sisters of Divine Providence, on land Peter O'Shaughnessy donated in 1908. Peter, Emma, Rita and Mother Celeste are buried here.")
p('xavier-university', 'Xavier University, Cincinnati', 'school', 'cincinnati', 'Xavier University, Cincinnati, OH', 'landmark')
p('st-xavier-high-school', 'St. Xavier High School, Cincinnati', 'school', 'cincinnati', 'St. Xavier High School, Cincinnati, OH', 'landmark')
# ---------------- Churches ----------------
p('corpus-christi-newport', 'Corpus Christi Church, Newport, KY', 'church', 'newport-ky', None, 'town', note='Newport\'s German parish; exact site not looked up.')
p('vine-street-425', '425 Vine Street, Cincinnati', 'residence', 'cincinnati', 'Vine St, Cincinnati, OH', 'street', note='Pre-1896 house number (Marie Agatha Uihlein\'s birthplace, 1891).')
p('dayton-street-835', '835 Dayton Street, Cincinnati', 'residence', 'cincinnati', '835 Dayton St, Cincinnati, OH', 'address')
p('st-joseph-old-cemetery', 'St. Joseph (Old) Cemetery, Price Hill, Cincinnati', 'cemetery', 'price-hill', 'Old St. Joseph Cemetery, Cincinnati, OH', 'landmark')
p('calvary-cemetery-memphis', 'Calvary Cemetery, Memphis, TN', 'cemetery', 'memphis', 'Calvary Cemetery, Memphis, TN', 'landmark')
p('mount-calvary-cemetery', 'Mount Calvary Cemetery', 'cemetery', 'cincinnati', None, 'town', note='City not confirmed.')
p('sacred-heart-church', 'Sacred Heart Church, Camp Washington, Cincinnati', 'church', 'camp-washington',
  'Sacred Heart Church, 2733 Massachusetts Ave, Cincinnati, OH', 'landmark',
  note='At Marshall and Massachusetts Avenues; founded 1870 for German immigrants, near the family\'s Marshall Ave dairy (research M7).')
p('annunciation-church', 'Church of the Annunciation, Clifton, Cincinnati', 'church', 'cincinnati', 'Church of the Annunciation, Clifton Ave, Cincinnati, OH', 'landmark')
p('nativity-church', 'Church of the Nativity, Pleasant Ridge', 'church', 'pleasant-ridge', 'Church of the Nativity, Pleasant Ridge, Cincinnati, OH', 'landmark')
p('bellarmine-chapel', 'Bellarmine Chapel, Xavier University', 'church', 'cincinnati', 'Bellarmine Chapel, Xavier University, Cincinnati, OH', 'landmark')
p('st-xavier-church', 'St. Francis Xavier Church, Cincinnati', 'church', 'cincinnati', 'St. Francis Xavier Church, Sycamore St, Cincinnati, OH', 'landmark')
p('christ-the-king-church', 'Christ the King Church, Mt. Lookout', 'church', 'mt-lookout', 'Christ the King Church, Mt Lookout, Cincinnati, OH', 'landmark')
p('st-edward-church', "St. Edward's Church, Cincinnati", 'church', 'cincinnati', 'St. Edward Church, Clark St, Cincinnati, OH', 'landmark')
p('st-marys-church-hyde-park', "St. Mary's Church, Hyde Park", 'church', 'hyde-park', 'St. Mary Church, Hyde Park, Cincinnati, OH', 'landmark')
p('st-vincent-ferrer-church', 'St. Vincent Ferrer Church, Kenwood', 'church', 'kenwood', 'St. Vincent Ferrer Church, Kenwood, OH', 'landmark')
p('st-monica-cathedral', 'St. Monica Cathedral, Cincinnati', 'church', 'cincinnati', 'St. Monica St. George Church, Cincinnati, OH', 'landmark')
p('st-francis-de-sales-church', 'St. Francis de Sales Church, Cincinnati', 'church', 'cincinnati', 'St. Francis de Sales Church, Madison Rd, Cincinnati, OH', 'landmark',
  note='Assumed to be the Walnut Hills church in Cincinnati, where the Uihleins lived (a Covington parish has the same name).')
p('immaculate-conception-newport', 'Immaculate Conception Church, Newport, KY', 'church', 'newport-ky', 'Immaculate Conception Church, Newport, KY', 'landmark')
p('covington-cathedral', 'Cathedral Basilica of the Assumption, Covington, KY', 'church', 'covington-ky', 'Cathedral Basilica of the Assumption, Covington, KY', 'landmark')
p('st-lawrence-church', 'St. Lawrence Church, Lawrenceburg, IN', 'church', 'lawrenceburg-in', 'St. Lawrence Church, Lawrenceburg, IN', 'landmark')
p('st-andrew-church-milford', "St. Andrew's Church, Milford, OH", 'church', 'milford', 'St. Andrew Church, Milford, OH', 'landmark')
p('st-james-of-the-valley', 'St. James of the Valley Church, Wyoming, OH', 'church', 'cincinnati', 'St. James of the Valley, Wyoming, OH', 'landmark')
p('st-louis-church-memphis', 'St. Louis Catholic Church, Memphis, TN', 'church', 'memphis', 'St. Louis Catholic Church, Memphis, TN', 'landmark')
p('st-johns-church', "St. John's Church", 'church', 'cincinnati', None, 'town', note='Which St. John\'s is not stated.')
p('blessed-sacrament-church', 'Blessed Sacrament Church, Fort Mitchell, KY', 'church', 'fort-mitchell-ky', 'Blessed Sacrament Church, Fort Mitchell, KY', 'landmark',
  note='Charlotte Bracke was from Fort Mitchell; the church\'s town is assumed.')
p('our-lady-of-lourdes-church', 'Our Lady of Lourdes Church, Cincinnati', 'church', 'westwood', 'Our Lady of Lourdes Church, Cincinnati, OH', 'landmark',
  note='Assumed to be the Westwood parish.')
p('mater-dei-chapel', 'Mater Dei Chapel, College of Mount St. Joseph', 'church', 'cincinnati', 'Mount St. Joseph University, Cincinnati, OH', 'landmark')
# ---------------- Cemeteries ----------------
p('st-marys-cemetery', "St. Mary's Cemetery, St. Bernard, OH", 'cemetery', 'st-bernard', 'St. Mary Cemetery, St. Bernard, OH', 'landmark')
p('st-joseph-cemetery', 'St. Joseph Cemetery, Price Hill, Cincinnati', 'cemetery', 'price-hill', 'St. Joseph New Cemetery, Cincinnati, OH', 'landmark',
  note='Assumed to be St. Joseph New Cemetery (with its mausoleum); there is also an older St. Joseph Cemetery on W. 8th St.')
p('spring-grove-cemetery', 'Spring Grove Cemetery, Cincinnati', 'cemetery', 'cincinnati', 'Spring Grove Cemetery, Cincinnati, OH', 'landmark')
p('greendale-cemetery', 'Greendale Cemetery, Greendale, IN', 'cemetery', 'greendale-in', 'Greendale Cemetery, Greendale, IN', 'landmark')
p('st-james-cemetery-white-oak', 'St. James Cemetery, White Oak, OH', 'cemetery', 'white-oak', 'St. James Cemetery, White Oak, Cincinnati, OH', 'landmark')
p('gate-of-heaven-cemetery', 'Gate of Heaven Cemetery, Montgomery, OH', 'cemetery', 'montgomery', 'Gate of Heaven Cemetery, Cincinnati, OH', 'landmark')
p('memorial-park-memphis', 'Memorial Park Cemetery, Memphis, TN', 'cemetery', 'memphis', 'Memorial Park Cemetery, Memphis, TN', 'landmark')
p('all-saints-des-plaines', 'All Saints Catholic Cemetery, Des Plaines, IL', 'cemetery', 'des-plaines', 'All Saints Cemetery, Des Plaines, IL', 'landmark')
p('st-stephen-cemetery', 'St. Stephen Cemetery, Fort Thomas, KY', 'cemetery', 'fort-thomas-ky', 'St. Stephen Cemetery, Fort Thomas, KY', 'landmark',
  note="Emma O'Shaughnessy was buried here first, then moved to St. Anne's Convent.")
# ---------------- Hospitals ----------------
p('good-samaritan-hospital', 'Good Samaritan Hospital, Cincinnati', 'hospital', 'cincinnati', 'Good Samaritan Hospital, Cincinnati, OH', 'landmark')
p('christ-hospital', 'Christ Hospital, Cincinnati', 'hospital', 'cincinnati', 'The Christ Hospital, Cincinnati, OH', 'landmark')
p('bethesda-oak-hospital', 'Bethesda Oak Hospital, Cincinnati', 'hospital', 'cincinnati', 'Bethesda Oak Hospital, Cincinnati, OH', 'landmark')
p('jewish-hospital', 'Jewish Hospital, Cincinnati', 'hospital', 'cincinnati', 'Jewish Hospital, Cincinnati, OH', 'landmark', note='City assumed.')
p('st-marys-hospital', "St. Mary's Hospital, Cincinnati", 'hospital', 'west-end', 'Betts St & Linn St, Cincinnati, OH', 'street',
  note='At Betts and Linn Streets in the West End; run by the Sisters of the Poor of St. Francis, 1859-1971 (research M8).')
p('st-luke-hospital', 'St. Luke Hospital, Fort Thomas, KY', 'hospital', 'fort-thomas-ky', 'St. Elizabeth Fort Thomas, Fort Thomas, KY', 'landmark',
  note='Assumed to be St. Luke Hospital in Fort Thomas (now St. Elizabeth Fort Thomas).')
p('baptist-memorial-memphis', 'Baptist Memorial Hospital, Memphis', 'hospital', 'memphis', None, 'town',
  note='The 1969 hospital was the Madison Ave building, since demolished.')
# ---------------- Towns, counties, regions (no street lookup) ----------------
for key in ('cincinnati', 'newport-ky', 'lawrenceburg-in', 'lexington-ky', 'chicago', 'oak-park-il', 'richmond-in', 'memphis', 'ogden-ar',
            'les-cheneaux', 'st-petersburg-fl', 'campbell-county-ky', 'cook-county-il', 'cuyahoga-county-oh', 'hamilton-county-oh',
            'ohio', 'indiana', 'connecticut', 'tullamore', 'hannover', 'herdorf', 'kirchen', 'altenberge', 'dromersheim', 'england', 'sandusky-oh', 'erie-pa', 'belgium',
            'price-hill'):
    p('town-' + key, TOWNS[key][0], 'area', key)

# Hand-checked positions: win over geocode_cache.json. id -> (lat, lng, precision, source).
# Checked 2026-12-22 with the US Census geocoder, OpenStreetMap, the 1913 Hamilton County street index
# (recordersoffice.hamilton-co.org) and the parish lists at hamilton.ohgenweb.org and rootsweb ~kycampbe.
PINS = {
    'ridge-ave-663': (39.113497, -84.857886, 'address', 'US Census geocoder'),
    'cleinview-ave-2709': (39.128217, -84.474037, 'address', 'US Census geocoder'),
    'cleinview-ave-2706': (39.128124, -84.473897, 'address', 'US Census geocoder'),
    'moorman-ave-2531': (39.125513, -84.476716, 'address', 'US Census geocoder'),
    'fifth-street-lexington': (38.050824, -84.486582, 'address', 'US Census geocoder'),
    'elm-street-lawrenceburg': (39.094225, -84.846097, 'address', 'US Census geocoder'),
    'mary-street-lawrenceburg': (39.091439, -84.849467, 'address', 'US Census geocoder'),
    'oakey-ave': (39.112231, -84.860283, 'address', 'US Census geocoder'),
    'oakey-ave-555': (39.112283, -84.863072, 'street', 'US Census geocoder'),
    'hamilton-ave-5449': (39.189208, -84.546283, 'address', 'US Census geocoder'),
    'marshall-ave': (39.132105, -84.530296, 'address', 'US Census geocoder'),  # 2803 Marshall
    'laurel-street': (39.109319, -84.527327, 'street', 'US Census geocoder'),  # 722 Ezzard Charles Dr
    'riddleview-lane-3121': (39.137350, -84.524597, 'address', 'US Census geocoder'),
    'crestwood-ave-1285': (39.132918, -84.419226, 'address', 'US Census geocoder'),
    'garfield-place-5': (39.104398, -84.514079, 'address', 'US Census geocoder'),
    'earlsview-court-3845': (39.122407, -84.423554, 'address', 'US Census geocoder'),
    'oak-crest-evanston': (42.046400, -87.686921, 'landmark', 'US Census geocoder'),  # 1570 Oak Ave
    'morris-ave-athens': (39.333469, -82.094026, 'address', 'US Census geocoder'),
    'st-annes-convent': (39.030154, -84.380717, 'landmark', 'US Census geocoder'),  # 1000 Saint Anne Dr
    'st-joseph-old-cemetery': (39.103333, -84.577778, 'landmark', 'Wikipedia'),
    'st-joseph-cemetery': (39.104042, -84.598872, 'landmark', 'US Census geocoder'),  # 4500 Foley Rd
    'st-james-cemetery-white-oak': (39.204275, -84.602603, 'landmark', 'US Census geocoder'),  # Hubble Rd, across from the church
    'gate-of-heaven-cemetery': (39.260496, -84.331199, 'landmark', 'OpenStreetMap Nominatim'),
    'bellarmine-chapel': (39.149008, -84.474540, 'landmark', 'OpenStreetMap Nominatim'),
    'st-xavier-church': (39.103254, -84.508559, 'landmark', 'US Census geocoder'),  # 607 Sycamore St
    'st-edward-church': (39.107588, -84.523418, 'landmark', 'US Census geocoder'),  # Clark and Mound
    'st-monica-cathedral': (39.128158, -84.523662, 'landmark', 'US Census geocoder'),  # 328 W McMillan St
    'st-francis-de-sales-church': (39.129923, -84.476450, 'landmark', 'OpenStreetMap Nominatim'),
    'immaculate-conception-newport': (39.090721, -84.497187, 'landmark', 'US Census geocoder'),  # 124 W 5th St
    'corpus-christi-newport': (39.088803, -84.499199, 'street', 'US Census geocoder'),  # Chestnut and Isabella
    'st-james-of-the-valley': (39.225542, -84.472923, 'landmark', 'US Census geocoder'),  # 411 Springfield Pike
    'mater-dei-chapel': (39.094831, -84.638037, 'landmark', 'OpenStreetMap Nominatim'),
    'st-marys-hospital': (39.108900, -84.527900, 'street', 'US Census geocoder'),  # Linn St near Betts
    'baptist-memorial-memphis': (35.140344, -90.031688, 'landmark', 'US Census geocoder'),  # 899 Madison Ave
}
# Lookup results that were checked and found wrong: these stay at town level.
NO_PIN = {'harrison-lane-8953'}

# Shown to visitors under the place name on the map.
GEONOTES = {
    'mary-street-lawrenceburg': 'Pinned at number 134, Eugene O\'Shaughnessy\'s address in 1917.',
    'oakey-ave-555': 'Number 555 isn\'t on today\'s maps, so the pin marks the street.',
    'marshall-ave': 'Pinned at 2803 Marshall Avenue, the 1900 census address, at the corner of McMicken Avenue where city directories put the dairy.',
    'laurel-street': 'Laurel Street is now Ezzard Charles Drive. Pinned near 722, the family\'s number from 1900; the earlier numbers (146 and 126) are from before Cincinnati renumbered its streets in the 1890s.',
    'cornell-place-3466': 'The Wennings\' home from about 1910 until 1940. The street was called Evans Place in the 1910 census. The house was built in 1900 and still stands.',
    'madison-road-1960': 'St. Margaret Hall, Dr. Theodore Wenning\'s last home.',
    'riddleview-lane-3121': 'Today\'s street name is Riddle View Lane.',
    'john-street-382': 'An 1880 house number, from before Cincinnati renumbered its streets in the 1890s, so only the street is known.',
    'vine-street-425': 'An 1891 house number, from before Cincinnati renumbered its streets, so only the street is known.',
    'trim-street-221': 'Trim Street no longer exists, so this is pinned at the city.',
    'cincinnati-ward-8': 'The 1850 to 1870 censuses numbered the households, not the street addresses.',
    'riddle-road': 'Records that name the road without a house number, or name several houses.',
    'earlsview-court-3845': 'Today\'s street name is Earls Court View.',
    'kreis-lane-1047': 'The family notes spell the street "Kries".',
    'ferncraft-drive-3401': 'Today\'s street name is Ferncroft Drive.',
    'stathem-ave-345': 'No number 345 exists on the street today.',
    'harrison-lane-8953': 'This street could not be found on today\'s maps.',
    'oak-crest-evanston': 'The Oak Crest building at 1570 Oak Avenue.',
    'st-edward-church': 'Stood at Clark and Mound Streets; closed in 1965.',
    'st-monica-cathedral': 'Now St. Monica-St. George Church, on West McMillan Street.',
    'immaculate-conception-newport': 'Stood at 124 West Fifth Street.',
    'corpus-christi-newport': 'In 1850 the church was on Chestnut Street near Isabella Street.',
    'st-marys-hospital': 'Stood at Betts and Linn Streets.',
    'baptist-memorial-memphis': 'Stood at 899 Madison Avenue; since demolished.',
    'st-luke-hospital': 'Assumed to be the hospital that is now St. Elizabeth Fort Thomas.',
    'st-francis-de-sales-church': 'Assumed to be the Cincinnati church; Covington has a parish of the same name.',
    'blessed-sacrament-church': 'Assumed to be the Fort Mitchell church.',
    'our-lady-of-lourdes-church': 'Assumed to be the Westwood parish.',
    'mater-dei-chapel': 'Pinned at the college campus, now Mount St. Joseph University.',
    'mount-calvary-cemetery': 'The records don\'t say which city this cemetery is in.',
    'st-johns-church': 'The records don\'t say which St. John\'s this was.',
}

ALIASES = [
    (r'st\.? joseph old|old st\.? joseph', 'st-joseph-old-cemetery'),
    (r'spring grove cem', 'spring-grove-cemetery'),
    (r'calvary cemetery, memphis', 'calvary-cemetery-memphis'), (r'mount calvary', 'mount-calvary-cemetery'),
    (r'corpus christi', 'corpus-christi-newport'), (r'^425 vine', 'vine-street-425'), (r'^835 dayton', 'dayton-street-835'),
    (r'^belgium$', 'town-belgium'),
    (r'^1577 elizabeth place|^elizabeth place', 'elizabeth-place-1577'),
    (r'^449 riddle', 'riddle-road-449'), (r'^646 riddle', 'riddle-road-646'), (r'^650 riddle', 'riddle-road-650'),
    (r'^656 riddle', 'riddle-road-656'), (r'^riddle r', 'riddle-road'),
    (r'^sacred heart', 'sacred-heart-church'),
    (r'marshal+ ave', 'marshall-ave'),
    (r'^(146|722|126) laurel|^laurel st', 'laurel-street'),
    (r'evans pl|cornell place', 'cornell-place-3466'),
    (r'riddle ?view', 'riddleview-lane-3121'),
    (r'1285 crestwood', 'crestwood-ave-1285'),
    (r'garfield place', 'garfield-place-5'),
    (r'trim street', 'trim-street-221'),
    (r'1329 [ls]inn', 'linn-street-1329'),
    (r'^382 john', 'john-street-382'),
    (r'130[13] john|^john & clark', 'john-street-1301'),
    (r'^john street$', 'john-street-382'),
    (r'8th ward|ward 8', 'cincinnati-ward-8'),
    (r'5449 hamilton', 'hamilton-ave-5449'),
    (r'1573 north bend', 'north-bend-road-1573'),
    (r'1960 madison', 'madison-road-1960'),
    (r'2057 queen city', 'queen-city-ave-2057'),
    (r'lylebourn', 'lylebourn-place-3420'),
    (r'telford', 'telford-ave-3435'),
    (r'hearne', 'hearne-ave-221'),
    (r'observatory', 'observatory-ave-3044'),
    (r'ferncraft', 'ferncraft-drive-3401'),
    (r'evanswood', 'evanswood-place-621'),
    (r'^6201 ridge', 'ridge-ave-6201'),
    (r'6441 montgomery', 'montgomery-rd-6441'),
    (r'6659 montgomery', 'montgomery-rd-6659'),
    (r'^montgomery rd apartment', 'montgomery-rd-apartment'),
    (r'1047 kr(ie|ei)s', 'kreis-lane-1047'),
    (r'michael dr', 'michael-dr-6524'),
    (r'grandin', 'grandin-road-3640'),
    (r'earlsview', 'earlsview-court-3845'),
    (r'2709 cleinview', 'cleinview-ave-2709'), (r'2706 cleinview', 'cleinview-ave-2706'), (r'2531 moorman', 'moorman-ave-2531'),
    (r'wakefield', 'wakefield-dr-704'),
    (r'rogers park', 'rogers-park-place-6265'),
    (r'meriweather', 'meriweather-ave-1212'),
    (r'stathem', 'stathem-ave-345'),
    (r'winfield', 'winfield-place-1130'),
    (r'west eighth', 'west-eighth-street-3514'),
    (r'harrison lane', 'harrison-lane-8953'),
    (r'2324 park', 'park-ave-2324'),
    (r'phelps', 'phelps-apartments'),
    (r'netherland', 'netherland-plaza'),
    (r'835 york', 'york-street-835'),
    (r'york st', 'york-street-newport'),
    (r'^555 oake', 'oakey-ave-555'), (r'oake', 'oakey-ave'),
    (r'^545 ridge', 'ridge-ave-545'), (r'^141 ridge', 'ridge-ave-141'), (r'^703 ridge', 'ridge-ave-703'), (r'^ridge ave$', 'ridge-ave-lawrenceburg'),
    (r'^663 ridge', 'ridge-ave-663'),
    (r'mary street, lawrenceburg', 'mary-street-lawrenceburg'),
    (r'elm st, lawrenceburg', 'elm-street-lawrenceburg'),
    (r'tebbs', 'tebbs-ave-244'),
    (r'nowlin', 'nowlin-ave-168'),
    (r'5th st', 'fifth-street-lexington'),
    (r'oak crest', 'oak-crest-evanston'),
    (r'cox ave', 'cox-ave-179'),
    (r'chisca', 'hotel-chisca'),
    (r'^1569', 'carr-ave-1569'),
    (r'vinton', 'vinton-ave-136'),
    (r'1271 poplar', 'poplar-1271'),
    (r'gwynne', 'gwynne-5421'),
    (r'mason road', 'mason-road-5100'),
    (r'malden', 'malden-st-4642'),
    (r'321 washington', 'washington-st-321-zanesville'),
    (r'muskingum', 'muskingum-ave-41-zanesville'),
    (r'110 oxford', 'oxford-ave-110-terrace-park'),
    (r'miami township', 'miami-twp-farm'),
    (r'south park, shaker', 'south-park-15900'),
    (r'morris ave', 'morris-ave-athens'),
    (r'milford novitiate|jesuit cemetery', 'milford-novitiate'),
    (r'west baden', 'west-baden-college'),
    (r"st\.? ann|st\.? stephen cemetery, exhumed", 'st-annes-convent'),
    (r'schott hall', 'xavier-university'),
    (r'st xavier high school', 'st-xavier-high-school'),
    (r'^sacred heart', 'sacred-heart-church'),
    (r'annunciation', 'annunciation-church'),
    (r'nativity', 'nativity-church'),
    (r'^bellarmine', 'bellarmine-chapel'),
    (r'^st\.? xavier church', 'st-xavier-church'),
    (r'ch[ir]+st the king', 'christ-the-king-church'),
    (r"st\.? edward", 'st-edward-church'),
    (r"st\.? mary's church, hyde park", 'st-marys-church-hyde-park'),
    (r'vincent ferrer', 'st-vincent-ferrer-church'),
    (r'st\.? monica', 'st-monica-cathedral'),
    (r'francis de sales', 'st-francis-de-sales-church'),
    (r'immaculate conception', 'immaculate-conception-newport'),
    (r'cathedral basilica', 'covington-cathedral'),
    (r'st\.? lawrence church', 'st-lawrence-church'),
    (r"st\.? andrew", 'st-andrew-church-milford'),
    (r'st\.? james of the valley', 'st-james-of-the-valley'),
    (r'st\.? louis catholic', 'st-louis-church-memphis'),
    (r"st\.? john's church", 'st-johns-church'),
    (r'blessed sacrament', 'blessed-sacrament-church'),
    (r'our lady of lourdes', 'our-lady-of-lourdes-church'),
    (r'mater dei', 'mater-dei-chapel'),
    (r"st\.? mary's cemetery or st\.? joseph", None),  # unresolved, listed as a question
    (r"^st\.? mary'?s? ?(cemetery)?(, st\.? bernard)?$|^st\.? mary cemetery", 'st-marys-cemetery'),
    (r"st\.? jo[es]+ph", 'st-joseph-cemetery'),
    (r'greendale,? cemet', 'greendale-cemetery'),
    (r'st\.? james cemet', 'st-james-cemetery-white-oak'),
    (r'gate of heaven', 'gate-of-heaven-cemetery'),
    (r'memorial park cemetery', 'memorial-park-memphis'),
    (r'all saints', 'all-saints-des-plaines'),
    (r'good samaritan', 'good-samaritan-hospital'),
    (r'christ hospital', 'christ-hospital'),
    (r'bethesda oak', 'bethesda-oak-hospital'),
    (r'jewish hospital', 'jewish-hospital'),
    (r"st\.? mary's hospital", 'st-marys-hospital'),
    (r'st\.? luke hospital', 'st-luke-hospital'),
    (r'baptist memorial', 'baptist-memorial-memphis'),
    (r'^cincinnati, oh$', 'town-cincinnati'), (r'^newport, ky$', 'town-newport-ky'), (r'^lawrenceburg, in$', 'town-lawrenceburg-in'),
    (r'^lexington, ky$', 'town-lexington-ky'), (r'^chicago, il$', 'town-chicago'), (r'^oak park, il$', 'town-oak-park-il'),
    (r'^richmond, in$', 'town-richmond-in'), (r'^ogden, ar$', 'town-ogden-ar'), (r'^les cheneaux', 'town-les-cheneaux'),
    (r'^st\.? petersburg, fl', 'town-st-petersburg-fl'), (r'^campbell county', 'town-campbell-county-ky'),
    (r'^cook county', 'town-cook-county-il'), (r'^cuyahoga county', 'town-cuyahoga-county-oh'),
    (r'^hamilton county', 'town-hamilton-county-oh'), (r'^ohio$', 'town-ohio'), (r'^indiana$', 'town-indiana'),
    (r'^connecticut$', 'town-connecticut'), (r'tullamore', 'town-tullamore'), (r'hannover', 'town-hannover'),
    (r'herdorf', 'town-herdorf'), (r'^kirchen', 'town-kirchen'), (r'westfalen', 'town-altenberge'),
    (r'dromersheim', 'town-dromersheim'), (r'^england$', 'town-england'), (r'^price hill', 'town-price-hill'),
    (r'^sandusky', 'town-sandusky-oh'), (r'^erie, pa', 'town-erie-pa'),
    # census text that is not a place, or no place at all
    (r'^at home$|^completed|^highest grade|^dedge ave$', None),
]
