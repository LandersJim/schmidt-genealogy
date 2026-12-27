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
      'Papa was sophomore and senior class president here and played on the football team. His brother Fr. Robert came back to chair the philosophy department, the O\u2019Shaughnessy brothers graduated a generation earlier, and William H. Wenning was its oldest alumnus when he died in 1935. Bill graduated in 1969.'],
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
    rx: /summit/i, about: ['Founded in 1890 by the Sisters of Notre Dame de Namur. Mom, Mary Beth Braeuning, graduated from Summit in 1973.', 'The year before, the Enquirer listed her with its \u201cStraight A\u201d students. She is the only Summit connection found so far.']},
  {id: 'msj', group: 'school', name: 'College of Mount St. Joseph', where: 'Delhi Township, west of Cincinnati. Now Mount St. Joseph University',
    sources: [['Mount St. Joseph University', 'https://www.msj.edu/about/history-and-heritage/'], ['Wikipedia: Mount St. Joseph University', 'https://en.wikipedia.org/wiki/Mount_St._Joseph_University']],
    test: (t, age) => MSJ.of(t, age).college, places: ['mater-dei-chapel'],
    img: (f, i, text) => /College of Mount St\.? Joseph|Mount St\.? Joseph College|Mater Dei/i.test(text && text[f] || '') || MSJ_COLLEGE_IMG.includes(f),
    about: ['Five women in the family graduated from here, across three generations: Rosemary O\u2019Shaughnessy in 1938, Papa\u2019s sister Betty in 1949, Rosemary\u2019s daughter Mary Anne (\u201cSam\u201d) in 1970, Bill\u2019s wife Mary Beth in 1977, and their daughter Kristen in 2007.',
      'The Sisters of Charity of Cincinnati opened the college in 1920 with 20 students, beside their <a href="#inst-msj-academy">academy for girls</a> on the hill above the Ohio River. It moved to its own campus nearby in 1962 and took the name Mount St. Joseph University in 2014.',
      'Sam was married in its Mater Dei Chapel in 1971 by her Jesuit uncles.']},
  {id: 'msj-academy', group: 'school', name: 'Mount St. Joseph Academy', where: 'Delhi Township, west of Cincinnati',
    test: (t, age) => MSJ.of(t, age).academy,
    img: (f, i, text) => /Mount St\.? Joseph Academy/i.test(text && text[f] || '') || MSJ_ACADEMY_IMG.includes(f),
    about: ['The Sisters of Charity\u2019s girls\u2019 school on the hill above the Ohio River. Both O\u2019Shaughnessy sisters came here from Lawrenceburg: Celeste around 1930, and Rosemary, who graduated in 1934 with a scholarship to the <a href="#inst-msj">College of Mount St. Joseph</a> next door.']},
  {id: 'notre-dame', group: 'school', name: 'Notre Dame schools', where: 'Cincinnati, Newport and South Bend',
    rx: /notre dame/i,
    about: ['Several family members went to schools named for Notre Dame: the Sisters of Notre Dame de Namur\u2019s academies in Cincinnati, the Academy of Notre Dame of Providence in Newport, Mount Notre Dame Academy, and the University of Notre Dame in Indiana. The rows below say which one each person attended.']},
  {id: 'uc', group: 'school', name: 'University of Cincinnati', where: 'Clifton, Cincinnati',
    rx: /university of cincinnati|\bUC\b/i, paper: /University of Cincinnati/i,
    about: ['Medical school, art school and night school for the family: Dr. Richard Schmidt graduated from its College of Medicine and later taught there, Celeste O\u2019Shaughnessy studied applied arts, and Ted Schmidt took evening business courses. In our own time, Jim Landers graduated in June 2004 and Patrick Oelrich in 2007, and Patrick finished law school here in 2015.']},
  {id: 'villa-madonna', group: 'school', name: 'Villa Madonna', where: 'Covington and Villa Hills, Kentucky',
    rx: /villa madonna|thomas mo+re/i, ocr: /Villa Madonna/i,
    about: ['Villa Madonna Academy and Villa Madonna College, which became Thomas More College in 1968. Celeste O\u2019Shaughnessy chaired the college\u2019s art department, and her aunt Mother Celeste was a trustee.']},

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
    rx: /aloysius'? ?(orphan|asylum|society)|orphan society|orphanage/i, paper: /Aloysius/i,
    about: ['A Catholic orphanage that two family lines supported: Gerhardt Schmidt was a trustee, and both J.J. Schmidt and William H. Wenning belonged to its orphan society.']},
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
      'william-j-schmidt-ii': 'A captain who worked in logistics in Vietnam.',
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
        'On Mary Beth\u2019s side, her father [[john-a-braeuning|Jack Braeuning]] served in Patton\u2019s Third Army in the invasion of Europe, according to his 2008 obituary.']},
      // Bill's start date and unit are left out until Jim confirms them
      {h: 'Bill in Vietnam', imgs: ['images/sam/sam-04.png'], text: [
        'A generation later it was the turn of Papa\u2019s son [[william-j-schmidt-ii|Bill]]. He finished at {{xavier|Xavier}} in June 1969 with a degree in business administration, and he served in Vietnam with the Air Force from 1968 to 1972. He worked in logistics and held the rank of captain.',
        'In May 1971, when his sister [[mary-ann-schmidt-benedict|Sam]] was married, the Enquirer\u2019s report of the wedding listed both her brothers by rank: Capt. Thomas Joseph Schmidt Jr. and Lt. William John Schmidt II.']},
    ]},

  {id: 'gustav-bruhl', title: 'Dr. Gustav Bruhl: physician, poet and world traveler', years: '1826\u20131903',
    dek: 'Bill\u2019s great-great-grandfather meant to settle in St. Louis. Low water on the Ohio River kept him in Cincinnati, where he fought cholera, helped found a hospital, wrote poetry under a secret name and set off to study the ancient Americas.',
    people: ['gustavus-bruhl', 'magdalena-reis-bruhl', 'fannie-bruhl-wenning', 'william-h-wenning', 'charles-w-bruhl', 'theodore-a-bruhl', 'dr-theodore-wenning'],
    // who the story is really about, with the line shown at the top of their page
    about: {
      'gustavus-bruhl': 'He fought cholera, helped found a hospital and wrote poetry under a secret name.',
    },
    insts: ['st-marys-hospital', 'uc', 'xavier'],
    hero: 'research/gustav-bruhl-portrait-wikimedia.jpg', heroPos: '50% 38%',
    captions: {
      'research/gustav-bruhl-findagrave-104597860-6.jpeg': 'Obituary in The Cincinnati Lancet-Clinic, 14 March 1903, pages 284\u2013286',
      'images/bruhl/bruhl-08.png': 'His impressions of Brigham Young, The Tennessean 6/9/1871',
    },
    more: ['images/bruhl/bruhl-03.png', 'images/bruhl/bruhl-09.png', 'research/gustav-bruhl-findagrave-104597860-4.jpeg', 'research/gustav-bruhl-findagrave-104597860-7.png', 'research/gustav-bruhl-findagrave-104597860-9.jpeg', 'research/gustav-bruhl-findagrave-104597860-3.jpg'],
    sources: [
      ['Max Kade Institute, University of Wisconsin: Gustav Br\u00fchl', 'https://mki.wisc.edu/gustav-bruhl-1826-1903/'],
      ['Wikipedia: Gustav Br\u00fchl', 'https://en.wikipedia.org/wiki/Gustav_Br%C3%BChl_(author)'],
      ['Deutsche Biographie: Gustav Br\u00fchl', 'https://www.deutsche-biographie.de/sfz6048.html'],
      ['Score of \u201cWeihe der K\u00fcnste\u201d (IMSLP)', 'https://imslp.org/wiki/Weihe_der_K%C3%BCnste_(Elsenheimer,_Nicholas_J.)'],
      ['City death record, University of Cincinnati', 'https://drc.libraries.uc.edu/items/aa98eac1-0c12-456d-af4c-94382df34bd9'],
      ['Appletons\u2019 Cyclop\u00e6dia of American Biography, 1600\u20131889', ''],
      ['Daniel Drake and His Followers, 1785\u20131909', ''],
      ['Marriage record, passport applications and census records in the family notes', ''],
    ],
    chapters: [
      {h: 'Stopped by low water', imgs: ['research/gustav-bruhl-portrait-wikimedia.jpg'], text: [
        '[[gustavus-bruhl|Gustav Bruhl]] was born on 31 May 1826 in Herdorf, in Rhenish Prussia. He studied medicine in Munich, Halle and Berlin, and in 1848 he sailed from Antwerp to practice in St. Louis. He never got there. The Ohio River was too low to travel on, and a relative in Cincinnati talked him into staying.',
        'He opened his practice in the West End, a part of town so far from the business center that people called it \u201cTexas.\u201d In January 1850 he married [[magdalena-reis-bruhl|Magdalena Reis]]. They had five children: Leo, Fannie, Charles, Theodore and Oscar, who died of typhoid at six. The Bruhls stayed in the West End for the rest of their lives.']},
      {h: 'A hundred visits a day', imgs: ['research/gustav-bruhl-findagrave-104597860-6.jpeg'], text: [
        'For years he was the only German doctor on the western side of the city. When cholera broke out he worked day and night among the sick, and he came out of it with one of the largest practices in Cincinnati. His obituary in the Lancet-Clinic, a medical journal, says he often made a hundred visits a day, on top of the patients who came to his office.',
        'In 1858 a group of German nuns from Aachen arrived to found a hospital that would take patients of any creed or nationality. He gave them money and his time, and for a while he was the only doctor they had. It became {{st-marys-hospital|St. Mary\u2019s Hospital}}, on Betts Street. His son-in-law [[william-h-wenning|Dr. William H. Wenning]] and grandson [[dr-theodore-wenning|Dr. Theodore Wenning]] both practiced there after him.',
        'He traveled to Prague and Vienna to learn to use the laryngoscope, soon after it was invented, and was the first to bring it to Cincinnati. He taught it at the Miami Medical College. The Ohio Medical College offered him a chair in obstetrics and he turned it down, partly because he was shy of lecturing in English with a heavy accent.']},
      {h: 'The poet called Kara Giorg', text: [
        'In German he had no such shyness. He published his poems as \u201cKara Giorg,\u201d Serbian for Black George, and many of his close friends did not know for years that he was the author. <i>Poesien des Urwalds</i> (Poems of the Primeval Forest) came out in 1871. The Cincinnati Post later counted him among the six foremost German-American poets.',
        'His poem \u201cWeihe der K\u00fcnste\u201d (The Glorification of the Arts) became the text of a cantata by N. J. Elsenheimer. It won the Alms prize and was first performed at the great Cincinnati Saengerfest, the German singing festival, in June 1899. The score survives.',
        'He edited <i>Der Deutsche Pionier</i>, a magazine of German settlers\u2019 history, from 1869 to 1871, and he founded the German Literary Club. He sat on the first board of trustees of what became the {{uc|University of Cincinnati}} and examined teachers for the public schools. He was a founder and the first president of the Peter Claver Society, which worked for the education of Black children. In 1871 the Democrats nominated him for state treasurer.']},
      {h: 'From Alaska to Patagonia', imgs: ['images/bruhl/bruhl-08.png'], text: [
        'Editing the <i>Pionier</i> turned him toward history, first of the German settlers and then of the people who were here long before them. He traveled the length of the Americas to study their ancient civilizations, and he wrote two large books, <i>Die Culturv\u00f6lker Alt-Amerikas</i> (The Civilized Peoples of Ancient America) and <i>Zwischen Alaska und Feuerland</i> (Between Alaska and Tierra del Fuego), published in 1896.',
        'He did not hide his opinions. In 1871 he stopped in Salt Lake City and called on Brigham Young. He told readers of a Cincinnati German paper, the Volksfreund, that the Mormon leader had \u201ca real boorish appearance,\u201d and that \u201cthe actual moving genius of Mormondom had to be sought elsewhere.\u201d',
        'In March 1896, at 69, he sailed for Egypt and the Holy Land. He was caught in a furious rainstorm near Jerusalem, and he blamed it for his poor health from then on. The next year he lectured at {{xavier|St. Xavier College}}, in German, on \u201cAthens: The Eye of Hellas.\u201d']},
      {h: 'Among his books', imgs: ['images/bruhl/bruhl-04.png', 'images/bruhl/bruhl-10.png', 'research/gustav-bruhl-findagrave-104597860-10.jpg'], text: [
        'Magdalena died in April 1891, and he retired soon after. He spent his last years with his library, one of the most valuable private collections on the early Americas. The Post, in an article headed \u201cWidely Known in the German Universities,\u201d said he was better known in Heidelberg than at home. It also called him a woman-hater. When someone toasted women at a banquet, he is supposed to have said: \u201cThe toast was all right, but not the subject.\u201d',
        'On 16 February 1903 he spent the morning with his little granddaughter Regina, who was visiting from Zanesville with her father, [[charles-w-bruhl|Charles]]. After dinner he went to the library to read. A few minutes later she went in to ask him for a story and found him on the floor by the bookcase, its glass door broken. He had had a stroke as he reached for a book. He was 76.',
        'The funeral was at St. Edward\u2019s Church, and he is buried at St. Mary Cemetery in St. Bernard. The city\u2019s German daily, the Volksblatt, wrote that he \u201calways had an open hand for the needy\u201d and \u201cnever made any display of his charities.\u201d',
        'His daughter [[fannie-bruhl-wenning|Fannie]] had married Dr. Wenning. Their daughter [[elsa-wenning-schmidt|Elsa]] married [[jj-schmidt|J.J. Schmidt]], the <<ice-cream|ice cream maker>>, and was Papa\u2019s mother.']},
    ]},
];

/* Pets shown in the lower half of Bill's fan chart (not people, so they have no page) */
window.PETS = [
  {id: 'pet-molly', name: 'Molly', kind: 'dog', owner: 'kristen-schmidt', note: 'Kristen and Pat\u2019s dog'},
];
