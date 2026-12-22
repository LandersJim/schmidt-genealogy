# Family data

- `family.json`: one structured file for the site. 216 people (73 with their own page, 139 named only in someone else's notes, marked `stub`), 67 families (couples and their children), 136 places (cleaned from 238 raw spellings, each with coordinates and a precision level), and a census index by year.
- Questions and assumptions for Jim: `working/open-questions.md`.
- Sources: the person pages plus the two family-tree PDFs (transcribed in `converted/sources/family-trees.md`).
- **Rule (Jim, 2026-12-22, replaces the 2026-12-19 rule):** the trees are the source of truth for *relationships*. Their birth and death years may be slightly off, so where the tree, the notes and outside records (city birth/death records, church registers, Find a Grave, obituaries; see `research/findings.md`) disagree, the best-supported date is used. Each such date carries `source`, `basis` (why) and `others` (the other values seen). The decisions are in `DATES` at the end of `_tools/family_curated.py`.
- `_tools/`: `family_curated.py` (hand-read names, relationships, marriages, places, guesses) and `build_family.py` (reads the person pages, pulls birth/death/funeral/burial/census/residence/school rows, merges the curated facts, runs consistency checks).

Rebuild from the `working/` folder: `python3 -I data/_tools/build_family.py converted data`

## Shape of family.json

- `people[]`: `id` (same as the page id), `name` {full, display, given, middle, birth_surname, married_surname, prefix, suffix}, `nicknames`, `also_known_as`, `sex`, `birth`/`death` {date, approx, place, source, url, links[{label, url}], basis, others[{date, source}], guess, page_says}, `funeral`, `burial`, `parents`, `spouses`, `children`, `siblings`, `parent_family`, `residences`, `census`, `schools`, `religious_life`, `page` (markdown page under converted/), `images` (paths under converted/, with link strength and caption), `note`, `guess`, `stub`.
- `families[]`: `id`, `partners`, `children` (each may carry a `guess`), `marriage` {date, place, source}, `order` (1st/2nd marriage), `ended`.
- `places[]`: each distinct place as written, with what happened there (birth, death, residence, census, marriage, funeral, burial) and who. `lat`/`lng` are empty until geocoded.
- `census{year: [...]}`: every census row, grouped by year, with address where one was given.

Dates are ISO (`1850`, `1917-09`, `1903-02-06`, ranges `1937/1965`). `approx: true` marks approximate dates. A `guess` field always says why.

## Places and the map

`_tools/places_curated.py` maps every raw place spelling onto one real place, with town or neighbourhood coordinates. `_tools/geocode.py` looks up street addresses (US Census geocoder) and churches, cemeteries and streets (OpenStreetMap Nominatim), and saves the results in `_tools/geocode_cache.json`. Hand-checked positions are in `PINS` in `places_curated.py` (they win over the cache), known-wrong lookups in `NO_PIN`, and the short explanations shown on the map in `GEONOTES`. Rerun `build_family.py` afterwards to apply them. Only place queries are sent. Each place has `precision` (how exact it is now) and `target_precision` (what a lookup should reach).

## Source links (Jim, 2026-12-22: "link it out")

Every record that has a web address carries `url` (the main link) and `links[{label, url}]`, and `source` stays as the citation text. The links come from addresses written in the notes, from `refs` in `family_curated.py` (`uc:` city record, `fag:` Find a Grave memorial, `cna:` Catholic News Archive, or a full URL) and from `_tools/research_links.json`, a snapshot of the links in `research/findings.md`. `research` holds the internal finding ids and isn't for display. Each person has `sources` (every link used for them), `extra_timeline` (dated facts from the research) and `about` (undated facts).
