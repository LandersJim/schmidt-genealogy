/* Hand-written content: school, parish and institution pages, and story pages.
   Facts come from the family notes and clippings (data/converted). Where sources disagree the text
   says so, and the question is in open-questions.md.
   Story text markup: [[person-id|text]] links a person, {{inst-id|text}} an institution page,
   <<story-id|text>> another story. */
/* Xavier University and St. Xavier High School were one school (St. Xavier College) downtown until they split
   (1919-1934). Jim's rule (2026-12-21): sort students by age, under about 17-18 to the high school, older to the
   university, whatever the school was called then. Other rows go by what they say; the 1913 event in the shared
   downtown hall shows on both. */
const XAV = {
  any: /\bXU\b|xavier|\bSt\.? ?X\b|athenaeum/i,
  skip: /Francis Xavier|Xavier Church|Free Day Nursery/i,
  hs: /(\bSt\.? ?X\.?|Xavier)\s*(HS|High)\b|High Sch|St\.? X\.? year ?book|Scrivener|St\. X basketball|Dad'?s Club/i,
  xu: /\bXU\b|Xavier U|College|Athenaeum|Bellarmine/i,
  both: /school hall/i,
  student: /student|attend|enroll|graduat/i,
  of(t, age) {
    if (!this.any.test(t) || this.skip.test(t)) return {};
    if (this.both.test(t)) return {hs: true, xu: true};
    if (this.hs.test(t)) return {hs: true, xu: this.xu.test(t.replace(/St\.? X\.? year ?book/i, ''))};
    if (age != null && age < 17 && this.student.test(t)) return {hs: true};
    return {xu: true};
  },
  hsImg: ['images/celeste/celeste-08.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-09.png'],
  img(f, i, text) {
    if (this.hsImg.includes(f)) return {hs: true};
    const cap = (i.paper || '') + ' ' + (i.caption || '');
    if (/St\.? X(avier)? (HS|High)/i.test(cap)) return {hs: true};
    if (/Xavier yearbook|Musketeer|XU yearbook/i.test(cap) || i.doc === 'St X Church & College.docx') return {xu: true};
    const o = text && text[f] || '';
    return {hs: /Xavier[!,.]?\s+(High|Wirh)/i.test(o), xu: /Xavier\s+Univers|Xavier College/i.test(o)};
  }
};
/* Mount St. Joseph was an academy for girls and a college on the same hill. A row naming the academy, or a girl under 18, goes to the
   academy; the rest go to the college. A row that names both shows on both. */
const MSJ = {
  any: /mount st\.? jose?ph|mount st\.? joesph|\bMSJ\b|mater dei|mother seton journal/i,
  of(t, age) {
    if (!this.any.test(t)) return {};
    const academy = /academy/i.test(t) || (age != null && age < 17);
    return {academy, college: !academy || /College of Mount/i.test(t)};
  }
};
const MSJ_COLLEGE_IMG = ['images/rosemary-schmidt/rosemary-schmidt-15.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-44.png', 'images/sam/sam-01.png', 'images/sam/sam-02.png', 'images/sam/sam-04.png'];
const MSJ_ACADEMY_IMG = ['images/rosemary-schmidt/rosemary-schmidt-01.png', 'images/rosemary-schmidt/rosemary-schmidt-02.png', 'images/rosemary-schmidt/rosemary-schmidt-03.png'];
window.INST = [
  /* ---- schools ---- */
  {id: 'xavier', group: 'school', name: 'Xavier University',
    sources: [['Xavier University archives', 'https://libguides.xavier.edu/archives/xavier_history'], ['Wikipedia: St. Xavier High School', 'https://en.wikipedia.org/wiki/St._Xavier_High_School_(Ohio)'], ['Wikipedia: Xavier University', 'https://en.wikipedia.org/wiki/Xavier_University']], where: 'St. Xavier College on Sycamore Street, then Avondale from 1919',
    test: (t, age) => XAV.of(t, age).xu,
    places: ['xavier-university', 'bellarmine-chapel'],
    img: (f, i, text) => XAV.img(f, i, text).xu,
    pic: 'images/st-x-church-and-college/st-x-church-and-college-01.png',
    about: ['Xavier University and <a href="#inst-st-x">St. Xavier High School</a> started as one school. Bishop Fenwick opened the Athenaeum on Sycamore Street downtown in 1831, and in 1840 the Jesuits took it over as St. Xavier College, teaching boys of high school and college age together. From 1869 its catalog listed the high school (\u201cacademic\u201d) course separately. In 1919 the college bought land in Avondale and began moving there, while the high school stayed downtown. College classes on the new campus were under way by 1924, the college took the name Xavier University in 1930, and the two schools separated for good in 1934.',
      'So the older clippings say \u201cSt. Xavier College\u201d for both. On this site, family members of about college age and older are listed here, and younger students are on the <a href="#inst-st-x">St. Xavier High School</a> page.',
      'Papa was sophomore and senior class president here and played on the football team. His brother Fr. Robert came back to chair the philosophy department, the O\u2019Shaughnessy brothers graduated a generation earlier, and William H. Wenning was its oldest alumnus when he died in 1935. Bill graduated in 1969, and his daughters Laura and Juliane followed in 2004 and 2008.'],
    hist: /xavier|athen/i},
  {id: 'st-x', group: 'school', name: 'St. Xavier High School',
    sources: [['Xavier University archives', 'https://libguides.xavier.edu/archives/xavier_history'], ['Wikipedia: St. Xavier High School', 'https://en.wikipedia.org/wiki/St._Xavier_High_School_(Ohio)'], ['Wikipedia: Xavier University', 'https://en.wikipedia.org/wiki/Xavier_University']], where: 'Sycamore Street downtown, then Finneytown from 1960',
    test: (t, age) => XAV.of(t, age).hs,
    places: ['st-xavier-high-school'],
    img: (f, i, text) => XAV.img(f, i, text).hs,
    pic: 'images/papa/papa-13.png',
    about: ['St. X and <a href="#inst-xavier">Xavier University</a> started as one school. Bishop Fenwick opened the Athenaeum on Sycamore Street downtown in 1831, and in 1840 the Jesuits took it over as St. Xavier College, teaching boys of high school and college age together. From 1869 its catalog listed the high school (\u201cacademic\u201d) course separately. When the college began moving to Avondale in 1919, the high school stayed downtown beside St. Francis Xavier Church, and the two separated for good in 1934. St. X moved to North Bend Road in Finneytown in 1960.',
      'So the older clippings say \u201cSt. Xavier College\u201d even for boys in their early teens. On this site, family members of high school age are listed here, and older students are on the <a href="#inst-xavier">Xavier University</a> page.',
      'Papa lettered in football, basketball and tennis here, and his brother Fr. William came back as its president in 1950. Three O\u2019Shaughnessy boys came in from Lawrenceburg in the 1930s, and Bill graduated in 1964.'],
    hist: /xavier|athen/i},
  {id: 'summit', group: 'school', name: 'The Summit Country Day School', where: 'Hyde Park, Cincinnati',
    rx: /summit/i, about: ['Founded in 1890 by the Sisters of Notre Dame de Namur. Mom, Marybeth Braeuning, graduated from Summit in 1973.', 'The year before, the Enquirer listed her with its \u201cStraight A\u201d students. She is the only Summit connection found so far.']},
  {id: 'msj', group: 'school', name: 'College of Mount St. Joseph', where: 'Delhi Township, west of Cincinnati. Now Mount St. Joseph University',
    sources: [['Mount St. Joseph University', 'https://www.msj.edu/about/history-and-heritage/'], ['Wikipedia: Mount St. Joseph University', 'https://en.wikipedia.org/wiki/Mount_St._Joseph_University']],
    test: (t, age) => MSJ.of(t, age).college, places: ['mater-dei-chapel'],
    img: (f, i, text) => /College of Mount St\.? Joseph|Mount St\.? Joseph College|Mater Dei/i.test(text && text[f] || '') || MSJ_COLLEGE_IMG.includes(f),
    about: ['Five women in the family graduated from here, across three generations: Rosemary O\u2019Shaughnessy in 1938, Papa\u2019s sister Betty in 1949, Rosemary\u2019s daughter Mary Anne (\u201cSam\u201d) in 1970, Bill\u2019s wife Marybeth in 1977, and their daughter Kristen in 2007.',
      'The Sisters of Charity of Cincinnati opened the college in 1920 with 20 students, beside their <a href="#inst-msj-academy">academy for girls</a> on the hill above the Ohio River. It moved to its own campus nearby in 1962 and took the name Mount St. Joseph University in 2014.',
      'Sam was married in its Mater Dei Chapel in 1971 by her Jesuit uncles, and Bill and Marybeth were married there in 1980.']},
  {id: 'msj-academy', group: 'school', name: 'Mount St. Joseph Academy', where: 'Delhi Township, west of Cincinnati',
    test: (t, age) => MSJ.of(t, age).academy,
    img: (f, i, text) => /Mount St\.? Joseph Academy/i.test(text && text[f] || '') || MSJ_ACADEMY_IMG.includes(f),
    about: ['The Sisters of Charity\u2019s girls\u2019 school on the hill above the Ohio River. Both O\u2019Shaughnessy sisters came here from Lawrenceburg: Celeste around 1930, and Rosemary, who graduated in 1934 with a scholarship to the <a href="#inst-msj">College of Mount St. Joseph</a> next door.']},
  {id: 'notre-dame', group: 'school', name: 'Notre Dame schools', where: 'Cincinnati, Newport and South Bend',
    rx: /notre dame/i, img: f => f === 'images/wenning-2026-12/wenning-2026-12-24.png', // the academy's 1926 advertisement
    about: ['Several family members went to schools named for Notre Dame: the Sisters of Notre Dame de Namur\u2019s academies in Cincinnati, the Academy of Notre Dame of Providence in Newport, Mount Notre Dame Academy, and the University of Notre Dame in Indiana. The rows below say which one each person attended.']},
  {id: 'uc', group: 'school', name: 'University of Cincinnati', where: 'Clifton, Cincinnati',
    rx: /university of cincinnati|\bUC\b/i, paper: /University of Cincinnati/i,
    about: ['Medical school, art school and night school for the family: Dr. Richard Schmidt graduated from its College of Medicine and later taught there, Celeste O\u2019Shaughnessy studied applied arts, and Ted Schmidt took evening business courses. In our own time, Jim Landers graduated in biomedical engineering in June 2004 and Patrick Oelrich in 2007, and Patrick finished law school here in 2015.',
      'Dr. Gustav Bruhl sat on its first board. In 1904 his son Theodore, who had finished law school here in 1880, gave it his father\u2019s library of 1,330 books on the early Americas. <a href="#story-gustav-bruhl">Read the story</a>.']},
  {id: 'villa-madonna', group: 'school', name: 'Villa Madonna', where: 'Covington and Villa Hills, Kentucky',
    rx: /villa madonna|thomas mo+re/i, ocr: /Villa Madonna/i,
    about: ['Villa Madonna Academy and Villa Madonna College, which became Thomas More College in 1968. Celeste O\u2019Shaughnessy chaired the college\u2019s art department, and her aunt Mother Celeste was a trustee.']},
  {id: 'harvard', group: 'school', name: 'Harvard University', where: 'Cambridge, Massachusetts',
    rx: /harvard/i,
    about: ['Laura Landers, Bill and Marybeth\u2019s daughter, earned her M.Ed. in Mind, Brain, and Education here in 2008.']},
  {id: 'wisconsin', group: 'school', name: 'University of Wisconsin\u2013Madison', where: 'Madison, Wisconsin',
    rx: /university of wisconsin/i,
    about: ['Laura Landers, Bill and Marybeth\u2019s daughter, earned her second master\u2019s degree here in 2012, an MS in Education Policy and Leadership Analysis.']},

  /* ---- parishes ---- */
  {id: 'sacred-heart', group: 'parish', name: 'Sacred Heart Church', where: 'Marshall Avenue, Camp Washington, Cincinnati',
    rx: /sacred heart/i, not: /novitiate|academy|college/i, places: ['sacred-heart-church'],
    about: ['The Camp Washington parish of Gerhardt and Angela Schmidt, on the same street as the family dairy. Their funerals were here, and so were those of their daughters Lillian, Mayme and Clara and of their sons-in-law Joseph Kiefer and George Tobin. Mayme\u2019s husband William Meyer was the church organist until 1960.']},
  {id: 'immaculate-conception', group: 'parish', name: 'Immaculate Conception, Newport', where: 'Newport, Kentucky',
    rx: /immaculat/i, places: ['immaculate-conception-newport'], ocr: /Immaculat/i,
    about: ['The O\u2019Shaughnessy parish in Newport. Peter O\u2019Shaughnessy taught boys at its school when he first arrived from Ireland, married Emma Daly here on 30 July 1874, served as treasurer until the $62,000 church debt was paid off in 1895, and gave the stained glass window of the Immaculate Conception in 1896. Emma played the organ here for about 30 years.',
      'Their daughters went to Immaculata Academy across the street.']},
  {id: 'st-lawrence', group: 'parish', name: 'St. Lawrence Church', where: 'Lawrenceburg, Indiana',
    rx: /st\.? lawrence/i, places: ['st-lawrence-church'],
    about: ['The parish of the three O\u2019Shaughnessy distiller brothers after the family business moved to Lawrenceburg. William Peter was a trustee, Victor a member for more than 50 years, and William\u2019s children, Rosemary and Celeste among them, went to St. Lawrence School.']},

  /* ---- Jesuit houses and convents ---- */
  {id: 'jesuits', group: 'religious', name: 'Jesuit houses', where: 'Ohio, Indiana, Illinois and Michigan',
    rx: /milford novit|novitiate|entered milford|jesuit|west baden|loyola|brebeuf|colombiere|columbiere|john carroll|ignatius high|bellarmine|provincial of (the )?society|society of jesus/i,
    not: /milford retreat|stock farm|milford farm|st\.? andrew|\bdon\b/i,
    places: ['milford-novitiate', 'west-baden-college', 'bellarmine-chapel'],
    about: ['Two of Dad\u2019s uncles, Papa\u2019s brothers <a href="#person-fr-robert-schmidt-sj">Fr. Robert</a> and <a href="#person-fr-william-schmidt-sj">Fr. William Schmidt</a>, became Jesuit priests. Between them they lived and taught in many of the Chicago Province\u2019s houses. Their story is told in <a href="#story-philosopher-and-builder">The Philosopher and the Builder</a>.'],
    houses: [
      ['Milford Novitiate', 'Milford, Ohio. Where both brothers began, and where Fr. Robert is buried.', /milford|novitiate/i],
      ['West Baden College', 'The old West Baden Springs Hotel in Indiana, a Jesuit seminary from 1934 to 1964.', /west baden/i],
      ['Loyola, Chicago', 'Loyola University and Loyola Academy.', /loyola/i],
      ['Cleveland', 'John Carroll University and St. Ignatius High School.', /john carroll|ignatius high|cleveland/i],
      ['Brebeuf', 'Brebeuf Jesuit Preparatory School, Indianapolis, founded by Fr. William.', /brebeuf/i],
      ['The Provincial', 'Headquarters of the Chicago Province in Oak Park, Illinois.', /provincial|oak park/i],
      ['Colombiere Center', 'Clarkston, Michigan, where older Jesuits retire.', /colombiere|columbiere|clarkston/i],
      ['Bellarmine Chapel', 'The Jesuit chapel at Xavier University.', /bellarmine/i],
    ]},
  {id: 'st-anne', group: 'religious', name: 'St. Anne Convent', where: 'Melbourne, Kentucky',
    rx: /st\.? ann(e)?'?s?\b(?! society)|divine providence|mount st\.? martin|mt\.? st\.? martin|holy family home/i, not: /st\.? anne'?s society/i,
    places: ['st-annes-convent'], ocr: /St\.? Ann(e)? Convent|Divine Providence/i,
    about: ['The American motherhouse of the Sisters of Divine Providence, on land Peter O\u2019Shaughnessy bought for them in 1908. It opened in 1919. His daughter, Mother Celeste, lived here for most of her life and led the province from 1937 to 1965. Peter, Emma and their daughter Rita are buried in the convent cemetery.', 'Read her story in <a href="#story-mother-celeste">Mother Celeste</a>.']},

  /* ---- hospitals and charities ---- */
  {id: 'good-sam', group: 'care', name: 'Good Samaritan Hospital', where: 'Clifton, Cincinnati',
    rx: /good sam/i, places: ['good-samaritan-hospital'], paper: /Good Samaritan/i,
    about: ['The Sisters of Charity\u2019s hospital in Clifton, where more of the family were born, treated and died than anywhere else. J.J. Schmidt led its Cooperators\u2019 Society in the early 1930s.']},
  {id: 'st-marys-hospital', group: 'care', name: 'St. Mary\u2019s Hospital', where: 'Betts and Linn Streets, Cincinnati',
    rx: /st\.? mary'?s hospital|betts/i, places: ['st-marys-hospital'], docs: ['St Mary_s Hospital.docx'],
    about: ['Founded in 1858\u20131859 by the Sisters of the Poor of St. Francis in the West End. Dr. Gustavus Bruhl helped organize it and was one of its physicians. His son-in-law Dr. William H. Wenning joined the staff in 1871 and was honored for 50 years there in 1921. William\u2019s son, Dr. Theodore Wenning, was a surgeon here, vice president of the staff in 1935 and president in 1936.']},
  {id: 'st-aloysius', group: 'care', name: 'St. Aloysius Orphanage', where: 'Cincinnati',
    pic: 'images/updates-2026-12/updates-2026-12-50.png',
    rx: /aloysius'? ?(orphan|asylum|society)|orphan society|orphanage/i, paper: /Aloysius/i,
    about: ['A Catholic orphanage that two family lines supported: Gerhardt Schmidt was a trustee, and both J.J. Schmidt and William H. Wenning belonged to its orphan society.',
      'Father John Henni founded it in 1837 for German-speaking Catholic children, many of them orphaned by the cholera outbreaks of the 1830s. The main building has been its home since 1856, and the other buildings were finished by 1930. Land bought in 1864 let it run its own farm and feed itself. This history comes from Ohio historical marker 82-31.']},
];

