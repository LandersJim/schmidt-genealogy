#!/usr/bin/env python3
"""Build the review list from one source file.

Source:  data/review/items.json  (open questions, assumptions, things left out)
         data/review/resolved.md (the "Resolved" section, kept by hand)
Writes:  data/open-questions.md  (the readable list)
         docs/review/items.json  (data for the review page at docs/review/)

To settle an item, add "resolved": "<what was decided> (<who>, <date>)" to it in
items.json and run this script. It moves to the top of the Resolved section and
drops off the review page. Then copy data/open-questions.md to the shared folder.
"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = json.loads((ROOT / 'data/review/items.json').read_text())
SITE = json.loads((ROOT / 'docs/data/site.json').read_text())
PAGE = 'https://landersjim.github.io/schmidt-genealogy/review/'
LINES = {'schmidt': 'Schmidt', 'oshaughnessy': "O'Shaughnessy and Daly", 'wenning': 'Wenning',
         'bruhl': 'Bruhl', 'uihlein': 'Uihlein and Wetterer', 'braeuning': 'Braeuning'}
images = {k.split('/')[-1].rsplit('.', 1)[0]: v for k, v in SITE['images'].items()}
people = {p['id'] for p in SITE['people']}

def check(it):
    for l in it.get('links', []):
        h = l['href']
        if h.startswith('#person-') and h[8:] not in people:
            raise SystemExit(f"{it['id']}: no person {h}")
    for d in it.get('docs', []):
        if d not in images:
            raise SystemExit(f"{it['id']}: no image {d}")
    for l in it.get('lines', []):
        if l not in LINES:
            raise SystemExit(f"{it['id']}: unknown family line {l}")

items = SRC['items']
for it in items:
    check(it)
open_items = [i for i in items if not i.get('resolved')]
done = [i for i in items if i.get('resolved')]

# ---- review page data ----
out = []
for it in open_items:
    x = {k: v for k, v in it.items() if k != 'docs'}
    x['docs'] = [{'href': f'../#clip-{d}', 'src': '../' + images[d]['src'],
                  'caption': images[d].get('caption') or d} for d in it.get('docs', [])]
    out.append(x)
for page in (ROOT / 'docs/review/items.json', ROOT / 'site/src/review/items.json'):
    page.parent.mkdir(exist_ok=True)
    page.write_text(json.dumps({'updated': SRC['updated'], 'lines': LINES, 'items': out}, ensure_ascii=False, indent=0))

# ---- markdown list ----
site = 'https://landersjim.github.io/schmidt-genealogy/'
def links(it):
    parts = [f"[{l['label']}]({site + l['href'] if l['href'].startswith('#') else l['href']})" for l in it.get('links', [])]
    parts += [f"[{images[d].get('caption') or d}]({site}#clip-{d})" for d in it.get('docs', [])]
    return (' Links: ' + ', '.join(parts) + '.') if parts else ''
def fam(it): return ', '.join(LINES[l] for l in it['lines'])
md = ['# Open questions and assumptions', '',
      f"Last updated {SRC['updated']}. Generated from `data/review/items.json` by `site/tools/build_review.py`: edit that file, not this one.", '',
      f"**Who answers what (Jim, 2026-12-28):** genealogy questions are for Kristen, on the review page {PAGE} (filters by family line, links to each page and document, buttons to confirm or correct). Only site design questions are for Jim. Photo questions are on the photo review page instead.", '',
      'Numbers: new questions take the next free number (next: Q108). Next assumption: A26. Next left-out item: L12.', '', '---', '',
      '## For Jim (site design)', '', 'Nothing open right now.', '', '---', '',
      '## For Kristen', '']
for it in [i for i in open_items if i['type'] == 'question']:
    s = f"- **{it['id']}. {it['title']}** ({fam(it)}). {it['background']} *{it['site']}* **Question:** {it['ask']}"
    for r in it.get('table', []):
        s += f"\n  - {r[0]}: {r[1]} ({r[2]})" + (f" [source]({r[3]})" if r[3] else '')
    md.append(s + links(it))
md += ['', '---', '', '## Assumptions to check', '', 'These are on the site now. Kristen can mark each one correct or not right on the review page.', '']
for it in [i for i in open_items if i['type'] == 'assumption']:
    md.append(f"- **{it['id']}.** {it['title']}" + (f" *({it['note']})*" if it.get('note') else '') + f" ({fam(it)})." + links(it))
md += ['', '---', '', '## Left out on purpose', '', "Things I found or was sent and decided not to put on the site, and why. Kristen can say \"please add\" on the review page.", '']
for it in [i for i in open_items if i['type'] == 'leftout']:
    md.append(f"- **{it['id']}. {it['title']}** ({fam(it)}). {it['background']}" + links(it))
md += ['', '---', '']
res = (ROOT / 'data/review/resolved.md').read_text().splitlines()
newly = [f"- **{i['id']}.** {i['title']} {i['resolved']}" for i in done]
md += res[:2] + newly + res[2:]
(ROOT / 'data/open-questions.md').write_text('\n'.join(md).rstrip() + '\n')
print(f"{len(open_items)} open ({sum(i['type']=='question' for i in open_items)} questions, "
      f"{sum(i['type']=='assumption' for i in open_items)} assumptions, {sum(i['type']=='leftout' for i in open_items)} left out), {len(done)} resolved")
