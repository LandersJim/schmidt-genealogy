# Schmidt Genealogy

A website documenting the family history of William J. Schmidt II, built from newspaper clippings, census rows, yearbooks, family trees and photographs gathered by the family.

The site is not meant to be found yet: every page carries a `noindex` tag and `docs/robots.txt` blocks search engines and AI crawlers. Remove both at launch.

## Layout

| Folder | What it is |
|---|---|
| `docs/` | The built website. Generated: don't edit by hand. GitHub Pages serves a copy of it from the `gh-pages` branch: after changing `docs/` on main, run `git subtree split --prefix docs -b pages && git push origin pages:gh-pages`. |
| `site/` | Site source (`src/`: HTML, CSS, JavaScript) and build tools (`tools/`). See `site/README.md`. |
| `site/src/census.js` | Census households, put together by hand from the census rows. After changing it or the notes, run `node site/tools/check_census.mjs`. |
| `data/family/` | `family.json` (people, families, places with coordinates, census) and the scripts that build it. |
| `data/converted/` | The research notes converted to Markdown, image manifests, text read from the clippings (`ocr/`), and the scripts that made them. The full-size PNG images and the original Word and Excel files are kept off GitHub. |
| `data/open-questions.md` | Open questions and assumptions to check. |

## Rebuild the site

```
python3 -I site/tools/build.py <converted folder with images/> data/family/family.json docs
```

The converted folder must include `images/` (full-size PNGs, kept on the family laptop in `working/converted`). The map's base layers (`docs/data/basemap.json`) only need rebuilding if they change; see `site/README.md`.
