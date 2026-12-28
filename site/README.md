# Site (mockup v1, 2026-12-19)

Static site for GitHub Pages. One page (`index.html`) with views picked by the URL hash:
`#home`, `#fan` (Dad), `#fan-<id>`, `#person-<id>`, `#people`, `#wall`, `#map`, `#xavier`, `#later`.

- `src/`: index.html, style.css, app.js (no build step, no libraries).
- `tools/clip_subjects.json`: who each clipping is really about. A person page shows a clipping only when they are a subject of it, not when it just names them.
- `tools/row_clips.json`: clippings for timeline entries that the build can't match by paper and date, plus matches to leave out.
- Sources that are only a person, a note document or the family tree are not shown (`clean_source` in build.py).
- `tools/build.py`: reads `converted/` + `data/family.json`, writes `dist/` (data/site.json, web-sized JPEGs in img/, copies src/).
- `tools/family_photos.json`: scanned family photos (files in `patrick-2026-12/` under the research images folder), with caption, date and people.
- `brown-family-2026-12/` in the same folder: Juliane and Larry's family photos, listed in the same file. The children show birth years only (`BIRTH_YEAR_ONLY` in build.py).
- `landers-family-2026-12/` in the same folder: Jim and Laura's family photos, handled the same way.
- `oelrich-family-2026-12/` in the same folder: Kristen and Patrick's photos, handled the same way.
- `bill-service-2026-12/` in the same folder: Bill's 1972 medal certificate and citation. The certificate's private number is covered; never replace it with an uncovered copy.
- `family-feedback-2026-12/` in the same folder: photos emailed to the family feedback address.
- `src/feedback.js`, `src/feedback.css`: the "Know something about this?" form on people, stories, clippings and the footer. Comments are emailed by Web3Forms; photos go from the visitor's own mail app.
- `src/photo-review/`: temporary page where Kristen and Patrick check names. Delete the folder (here and in `docs/`) when they are done.
- `tools/portraits.json`: hand-picked portrait crops per person (fractions of the source image).

Rebuild from `working/`: `python3 -I site/tools/build.py converted data/family.json site/dist research-images`

The last argument is the folder of photos found online (Find a Grave and similar). `tools/research_photos.json` lists each one with its person, caption and credit; leave the argument off to build without them.
Preview locally: `cd site/dist && python3 -m http.server`, then open http://localhost:8000
Map base layers (only when they change): `node site/tools/basemap.cjs <us-atlas> <world-atlas> <topojson-client.js> site/dist` using the npm packages us-atlas@3.0.1, world-atlas@2.0.2, topojson-client@3.1.0 (unpack with `npm pack`). Writes data/basemap.json (kept in docs/data/ in the repository). `src/vendor/d3.min.js` is d3 7.9.0, used by the map only.
Needs Python 3 with Pillow. Nothing under `converted/` or `raw inputs/` is changed.
