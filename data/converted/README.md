# Converted genealogy data (passes one and two)

Built 2026-12-19 from `raw inputs/` (nothing there was changed). Pass two (same day) added the text read from every image, caption fixes and a people index keyed to `working/data/family.json`. Laid out to drop into the site repository later.

## What is here

| Folder | Contents |
|---|---|
| `people/` | One markdown page per person (74 pages) with YAML front matter, a timeline table (Date / As written / Age / Event / Source), the notes from the bottom of each tab (parents, children, residences...), linked images, and any stray cells. `people/index.csv` lists them all. |
| `images/<doc>/` | 412 unique image files pulled from the 26 Word docs (using `Book Pages_updated.docx` in place of `Book Pages_.docx`), with Word's crops applied. Named `<doc>-NN` by position in the first doc they appear in. |
| `manifests/` | One CSV per Word doc (plus `all-images.csv`): every image placement with file, caption, how the caption was matched, crop, duplicate flag, linked people and topic. |
| `sources/` | Each Word doc as markdown, in order: images, captions and any typed text (e.g. the WWI, St. Mary's and James Walsh write-ups). |
| `context/historical-timeline.md` | `Dad Timeline.xlsx`, treated as historical context rather than family events. |
| `ocr/<doc>/` | The text read from each image by OCR (Tesseract 5), one `.txt` per image file. Machine-read, so expect errors, especially on faded or handwritten records. Also shown under each image on the `sources/` pages. |
| `index/` | People to files, keyed by the ids in `working/data/family.json` (all 202 people, not only the 74 with pages): `people-files.csv` / `.json` (one row per person and file, with link strength and why) and `files-people.csv` (one row per image: caption, kind, people). |
| `data/` | `docs.json` (raw extraction), `ocr-mentions.json` (names found in the image text) and `stats.json`. |
| `_tools/` | The scripts that produced all of this, so it can be re-run when the raw files change. Order: `extract_docs.py <raw> <out>`, `ocr_all.sh` (needs Tesseract; paths at the top), `index_people.py <out> <family.json>`, `build.py <raw> <out> <family.json>`. Hand-checked caption fixes live in `caption_fixes.py`. |

## Counts

- **People:** 74 pages = 51 from their own tab (the Wenning "Other kids" tab is split into 5), 22 spouses from the side columns of a tab, 1 stub (Sam, who has no tab). 1387 timeline rows in all.
- **Images:** 439 placements in the Word docs, 412 unique files after removing 27 duplicates. 98 unique images had a Word crop applied (104 placements carry crop settings; 5 of those only pad the edge, so there is nothing to trim).
- **Captions:** 334 images have their own caption directly below; 99 sat in a run of images that share the caption below the run; 6 have no caption. Pass two fixed 26 captions in those runs from the image text (the Word doc's caption is kept in the `caption_in_word` column); the other 73 read as pieces of one clipping.
- **Kinds (unique images):** 355 clipping or document, 29 photo or image (little or no text), 11 yearbook page, 9 probate record, 4 death certificate, 2 cemetery record, 1 marriage record, 1 military record. See the `kind` column; the newspaper wall can leave out records and yearbook pages.
- **Image links to people:** 174 confirmed, 655 likely, 188 uncertain, covering 363 unique images and 131 people. 37 images are linked to no person or topic (see below).
- **Text:** all 412 images read; 283 of them name at least one family member (676 clear mentions, 173 where two relatives share the name).
- **Dates:** 96 marked `~` (approximate or inferred) and 9 marked `?` (could not be normalised; the original is kept).

## How links were made

- **confirmed:** the caption's date and paper match a source cited on that person's tab (e.g. caption "The Kentucky Post 6/15/1895" and a row whose source is "The Kentucky Post 6/15/1895").
- **confirmed (label):** a label Jim added under the image in the Word doc names the person (so far only in `Book Pages_updated.docx`).
- **confirmed (pass two):** for the 26 fixed captions, the image text shows who the item is about (checked by hand, listed in `_tools/caption_fixes.py`).
- **likely:** the image is in a Word doc devoted to that person (Papa, Celeste, Mom, Sam, Rosemary Schmidt, Peter O'Shaughnessy, JJ Schmidt, Ice cream Co, WWI, William P O'S & Marie U).
- **uncertain:** the caption date matches a cited date but the paper differs, or the image is in a doc mostly about that person (Eugene O'Shaughnessy, Gerhardt Schmidt, Wetterer) and dated within their lifetime.
- **likely (named in text):** the person's name appears in the image text: given name or nickname + surname, initials + surname ("J. J. Schmidt"), "SURNAME, Given" (yearbook lists), or "Mrs. <husband's name>" for wives. Surnames are matched loosely to survive OCR errors ("Sehmidt", "O'Shnughnessy"). Only people alive at the item's date count (born by then, died no more than 3 years before, or "the late ..."). Married names only count after the wedding. Where two relatives fit, context picks one if it can (Jr./Sr., Rev./Mother, "Miss", only one of them an adult); otherwise both get an **uncertain** link that names the other.
- Not linked: book-pages 1, bruhl 2, gerhardt-schmidt 1, oshaughnessy-brothers 5, oshaughnessy-girls 3, schmidt 3, schmidt-uncles-and-aunt 9, uihlein 6, wenning 7. Most are neighbouring stories, ads or local events that name no relative.

## Changes

- **2026-12-19, pass two.** OCR of every image; 26 captions fixed from the image text (Papa 4-8 are 1933 and 1935 Musketeer yearbook pages; Gerhardt 6 is his 1923 death notice and 12-15 his estate papers; Gerhardt/JJ 23 is the 1938 "Milk Firm" story; probate papers, death certificates and later obituaries in other runs); a `kind` for every image; names found in the text added as links; the family-id index in `index/`. New questions for Jim are Q59-Q65 in `working/open-questions.md`.
- **2026-12-24, Kristen's 23.docx.** Added 35 new images as `images/kristen-2026-12/` (447 unique images in all) and swapped in her better scans for `gerhardt-schmidt-17`, `ice-cream-co-02` and `papa-03`. Captions, manifests, links to people and page rows were updated by `_tools/add_kristen_2026_12.py`. The counts higher up this page are from before this.
- **2026-12-19, Book Pages.** `Book Pages_updated.docx` replaces `Book Pages_.docx`, which is now skipped. It has the same 12 images, but one moved: the old image 6 (Rosemary's birth certificate) is now image 12, and old images 7 to 12 are now 6 to 11. The new labels are kept in the manifests (`label` column) and on `sources/book-pages.md`, and they link 10 of the 12 images to people. Labels are also picked up in other docs where extra short lines follow a caption (Bruhl 5, Peter O'Shaughnessy 3, O'Shaughnessy Girls 21, Uihlein 18).
- **2026-12-19, Don.** Middle name Julius added to his page.

## Date rules

- Output is ISO: `1850`, `1917-09`, `1903-02-06`; ranges as `1858/1870`.
- Excel had turned month-only entries like "8/1904" into the 1st of the month. Those show as `1904-08 ~` with the stored value under "As written".
- Seasons ("Summer 1921"), a trailing "?" ("1942?") and a year borrowed across a range ("July 23 - 8/5/1948") are marked `~`.
- Anything else ("???", "WWII", "Summer 1938, '40, '43") is `?` with the original kept. Rows keep the spreadsheet order; they are not re-sorted.

## Tabs

| Workbook | Tab | Result | Notes |
|---|---|---|---|
| Schmidt.xlsx | Gerhardt | converted | 24 timeline rows; spouse Angela (Eugel) Nadermann Schmidt: 25 rows |
| Schmidt.xlsx | John | converted | 50 timeline rows; spouse Elsa Wenning Schmidt: 20 rows |
| Schmidt.xlsx | Lillian | converted | 9 timeline rows |
| Schmidt.xlsx | Mary | converted | 18 timeline rows; spouse William Anthony Meyer: 10 rows |
| Schmidt.xlsx | Clara | converted | 17 timeline rows; spouse Joseph Peter Kiefer: 14 rows |
| Schmidt.xlsx | Cecilia | converted | 18 timeline rows; spouse George Joseph Tobin: 10 rows |
| Schmidt.xlsx | Ted | converted | 32 timeline rows; spouse Clara Phyllis Schrand Schmidt: 12 rows |
| Schmidt.xlsx | Bob | converted | 46 timeline rows |
| Schmidt.xlsx | Bill | converted | 22 timeline rows |
| Schmidt.xlsx | Papa | converted | 21 timeline rows |
| Schmidt.xlsx | Dick | converted | 41 timeline rows; spouse Margaret "Peg" Manchester Schmidt: 23 rows |
| Schmidt.xlsx | Betty | converted | 25 timeline rows; spouse Robert Anthony Schoettinger: 12 rows |
| Schmidt.xlsx | Dad | converted | 22 timeline rows; spouse Mary Beth Schmidt (née Braeuning): 2 rows |
| O_Shaughnessy.xlsx | Peter + Emma | converted | 51 timeline rows; spouse Emma Daly O'Shaughnessy: 28 rows |
| O_Shaughnessy.xlsx | Victor | converted | 37 timeline rows; spouse Agnes L. Haverscek O'Shaughnessy: 17 rows; 20 stray cells kept in conversion notes |
| O_Shaughnessy.xlsx | Mary | converted | 20 timeline rows; spouse James P. Tocher: 11 rows |
| O_Shaughnessy.xlsx | Rita | converted | 39 timeline rows; 17 stray cells kept in conversion notes |
| O_Shaughnessy.xlsx | Celeste | converted | 40 timeline rows; 15 stray cells kept in conversion notes |
| O_Shaughnessy.xlsx | Rosalia | converted | 28 timeline rows; spouse Samuel Ogden Bates: 19 rows |
| O_Shaughnessy.xlsx | John | converted | 1 timeline rows |
| O_Shaughnessy.xlsx | William Peter | converted | 28 timeline rows; spouse Marie Agatha Uihlein O'Shaughnessy: 15 rows |
| O_Shaughnessy.xlsx | Eugene | converted | 44 timeline rows; spouse Florence Emily Semrad O'Shaughnessy: 18 rows; 24 stray cells kept in conversion notes |
| O_Shaughnessy.xlsx | Marie Celeste | converted | 40 timeline rows |
| O_Shaughnessy.xlsx | Rosemary | converted | 38 timeline rows |
| O_Shaughnessy.xlsx | William | converted | 27 timeline rows; spouse Ruth Klein O'Shaughnessy: 11 rows |
| O_Shaughnessy.xlsx | Larry | converted | 29 timeline rows; spouse Charlotte Bracke O'Shaughnessy: 9 rows |
| O_Shaughnessy.xlsx | Don | converted | 23 timeline rows |
| Wenning.xlsx | Wilhelm | converted | 22 timeline rows; spouse Elizabeth "Lizzy" Goas Wenning: 19 rows |
| Wenning.xlsx | William H | converted | 41 timeline rows; spouse Francisca "Fannie" Xavier Bruhl Wenning: 22 rows |
| Wenning.xlsx | Other kids | converted | 5 people on one tab, split into separate pages |
| Wenning.xlsx | Elsa Schmidt | skipped | Pointer only ("See JJSchmidt") plus one cell "449 Riddle Road"; Elsa is on the Schmidt.xlsx "John" tab |
| Wenning.xlsx | Theodore | converted | 13 timeline rows |
| Wenning.xlsx | Alma | converted | 10 timeline rows |
| Wenning.xlsx | Laura | converted | 18 timeline rows |
| Wenning.xlsx | Eleanor | converted | 33 timeline rows; spouse Edward I. Davies: 1 rows |
| Bruhl.xlsx | Gustavus | converted | 48 timeline rows; spouse Magdalena Reis Bruhl: 13 rows |
| Bruhl.xlsx | Leo | converted | 6 timeline rows |
| Bruhl.xlsx | Francis | skipped | Pointer only ("See William Wenning"); Fannie is on the Wenning.xlsx "William H" tab |
| Bruhl.xlsx | Charles W | converted | 25 timeline rows; spouse Catherine "Kittie" Elizabeth Deepe Bruhl: 7 rows |
| Bruhl.xlsx | Theodore A | converted | 12 timeline rows |
| Bruhl.xlsx | Oscar | converted | 4 timeline rows |
| Uihlein.xlsx | Philip | skipped | Empty tab |
| Uihlein.xlsx | Kate | skipped | Empty tab |
| Uihlein.xlsx | Juilius I | converted | 3 timeline rows |
| Uihlein.xlsx | Leo | converted | 3 timeline rows |
| Uihlein.xlsx | Maria | skipped | Empty tab |
| Uihlein.xlsx | Euphronia Rose | converted | 4 timeline rows |
| Uihlein.xlsx | Calmer | converted | 7 timeline rows |
| Uihlein.xlsx | Robert F | converted | 3 timeline rows |
| Uihlein.xlsx | Rose M | converted | 2 timeline rows |
| Uihlein.xlsx | Julius II | converted | 3 timeline rows |
| Uihlein.xlsx | Marie Agatha | skipped | Stub: only the fragment "Mai"; her notes are on the O_Shaughnessy.xlsx "William Peter" tab |
| Uihlein.xlsx | Julius P III | converted | 8 timeline rows |
| Uihlein.xlsx | Julius H | skipped | Empty tab |
| Uihlein.xlsx | Paul | skipped | Empty tab |

## Open questions

Kept in one shared list for Jim: `working/open-questions.md`.
