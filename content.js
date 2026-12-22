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
      'Papa was sophomore and senior class president here and played on the football team. His brother Fr. Robert came back to chair the philosophy department, the O\u2019Shaughnessy brothers graduated a generation earlier, and William H. Wenning was its oldest alumnus when he died in 1935. Bill graduated in 1968.'],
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
    rx: /summit/i, about: ['Founded in 1890 by the Sisters of Notre Dame de Namur. Mom, Mary Beth Braeuning, graduated from Summit in 1973.', 'So far the notes have only this one Summit connection. Yearbook pages or clippings would fill this page out.']},
  {id: 'msj', group: 'school', name: 'Mount St. Joseph', where: 'Delhi Township, west of Cincinnati',
    rx: /mount st\.? joseph|\bMSJ\b|mater dei/i, places: ['mater-dei-chapel'], ocr: /Mount St\.? Joseph|Mater Dei/i,
    about: ['The Sisters of Charity\u2019s academy and college on the hill above the Ohio River. Both O\u2019Shaughnessy sisters went to the academy: Celeste around 1930, and Rosemary, who graduated in 1934 with a scholarship to the college. Papa\u2019s sister Betty graduated from the college magna cum laude in 1949.', 'Papa\u2019s daughter Mary Anne (\u201cSam\u201d) was married in its Mater Dei Chapel in 1971 by her three Jesuit uncles.']},
  {id: 'notre-dame', group: 'school', name: 'Notre Dame schools', where: 'Cincinnati, Newport and South Bend',
    rx: /notre dame/i,
    about: ['Several family members went to schools named for Notre Dame: the Sisters of Notre Dame de Namur\u2019s academies in Cincinnati, the Academy of Notre Dame of Providence in Newport, Mount Notre Dame Academy, and the University of Notre Dame in Indiana. The rows below say which one each person attended.']},
  {id: 'uc', group: 'school', name: 'University of Cincinnati', where: 'Clifton, Cincinnati',
    rx: /university of cincinnati|\bUC\b/i, paper: /University of Cincinnati/i,
    about: ['Medical school, art school and night school for the family: Dr. Richard Schmidt graduated from its College of Medicine and later taught there, Celeste O\u2019Shaughnessy studied applied arts, and Ted Schmidt took evening business courses.']},
  {id: 'villa-madonna', group: 'school', name: 'Villa Madonna', where: 'Covington and Villa Hills, Kentucky',
    rx: /villa madonna|thomas mo+re/i, ocr: /Villa Madonna/i,
    about: ['Villa Madonna Academy and Villa Madonna College, which became Thomas More College in 1968. Celeste O\u2019Shaughnessy chaired the college\u2019s art department, and her aunt Mother Celeste was a trustee.']},

  /* ---- parishes ---- */
  {id: 'sacred-heart', group: 'parish', name: 'Sacred Heart Church', where: 'Marshall Avenue, Camp Washington, Cincinnati',
    rx: /sacred heart/i, not: /novitiate|academy/i, places: ['sacred-heart-church'],
    about: ['The Camp Washington parish of Gerhardt and Angela Schmidt, on the same street as the family dairy. Their funerals were here, and so were those of their daughters Lillian, Mayme and Clara and of their sons-in-law Joseph Kiefer and George Tobin. Mayme\u2019s husband William Meyer was the church organist until 1960.']},
  {id: 'immaculate-conception', group: 'parish', name: 'Immaculate Conception, Newport', where: 'Newport, Kentucky',
    rx: /immaculat/i, places: ['immaculate-conception-newport'], ocr: /Immaculat/i,
    about: ['The O\u2019Shaughnessy parish in Newport. Peter O\u2019Shaughnessy taught boys at its school when he first arrived from Ireland, married Emma Daly here on 30 July 1874, served as treasurer until the $62,000 church debt was paid off in 1895, and gave the stained glass window of the Immaculate Conception in 1896. Emma played the organ here for about 30 years.',
      'Their daughters went to Immaculata Academy across the street.']},
  {id: 'st-lawrence', group: 'parish', name: 'St. Lawrence Church', where: 'Lawrenceburg, Indiana',
    rx: /st\.? lawrence/i, places: ['st-lawrence-church'],
    about: ['The parish of the three O\u2019Shaughnessy distiller brothers after the family business moved to Lawrenceburg. William Peter was a trustee, Victor a member for more than 50 years, and William\u2019s children Rosemary, Celeste and Don went to St. Lawrence School.']},

  /* ---- Jesuit houses and convents ---- */
  {id: 'jesuits', group: 'religious', name: 'Jesuit houses', where: 'Ohio, Indiana, Illinois and Michigan',
    rx: /milford novit|novitiate|entered milford|jesuit|west baden|loyola|brebeuf|colombiere|columbiere|john carroll|ignatius high|bellarmine|provincial of (the )?society|society of jesus/i,
    not: /milford retreat|stock farm|milford farm|st\.? andrew/i,
    places: ['milford-novitiate', 'west-baden-college', 'bellarmine-chapel'],
    about: ['Three of Dad\u2019s uncles became Jesuit priests: Papa\u2019s brothers <a href="#person-fr-robert-schmidt-sj">Fr. Robert</a> and <a href="#person-fr-william-schmidt-sj">Fr. William Schmidt</a>, and Rosemary\u2019s brother <a href="#person-donald-oshaughnessy">Fr. Don O\u2019Shaughnessy</a>. Between them they lived and taught in most of the Chicago Province\u2019s houses. Their story is told in <a href="#story-jesuits">Three Jesuits</a>.'],
    houses: [
      ['Milford Novitiate', 'Milford, Ohio. Where all three began, and where Fr. Robert is buried.', /milford|novitiate/i],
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
    about: ['Founded in 1858\u20131859 by the Sisters of the Poor of St. Francis in the West End. Dr. Gustavus Bruhl helped organize it and was one of its physicians. His grandson Dr. Theodore Wenning was its vice president in the mid-1930s.']},
  {id: 'st-aloysius', group: 'care', name: 'St. Aloysius Orphanage', where: 'Cincinnati',
    rx: /aloysius'? ?(orphan|asylum|society)|orphan society|orphanage/i, paper: /Aloysius/i,
    about: ['A Catholic orphanage that two family lines supported: Gerhardt Schmidt was a trustee, and both J.J. Schmidt and William H. Wenning belonged to its orphan society.']},
];

