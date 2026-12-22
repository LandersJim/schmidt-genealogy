// Check site/src/census.js against the census rows in docs/data/site.json.
// Usage: node site/tools/check_census.mjs [docs/data/site.json]
import fs from 'node:fs';
import vm from 'node:vm';
const root = new URL('../../', import.meta.url);
const ctx = {window: {}};
vm.runInNewContext(fs.readFileSync(new URL('site/src/census.js', root), 'utf8'), ctx);
const site = JSON.parse(fs.readFileSync(process.argv[2] || new URL('docs/data/site.json', root), 'utf8'));
const P = Object.fromEntries(site.people.map(p => [p.id, p])), places = new Set(site.places.map(p => p.id));
const isRow = r => /^1[89]\d0$/.test(r.date || '') && /census/i.test(r.source || '');
const rows = site.people.flatMap(p => (p.timeline || []).filter(isRow).map(r => `${p.id} ${r.date}`));
const count = {}; rows.forEach(r => count[r] = (count[r] || 0) + 1);
const used = {}, bad = [], keys = new Set();
for (const h of ctx.window.CENSUS) {
  const at = `${h.y} ${h.t}`;
  if (keys.has(h.y + h.f)) bad.push(`${at}: two households share the key ${h.f}`);
  keys.add(h.y + h.f);
  if (!ctx.window.CENSUS_YEARS[h.y]) bad.push(`${at}: no year entry`);
  if (h.pl && !places.has(h.pl)) bad.push(`${at}: unknown place ${h.pl}`);
  for (const [id, , flag] of h.m) {
    if (!P[id]) { if (!id.includes(' ')) bad.push(`${at}: unknown person ${id}`); continue; }
    const k = `${id} ${h.y}`, b = +(P[id].birth?.date || '').slice(0, 4), d = +(P[id].death?.date || '').slice(0, 4);
    if (b > h.y || (d && d < h.y)) bad.push(`${at}: ${id} was not alive`);
    if (flag && count[k]) bad.push(`${at}: ${id} is flagged ${flag} but has a row`);
    if (!flag && !count[k]) bad.push(`${at}: ${id} has no row`);
    if (!flag) used[k] = (used[k] || 0) + 1;
  }
}
for (const k in count) if (used[k] !== count[k]) bad.push(`row ${k}: ${count[k]} in the notes, ${used[k] || 0} on the page`);
console.log(`${ctx.window.CENSUS.length} households, ${rows.length} census rows`);
console.log(bad.length ? bad.join('\n') : 'All rows placed.');
process.exit(bad.length ? 1 : 0);