window.STORIES = [
  {id: 'ice-cream', title: 'From milk wagon to ice cream maker', years: '1867\u20131992',
    dek: 'Three generations of Schmidts in the Cincinnati dairy business, from a Camp Washington dairy barn to J.J. Schmidt Inc. on Central Avenue.',
    people: ['gerhardt-schmidt', 'angela-nadermann-schmidt', 'jj-schmidt', 'thomas-j-schmidt', 'ted-schmidt'],
    // who the story is really about, with the line shown at the top of their page
    about: {
      'gerhardt-schmidt': 'His dairy in Camp Washington started the family in the business.',
      'jj-schmidt': 'From railroad clerk to founder of J.J. Schmidt Inc., the maker of Sterling Ice Cream.',
      'thomas-j-schmidt': 'He quit his job to help his father start J.J. Schmidt Inc., and drove a truck and kept the books.',
      'ted-schmidt': 'He and Papa ran the ice cream company together until they sold it in 1979.',
    },
    insts: ['sacred-heart', 'st-aloysius', 'st-x', 'xavier'],
    hero: 'images/jj-schmidt/jj-schmidt-05.png',
    chapters: [
      {h: 'The dairy on Marshall Avenue', imgs: ['images/gerhardt-schmidt/gerhardt-schmidt-02.png'], text: [
        '[[gerhardt-schmidt|Gerhardt Schmidt]] was born near Hannover in 1841 and landed in New York in March 1867. The passenger list calls him a butcher. Within two years he was in Cincinnati, and by 1879 he was running a dairy in Camp Washington, near Charles Street and Second Avenue.',
        'In 1874 he married [[angela-nadermann-schmidt|Angela Nadermann]]. For the next 25 years the family lived and worked on Marshall Avenue, first at Browne Street and later at McMicken. The 1900 census lists Gerhardt as a dairyman who owned his place free and clear, with four daughters at home and four German-born farm hands.',
        'When their son [[jj-schmidt|John Joseph]] retired decades later, the Enquirer called Gerhardt \u201cone of the pioneer milk distributors of Hamilton County.\u201d By 1905 he had become a livestock dealer living on Riddle Road. The city condemned his old dairy barn and wagon shed on Marshall Avenue in November 1915.',
        'Gerhardt and Angela belonged to {{sacred-heart|Sacred Heart}} in Camp Washington, and Gerhardt served as a trustee of the {{st-aloysius|St. Aloysius Orphanage}}. He died in January 1923 and left $1,000 for a charitable or religious purpose.']},
      {h: 'J.J. and French Bros.-Bauer', imgs: ['images/jj-schmidt/jj-schmidt-13.png', 'images/jj-schmidt/jj-schmidt-02.png'], text: [
        'J.J., born in 1876, started out as a railroad freight clerk and bookkeeper. By 1909 he was secretary and treasurer of the Bauer Ice Cream Company. When Bauer merged with French Bros. in 1910 he kept the same job in the larger firm.',
        'In 1917 he left to manage the Merchants\u2019 Ice and Cold Storage Company on Freeman Avenue. He then ran the Cline Ice Cream Company, which had plants in Athens, Ohio, and in West Virginia. The family lived on Morris Avenue in Athens in 1920. He came back to Cincinnati around 1925 as general manager of French Bros.-Bauer, the milk and ice cream arm of the Cooperative Pure Milk Association.',
        'He became a well-known voice for the trade. In 1926 he told a dairy journal that \u201cice cream is the philanthropist of the dairy family,\u201d because it soaked up the summer milk surplus. He was an officer of the national ice cream manufacturers\u2019 association and president of the Ohio Dairy Products Association.']},
      {h: 'J.J. Schmidt Inc.', imgs: ['images/jj-schmidt/jj-schmidt-08.png', 'images/gerhardt-schmidt/gerhardt-schmidt-17.png', 'images/jj-schmidt/jj-schmidt-05.png'], text: [
        'In March 1938, after 13 years running French-Bauer, J.J. resigned \u201cto engage in other business\u201d and would not say what it was. The answer came in February 1939. The Enquirer reported that J.J. Schmidt, Inc. had leased a one-story building at 2140-44 Freeman Avenue for a new ice cream plant, with production to start about May 1. The company became known for Sterling Ice Cream and Snowman novelties, and by the mid-1950s it had moved to 2133 Central Avenue.',
        '[[thomas-j-schmidt|Papa]] quit his job to help get it started. His obituary says he drove a truck, kept the books and worked in sales and manufacturing. After the Army Air Corps he came back in 1946 to work alongside his father and his brother [[ted-schmidt|Ted]]. The 1950 census lists Papa as treasurer of an ice cream manufacturer, working 60 hours a week.',
        'Other relatives worked there too. [[joseph-peter-kiefer|Joseph Kiefer]], the husband of J.J.\u2019s sister Clara, had run a meat packing company and spent years out of work in the 1930s. By 1950 he was a bookkeeper for an ice cream maker, and his 1958 death notice names J.J. Schmidt, Inc. Papa\u2019s nephew [[michael-richard-schmidt|Mike]] grew up working at the plant, near old Crosley Field.']},
      {h: 'In the papers', imgs: ['images/ice-cream-co/ice-cream-co-02.png', 'images/ice-cream-co/ice-cream-co-03.png', 'images/kristen-2026-12/kristen-2026-12-30.png', 'images/kristen-2026-12/kristen-2026-12-33.png'], text: [
        'The company turned up in the news in small ways. In April 1949 police caught four 16-year-olds trying to force a door at the Freeman Avenue plant. They had already helped themselves to four dozen doughnuts from a bakery. In March 1952 the federal wage board approved shorter hours, with pay adjusted to match, for nine of the company\u2019s workers.',
        'In December 1956 Ted and Papa read that the manager of the Capitol Theater was letting orphans in free for Christmas. They phoned to ask if they could send 3,000 chocolate-covered ice cream sticks for the children to eat at the show. The Enquirer ran it under \u201cMore Santa Clauses.\u201d',
        'In November 1961 the workers voted 7 to 0 to stay with their independent milk drivers\u2019 union instead of rejoining Jimmy Hoffa\u2019s Teamsters.']},
      {h: 'After J.J.', imgs: ['images/ice-cream-co/ice-cream-co-01.png', 'images/kristen-2026-12/kristen-2026-12-32.png', 'images/kristen-2026-12/kristen-2026-12-31.png'], text: [
        'J.J. died in 1961 at 85. Papa and Ted ran the company together until they sold it in 1979.',
        'In February 1992 a suspicious fire did about $1,000 of damage at the old Sterling plant on Central Avenue. J.J. Schmidt, Inc. still existed on paper, with its office at the same address, until it was dissolved on December 30, 1992.']},
    ]},

  {id: 'distillers', title: 'The distillers of Newport and Lawrenceburg', years: '1865\u20131958',
    sources: [['Rossville Distillery, sold to Seagram in September 1933 (Pre-Pro distillery database)', 'https://www.pre-pro.com/midacore/view_distillery.php?did=DST499'], ['\u201cThe Spirits of Lawrenceburg\u201d historical marker: the 1932 fire', 'https://indianaplaces.blogspot.com/2016/10/dearborn-county-historical-markers_14.html']],
    dek: 'Peter O\u2019Shaughnessy came from Tullamore, Ireland, and rose from parish schoolteacher to partner in James Walsh & Co. His three sons carried the business through Prohibition, the industrial alcohol years and the sale to Seagram.',
    people: ['peter-oshaughnessy', 'emma-daly-oshaughnessy', 'victor-oshaughnessy', 'william-peter-oshaughnessy', 'eugene-oshaughnessy'],
    // who the story is really about, with the line shown at the top of their page
    about: {
      'peter-oshaughnessy': 'From parish schoolteacher to partner in James Walsh & Co.',
      'victor-oshaughnessy': 'The oldest of the three brothers, and president of a $21 million merger in 1930.',
      'william-peter-oshaughnessy': 'He was president of the new James Walsh & Co. from 1933 until he died in 1948.',
      'eugene-oshaughnessy': 'The youngest of the three brothers who took the business through Prohibition.',
    },
    insts: ['immaculate-conception', 'st-lawrence', 'xavier', 'st-anne'],
    hero: 'images/james-walsh-distillery/james-walsh-distillery-01.png',
    chapters: [
      {h: 'From Tullamore to Newport', imgs: ['images/peter-oshaughnessy/peter-oshaughnessy-12.png'], text: [
        '[[peter-oshaughnessy|Peter O\u2019Shaughnessy]] was born in Tullamore, King\u2019s County (now Offaly), in January 1843. He came to America in his early twenties; the records disagree on the year. After a short stay with relatives at Stony Point, near Maysville, he settled in Newport, where he lived for the next 60 years.',
        'His first job was teaching boys at the {{immaculate-conception|Immaculate Conception}} parish school. A fellow parishioner, James Walsh, founder of the Walsh distillery in Covington, noticed him there and hired him as a clerk.',
        'In 1874 he married [[emma-daly-oshaughnessy|Emma Daly]], daughter of a former mayor of Newport and the church organist for some 30 years.']},
      {h: 'James Walsh & Co.', imgs: ['images/james-walsh-distillery/james-walsh-distillery-01.png', 'images/peter-oshaughnessy/peter-oshaughnessy-07.png'], text: [
        'Peter worked his way up from clerk to foreman, compounder and manager. He became a partner in James Walsh & Co., a firm founded in 1840, at Front and Scott Streets in Covington. His money went into Newport land. In 1899 the papers reported him building new homes in Newport, including brick rental houses on Maple Avenue, and he served on the committee that raised money for the Newport library site.',
        'He gave generously to the church. He was treasurer of Immaculate Conception until its $62,000 debt was cleared, and he gave it a stained glass window. In 1908 he bought land in Melbourne for the Sisters of Divine Providence, where his daughter <<mother-celeste|Celeste>> had become a nun. When he died in 1926 he was one of Newport\u2019s wealthiest men. His estate was settled at $889,706.']},
      {h: 'Three brothers in Lawrenceburg', imgs: ['images/eugene-oshaughnessy/eugene-oshaughnessy-18.png', 'images/eugene-oshaughnessy/eugene-oshaughnessy-04.png'], text: [
        'All three sons, [[victor-oshaughnessy|Victor]], [[william-peter-oshaughnessy|William Peter]] and [[eugene-oshaughnessy|Eugene]], graduated from {{xavier|St. Xavier College}} and went into the business. Victor\u2019s obituary says the company moved to Lawrenceburg, Indiana, around 1905. William was a distilling chemist there by 1910.',
        'Prohibition closed the whiskey business, and the brothers liquidated James Walsh & Co. in 1920. They moved into industrial alcohol with the Rossville Company. In 1930 Victor became president of a merger worth more than $21 million, with Lawrenceburg as its base. A fire in 1932 destroyed much of the Rossville plant, and in September 1933 the brothers sold it to Seagram, which reopened it as a whiskey distillery.',
        'When Prohibition ended, the brothers went back to whiskey. In March 1934 they won a permit for a new James Walsh & Co. distillery on Probasco Avenue in Lawrenceburg, which would make 100 barrels of bourbon and rye a day. William Peter was its president from 1933 until his death in 1948. Victor stayed until the company was sold, and Eugene was vice president.']},
      {h: 'Leading citizens', imgs: ['images/book-pages/book-pages-09.png', 'images/eugene-oshaughnessy/eugene-oshaughnessy-15.png'], text: [
        'The brothers became pillars of Dearborn County. They were mainstays of {{st-lawrence|St. Lawrence}} parish, and Victor chaired the levee committee that won Lawrenceburg its floodwall after the 1937 flood. Eugene was president of the Xavier alumni and commander of the American Legion post. Victor was a lifelong Democratic Party worker.',
        'When William Peter died in 1948, the Lawrenceburg Register wrote that the \u201ctrio of O\u2019Shaughnessy brothers\u201d had been \u201cprominent in the industrial and civic life of the community for about forty years.\u201d His daughter [[rosemary-oshaughnessy-schmidt|Rosemary]] had married Papa in 1943, which joined the distillers\u2019 family to the ice cream makers\u2019.']},
    ]},

  {id: 'mother-celeste', title: 'Mother Celeste', years: '1882\u20131971',
    dek: 'The distiller\u2019s daughter who gave away her jewels at 23, entered the convent, and led the Sisters of Divine Providence in America for 28 years.',
    people: ['mother-celeste-oshaughnessy', 'peter-oshaughnessy', 'emma-daly-oshaughnessy', 'rita-oshaughnessy'],
    // who the story is really about, with the line shown at the top of their page
    about: {
      'mother-celeste-oshaughnessy': 'At 23 she gave away her jewels and entered the convent. She went on to lead the order in America for 28 years.',
    },
    insts: ['st-anne', 'immaculate-conception', 'notre-dame', 'xavier', 'villa-madonna'],
    hero: 'images/oshaughnessy-girls/oshaughnessy-girls-01.png',
    chapters: [
      {h: 'A Newport girl', imgs: ['images/oshaughnessy-girls/oshaughnessy-girls-15.png'], text: [
        'Celeste O\u2019Shaughnessy was born in Newport in November 1882, the fourth child of [[peter-oshaughnessy|Peter]] and [[emma-daly-oshaughnessy|Emma]]. At {{immaculate-conception|Immaculata Academy}}, across the street from the family\u2019s church, she played piano at the 1896 commencement and won a literature prize in 1899. She graduated in 1902 and finished the French course at the {{notre-dame|Academy of Notre Dame of Providence}} in 1906.',
        'She spent summers with her brothers and sisters at Devil\u2019s Lake and Lake Ripley in Wisconsin. The newspapers called her accomplished and beautiful, a social favorite who spoke four languages and was a finished musician.']},
      {h: '\u201cForsakes her millions for convent\u201d', imgs: ['images/oshaughnessy-girls/oshaughnessy-girls-01.png', 'images/oshaughnessy-girls/oshaughnessy-girls-10.png'], text: [
        'In August 1906 she called on her closest friends, gave them her jewels, and was driven to Mount St. Martin\u2019s Convent in the hills behind Newport. The story ran under that headline as far away as California. The only reason her family gave was that she \u201cyearned for the atmosphere in which she had been educated.\u201d',
        'Bishop Maes received her into the Sisters of Divine Providence in February 1907, in a ceremony the Catholic Columbian described in loving detail. She made her first profession in March 1909.',
        'The order needed a motherhouse. In November 1908 her father quietly bought about 70 acres in Melbourne, Kentucky, and gave them to the sisters. On that land they built {{st-anne|St. Anne Convent}}, which opened in 1919.']},
      {h: 'Mother Provincial', imgs: ['images/oshaughnessy-girls/oshaughnessy-girls-03.png'], text: [
        'Sister Celeste Marie became provincial secretary in 1922 and local superior at St. Anne in 1925. Her passport and ship records show business trips to France and at least seven Atlantic crossings between 1922 and 1938. She also earned a bachelor\u2019s degree from {{xavier|St. Xavier College}} in 1925.',
        'From 1937 to 1965 she was Mother Provincial, the head of the order in the United States. During those years the sisters opened convents across the eastern half of the country, and she founded the Holy Family Home at Melbourne for retired nuns. She was also a trustee of {{villa-madonna|Villa Madonna College}}. In 1959 Pope John XXIII awarded her the Pro Ecclesia et Pontifice medal for her service to the church.',
        'She retired in 1965 and died in August 1971, at 88. Her funeral was at the Cathedral Basilica of the Assumption in Covington, which her father had helped build. She is buried at St. Anne, near her parents and her sister [[rita-oshaughnessy|Rita]].']},
    ]},

  {id: 'philosopher-and-builder', title: 'The Philosopher and the Builder', years: 'from 1929',
    dek: 'Two of Papa\u2019s brothers became Jesuit priests: Robert, the philosopher of West Baden and Xavier, and William, who ran St. X, led the Chicago Province and founded a school.',
    people: ['fr-robert-schmidt-sj', 'fr-william-schmidt-sj', 'jj-schmidt', 'elsa-wenning-schmidt', 'mary-ann-schmidt-benedict'],
    // who the story is really about, with the line shown at the top of their page
    about: {
      'fr-robert-schmidt-sj': 'He is the philosopher, who taught at West Baden for 17 years and then at Xavier.',
      'fr-william-schmidt-sj': 'He is the builder, who ran St. X, led the Chicago Province and founded a school.',
    },
    insts: ['jesuits', 'st-x', 'xavier', 'msj'],
    hero: 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-19.png', heroPos: '50% 30%',
    chapters: [
      {h: 'Fr. Robert Schmidt, the philosopher', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-12.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-11.png'], text: [
        '[[fr-robert-schmidt-sj|Bob]] was J.J. and Elsa\u2019s second son, born in 1909. At {{st-x|St. X}} he played in the orchestra and was on the debate team. At the college he was sophomore class president and competed in the intercollegiate Latin contest. In September 1929 he joined the Jesuits at the Milford novitiate.',
        'His training took him far from home. He earned Latin degrees from Xavier, studied French at the University of Poitiers in 1935, and took a degree at the Jesuit college on the island of Jersey in 1937. He was ordained in 1942 and earned a doctorate in philosophy at the University of Toronto.',
        'For 17 years he taught metaphysics at West Baden College in Indiana. He translated part of St. Thomas Aquinas\u2019s <i>Truth</i> and wrote <i>The Domain of Logic According to Saint Thomas Aquinas</i>. In 1964 he came home to Xavier, where he chaired the philosophy department from 1967. His sister Betty remembered that he \u201cbaptized our babies, married our young and buried our loved ones. And he never forgot a birthday.\u201d He died in 1999 at 90.']},
      {h: 'Fr. William Schmidt, the builder', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-20.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-22.png'], text: [
        '[[fr-william-schmidt-sj|Bill]], born in 1911, followed his brother to St. X and then to Milford in 1930. He earned a master\u2019s at Loyola in Chicago with a thesis on Plato\u2019s use of the Socratic method, and he was ordained at West Baden in 1943.',
        'He was a gifted administrator. He served as treasurer and assistant to the president at John Carroll University in Cleveland, then came back in 1950 as president of {{st-x|St. Xavier High School}}. In 1954 the head of the order named him Provincial of the Chicago Province, putting him at the head of the Jesuits of the Chicago Province.',
        'He then founded Brebeuf Preparatory School in Indianapolis and was its first president from 1962 to 1968. He died in Oak Park, Illinois, in 1978, and his funeral was in the St. Xavier High School chapel.']},
      {h: 'Together', imgs: ['images/jj-schmidt/jj-schmidt-06.png', 'images/sam/sam-02.png'], text: [
        'On J.J. and Elsa\u2019s 50th wedding anniversary in August 1956, which was also J.J.\u2019s 80th birthday, Fr. Robert said the anniversary Mass at the Church of the Nativity, with Fr. William assisting.',
        'Fifteen years later the brothers stood together at the altar for their niece. In May 1971 Papa\u2019s daughter [[mary-ann-schmidt-benedict|Mary Anne]] married Paul Benedict in the Mater Dei Chapel at {{msj|Mount St. Joseph}}. Fr. William performed the ceremony, and Fr. Robert assisted.']},
    ]},

  {id: 'wars', title: 'The family at war', years: '1863\u20131972',
    dek: 'A signalman in France, a surgeon in Serbia, three brothers in uniform, an Army nurse behind the front lines, a paratrooper who came down in Normandy on D-Day, and Bill in Vietnam.',
    people: ['wilhelm-wenning', 'dr-theodore-wenning', 'laura-wenning', 'eugene-oshaughnessy', 'thomas-j-schmidt', 'ted-schmidt', 'dr-richard-schmidt', 'peg-manchester-schmidt', 'william-peter-oshaughnessy-ii', 'lawrence-oshaughnessy', 'julius-p-uihlein-iii', 'agnes-haverscek-oshaughnessy', 'john-a-braeuning', 'william-j-schmidt-ii'],
    // who the story is really about, with the line shown at the top of their page
    about: {
      'william-j-schmidt-ii': 'An Air Force captain who ran air cargo operations in Vietnam and was awarded the Joint Service Commendation Medal.',
      'wilhelm-wenning': 'He was entered on the Civil War draft rolls in 1863, at about 41.',
      'dr-theodore-wenning': 'A volunteer surgeon with the Serbian army in 1913, then an Army doctor who reached France just after the Armistice.',
      'eugene-oshaughnessy': 'A signalman in France in 1918, whose son was born nine days after the Armistice.',
      'thomas-j-schmidt': 'He enlisted in January 1942 and served in the Army Air Forces until 1946.',
      'ted-schmidt': 'He joined the Navy at 35 and served in the Pacific.',
      'dr-richard-schmidt': 'An Army doctor in Alaska, where he met Peg.',
      'peg-manchester-schmidt': 'An Army nurse who followed the front lines through North Africa and Italy.',
      'william-peter-oshaughnessy-ii': 'A paratrooper the Enquirer said was \u201cknocked out of skies four times.\u201d',
      'julius-p-uihlein-iii': 'A young Army pilot whose argument about the B-26 bomber went all the way to Congress.',
      'lawrence-oshaughnessy': 'He spent 14 months at sea as a gunnery officer on the destroyer USS Hopewell.',
      'agnes-haverscek-oshaughnessy': 'She directed the women\u2019s division of the county\u2019s Civilian Defense Council.',
      'john-a-braeuning': 'He served in Patton\u2019s Third Army in the invasion of Europe.',
    },
    insts: ['xavier', 'st-x', 'uc', 'jesuits'],
    hero: 'images/oshaughnessy-brothers/oshaughnessy-brothers-20.png',
    captions: {
      'images/wwi/wwi-01.png': 'Eugene\u2019s trip home: Army passenger list of the Venezia, Marseille to Brooklyn, March 1919 (line 4)',
      'images/wenning-2026-12/wenning-2026-12-13.png': 'Theodore registers with the American consul in Belgrade, April 1913',
      'images/wenning-2026-12/wenning-2026-12-12.png': 'Theodore\u2019s trip home: Army passenger list of the Leviathan, Brest to Hoboken, 29 June to 5 July 1919 (line 17)',
      'images/wwi/wwi-02.png': 'Eugene\u2019s draft registration card, Lawrenceburg, 5 June 1917',
    },
    more: ['images/oshaughnessy-brothers/oshaughnessy-brothers-15.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-16.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-18.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-06.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-08.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-08.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-24.png', 'images/papa/papa-17.png', 'images/wwi/wwi-03.png', 'images/eugene-oshaughnessy/eugene-oshaughnessy-01.png'],
    sources: [
      ['Muster rolls and rosters, Company A, 310th Field Signal Battalion, 1917\u20131919 (Eugene O\u2019Shaughnessy)', ''],
      ['U.S. Army WWI Transport Service passenger lists, 1918\u20131919 (Eugene O\u2019Shaughnessy)', ''],
      ['U.S. Consular registration certificate, Belgrade, April 1913 (Dr. Theodore Wenning)', ''],
      ['The Catholic Telegraph, 28 October 1926, page 16 (Dr. Theodore Wenning)', 'https://thecatholicnewsarchive.org/?a=d&d=TCT19261028-01.1.48'],
      ['Official Roster of Ohio Soldiers, Sailors and Marines in the World War, page 18463 (Dr. Theodore Wenning)', ''],
      ['The Lawrenceburg Register 4/24/1919 (Eugene\u2019s return)', ''],
      ['National Archives, WWII Army enlistment records: Thomas J. Schmidt', 'https://aad.archives.gov/aad/record-detail.jsp?dt=893&mtch=14&cat=GP23&tf=F&q=thomas+j+schmidt&bc=sl&rpp=10&pg=1&rid=1068988'],
      ['National Archives, WWII Army enlistment records: Richard T. Schmidt', 'https://aad.archives.gov/aad/record-detail.jsp?dt=929&mtch=1&cat=WR26&tf=F&q=richard+t+schmidt&bc=sl&rpp=10&pg=1&rid=171893'],
      ['U.S. Navy ship history: USS Hopewell (DD-681)', 'https://history.navy.mil/research/histories/ship-histories/danfs/h/hopewell-ii.html'],
      ['Lawrence O\u2019Shaughnessy obituary, The Commercial Appeal, 2011', 'https://www.legacy.com/us/obituaries/commercialappeal/name/lawrence-o-shaughnessy-obituary?id=13717375'],
      ['Jack Braeuning, Find a Grave (with details from his 2008 Enquirer obituary)', 'https://www.findagrave.com/memorial/171453159'],
      ['Civil War draft registration, 1863 (Wilhelm Wenning)', ''],
    ],
    chapters: [
      {h: 'Before the world wars', imgs: ['images/wenning-2026-12/wenning-2026-12-13.png'], text: [
        'The earliest military record in the family files is a registration, not a service record. In 1863 [[wilhelm-wenning|Wilhelm Wenning]], a soapmaker in Cincinnati\u2019s Eighth Ward who had come from Westphalia, was entered on the Civil War draft rolls. He was about 41. Nothing in the files suggests he was called up.',
        'His grandson, [[dr-theodore-wenning|Dr. Theodore Wenning]], went to a war before his own country did. After finishing at Johns Hopkins in 1910 and an internship in New York, he toured clinics in Scotland, England, Germany and Austria. On 3 April 1913 he arrived in Belgrade to help with Red Cross work. He spent that April and May as a volunteer surgeon with the Serbian army in the Balkan War, at the military hospital in Kragujevac, and landed back in New York in August.']},
      {h: 'World War I: a surgeon and a signalman', imgs: ['images/wwi/wwi-02.png', 'images/wenning/wenning-12.png', 'images/wenning-2026-12/wenning-2026-12-12.png', 'images/wwi/wwi-01.png'], text: [
        'In July 1918 Theodore was commissioned in the Army Medical Corps and sent to the Rockefeller Institute in New York for a course in treating infected wounds. He made captain on 25 September. His overseas service began on 12 November 1918, the day after the Armistice, and he spent that winter and spring in France with the Army\u2019s base hospitals. He sailed home from Brest on the <i>Leviathan</i> and landed at Hoboken on 5 July 1919. Three days later he was discharged. When he died in 1977, his nephew [[ted-schmidt|Ted]] applied for a veteran\u2019s gravestone for him: \u201cCapt US Army, WW I.\u201d After the war his sister [[laura-wenning|Laura]] joined the Mothers of Democracy, who planted a memorial tree, put flags on soldiers\u2019 graves and entertained the wounded at General Hospital.',
        '[[eugene-oshaughnessy|Eugene O\u2019Shaughnessy]], the youngest of the <<distillers|distiller brothers>>, registered for the draft in Lawrenceburg on 5 June 1917. He was 23 and managing an industrial alcohol distillery for James Walsh & Co. Asked whether he claimed an exemption, he answered \u201cYes, Industrial Reserve.\u201d By December he was in the Army all the same. He enrolled on the 11th, and on the 22nd he married Florence Semrad of Chicago.',
        'He trained at Camp Custer, near Battle Creek, Michigan, in Company A of the 310th Field Signal Battalion, part of the 85th Division. His parents and his brother Victor came up to see him that spring. In July 1918 he sailed from New York on the <i>Minnekahda</i>, and by early August he was crossing from Southampton to France.',
        'The Armistice came on 11 November. Nine days later, in Chicago, Florence gave birth to their son, Robert. Eugene was made a corporal and stayed on through the winter. He sailed from Marseille on 8 March 1919 and reached Brooklyn on the 25th. In April the Lawrenceburg Register reported him home and honorably discharged. He later commanded the Lawrenceburg post of the American Legion, and the Legion held a service at his house when he died in 1961.']},
      {h: 'World War II: the Schmidt brothers', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-07.png', 'images/papa/papa-16.png', 'images/papa/papa-12.png'], text: [
        'Three of J.J. and Elsa\u2019s sons went into uniform. The other two, Robert and William, were <<philosopher-and-builder|Jesuits>>.',
        '[[thomas-j-schmidt|Papa]] enlisted in January 1942 at Lockbourne Army Air Base in Columbus. By the spring of 1943 he was a lieutenant, teaching in the Adjutant General\u2019s office at Fort Washington, Maryland. He married [[rosemary-oshaughnessy-schmidt|Rosemary O\u2019Shaughnessy]] that March in Bellarmine Chapel. Robert performed the ceremony, and Richard, also a lieutenant, was best man. The Army Air Forces then sent Papa to Carlsbad, New Mexico, and in 1944 to the Materiel Command at Wright Field in Dayton. He came home to the <<ice-cream|ice cream business>> in 1946.',
        '[[ted-schmidt|Ted]] joined the Navy in June 1942, at 35, and worked at the Cincinnati recruiting station. On the last day of March 1943 he was sworn in as an officer, and the Enquirer ran a picture. He served in the Pacific as a lieutenant and was discharged in August 1945.',
        '[[dr-richard-schmidt|Richard]] had led Xavier\u2019s R.O.T.C. battalion as a senior. He was in medical school when he enlisted in April 1943, and he finished his degree there. He served at Halloran General Hospital, and from 1946 to 1948 he was chief of obstetrics and gynecology at the 183rd General Hospital at Fort Richardson, Alaska.']},
      {h: 'Peg, the Army nurse', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-39.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-36.png'], text: [
        '[[peg-manchester-schmidt|Peg Manchester]] of Minneapolis saw more of the war than her future husband did. A University of Minnesota nursing graduate, she followed the front lines through North Africa and Italy with the university\u2019s mobile hospital unit, which could be told to move on 48 hours\u2019 notice. In Tunisia she had dinner with General Charles de Gaulle. She left the Army as a captain.',
        'She met Richard in Alaska in 1947, when she was head nurse and he was the young doctor in charge. \u201cThe first thing we delivered,\u201d she told the Enquirer, \u201cwas a baby moose in the snow.\u201d They married in June 1948.']},
      {h: 'William O\u2019Shaughnessy Jr., paratrooper', imgs: ['images/oshaughnessy-brothers/oshaughnessy-brothers-20.png', 'images/oshaughnessy-brothers/oshaughnessy-brothers-17.png'], text: [
        'Rosemary\u2019s brother [[william-peter-oshaughnessy-ii|William Jr.]] was a machinist when he enlisted in March 1942. That Christmas he wrote to the Lawrenceburg Press from Fort Bragg, where he was a corporal in the 82nd Airborne\u2019s artillery: \u201cThe clothes are warm, the quarters comfortable, the food\u2019s O.K., and the fellowship is grand.\u201d',
        'He went to Europe with the 101st Airborne as a radio technician. In November 1945 the Enquirer told his story under the headline \u201cKnocked Out of Skies Four Times.\u201d On D-Day his transport was shot up and he had to bail out near Montebourg. By the paper\u2019s account he was one of three survivors in a group of 16. With shrapnel in his ankle, he hid for three days before he reached the American lines.',
        'His glider cracked up on landing in Holland and wrenched his shoulder. He was at Bastogne for Christmas 1944, and near there he was captured, then freed 12 hours later when an American advance overran his captors. He ended the war at Berchtesgaden, where he spent a night in Hitler\u2019s chateau and drove one of his cars to France.',
        'He mailed his Purple Heart home to his mother in the same parcel as three bottles of Paris perfume. He came out with four combat stars and the arrowhead for a beachhead landing.']},
      {h: 'Julius Uihlein and the B-26', imgs: ['images/uihlein/uihlein-19.png', 'images/uihlein/uihlein-01.png', 'images/uihlein/uihlein-02.png', 'images/uihlein/uihlein-14.png'], text: [
        'William Jr.\u2019s cousin [[julius-p-uihlein-iii|Julius Uihlein III]] learned to fly in the civilian program at Xavier. In September 1942, at 21, he was about to earn his commission as a second lieutenant at the Army Flying School in Columbus, Mississippi. Within months his career as an Army pilot was over.',
        'His lawyer later gave Congress his side of it. The trouble began, he said, when Julius argued with a superior officer about the B-26 bomber, called it a \u201cman-killer\u201d and said he \u201cwouldn\u2019t fly the thing.\u201d He was court-martialed for that and acquitted. In December 1942 he quarreled with a chaplain over the chaplain\u2019s right to give him orders. He was later locked in a makeshift jail at the Myrtle Beach bombing range in South Carolina, and he pried the grating off the window with a piece of plumbing and got out. The lawyer said he had been under emotional stress.',
        'A second court-martial convicted him of being absent without leave and of intoxication, and he was dismissed from the Army Air Forces in early 1943. President Roosevelt upheld the conviction that December. In May 1944 Cincinnati\u2019s congressman, Charles Elston, sponsored a bill to give him back his commission. The undersecretary of war, Robert Patterson, opposed it and said the trial had been conducted properly. A House subcommittee put off its decision to ask for more records, and the family files don\u2019t say how it ended.',
        'He did get back into uniform. The family notes say he rejoined the Air Force as a flight instructor from 1952 to 1956, and the Cincinnati Post described him as a flight instructor in 1966.']},
      {h: 'At sea and at home', imgs: ['images/oshaughnessy-brothers/oshaughnessy-brothers-10.png', 'images/wwii/wwii-01.png'], text: [
        '[[lawrence-oshaughnessy|Lawrence O\u2019Shaughnessy]], William Jr.\u2019s younger brother, took a Navy commission after finishing his engineering degree in 1944. He spent 14 months at sea as a gunnery officer on the destroyer USS <i>Hopewell</i> with the Third Fleet. His ship operated in Japanese waters after the surrender and was back in Washington State that November.',
        'In Lawrenceburg, Victor\u2019s wife [[agnes-haverscek-oshaughnessy|Agnes]] directed the women\u2019s division of the county\u2019s Civilian Defense Council. She recruited drivers, nurses\u2019 aides and emergency food workers.',
        'On Marybeth\u2019s side, her father [[john-a-braeuning|Jack Braeuning]] served in Patton\u2019s Third Army in the invasion of Europe, according to his 2008 obituary.']},
      {h: 'Bill in Vietnam', imgs: ['images/bill-service-2026-12/bill-medal-1972.jpg', 'images/bill-service-2026-12/bill-citation-1972.jpg', 'images/sam/sam-04.png'], text: [
        'A generation later it was the turn of Papa\u2019s son [[william-j-schmidt-ii|Bill]]. He finished at {{xavier|Xavier}} in June 1969 with a degree in business administration, then served in the Air Force until 1972. In May 1971, when his sister [[mary-ann-schmidt-benedict|Sam]] was married, the Enquirer\u2019s report of the wedding listed both her brothers by rank: Capt. Thomas Joseph Schmidt Jr. and Lt. William John Schmidt II.',
        'Bill\u2019s medal citation covers his service in Vietnam from August 1971 to July 1972. By then he was a captain. He was officer in charge of Detachment 8 of the 14th Aerial Port Squadron, which handled air cargo at Phan Rang Air Base, and later chief of the line loading section at Cam Ranh Bay. The citation says the cargo operations at both bases ran \u201cwith efficiency and safety.\u201d',
        'He was also an adviser to the Vietnamese Air Force, and helped set up an aerial port at Phan Rang that the Vietnamese ran themselves. Then he led the division that shipped out the baggage of Americans stationed around Saigon, more than 2,500 shipments a month.',
        'On 3 August 1972 he was awarded the Joint Service Commendation Medal. The certificate is signed by Gen. Fred C. Weyand for the Secretary of Defense. The family found it on Bill\u2019s bookshelf in December 2026.']},
    ]},

  {id: 'gustav-bruhl', title: 'Dr. Gustav Bruhl: physician, poet and world traveler', years: '1826\u20131903',
    dek: 'Bill\u2019s great-great-grandfather meant to settle in St. Louis. Low water on the Ohio River kept him in Cincinnati, where he fought cholera, helped found a hospital, wrote poetry under a secret name and set off to study the ancient Americas.',
    people: ['gustavus-bruhl', 'magdalena-reis-bruhl', 'fannie-bruhl-wenning', 'william-h-wenning', 'charles-w-bruhl', 'theodore-a-bruhl', 'dr-theodore-wenning', 'leo-p-bruhl', 'eleanor-wenning-davies', 'betty-schmidt-schoettinger'],
    // who the story is really about, with the line shown at the top of their page
    about: {
      'gustavus-bruhl': 'He fought cholera, helped found a hospital and wrote poetry under a secret name.',
      'theodore-a-bruhl': 'He gave his father\u2019s library to the university, then set off to see the world.',
    },
    insts: ['st-marys-hospital', 'uc', 'xavier'],
    hero: 'research/gustav-bruhl-portrait-wikimedia.jpg', heroPos: '50% 38%',
    captions: {
      'research/gustav-bruhl-findagrave-104597860-6.jpeg': 'Obituary in The Cincinnati Lancet-Clinic, 14 March 1903, pages 284\u2013286',
      'images/bruhl/bruhl-08.png': 'His impressions of Brigham Young, The Tennessean 6/9/1871',
      'images/bruhl-2026-12/bruhl-2026-12-06.png': 'His passport application of December 1895, sworn before his son Theodore',
      'images/bruhl-2026-12/bruhl-2026-12-05.png': 'How low water brought the city his books, The Cincinnati Post 3/17/1943',
      'images/bruhl-2026-12/bruhl-2026-12-02.png': 'The library\u2019s value, The Cincinnati Enquirer 3/14/1906',
      'images/bruhl-2026-12/bruhl-2026-12-16.png': 'The German family chart: born (*), died (+), married (\u221e)',
      'images/bruhl-2026-12/bruhl-2026-12-01.png': 'No word from Theodore, The Cincinnati Enquirer 9/19/1923',
    },
    more: ['images/bruhl/bruhl-03.png', 'images/bruhl/bruhl-09.png', 'research/gustav-bruhl-findagrave-104597860-4.jpeg', 'research/gustav-bruhl-findagrave-104597860-7.png', 'research/gustav-bruhl-findagrave-104597860-9.jpeg', 'research/gustav-bruhl-findagrave-104597860-3.jpg'],
    sources: [
      ['Max Kade Institute, University of Wisconsin: Gustav Br\u00fchl', 'https://mki.wisc.edu/gustav-bruhl-1826-1903-published-also-as-kara-giorg/'],
      ['Wikipedia: Gustav Br\u00fchl', 'https://en.wikipedia.org/wiki/Gustav_Br%C3%BChl_(author)'],
      ['Deutsche Biographie: Gustav Br\u00fchl', 'https://www.deutsche-biographie.de/sfz6048.html'],
      ['Score of \u201cWeihe der K\u00fcnste\u201d (IMSLP)', 'https://imslp.org/wiki/Weihe_der_K%C3%BCnste_(Elsenheimer,_Nicholas_J.)'],
      ['City death record, University of Cincinnati', 'https://drc.libraries.uc.edu/items/aa98eac1-0c12-456d-af4c-94382df34bd9'],
      ['Appletons\u2019 Cyclop\u00e6dia of American Biography, 1600\u20131889', ''],
      ['Daniel Drake and His Followers, 1785\u20131909', ''],
      ['C. Alexander v. Volborth, master\u2019s thesis on Gustav Bruehl, M.D., July 1977, with interviews of Eleanor Davies and Elizabeth Schoettinger', ''],
      ['Baptism and marriage records, passport application of 1895, ship manifests and census records', ''],
    ],
    chapters: [
      {h: 'The Br\u00fchls of the Br\u00fchlhof', imgs: ['images/bruhl-2026-12/bruhl-2026-12-16.png'], text: [
        'A chart written by hand in German takes the family back to the 1720s and the generation before. Nobody has signed or dated it, and it doesn\u2019t say where its facts come from. At the top are [[johann-bruhl-bruhlhof|Johann Br\u00fchl]] and [[maria-stahl-bruhl|Maria Stahl]] of the Br\u00fchlhof, the Br\u00fchl farm, near the town of Kirchen on the Sieg river.',
        'Their son [[johann-peter-bruhl-1727|Johann Peter]], born in 1727, married [[anna-maria-assmann-bruhl|Anna Maria Assmann]] of Herdorf, a few miles away. The next generation was [[peter-r-bruehl-sr|Peter Regulatus]], who lived to 88 or 93, depending on the source, and then another [[johann-peter-bruhl|Johann Peter]], Gustav\u2019s father. The chart gives Gustav\u2019s pen name and names one of his children, Theo, but has only a question mark for his wife. Whoever wrote it seems to have known the German side of the family best.']},
      {h: 'Stopped by low water', imgs: ['research/gustav-bruhl-portrait-wikimedia.jpg'], text: [
        '[[gustavus-bruhl|Gustav Bruhl]] was born on 31 May 1826 in Herdorf, in Rhenish Prussia, where his father owned a mining and smelting business. He wrote his first poem at nine. He studied medicine in Munich, Halle and Berlin, but Germany had more doctors than it needed, and in June 1848 he sailed from Antwerp. He was bound for Missouri, where his uncle Johann Gerlach Bruhl had settled. He never got there. The Ohio River was too low to travel on, and a relative in Cincinnati talked him into staying.',
        'He opened an office at Laurel and Linn Streets and lived there too. It was in the West End, a part of town so far from the business center that people called it \u201cTexas.\u201d According to his granddaughter [[eleanor-wenning-davies|Eleanor Davies]], he fell in love with the girl next door, [[magdalena-reis-bruhl|Magdalena Reis]], who was 15. They married on 31 January 1850. They had five children: Leo, Fannie, Charles, Theodore and Oscar, who died of typhoid at six. In 1870 the family moved to a \u201cspacious house\u201d at John and Hopkins Streets, still in the West End, and he lived there for the rest of his life.']},
      {h: 'A hundred visits a day', imgs: ['research/gustav-bruhl-findagrave-104597860-6.jpeg'], text: [
        'For years he was the only German doctor on the western side of the city. Cholera was at its worst in 1849, his first full year in Cincinnati, when it killed about one in twenty of the city\u2019s 115,000 people. He worked day and night among the sick, and he came out of it with one of the largest practices in the city. His obituary in the Lancet-Clinic, a medical journal, says he often made a hundred visits a day, on top of the patients who came to his office.',
        'In 1858 a group of German nuns from Aachen arrived to found a hospital that would take patients of any creed or nationality. He gave them money and his time, and for a while he was the only doctor they had. It became {{st-marys-hospital|St. Mary\u2019s Hospital}}, on Betts Street. His son-in-law [[william-h-wenning|Dr. William H. Wenning]] and grandson [[dr-theodore-wenning|Dr. Theodore Wenning]] both practiced there after him. In 1881 he was elected president of the Cincinnati Medical Society.',
        'He traveled to Prague and Vienna to learn to use the laryngoscope, soon after it was invented, and was the first to bring it to Cincinnati. He taught it at the Miami Medical College. The Ohio Medical College offered him a chair in obstetrics and he turned it down, partly because he was shy of lecturing in English with a heavy accent.']},
      {h: 'The poet called Kara Giorg', text: [
        'In German he had no such shyness. He published his poems as \u201cKara Giorg,\u201d Serbian for Black George. It was the name of the first Serbian prince, the hero of a drama he had written. He used it for his poetry all his life, and many of his close friends did not know for years that he was the author. <i>Poesien des Urwalds</i> (Poems of the Primeval Forest) came out in 1871 and won him readers in Europe. The Cincinnati Post later counted him among the six foremost German-American poets.',
        'His poem \u201cWeihe der K\u00fcnste\u201d (The Glorification of the Arts) became the text of a cantata by N. J. Elsenheimer. It won the Alms prize and was first performed at the great Cincinnati Saengerfest, the German singing festival, in June 1899. The score survives.',
        'He edited <i>Der Deutsche Pionier</i>, a magazine of German settlers\u2019 history, from 1869 to 1871, and wrote 20 articles and poems for it himself, along with many of its editorials. He joined the Literary Club of Cincinnati in 1873 and was soon its vice president. In 1877 he founded a German one, the Deutsche Literarische Klub, to keep German writing alive in the city. He sat on the first board of trustees of what became the {{uc|University of Cincinnati}} and examined teachers for the public schools. He was a founder and the first president of the Peter Claver Society, which worked for the education of Black children. In 1871 the Democrats nominated him for state treasurer.']},
      {h: 'From Alaska to Patagonia', imgs: ['images/bruhl/bruhl-08.png', 'images/bruhl-2026-12/bruhl-2026-12-06.png'], text: [
        'Editing the <i>Pionier</i> turned him toward history, first of the German settlers and then of the people who were here long before them. He traveled the length of the Americas to study their ancient civilizations, and he wrote two large books, <i>Die Culturv\u00f6lker Alt-Amerikas</i> (The Civilized Peoples of Ancient America) and <i>Zwischen Alaska und Feuerland</i> (Between Alaska and Tierra del Fuego), published in 1896.',
        'He did not hide his opinions. In 1871 he stopped in Salt Lake City and called on Brigham Young. He told readers of a Cincinnati German paper, the Volksfreund, that the Mormon leader had \u201ca real boorish appearance,\u201d and that \u201cthe actual moving genius of Mormondom had to be sought elsewhere.\u201d',
        'The family told another story about all this travel. His eldest son, [[leo-p-bruhl|Leo]], was the \u201cblack sheep.\u201d He joined the merchant marine and was never heard of again, and many of his father\u2019s journeys are said to have had a second purpose: to find him.',
        'In December 1895 he applied for a passport, and his son Theodore, a notary, took his oath. In March 1896, at 69, he sailed for Egypt and the Holy Land. He was caught in a furious rainstorm near Jerusalem, and he blamed it for his poor health from then on. The next year he lectured at {{xavier|St. Xavier College}}, in German, on \u201cAthens: The Eye of Hellas.\u201d']},
      {h: 'Among his books', imgs: ['images/bruhl/bruhl-04.png', 'images/bruhl/bruhl-10.png', 'research/gustav-bruhl-findagrave-104597860-10.jpg'], text: [
        'Magdalena died in April 1891, and he retired soon after. He spent his last years with his library, one of the most valuable private collections on the early Americas. The Post, in an article headed \u201cWidely Known in the German Universities,\u201d said he was better known in Heidelberg than at home. It also called him a woman-hater. When someone toasted women at a banquet, he is supposed to have said: \u201cThe toast was all right, but not the subject.\u201d',
        'On 16 February 1903 he spent the morning with his little granddaughter Regina, who was visiting from Zanesville with her father, [[charles-w-bruhl|Charles]]. After dinner he went to the library to read. A few minutes later she went in to ask him for a story and found him on the floor by the bookcase, its glass door broken. He had had a stroke as he reached for a book. He was 76.',
        'The funeral was at St. Edward\u2019s Church, and he is buried at St. Mary Cemetery in St. Bernard. The city\u2019s German daily, the Volksblatt, wrote that he \u201calways had an open hand for the needy\u201d and \u201cnever made any display of his charities.\u201d',
        'His daughter [[fannie-bruhl-wenning|Fannie]] had married Dr. Wenning. Their daughter [[elsa-wenning-schmidt|Elsa]] married [[jj-schmidt|J.J. Schmidt]], the <<ice-cream|ice cream maker>>, and was Papa\u2019s mother.']},
      {h: 'What became of the books', imgs: ['images/bruhl-2026-12/bruhl-2026-12-02.png', 'images/bruhl-2026-12/bruhl-2026-12-05.png'], text: [
        'On 2 November 1904 his son [[theodore-a-bruhl|Theodore]] gave the library to the {{uc|University of Cincinnati}}: 1,330 volumes and 1,136 pamphlets. Some had been printed in Mexico City in the 1500s, among the first books made in the Americas. One manuscript, brought to Mexico by a Spanish monk, was the only copy in existence, and the university lent it to the Mexican government so that it could be reprinted. The Enquirer valued the collection at $30,000 and ranked it third of its kind in the country.',
        'In 1943 the university put pieces of it on display. \u201cDrop in River Brings City Valuable Collection of Books,\u201d said the Post\u2019s headline. If the Ohio had been a little deeper in 1848, they would have gone to St. Louis.',
        'In 1977 C. Alexander v. Volborth wrote a master\u2019s thesis about him and interviewed two of his descendants: his granddaughter Eleanor Davies, and his great-granddaughter [[betty-schmidt-schoettinger|Betty Schoettinger]], Papa\u2019s sister. Much of what we know about the family side of this story comes from them.']},
      {h: 'The son who kept traveling', imgs: ['images/bruhl-2026-12/bruhl-2026-12-01.png', 'images/bruhl-2026-12/bruhl-2026-12-15.png'], text: [
        'Theodore was a lawyer and never married. He lived in his father\u2019s house on John Street until after 1910, and once he had retired he went to see the world. In 1923, at 64, he went to Japan. On September 1 an earthquake destroyed Yokohama and much of Tokyo, and his last news had come from Yokohama. More than two weeks later the Enquirer ran a short item headed \u201cFriends Still Anxious.\u201d',
        'He came through it. In 1926 he sailed from Durban, up the coast of Africa to England, and home from Belfast. In June 1929 he took a ship from San Francisco to Honolulu. Seven weeks later he boarded the City of Fairbury in Gdynia, Poland, bound for Boston. In 1930, at 71, he crossed the Atlantic again, from Hamburg. He died in Cincinnati in December 1936, at 78, and is buried with his parents at St. Mary Cemetery.']},
    ]},

  {id: 'papa-and-rosemary', title: 'Papa and Rosemary', years: '1943\u20131978',
    dek: 'They married in wartime and had three children in five years. Then polio left Rosemary partly paralyzed at 35, and Papa took care of her for the rest of her life.',
    people: ['thomas-j-schmidt', 'rosemary-oshaughnessy-schmidt', 'tom-schmidt', 'william-j-schmidt-ii', 'mary-ann-schmidt-benedict', 'dr-richard-schmidt', 'marie-celeste-oshaughnessy'],
    // who the story is really about, with the line shown at the top of their page
    about: {
      'thomas-j-schmidt': 'He cared for Rosemary for 25 years after polio, while raising their three children and running the ice cream company.',
      'rosemary-oshaughnessy-schmidt': 'A hospital dietitian and mother of three who was struck by polio in 1952 and learned to breathe outside the iron lung.',
    },
    insts: ['msj-academy', 'msj', 'st-lawrence', 'st-x', 'xavier', 'good-sam'],
    hero: 'images/patrick-2026-12/patrick-2026-12-09.jpg', heroPos: '50% 30%',
    captions: {
      'images/rosemary-schmidt/rosemary-schmidt-15.png': '\u201cBright Local Girl Graduates June 6,\u201d The Lawrenceburg Press 6/3/1938',
      'images/rosemary-schmidt/rosemary-schmidt-08.png': 'The wedding, The Lawrenceburg Press 3/26/1943',
      'images/rosemary-schmidt/rosemary-schmidt-11.png': 'The polio ward at General Hospital. The caption says Rosemary is in the last iron lung, at the rear. The Aurora Journal 1/29/1953',
      'images/rosemary-schmidt/rosemary-schmidt-14.png': 'News from Good Samaritan, The Lawrenceburg Press 4/9/1953',
      'images/papa/papa-03.png': 'Papa\u2019s obituary, The Cincinnati Enquirer 10/15/2002',
      'images/papa/papa-13.png': 'Papa in the St. Xavier High School yearbook, 1931',
    },
    more: ['images/papa/papa-09.png', 'images/papa/papa-10.png', 'images/papa/papa-12.png', 'images/papa/papa-16.png', 'images/rosemary-schmidt/rosemary-schmidt-02.png', 'images/rosemary-schmidt/rosemary-schmidt-03.png', 'images/patrick-2026-12/patrick-2026-12-05.jpg', 'images/patrick-2026-12/patrick-2026-12-18.jpg', 'images/patrick-2026-12/patrick-2026-12-22.jpg', 'images/patrick-2026-12/patrick-2026-12-24.jpg', 'images/patrick-2026-12/patrick-2026-12-50.jpg', 'images/kristen-2026-12/kristen-2026-12-12.png', 'images/kristen-2026-12/kristen-2026-12-13.png'],
    sources: [
      ['The Mother Seton Journal, February 1932 (Rosemary\u2019s \u201cDo You Follow This Plan?\u201d)', 'https://www.ohiomemory.org/digital/collection/p16007coll85/id/341/rec/2'],
      ['Mountings, College of Mount St. Joseph, fall 1952 (Rosemary\u2019s illness)', 'https://ohiomemory.org/digital/collection/p16007coll85/id/8503/rec/6'],
      ['The Lawrenceburg Press 9/18/1952 (Rosemary in the hospital)', ''],
      ['Rosemary\u2019s death notice, March 1978', ''],
      ['The Cincinnati Enquirer 1/1/1942 (engagement) and 10/21/1934 (Papa\u2019s offices at Xavier)', ''],
      ['National Archives, WWII Army enlistment records: Thomas J. Schmidt', 'https://aad.archives.gov/aad/record-detail.jsp?dt=893&mtch=14&cat=GP23&tf=F&q=thomas+j+schmidt&bc=sl&rpp=10&pg=1&rid=1068988'],
      ['History.com: polio in the United States in 1952', 'https://www.history.com/this-day-in-history/march-26/salk-announces-polio-vaccine'],
    ],
    chapters: [
      {h: 'The bright local girl', imgs: ['images/patrick-2026-12/patrick-2026-12-04.jpg', 'images/rosemary-schmidt/rosemary-schmidt-15.png', 'images/papa/papa-13.png'], text: [
        '[[rosemary-oshaughnessy-schmidt|Rosemary O\u2019Shaughnessy]] grew up on Oakey Avenue in Greendale, next to Lawrenceburg, the second child of a <<distillers|distiller\u2019s>> family. As a sophomore at {{msj-academy|Mount St. Joseph Academy}}, she published in the school paper a set of instructions called \u201cDo You Follow This Plan?\u201d It began: \u201cIf you want a day to go badly, follow this plan.\u201d Step one was to stay in bed longer than you should. Skipping breakfast and sulking through the meal came soon after.',
        'She won a scholarship to the {{msj|College of Mount St. Joseph}}, studied dietetics, and was president of the glee club and the freshman athletic association. When she graduated in 1938 the Lawrenceburg Press ran her picture under the headline \u201cBright Local Girl Graduates June 6.\u201d Her teachers, it said, would find it difficult \u201cto find her equal in willingness to further the interests of the school activities.\u201d She trained at {{good-sam|Good Samaritan Hospital}} and became a dietitian.',
        '[[thomas-j-schmidt|Tom Schmidt]], the Papa of this site, came from Bond Hill. At {{st-x|St. Xavier High School}} he played football, basketball and tennis, and the yearbook was \u201cquite confident that Tom\u2019s dark eyes and enigmatical glances entice many more than his classmates.\u201d At {{xavier|Xavier}} he was class president three years running and captain of the football team. In 1939 he quit his job to help his father start an <<ice-cream|ice cream company>>.']},
      {h: 'A wartime wedding', imgs: ['images/patrick-2026-12/patrick-2026-12-08.jpg', 'images/patrick-2026-12/patrick-2026-12-09.jpg', 'images/rosemary-schmidt/rosemary-schmidt-08.png'], text: [
        'The Enquirer announced their engagement on New Year\u2019s Day 1942, less than four weeks after Pearl Harbor. Three weeks later he enlisted.',
        'They were married on Saturday, 20 March 1943, at ten in the morning, in Bellarmine Chapel at Xavier. He was a lieutenant by then and wore his uniform. She wore white satin, with a long veil that fell from a coronet of heirloom lace, and carried calla lilies. His brother [[fr-robert-schmidt-sj|Fr. Robert]] performed the ceremony, his brother [[dr-richard-schmidt|Richard]] was best man, and her sister [[marie-celeste-oshaughnessy|Celeste]] was the only attendant, in French blue with a feathered hat to match. After a breakfast at the Netherland Plaza they left for a honeymoon trip through Kentucky.',
        'The Army moved him from Washington to New Mexico to Dayton. [[tom-schmidt|Tom]] was born in January 1945, in Connecticut, and [[william-j-schmidt-ii|Bill]] in April 1946. That year Papa left the Army and went back to the ice cream company. [[mary-ann-schmidt-benedict|Mary Anne]], whom everyone calls Sam, was born in February 1948.']},
      {h: 'Hearne Avenue and Kreis Lane', imgs: ['images/patrick-2026-12/patrick-2026-12-12.jpg', 'images/patrick-2026-12/patrick-2026-12-13.jpg', 'images/patrick-2026-12/patrick-2026-12-51.jpg'], text: [
        'The snapshots from those years are of an ordinary young family. In August 1946, in the yard on Hearne Avenue, Rosemary holds baby Bill over her shoulder in a flowered dress, and Papa kneels on the grass beside both boys. There are picnics at Burnet Woods. In one from about 1949 she sits on the grass in a striped dress with Sam reaching for her hand.',
        'By 1950 they had a house at 1047 Kreis Lane in Price Hill. The census taker found them there with three children, none older than five, and wrote down that Papa was working 60 hours a week.']},
      {h: 'September 1952', imgs: ['images/rosemary-schmidt/rosemary-schmidt-11.png', 'images/rosemary-schmidt/rosemary-schmidt-14.png'], text: [
        'Rosemary fell ill on 15 September 1952. She was 35. At Good Samaritan, where she had once worked, it was first taken for a back injury. It was polio, and on 24 September she was moved to General Hospital. Tom was seven, Bill was six and Sam was four.',
        'It was an epidemic year, with about 58,000 new cases in the United States. The Aurora Journal later wrote that hers was one of the worst cases in the Cincinnati area, \u201cand for weeks her condition was very critical.\u201d',
        'She was in an iron lung, the metal cylinder that breathed for patients who could not, almost constantly for months. In January 1953 the Journal printed a photograph of the ward to raise money for the March of Dimes. It shows a row of the machines and nurses in masks. The last one, at the back, is Rosemary\u2019s.',
        'On 4 March she went back to Good Samaritan for therapy. A month later the Lawrenceburg Press had news of her: \u201cShe is now able to be propped up in a wheel chair for an hour and a half a day.\u201d In time she learned to breathe outside the iron lung.']},
      {h: 'Twenty-five years', imgs: ['images/papa/papa-03.png', 'images/patrick-2026-12/patrick-2026-12-62.jpg'], text: [
        'She came home to Price Hill, though the files don\u2019t say when, and she lived partly paralyzed for the rest of her life. Papa took care of her and raised the children, and he and his brother [[ted-schmidt|Ted]] kept the ice cream company going. The records from those years say very little about any of it. What we know comes from what his family said later.',
        '\u201cThe most remarkable thing about Tom\u2019s life was the loving care he gave Rosemary through the long years of her illness,\u201d his brother Richard told the Enquirer. Tom Jr. said his father did it with \u201cselfless devotion and good humor.\u201d',
        'She lived to see all three children grown, and two grandchildren. She died at home on 12 March 1978, at 61. The funeral Mass was at St. William Church in Price Hill. The next year Papa and Ted sold the company.',
        'Papa lived another 24 years. He is in the back row at Bill and Marybeth\u2019s wedding in 1980, with a white flower in his lapel. When he died in October 2002, at 88, the Enquirer\u2019s headline called him \u201cselfless.\u201d His son Tom described him this way: \u201cDad loved his family deeply, and he was a man of honor and integrity who always did his duty, regardless of the difficulty.\u201d He and Rosemary are buried at St. Mary Cemetery in St. Bernard.']},
    ]},

  {id: 'celeste-art-teacher', title: 'Celeste the art teacher', years: '1915\u20131968',
    dek: 'Rosemary\u2019s sister taught art to the children of Lawrenceburg for 18 years, then built up the art department of a college, going back to school every summer until she had the degree for it.',
    people: ['marie-celeste-oshaughnessy', 'william-peter-oshaughnessy', 'marie-agatha-uihlein-oshaughnessy', 'rosemary-oshaughnessy-schmidt', 'victor-oshaughnessy', 'mother-celeste-oshaughnessy'],
    about: {
      'marie-celeste-oshaughnessy': 'She taught art in Lawrenceburg for 18 years, then led the art department at Villa Madonna College.',
    },
    insts: ['uc', 'villa-madonna', 'msj-academy', 'st-lawrence', 'good-sam'],
    hero: 'images/celeste/celeste-20.png', heroPos: '50% 20%',
    captions: {
      'images/celeste/celeste-01.png': 'Professor Celeste O\u2019Shaughnessy, 1956 (Thomas More University Archives)',
      'images/celeste/celeste-04.png': 'Celeste as a junior at the University of Cincinnati, 1936',
      'images/celeste/celeste-20.png': 'Celeste, standing, center, with her creative crafts class at Villa Madonna. Our Sunday Visitor 10/14/1956',
      'images/celeste/celeste-22.png': 'Her \u201cFourteenth Station of the Cross,\u201d left. The Cincinnati Enquirer 4/2/1961',
      'images/celeste/celeste-17.png': 'Her enamel bowl \u201cAutumn,\u201d The Lawrenceburg Press 6/3/1965',
      'images/celeste/celeste-09.png': 'The memorial fund, The Aurora Journal 3/28/1968',
      'images/celeste/celeste-18.png': 'Named to a Kentucky state committee, The Dearborn County Register 6/21/1960',
    },
    more: ['images/celeste/celeste-23.png', 'images/celeste/celeste-02.png', 'images/celeste/celeste-21.png', 'images/celeste/celeste-19.png', 'images/celeste/celeste-16.png', 'images/celeste/celeste-15.png', 'images/patrick-2026-12/patrick-2026-12-02.jpg'],
    sources: [
      ['Northern Kentucky Tribune, January 2023: the fine arts at Villa Madonna College', 'https://nkytribune.com/2023/01/our-rich-history-historical-perspective-and-focus-the-fine-arts-at-villa-madonna-college/'],
      ['The Lawrenceburg Register 6/17/1937 (her degrees)', ''],
      ['The Lawrenceburg Press 8/26/1937, 6/30/1938, 8/31/1939, 8/17/1944 and 8/23/1945 (her teaching)', ''],
      ['The Lawrenceburg Register 5/23/1940, 8/1/1940 and 9/5/1940', ''],
      ['The Aurora Journal 6/26/1947 (Girl Scout camp)', ''],
      ['The Dearborn County Register 12/15/1960 (Scholastic Art Awards), 10/6/1966 and 2/15/1968', ''],
      ['The Kentucky Post 2/12/1968 (obituary)', ''],
    ],
    chapters: [
      {h: 'Two degrees at once', imgs: ['images/celeste/celeste-04.png', 'images/patrick-2026-12/patrick-2026-12-03.jpg'], text: [
        '[[marie-celeste-oshaughnessy|Marie Celeste O\u2019Shaughnessy]], always called Celeste, was born in November 1915, the oldest child of [[william-peter-oshaughnessy|William Peter]] and [[marie-agatha-uihlein-oshaughnessy|Marie]]. She shared the name with her aunt, <<mother-celeste|Mother Celeste>>, the nun.',
        'She studied applied arts at the {{uc|University of Cincinnati}} and was in the middle of everything there. She was president of her sorority and of the applied arts honor society, sat on the student Tribunal, played basketball, took up archery and ran the entertainment for the Beaux Arts Ball. In June 1937 she came away with two bachelor\u2019s degrees, one in applied arts and one in art education, and a teacher\u2019s certificate as well.']},
      {h: 'Eighteen years in Lawrenceburg', imgs: ['images/patrick-2026-12/patrick-2026-12-34.jpg'], text: [
        'That fall she went to work at home. She taught art at Lawrenceburg Consolidated High School and supervised it in the grade schools of Lawrenceburg, Greendale and Homestead. She taught French too, and later social studies, and she sponsored the French and opera clubs. The 1940 census gives her pay: $1,000 for 40 weeks.',
        'She did not sit still in the summers. She took courses at Columbia University in New York in 1938 and 1940. In August 1940 she filled in for two weeks as private secretary to her uncle [[victor-oshaughnessy|Victor]] so that his own secretary could have a vacation.',
        'She started the first Girl Scout troop at {{st-lawrence|St. Lawrence}} parish. In June 1947 she directed a camp for 126 girls from Aurora, Dillsboro and Lawrenceburg. Eleven years later she was still turning up to teach the Scouts block printing, songs and games.']},
      {h: 'Villa Madonna', imgs: ['images/celeste/celeste-20.png', 'images/celeste/celeste-01.png', 'images/celeste/celeste-18.png'], text: [
        'In September 1955, at 39, she joined the faculty of {{villa-madonna|Villa Madonna College}} in Covington, now Thomas More University. Art had been a formal field of study there for only two years. Within a year she was acting head of the department.',
        'The college wanted a chairman with a graduate degree, so she set about earning one. In June 1956 she left for the summer session at Notre Dame, and she kept studying there in the summers until she had her Master of Fine Arts in 1961. She led the department until she died. The Northern Kentucky Tribune, looking back in 2023, called her \u201cthe linchpin\u201d of the young department.',
        'Through it all she lived with her mother on Oakey Avenue and commuted to Covington. She lectured on French painting, Greek art and the art of China. She judged the regional Scholastic Art Awards year after year, and in 1960 she was named to a Kentucky state committee on the training of art teachers.',
        'A niece told the Tribune that she was \u201cvery dedicated to students and to teaching.\u201d The article calls her quiet and unassuming, a \u201csweet, good person.\u201d']},
      {h: 'Her own work', imgs: ['images/celeste/celeste-22.png', 'images/celeste/celeste-17.png'], text: [
        'Only two of her pieces are described in the family\u2019s files. The first is a \u201cFourteenth Station of the Cross,\u201d the laying of Jesus in the tomb, modeled in terra cotta. The Enquirer photographed it for a feature called \u201cThe New Look of Sacred Art\u201d in April 1961, when it was entered for a show of religious art at the Public Library. Her obituary says she was treasurer of the group behind the show.',
        'The second is a seven-inch enamel bowl in yellows, yellow green and brown. She called it \u201cAutumn.\u201d It was accepted for the Indiana Crafts 1965 show at the Herron Museum of Art in Indianapolis. That same summer Notre Dame asked her back, this time to teach a six-week course, mostly to graduate students.']},
      {h: 'The last talk', imgs: ['images/celeste/celeste-09.png'], text: [
        'In October 1966 she had surgery at {{good-sam|Good Samaritan}}. On 7 December she was in Aurora, showing slides of Chinese art to the local branch of the American Association of University Women and tracing it from the Bronze Age to Mao.',
        'She died of cancer on 10 February 1968, at 52, still chairman of the department. She is buried at Greendale Cemetery with her father. Her friends in the association, which she had helped found, set up a fellowship fund in her name for the higher education of women. They called it an \u201cappropriate memorial to one whose life was dedicated to education.\u201d To raise money for it, they planned to bring an animal show to Lawrenceburg that April.']},
    ]},

  {id: 'grand-tours', title: 'The O\u2019Shaughnessy grand tours', years: '1900\u20131948',
    dek: 'For almost 50 years Rita O\u2019Shaughnessy and her brothers and sisters kept packing their trunks: for England, Cuba, the French Riviera and, when Rita was turning 68, the Caribbean.',
    people: ['rita-oshaughnessy', 'rosalia-oshaughnessy-bates', 'mary-oshaughnessy-tocher', 'victor-oshaughnessy', 'william-peter-oshaughnessy', 'eugene-oshaughnessy', 'florence-semrad-oshaughnessy', 'robert-paul-oshaughnessy', 'marilee-mcfaul'],
    about: {
      'rita-oshaughnessy': 'She was on nearly every trip, from the Wisconsin lakes in 1900 to the Caribbean in 1948.',
    },
    insts: ['immaculate-conception', 'st-anne'],
    pic: 'cards/grand-tours-atlantic.svg',
    maps: [['cards/grand-tours-atlantic.svg', 'Across the Atlantic: England in 1907 and the French Riviera in 1933', 'Map of the North Atlantic with lines between New York and England, 1907, and between Cannes and New York, 1933'], ['cards/grand-tours-caribbean.svg', 'South by sea: Cuba in 1920, the Canal Zone in 1932 and 1941, and the 1948 cruise', 'Map of the Caribbean with lines from Havana and Cristobal to New Orleans and a loop from New York to Curacao, Venezuela, Colombia and back']],
    mapNote: 'The lines join the places the records name. They are not the ships\u2019 actual courses.',
    captions: {
      'images/oshaughnessy-girls/oshaughnessy-girls-22.png': 'Leaving, The Kentucky Post 6/22/1907',
      'images/oshaughnessy-girls/oshaughnessy-girls-23.png': 'Home again, The Kentucky Post 9/20/1907',
      'images/oshaughnessy-girls/oshaughnessy-girls-24.png': 'The Adirondacks and the Thousand Islands, The Kentucky Post 8/4/1908',
      'images/oshaughnessy-girls/oshaughnessy-girls-25.png': 'The burglary, The Cincinnati Enquirer 3/19/1909',
      'images/oshaughnessy-girls/oshaughnessy-girls-28.png': 'Rosalia\u2019s wedding, Lexington Herald-Leader 9/25/1909',
      'images/photos/photos-09.png': 'Rosemary at the Hotel Dennis, Atlantic City Press 8/18/1936',
    },
    more: ['images/oshaughnessy-girls/oshaughnessy-girls-27.png', 'images/oshaughnessy-girls/oshaughnessy-girls-14.png'],
    sources: [
      ['The Baraboo Republic 7/18/1900 and The Kentucky Post 8/2/1904 (the Wisconsin lakes)', ''],
      ['Press of Atlantic City 8/15/1910 (Hotel Dennis)', ''],
      ['The Lexington Herald 9/2/1917 (New England)', ''],
      ['U.S. passport applications of Rita and Victor O\u2019Shaughnessy, October 1920', ''],
      ['Ship passenger lists: Havana to New Orleans, 1920; Halifax, 1928; Cristobal to New Orleans, 1932 and 1941; Cannes to New York, 1933; Santa Rosa, New York, 1948', ''],
      ['The Commercial Appeal 8/20/1936 (Canada) and The Greenwood Commonwealth 4/15/1937 (Malmaison)', ''],
      ['The Lawrenceburg Register 8/5/1948 (the Caribbean cruise)', ''],
      ['Baptism register, Immaculate Conception, Newport (Rita\u2019s birth date)', 'https://www.usgenwebsites.org/KYCampbell/immaculate1880baptisms.htm'],
    ],
    chapters: [
      {h: 'First the lakes, then England', imgs: ['images/oshaughnessy-girls/oshaughnessy-girls-22.png', 'images/oshaughnessy-girls/oshaughnessy-girls-23.png'], text: [
        'The children of the <<distillers|distiller>> [[peter-oshaughnessy|Peter O\u2019Shaughnessy]] grew up on York Street in Newport, and the society columns kept track of their comings and goings. In July 1900 five of them were at Devil\u2019s Lake, Wisconsin. In 1904 four of them spent part of the summer at Lake Ripley.',
        'In June 1907 they went farther. The Kentucky Post reported that \u201cMisses Rita and Rosalia O\u2019Shaughnessy and brothers, William and Eugene,\u201d had left for New York and would sail on Saturday for \u201ca several months\u2019 tour of Europe.\u201d [[rita-oshaughnessy|Rita]] was 26. [[rosalia-oshaughnessy-bates|Rosalia]] was 21 and had just finished at Trinity College in Washington. [[william-peter-oshaughnessy|William]] was 19 and [[eugene-oshaughnessy|Eugene]] had just turned 13. Their sister Celeste had entered the <<mother-celeste|convent>> the summer before.',
        'They were home by 20 September. The paper now called it \u201ca three months\u2019 tour of England,\u201d so we can\u2019t be sure they ever crossed the Channel.']},
      {h: 'A burglar, a bride and a boardwalk', imgs: ['images/oshaughnessy-girls/oshaughnessy-girls-24.png', 'images/oshaughnessy-girls/oshaughnessy-girls-25.png', 'images/oshaughnessy-girls/oshaughnessy-girls-28.png', 'images/photos/photos-09.png'], text: [
        'The same four were off again in 1908, to the Adirondacks and the Thousand Islands. In March 1909 a burglar climbed the porch on York Street, forced a second-floor window and took $138 from Rita and Rosalia. He left their jewelry.',
        'That September Rosalia married Samuel Bates, a lawyer from Memphis. One paper said they would tour Europe. Another, writing after the wedding, sent them on a month\u2019s trip in the East instead.',
        'In August 1910 Rita and Eugene were at the Hotel Dennis in Atlantic City. The family remembered the place. In 1936 the Atlantic City Press photographed their niece [[rosemary-oshaughnessy-schmidt|Rosemary]] on the beach there, 19 years old, between two young men who were also staying at the Dennis.',
        'In September 1917 Rita, Eugene and their sister [[mary-oshaughnessy-tocher|Mary Tocher]] drove through New England with Mary\u2019s daughter Dorothy. By December Eugene was in the <<wars|Army>>.']},
      {h: 'Pleasure and molasses', text: [
        'In October 1920 Rita and her oldest brother, [[victor-oshaughnessy|Victor]], applied for passports to Cuba and Mexico. She was 40, and gave her reason as pleasure. He was 45, and his was \u201cto investigate\u201d the molasses situation. Prohibition had begun that January. The brothers had closed the whiskey business and were making industrial alcohol, and molasses was one of the things it could be made from.',
        'They sailed from Havana on 27 October and landed at New Orleans two days later. If they reached Mexico, the family has not found the record of it.']},
      {h: 'The Riviera, 1933', text: [
        'In July 1928 Rita sailed from Halifax, Nova Scotia, with Rosalia, Samuel and their daughter Winona. In August 1932 Eugene, his wife [[florence-semrad-oshaughnessy|Florence]] and their son [[robert-paul-oshaughnessy|Robert]] came back from the Panama Canal Zone.',
        'The next summer the three of them went to France with Rita. They sailed from Cannes on 24 August 1933 and reached New York on the 31st. Robert was 14, about the age his father had been on the trip to England.',
        'Mother Celeste had come home from France only weeks before. She sailed from Le Havre on 31 July, on one of her many crossings, and landed in New York on 6 August. In September Eugene and his brothers sold their distillery to Seagram.']},
      {h: 'One last cruise', text: [
        'They went by car as well. In August 1936 Rita, Rosalia and Samuel drove through Canada. The next spring Rita, Rosalia and Winona went down from Memphis to Greenwood, Mississippi, to see Malmaison, the old Leflore mansion. In October 1941 Mary and her husband, James, sailed home from the Canal Zone to New Orleans, two months before Pearl Harbor.',
        'On 23 July 1948 Rita and Mary left New York on the <i>Santa Rosa</i>, with Mary\u2019s granddaughter [[marilee-mcfaul|Marilee]]. They called at the Netherlands West Indies, Venezuela and Colombia, and were back on 5 August. Mary was 70. Rita turned 68 on the way, if the baptism register is right about her birthday.',
        'It is the last voyage in the files. Rita never married. She was living at the Netherland Plaza hotel in Cincinnati when she fell ill, and she died in March 1956. She is buried at {{st-anne|St. Anne Convent}}, on the land her father gave the sisters. Mary, who had started with the lake in Wisconsin, lived to 101.']},
    ]},

  {id: 'dr-dick', title: 'Dr. Dick Schmidt', years: '1918\u20132007',
    dek: 'Papa\u2019s youngest brother went from a glee club solo to an Army hospital in Alaska, ran obstetrics at Good Samaritan for 21 years, and became president of the country\u2019s obstetricians.',
    people: ['dr-richard-schmidt', 'peg-manchester-schmidt', 'jj-schmidt', 'elsa-wenning-schmidt', 'thomas-j-schmidt', 'fr-william-schmidt-sj', 'gregory-schmidt', 'john-j-schmidt', 'steve-schmidt', 'kristen-schmidt-brady'],
    about: {
      'dr-richard-schmidt': 'He ran obstetrics at Good Samaritan for 21 years and was president of the American College of Obstetricians and Gynecologists.',
      'peg-manchester-schmidt': 'An Army nurse who met the doctor in Alaska and founded Cincinnati\u2019s childbirth classes.',
    },
    insts: ['st-x', 'xavier', 'uc', 'good-sam'],
    hero: 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-34.png', heroPos: '80% 30%',
    captions: {
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-28.png': 'Richard, center, with two fellow cadets, The Cincinnati Enquirer 4/11/1940',
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-27.png': 'Chairman of the junior prom, The Cincinnati Enquirer 12/18/1938',
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-39.png': 'Peg and the Action Auction, The Cincinnati Enquirer 10/11/1974',
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-34.png': 'Chosen to lead the college, The Cincinnati Post 6/14/1976',
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-32.png': 'His telegram to NBC, The Cincinnati Post 9/10/1975',
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-33.png': 'Dick and Peg, The Cincinnati Enquirer 11/8/1975',
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-24.png': 'His obituary, The Cincinnati Enquirer 8/25/2007',
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-23.png': 'The wedding, The Cincinnati Enquirer 6/6/1948',
      'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-35.png': 'His first speech as president, The Cincinnati Enquirer 6/8/1977',
    },
    more: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-25.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-26.png', 'images/kristen-2026-12/kristen-2026-12-20.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-30.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-31.png'],
    sources: [
      ['The Cincinnati Enquirer 12/6/1934, 5/1/1938, 11/3/1939, 3/8/1940 and 5/19/1940 (school and college)', ''],
      ['National Archives, WWII Army enlistment records: Richard T. Schmidt', 'https://aad.archives.gov/aad/record-detail.jsp?dt=929&mtch=1&cat=WR26&tf=F&q=richard+t+schmidt&bc=sl&rpp=10&pg=1&rid=171893'],
      ['The Cincinnati Post 10/30/1984 and The Cincinnati Enquirer 10/30/1984 (Peg)', ''],
    ],
    chapters: [
      {h: 'The baritone battalion commander', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-28.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-27.png'], text: [
        '[[dr-richard-schmidt|Richard Schmidt]], called Dick, was born in September 1918, the youngest of the five sons of [[jj-schmidt|J.J.]] and [[elsa-wenning-schmidt|Elsa]]. His mother\u2019s father and grandfather, <<gustav-bruhl|Dr. Wenning and Dr. Bruhl>>, had both been Cincinnati doctors.',
        'He seems to have joined everything. At {{st-x|St. X}} he edited the school magazine. At {{xavier|Xavier}} he was chairman of the junior prom, president of the honor society, an actor in the Masque Society, and cadet lieutenant colonel in command of the R.O.T.C. battalion. He was president of the glee club as well. At its spring concert in May 1940 he sang three baritone solos, one of them \u201cGive a Man a Horse He Can Ride.\u201d He graduated that year, cum laude.']},
      {h: 'Alaska, and the moose', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-23.png'], text: [
        'He went on to the {{uc|University of Cincinnati}} College of Medicine and enlisted in the Army while he was still a student there. In March 1943 he stood up as best man for his brother [[thomas-j-schmidt|Tom]]. The Army made him chief of the women\u2019s division at Halloran General Hospital and then, from 1946 to 1948, chief of obstetrics and gynecology at the 183rd General Hospital at Fort Richardson, Alaska.',
        'His head nurse there was [[peg-manchester-schmidt|Peg Manchester]] of Minneapolis, who had <<wars|followed the front lines>> through North Africa and Italy. They met in 1947. \u201cThe first thing we delivered,\u201d she liked to say, \u201cwas a baby moose in the snow.\u201d',
        'They were married on 3 June 1948 in Bellarmine Chapel at Xavier. His brother [[fr-william-schmidt-sj|Fr. William]] performed the ceremony. After a residency in Cleveland they came back to Cincinnati, where he practiced for more than 40 years and they raised a daughter and three sons.']},
      {h: 'Good Samaritan', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-24.png'], text: [
        'He directed the training of new obstetricians at {{good-sam|Good Samaritan Hospital}} from 1963 to 1978, and the number of residents grew from six to 32. From 1966 to 1987 he ran the whole department. He also taught at the UC College of Medicine for 25 years.',
        'Dr. Anant Bhati, who later headed gynecology at the hospital, called him a visionary. In 1971, Bhati said, he brought in fetal monitoring, which tracks a baby\u2019s heartbeat during labor, even though others resisted. In 1974 he started a unit for high-risk pregnancies when almost no one had heard the term. Bhati also remembered him as a great and very disciplined surgical teacher. \u201cHe could probably walk into any city in the United States,\u201d he said, \u201cand find residents trained by him.\u201d',
        'His son Greg put it more simply: he \u201calways put his patients first.\u201d']},
      {h: 'A telegram to NBC', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-32.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-34.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-35.png'], text: [
        'In September 1975 NBC opened a new drama, <i>Medical Story</i>, with an episode about a surgeon whose needless operation kills a young woman. Dick sent the network a telegram, and the Cincinnati Post printed it. \u201cThe technical accuracy and medical insight displayed in the premiere of \u2018Medical Story\u2019 were considerably exceeded by the Pepto-Bismol commercial that immediately followed,\u201d he wrote. If NBC meant to spend the season on slander, it \u201cmight at least bring the proceedings up to the intellectual and emotional level of the average soap opera.\u201d',
        'The next June he was chosen president-elect of the American College of Obstetricians and Gynecologists, which had 18,000 members. He took office in the spring of 1977. In his first speech as president, in Chicago, he turned on his own profession. Doctors had to rethink their role, he said, and above all face what they cost. \u201cGeneral Motors now pays more for health care than it does to U.S. Steel for steel.\u201d']},
      {h: 'Dick and Peg', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-33.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-39.png'], text: [
        'Peg was as busy as he was. She founded the Childbirth Education classes in Cincinnati in 1950 and was still their director in the 1970s. She worked for the May Festival, the symphony and the Fine Arts Fund, and in 1975 she headed the Action Auction for WCET, Channel 48, which she called \u201cthe biggest show in town.\u201d The Enquirer named her a Woman of the Year. He was a trustee of the Cincinnati Music Festival Association. She died in October 1984.',
        'He retired in 1987 and spent his summers at Les Cheneaux, Michigan, in the islands at the top of Lake Huron. When his brother Tom died in 2002, it was Dick who told the Enquirer that the most remarkable thing about Tom\u2019s life was the care he gave <<papa-and-rosemary|Rosemary>>.',
        'Dick died at Les Cheneaux on 18 August 2007, at 88, the last of the five brothers. He had devoted his life to bringing life into the world, Greg said. \u201cThat was the focus of his being. He cared passionately about that.\u201d']},
    ]},
];
// The order on the Stories page, best first. A story not listed here goes at the end.
{
  const order = ['papa-and-rosemary', 'wars', 'mother-celeste', 'ice-cream', 'distillers', 'gustav-bruhl', 'grand-tours', 'dr-dick', 'philosopher-and-builder', 'celeste-art-teacher'];
  const at = st => order.includes(st.id) ? order.indexOf(st.id) : order.length;
  window.STORIES.sort((a, b) => at(a) - at(b));
}

/* Pets shown on Bill's family page and the family tree. Each has a small page of its own (#person-<id>), but is not counted as a person */
window.PETS = [
  {id: 'pet-molly', name: 'Molly', kind: 'dog', owner: 'kristen-schmidt', note: 'Kristen and Pat\u2019s dog'},
];