window.STORIES = [
  {id: 'ice-cream', title: 'From milk wagon to ice cream maker', years: '1867\u20131979',
    dek: 'Three generations of Schmidts in the Cincinnati dairy business, from a Camp Washington dairy barn to J.J. Schmidt Inc. on Central Avenue.',
    people: ['gerhardt-schmidt', 'angela-nadermann-schmidt', 'jj-schmidt', 'thomas-j-schmidt', 'ted-schmidt'],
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
      {h: 'J.J. Schmidt Inc.', imgs: ['images/jj-schmidt/jj-schmidt-08.png', 'images/jj-schmidt/jj-schmidt-05.png'], text: [
        'In March 1938, after 13 years running French-Bauer, J.J. resigned \u201cto engage in other business\u201d and would not say what it was. In 1939 he founded J.J. Schmidt Inc. at 2133 Central Avenue, later known for Sterling Ice Cream and Snowman novelties.',
        '[[thomas-j-schmidt|Papa]] quit his job to help get it started. His obituary says he drove a truck, kept the books and worked in sales and manufacturing. After the Army Air Corps he came back in 1946 to work alongside his father and his brother [[ted-schmidt|Ted]]. The 1950 census lists Papa as treasurer of an ice cream manufacturer, working 60 hours a week.',
        'J.J. died in 1961 at 85. Papa and Ted ran the company together until they sold it in 1979.']},
    ]},

  {id: 'distillers', title: 'The distillers of Newport and Lawrenceburg', years: '1865\u20131958',
    sources: [['Rossville Distillery, sold to Seagram in September 1933 (Pre-Pro distillery database)', 'https://www.pre-pro.com/midacore/view_distillery.php?did=DST499'], ['\u201cThe Spirits of Lawrenceburg\u201d historical marker: the 1932 fire', 'https://indianaplaces.blogspot.com/2016/10/dearborn-county-historical-markers_14.html']],
    dek: 'Peter O\u2019Shaughnessy came from Tullamore, Ireland, and rose from parish schoolteacher to partner in James Walsh & Co. His three sons carried the business through Prohibition, the industrial alcohol years and the sale to Seagram.',
    people: ['peter-oshaughnessy', 'emma-daly-oshaughnessy', 'victor-oshaughnessy', 'william-peter-oshaughnessy', 'eugene-oshaughnessy'],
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

  {id: 'jesuits', title: 'Three Jesuits', years: 'from 1929',
    dek: 'Two of Papa\u2019s brothers and one of Rosemary\u2019s became Jesuit priests: a philosopher, a school founder, and a teacher of boys for nearly forty years.',
    people: ['fr-robert-schmidt-sj', 'fr-william-schmidt-sj', 'donald-oshaughnessy', 'jj-schmidt', 'elsa-wenning-schmidt', 'mary-ann-schmidt-benedict'],
    insts: ['jesuits', 'st-x', 'xavier', 'msj'],
    hero: 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-19.png',
    chapters: [
      {h: 'Fr. Robert Schmidt, the philosopher', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-12.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-11.png'], text: [
        '[[fr-robert-schmidt-sj|Bob]] was J.J. and Elsa\u2019s second son, born in 1909. At {{st-x|St. X}} he played in the orchestra and was on the debate team. At the college he was sophomore class president and competed in the intercollegiate Latin contest. In September 1929 he joined the Jesuits at the Milford novitiate.',
        'His training took him far from home. He earned Latin degrees from Xavier, studied French at the University of Poitiers in 1935, and took a degree at the Jesuit college on the island of Jersey in 1937. He was ordained in 1942 and earned a doctorate in philosophy at the University of Toronto.',
        'For 17 years he taught metaphysics at West Baden College in Indiana. He translated part of St. Thomas Aquinas\u2019s <i>Truth</i> and wrote <i>The Domain of Logic According to Saint Thomas Aquinas</i>. In 1964 he came home to Xavier, where he chaired the philosophy department from 1967. His sister Betty remembered that he \u201cbaptized our babies, married our young and buried our loved ones. And he never forgot a birthday.\u201d He died in 1999 at 90.']},
      {h: 'Fr. William Schmidt, the builder', imgs: ['images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-20.png', 'images/schmidt-uncles-and-aunt/schmidt-uncles-and-aunt-22.png'], text: [
        '[[fr-william-schmidt-sj|Bill]], born in 1911, followed his brother to St. X and then to Milford in 1930. He earned a master\u2019s at Loyola in Chicago with a thesis on Plato\u2019s use of the Socratic method, and he was ordained at West Baden in 1943.',
        'He was a gifted administrator. He served as treasurer and assistant to the president at John Carroll University in Cleveland, then came back in 1950 as president of {{st-x|St. Xavier High School}}. In 1954 the head of the order named him Provincial of the Chicago Province, putting him at the head of the Jesuits of the Chicago Province.',
        'He then founded Brebeuf Preparatory School in Indianapolis and was its first president from 1962 to 1968. He died in Oak Park, Illinois, in 1978, and his funeral was in the St. Xavier High School chapel.']},
      {h: 'Fr. Don O\u2019Shaughnessy, the teacher', imgs: ['images/oshaughnessy-brothers/oshaughnessy-brothers-24.png'], text: [
        '[[donald-oshaughnessy|Donald Julius O\u2019Shaughnessy]], born in 1923, was the youngest son of William Peter and Marie. The 1937 flood closed {{st-lawrence|St. Lawrence School}} during his last year there, so he finished eighth grade with a tutor. He went on to {{st-x|St. X High School}} and spent a year at Xavier. On August 8, 1942, he entered the Jesuit novitiate at Milford. The Aurora Bulletin noted that he would be a priest \u201cafter 13 years\u2019 study.\u201d',
        'He studied at West Baden and taught at St. Ignatius High School in Cleveland. A 1955 Lawrenceburg clipping appears to report his ordination. Then came the work of his life: more than 30 years at Loyola Academy in Wilmette, Illinois, with a stint at Brebeuf in between. His later years were spent at the Colombiere Center in Michigan and other Jesuit communities.']},
      {h: 'Together', imgs: ['images/jj-schmidt/jj-schmidt-06.png', 'images/sam/sam-02.png'], text: [
        'On J.J. and Elsa\u2019s 50th wedding anniversary in August 1956, which was also J.J.\u2019s 80th birthday, Fr. Robert said the anniversary Mass at the Church of the Nativity, with Fr. William assisting.',
        'In May 1971 all three priests stood together at the altar. Papa\u2019s daughter [[mary-ann-schmidt-benedict|Mary Anne]] married Paul Benedict in the Mater Dei Chapel at {{msj|Mount St. Joseph}}. The Cincinnati Enquirer noted that Fr. William performed the ceremony, \u201cassisted by the Rev. Robert W. Schmidt and the Rev. Donald J. O\u2019Shaughnessy, all uncles of the bride.\u201d']},
    ]},
];

/* Pets shown in the lower half of Bill's fan chart (not people, so they have no page) */
window.PETS = [
  {id: 'pet-molly', name: 'Molly', kind: 'dog', owner: 'kristen-schmidt', note: 'Kristen and Pat\u2019s dog'},
];
