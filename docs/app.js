/* Schmidt family site: one page, views chosen by the URL hash.
   #home, #person-<id>, #fan-<id>, #tree-<id>, #clips-<id> (tabs of one person page; #fan and #tree are Dad's), #people, #wall, #clip-<file> (one clipping), #map, #map-<place>, #schools, #inst-<id> (#xavier),
   #stories, #story-<id>, #census, #census-<year>, #census-<year>-<household>, #later,
   #related-<id>--<id> (how two people are related; #related-<id> has the second box empty).
   Hand-written school and story text is in content.js, census households in census.js
   All data comes from data/site.json, built by tools/build.py. */
{
const ROOT_ID = 'william-j-schmidt-ii';
const FEATURED = ['william-j-schmidt-ii','mary-beth-braeuning-schmidt','thomas-j-schmidt','rosemary-oshaughnessy-schmidt',
  'jj-schmidt','elsa-wenning-schmidt','william-peter-oshaughnessy','marie-agatha-uihlein-oshaughnessy','peter-oshaughnessy',
  'emma-daly-oshaughnessy','william-h-wenning','fannie-bruhl-wenning','gerhardt-schmidt','gustavus-bruhl','mother-celeste-oshaughnessy','julius-uihlein-i'];
const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];

const view = document.getElementById('view');
let S, P = {}, IMG = {}, TEXT = null, wallState = {decade: null, paper: '', kind: '', q: '', shown: 48};
const KINDS = [['', 'Everything'], ['clipping', 'Clippings'], ['photo', 'Photos'], ['yearbook', 'Yearbooks'], ['record', 'Records'], ['grave', 'Gravestones']];
const KINDLABEL = {grave: 'gravestone'};
async function loadText() { if (!TEXT) { try { TEXT = await (await fetch('data/text.json')).json(); } catch { TEXT = {}; } } return TEXT; }

/* Sources: link any web address in a citation, showing the site's name; with a separate url, link the citation itself. */
const host = u => { try { return new URL(u).hostname.replace(/^www\./, ''); } catch { return 'link'; } };
const lnk = (u, t) => `<a href="${esc(u)}" target="_blank" rel="noopener">${esc(t)}</a>`;
function srcHtml(t, url) {
  t = String(t || '').trim().replace(/[;,]?\s*\(?research [A-Z]\d+(?:\s*(?:,|and)\s*[A-Z]?\d+)*\)?/g, '');
  const urls = t.match(/https?:\/\/[^\s;,)]+/g) || [];
  let h = urls.length ? t.split(/(https?:\/\/[^\s;,)]+)/).map((x, i) => i % 2 ? lnk(x, host(x)) : esc(x)).join('').replace(/^[\s;:,]+|[\s;:,]+$/g, '') : '';
  if (!urls.length) h = url && /^https?:/.test(url) ? lnk(url, t || host(url)) : esc(t);
  else if (url && !urls.includes(url)) h += ' \u00b7 ' + lnk(url, host(url));
  return h;
}
// marks for facts the research is only fairly sure of, and for estimated home dates
const PROB = '<span class="prob" title="The research is fairly but not fully sure of this">probably</span>';
const when2 = w => String(w).split('/').map(year).filter(Boolean).join('\u2013');
const evMark = e => (e.probably ? ' ' + PROB : '') + (e.when_estimated ? ' <span class="prob" title="Estimated period">estimated</span>' : '');
const srcUrl = o => o && (o.url || o.source_url || o.link) || null;
// A row, birth or death may also carry links: [{label, url}] or [[label, url]]; they are added after the citation.
const srcFor = o => { const ls = (o?.links || []).map(x => Array.isArray(x) ? x : [x.label || x.title, x.url]).filter(x => x[1]);
  const main = o?.source || srcUrl(o) ? srcHtml(o.source, srcUrl(o)) : '';
  return [main, ...ls.filter(([, u]) => !main.includes(esc(u))).map(([t, u]) => lnk(u, t || host(u)))].filter(Boolean).join(' \u00b7 '); };
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const year = d => { const m = /^(\d{4})/.exec(d || ''); return m ? +m[1] : null; };
function fmtDate(d) {
  if (!d) return '';
  const one = x => { const [y, m, dd] = x.split('-'); return dd ? `${+dd} ${MON[m - 1]} ${y}` : m ? `${MON[m - 1]} ${y}` : y; };
  return d.split('/').map(one).join(' to ');
}
const fullName = p => p.name.full || p.name.display;
// the name they went by, with the surname they were born with ("Elsa Wenning", "Rosemary O'Shaughnessy")
function fanName(p) {
  const n = p.name, ms = n.married_surname, bs = n.birth_surname;
  let s = n.display;
  if (ms && bs && ms !== bs) s = s.replace(new RegExp('\\s*' + ms.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '$'), '');
  if (bs && !s.includes(bs)) s += ' ' + bs;
  return s;
}
const initials = p => { const w = fanName(p).replace(/^(Dr|Fr|Rev|Capt|Mother|Sister|Sr)\.?\s+/i, '').split(' '); const v = w.filter(x => !/^(II|III|IV|Jr\.?|Sr\.?)$/.test(x)); return (v[0][0] + (v.length > 1 ? v.at(-1).replace(/^O'/, '')[0] : '')).toUpperCase(); };
function lifeYears(p) {
  const b = year(p.birth?.date), d = year(p.death?.date);
  if (!b && !d) return '';
  return `${b ? (p.birth.approx ? 'c.' : '') + b : '?'}\u2013${d || (b && b > 1925 ? '' : '?')}`;
}
const portrait = p => S.portraits[p.id];
// everyone with a portrait, the closest family first, then the featured ancestors who don't have one yet
const facesOfFamily = () => { const l = [...new Set([...FEATURED, ...Object.keys(S.portraits)])].map(id => P[id]).filter(p => p && !p.pet); return [...l.filter(portrait), ...l.filter(p => !portrait(p))]; };
const av = (p, cls = 'av') => { const pt = portrait(p); return `<span class="${cls}">${pt ? `<img src="${esc(pt.src)}" alt="" loading="lazy">` : esc(initials(p))}</span>`; };
const chip = (p, extra = '') => p ? (extra = extra || (nick(p) && !p.name.display.startsWith(nick(p) + ' ') ? `\u201c${nick(p)}\u201d` : ''), `<a class="chip" href="#person-${esc(p.id)}">${av(p)}<span>${esc(p.name.display)}<small>${esc([lifeYears(p), extra].filter(Boolean).join(' \u00b7 '))}</small></span></a>`) : '';
const nick = p => (p.nicknames || [])[0];

/* ---------- fan chart ---------- */
function ancestors(rootId, gens) {
  const slots = [];
  slots[1] = rootId;
  for (let n = 1; n < 2 ** (gens + 1); n++) {
    const p = P[slots[n]];
    if (!p) continue;
    const par = (p.parents || []).map(id => P[id]).filter(Boolean);
    const f = par.find(x => x.sex === 'M') || par.find(x => x.sex !== 'F' && x !== par.find(y => y.sex === 'F'));
    const m = par.find(x => x.sex === 'F') || par.find(x => x !== f);
    if (f) slots[2 * n] = f.id;
    if (m) slots[2 * n + 1] = m.id;
  }
  return slots;
}

function drawFan(svg, rootId, gens, onPick, selected, desc = false) {
  const W = svg.clientWidth || 600;
  const R = W / 2 - 4, cx = W / 2, cy = R + 4;
  const r0 = R * (gens >= 5 ? 0.14 : 0.17) * (desc ? 1.12 : 1);
  const wt = [0, 1, 1, 1.1, 1.45, 1.6].slice(1, gens + 1), tot = wt.reduce((a, b) => a + b, 0);
  const ring = g => { let r = r0; for (let i = 1; i < g; i++) r += (R - r0) * wt[i - 1] / tot; return [r, (R - r0) * wt[g - 1] / tot]; };
  // descendant rings: a bit deeper than the first ancestor rings, so names fit
  const dw = Math.min(R - r0, Math.max((R - r0) * 0.5, ring(1)[1] * 3.2));
  const H = desc ? cy + r0 + dw + 8 : R + 14;
  const slots = ancestors(rootId, gens);
  svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
  svg.setAttribute('height', H);
  const pt = (r, a) => [cx + r * Math.cos(a), cy + r * Math.sin(a)];
  const arc = (ri, ro, a0, a1) => {
    const [x0, y0] = pt(ro, a0), [x1, y1] = pt(ro, a1), [x2, y2] = pt(ri, a1), [x3, y3] = pt(ri, a0);
    const big = a1 - a0 > Math.PI ? 1 : 0;
    return `M${x0},${y0}A${ro},${ro} 0 ${big} 1 ${x1},${y1}L${x2},${y2}A${ri},${ri} 0 ${big} 0 ${x3},${y3}Z`;
  };
  const fit = (s, n) => s.length <= n ? s : s.slice(0, Math.max(1, n - 1)) + '\u2026';
  // one wedge: person p in ring [ri, ri+w] between angles a0 < a1; extra = a last small line
  const wedge = (id, ri, w, a0, a1, fill, extra, solid) => {
    const p = P[id], ro = ri + w, rm = ri + w / 2, span = a1 - a0, am = (a0 + a1) / 2;
    let deg = (am * 180 / Math.PI) % 360; if (deg < 0) deg += 360;
    const lower = deg < 180;
    const L = rm * span, tangent = L > w * 1.25;
    const [tx, ty] = pt(rm, am);
    const rot = lower ? (tangent ? deg - 90 : (deg > 90 ? deg + 180 : deg)) : (tangent ? deg + 90 : (deg < 270 ? deg + 180 : deg));
    const room = tangent ? L * 0.9 : w * 0.9, depth = tangent ? w : L;
    const fs = Math.max(11, Math.min(15, tangent ? w / 3.6 : L * 0.42, room / 6));
    const chars = Math.floor(room / (fs * 0.53));
    let lines = [];
    if (p) {
      const nm = fanName(p), yrs = extra || lifeYears(p);
      const parts = nm.split(' ');
      if (depth > fs * 3.4 && parts.length > 1) lines = [fit(parts.slice(0, -1).join(' '), chars), fit(parts.at(-1), chars)];
      else lines = [fit(nm.length <= chars ? nm : parts[0].replace(/\.$/, '') === parts[0] ? parts[0] : parts.slice(0, 2).join(' '), chars)];
      if (yrs && depth > fs * (lines.length + 1) * 1.15) lines.push(fit(yrs, Math.floor(room / (fs * 0.48))));
    } else if (depth > fs * 1.3 && !desc) lines = ['Unknown'];
    const lh = fs * 1.1, y0 = -((lines.length - 1) * lh) / 2, nb = p && lines.length > 1 ? lines.length - 1 : -1;
    const txt = lines.map((s, i) => `<tspan x="0" y="${(y0 + i * lh).toFixed(1)}" ${i === nb && (s === lifeYears(p) || extra) ? 'font-weight="400" opacity=".8"' : 'font-weight="600"'}>${esc(s)}</tspan>`).join('');
    return `<g class="slot ${p ? (p.stub && !solid ? 'stub' : '') : 'empty'} ${id && id === selected ? 'sel' : ''}" ${p ? `data-id="${esc(id)}" tabindex="0" role="button" aria-label="${esc(fullName(p))}"` : ''}>
      <path d="${arc(ri, ro, a0, a1)}" style="fill:${p ? fill : 'transparent'}"/>
      <text transform="translate(${tx.toFixed(1)},${ty.toFixed(1)}) rotate(${rot.toFixed(1)})" text-anchor="middle" dominant-baseline="middle" font-size="${fs.toFixed(1)}">${txt}</text></g>`;
  };
  let out = '';
  for (let g = 1; g <= gens; g++) {
    const count = 2 ** g, span = Math.PI / count, [ri, w] = ring(g);
    for (let k = 0; k < count; k++) {
      const line = g === 1 ? 0 : Math.floor(k / 2 ** (g - 2)) + 1;
      const a0 = Math.PI + k * span;
      out += wedge(slots[count + k], ri, w, a0, a0 + span, g === 1 ? 'light-dark(#efe8d6,#4b5a50)' : `var(--l${line})`);
    }
  }
  const root = P[rootId];
  const cfs = Math.max(12, Math.min(18, r0 / 5));
  const spouse = desc && (root.spouses || []).map(x => P[x.id]).find(Boolean);
  if (desc) {
    // lower half: children (with their spouses) and grandchildren, oldest on the left
    const kids = (root.children || []).map(id => P[id]).filter(Boolean).sort((a, b) => (a.birth?.date || '9').localeCompare(b.birth?.date || '9'));
    const pets = k => (window.PETS || []).filter(x => x.owner === k.id).map(x => P[x.id]);
    const share = kids.map(() => 1); // each daughter gets an equal slice
    const totS = share.reduce((a, b) => a + b, 0) || 1;
    const w1 = dw * 0.5, w2 = dw - w1;
    let at = Math.PI;
    kids.forEach((k, i) => {
      const span = Math.PI * share[i] / totS, a0 = at - span, a1 = at;
      const sp = (k.spouses || []).map(x => P[x.id]).filter(Boolean)[0];
      out += wedge(k.id, r0, w1, a0, a1, 'var(--d1)', sp ? '& ' + sp.name.display.split(' ')[0] : '', true);
      const gk = [...(k.children || []).map(id => P[id]).filter(Boolean).sort((a, b) => (a.birth?.date || '9').localeCompare(b.birth?.date || '9')), ...pets(k)];
      gk.forEach((c, j) => { const s2 = span / gk.length, b1 = a1 - j * s2; out += wedge(c.id, r0 + w1, w2, b1 - s2, b1, 'var(--d2)', c.pet ? '\u{1F43E} ' + c.pet.kind : '', true); });
      at = a0;
    });
  }
  out += `<g class="center slot ${rootId === selected ? 'sel' : ''}" data-id="${esc(rootId)}" tabindex="0" role="button" aria-label="${esc(fullName(root))}">
    <path d="M${cx - r0},${cy}A${r0},${r0} 0 0 1 ${cx + r0},${cy}Z" style="fill:var(--gold)"/>
    <text x="${cx}" y="${cy - r0 * 0.5}" text-anchor="middle" font-size="${cfs}" font-weight="700" style="fill:#1b1f1c">${esc(fanName(root).split(' ')[0])}</text>
    <text x="${cx}" y="${cy - r0 * 0.5 + cfs * 1.15}" text-anchor="middle" font-size="${cfs * 0.85}" style="fill:#1b1f1c">${esc(lifeYears(root))}</text></g>`;
  if (spouse) out += `<g class="center slot ${spouse.id === selected ? 'sel' : ''}" data-id="${esc(spouse.id)}" tabindex="0" role="button" aria-label="${esc(fullName(spouse))}">
    <path d="M${cx + r0},${cy}A${r0},${r0} 0 0 1 ${cx - r0},${cy}Z" style="fill:var(--d0)"/>
    <text x="${cx}" y="${cy + r0 * 0.42}" text-anchor="middle" font-size="${cfs}" font-weight="700" style="fill:#1b1f1c">${esc(fanName(spouse).split(' ').slice(0, -1).join(' ') || fanName(spouse))}</text>
    <text x="${cx}" y="${cy + r0 * 0.42 + cfs * 1.15}" text-anchor="middle" font-size="${cfs * 0.85}" style="fill:#1b1f1c">${esc(lifeYears(spouse))}</text></g>`;
  svg.innerHTML = out;
  svg.onclick = e => { const g = e.target.closest('[data-id]'); if (g) onPick(g.dataset.id); };
  svg.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { const g = e.target.closest('[data-id]'); if (g) { e.preventDefault(); onPick(g.dataset.id); } } };
  return slots;
}

function lineLegend(rootId) {
  const s = ancestors(rootId, 2);
  return [4, 5, 6, 7].map((n, i) => P[s[n]] ? `<span><i style="background:var(--l${i + 1})"></i>${esc(P[s[n]].name.birth_surname || P[s[n]].name.display)} line</span>` : '').join('');
}

/* ---------- views ---------- */
function home() {
  const root = P[ROOT_ID];
  const years = S.people.map(p => year(p.birth?.date)).filter(Boolean);
  const pick = f => IMG[f]?.src || '';
  // one thing from each part of the site, pictured by the thing itself; the menu holds the sections
  const cards = [
    ['#story-mother-celeste', 'Story', 'The distiller\u2019s daughter who gave away her jewels', 'At 23, Celeste O\u2019Shaughnessy left a fortune in Newport for the convent. She went on to lead it.', pick('images/oshaughnessy-girls/oshaughnessy-girls-01.png'), '50% 10px/min(68%, 250px) auto'],
    ['#clip-book-pages-05', 'Clipping', 'The front page on the day Bill was born', 'The Cincinnati Enquirer, 21 April 1946.', pick('images/book-pages/book-pages-05.png'), '50% 0'],
    ['#person-elsa-wenning-schmidt', 'Person', 'Elsa and J.J. in the church choir', 'She sang contralto and he sang bass in January 1905. They married the next year.', pick('images/wenning/wenning-32.png'), '50% 40%'],
    ['#census-1910-gerhardt', 'Census', 'Who lived in the old Schmidt homestead', 'The house on Riddle Road, and everyone in it when the census taker called in 1910.', pick('images/book-pages/book-pages-04.png'), '50% 28%'],
    ['#map-york-street-newport', 'Map', 'The O\u2019Shaughnessys\u2019 street in Newport', `York Street, one of ${S.places.length} homes, churches and cemeteries on the map.`, 'cards/map.jpg', '50% 50%'],
    ['#inst-st-x', 'School', 'Papa on the St. X basketball team', '\u201cA fast, heady forward,\u201d says the 1931 yearbook. See who else in the family went there.', pick('images/papa/papa-14.png'), '0 30%'],
  ];
  view.innerHTML = `
  <section class="hero band"><div>
      <h1>The family of William J. Schmidt II</h1>
      <p>Ice cream makers, distillers, doctors, Jesuits and nuns: five family lines from Germany and Ireland that met in Cincinnati, Newport and Lawrenceburg.</p>
      <div class="stats">
        <div><b>${S.people.length}</b><span>people</span></div>
        <div><b>${Object.keys(IMG).length}</b><span>clippings and photos</span></div>
        <div><b>${Math.min(...years)}</b><span>earliest birth</span></div>
      </div>
      <div class="btns"><a class="btn solid" href="#fan">See Bill\u2019s family</a><a class="btn" href="#person-thomas-j-schmidt">Meet Papa</a></div>
    </div>
    <div class="fanbox"><svg class="fan" id="homefan" role="img" aria-label="Fan chart of ${esc(fullName(root))}'s ancestors"></svg>
      <div class="legend">${lineLegend(ROOT_ID)}</div></div>
  </section>
  <section class="band"><div class="wrap">
    <div class="sechead"><h2>Ways in</h2></div>
    <div class="views ways">${cards.map(([h, k, t, d, img, at]) => `<a class="view" href="${h}"><span class="pic" style="background:url('${esc(img)}') ${at.includes('/') ? at : at + '/cover'} no-repeat #f1ede2"></span><div class="t"><span class="kind">${k}</span><h3>${t}</h3><p>${d}</p></div></a>`).join('')}</div>
  </div></section>
  <section class="band alt"><div class="wrap">
    <div class="sechead"><h2>Faces of the family</h2></div>
    <div class="faces">${facesOfFamily().map(p => `<a class="face" href="#person-${esc(p.id)}">${av(p)}<b>${esc(p.name.display)}</b><span>${esc(nick(p) ? `\u201c${nick(p)}\u201d ` : '')}${esc(lifeYears(p))}</span></a>`).join('')}</div>
  </div></section>
`;
  const f1 = document.getElementById('homefan');
  const go = id => location.hash = 'person-' + id;
  observe([f1], () => drawFan(f1, ROOT_ID, f1.clientWidth < 520 ? 3 : 4, go, null, false));
}

let ro;
function observe(els, draw) {
  ro?.disconnect();
  ro = new ResizeObserver(() => draw());
  els.forEach(e => ro.observe(e));
  draw();
}

// shown beside the fan chart and tree until someone is tapped: the page header already says who this page is about
const pickHint = '<h3>Who\u2019s who</h3><p class="muted" style="margin:0">Tap anyone in the chart to see who they are and open their page.</p>';

function fanTab(host, rootId) {
  let gens = innerWidth < 600 ? 3 : innerWidth < 1000 ? 4 : 5, sel = rootId;
  const dad = rootId === ROOT_ID;
  host.innerHTML = `<section class="fanpage band"><div class="wrap">
    ${dad ? '<p class="treeintro">His ancestors fan out above like branches. Below, his family with Marybeth spreads out like roots: their daughters, and their grandchildren.</p>' : ''}
    <div class="gens" role="group" aria-label="Generations shown">Generations
      ${[3, 4, 5].map(n => `<button data-g="${n}" aria-pressed="${n === gens}">${n}</button>`).join('')}</div>
    <div class="fanlayout"><div><svg class="fan" id="bigfan" role="img" aria-label="Fan chart"></svg>${dad ? rootsHtml() : ''}<div class="legend">${lineLegend(rootId)}</div></div>
    <aside class="fancard" id="fancard" aria-live="polite">${pickHint}</aside></div>
  </div></section>${dad ? famSection() : ''}`;
  const svg = document.getElementById('bigfan'), card = document.getElementById('fancard');
  const pick = id => { sel = id; draw(); showCard(id); };
  const draw = () => { drawFan(svg, rootId, gens, pick, sel, false); if (dad) drawRoots(pick, sel); };
  const showCard = id => personCard(card, id, id !== rootId && tabsOf(P[id]).fan ? `<a class="btn" href="#fan-${esc(id)}">Their fan chart</a>` : '');
  host.querySelectorAll('.gens button').forEach(b => b.onclick = () => {
    gens = +b.dataset.g;
    host.querySelectorAll('.gens button').forEach(x => x.setAttribute('aria-pressed', x === b));
    draw();
  });
  observe([svg], draw);
}

// the card beside the fan chart and the family tree
function personCard(card, id, btns) {
  const p = P[id];
  const kids = (p.children || []).length, clips = (p.images || []).length;
  const sp = (p.spouses || []).map(s => P[s.id]).filter(Boolean);
  card.innerHTML = `<div class="row">${av(p)}<div><h3 style="margin:0">${esc(fullName(p))}</h3>${p.name.birth_surname && p.name.married_surname && p.name.birth_surname !== p.name.married_surname ? `<div class="muted">born ${esc(p.name.birth_surname)}</div>` : ''}${nick(p) ? `<div class="muted">\u201c${esc(nick(p))}\u201d</div>` : ''}</div></div>
    <dl>${p.birth?.date ? `<dt>Born</dt><dd>${esc(fmtDate(p.birth.date))}${p.birth.place ? ', ' + esc(p.birth.place) : ''}</dd>` : ''}
    ${p.death?.date ? `<dt>Died</dt><dd>${esc(fmtDate(p.death.date))}${p.death.place ? ', ' + esc(p.death.place) : ''}</dd>` : ''}
    ${sp.length ? `<dt>Married</dt><dd>${sp.map(s => esc(s.name.display)).join(', ')}</dd>` : ''}
    ${kids ? `<dt>Children</dt><dd>${kids} in the records</dd>` : ''}
    ${p.pet || !clips ? '' : `<dt>Clippings</dt><dd>${clips}</dd>`}</dl>${p.pet ? `<p>${esc(p.pet.note)}</p>` : ''}
    <div class="btns"><a class="btn solid" href="#person-${esc(id)}">Open page</a>${p.pet ? '' : btns}</div>`;
}

/* ---------- family tree ----------
   Boxes and lines around one person. Their parents sit at the top, with direct ancestors above;
   brothers and sisters, spouses and descendants hang below. Parents are drawn side by side, everyone
   below them is one stacked card per couple, so no lines ever cross. #tree is Dad, #tree-<id> anyone. */
const TREE_STARTS = [[ROOT_ID, 'Bill\u2019s family'], ['jj-schmidt', 'Schmidt'], ['william-h-wenning', 'Wenning'], ['fannie-bruhl-wenning', 'Bruhl'],
  ['william-peter-oshaughnessy', 'O\u2019Shaughnessy'], ['julius-uihlein-i', 'Uihlein'], ['mary-beth-braeuning-schmidt', 'Marybeth\u2019s side']];
const TW = 172, TH = 60, TGAP = 14, TROW = 66; // box width and height, side gap, space between generations
let FAMOF = null; // child id -> family, partner id -> families
function famIndex() {
  if (FAMOF) return FAMOF;
  FAMOF = {child: {}, partner: {}};
  S.families.forEach(f => {
    (f.children || []).forEach(c => FAMOF.child[c.id] = {f, guess: c.guess || f.guess});
    f.partners.forEach(id => (FAMOF.partner[id] ||= []).push(f));
  });
  return FAMOF;
}
const byBirth = (a, b) => (P[a].birth?.date || '9').localeCompare(P[b].birth?.date || '9');
const treeKids = id => [...new Set((famIndex().partner[id] || []).flatMap(f => (f.children || []).map(c => c.id)))].filter(i => P[i]).sort(byBirth)
  .concat((window.PETS || []).filter(x => x.owner === id).map(x => x.id));
function coupleOf(childId) { // parents of childId, father first
  const c = famIndex().child[childId];
  const ids = c ? c.f.partners.filter(i => P[i]) : [];
  return ids.length ? {f: c.f, guess: c.guess, ids: ids.sort((a, b) => (P[a].sex === 'F') - (P[b].sex === 'F'))} : null;
}
function ancestorSet(id, out = new Set()) {
  out.add(id);
  coupleOf(id)?.ids.forEach(i => out.has(i) || ancestorSet(i, out));
  return out;
}
// Which of Dad's four grandparent lines a person was born into, for the same colors as the fan chart (0 = none or more than one)
let LINEOF = null;
function lineOf(id) {
  if (!LINEOF) {
    LINEOF = {};
    const s = ancestors(ROOT_ID, 2);
    [4, 5, 6, 7].forEach((n, i) => {
      if (!s[n]) return;
      const seen = new Set(), down = x => { if (seen.has(x)) return; seen.add(x); (LINEOF[x] ||= []).push(i + 1); treeKids(x).forEach(down); };
      ancestorSet(s[n]).forEach(down);
    });
  }
  return LINEOF[id]?.length === 1 ? LINEOF[id][0] : 0;
}

async function treeTab(host, focusId) {
  const phone = innerWidth < 700, here = location.hash;
  const label = p => `${fullName(p)}${lifeYears(p) ? ` (${lifeYears(p)})` : ''}`;
  host.innerHTML = `<section class="fanpage treepage band"><div class="wrap">
    <p class="treeintro">Tap a box to see who it is, or a round button to open more of the family. Drag to move around.</p>
    <div class="gens treestarts" role="group" aria-label="Jump to"><span style="flex:none">Jump to</span> ${TREE_STARTS.filter(([id]) => P[id] && (id === ROOT_ID || coupleOf(id))).map(([id, n]) => `<button data-to="${esc(id)}" aria-pressed="${id === focusId}">${esc(n)}</button>`).join('')}</div>
    <div class="fanlayout"><div>
      <div class="treebox" id="treebox"><div class="treeworld" id="treeworld"></div></div>
      <div class="gens treetools"><button id="tin" aria-label="Zoom in">+</button><button id="tout" aria-label="Zoom out">\u2212</button><button id="tfit">Fit all</button><button id="tall" aria-pressed="false">Open every branch</button></div>
    </div><aside class="fancard" id="treecard" aria-live="polite">${pickHint}</aside>
    <div class="treefoot"><input id="tfind" list="tnames" type="search" placeholder="Find a person" aria-label="Find a person"><datalist id="tnames">${S.people.map(p => `<option value="${esc(label(p))}">`).join('')}</datalist></div>
      <div class="legend"><span><i class="lg-direct"></i>Bill\u2019s direct line</span>${lineLegend(ROOT_ID)}<span><i class="lg-guess"></i>Not certain</span></div></div></div>
  </div></section>`;
  const box = document.getElementById('treebox'), world = document.getElementById('treeworld'), card = document.getElementById('treecard');
  const goTo = id => location.hash = id === ROOT_ID ? 'tree' : 'tree-' + id;
  host.querySelectorAll('.treestarts [data-to]').forEach(b => b.onclick = () => goTo(b.dataset.to));
  const find = document.getElementById('tfind');
  find.onchange = () => { const p = S.people.find(x => label(x) === find.value); if (p) goTo(p.id); };
  try { await loadScript('vendor/d3.min.js'); } catch { world.innerHTML = '<p style="padding:20px">Could not load the tree.</p>'; return; }
  if (location.hash !== here || !box.isConnected) return;

  const direct = ancestorSet(ROOT_ID), top = coupleOf(focusId);
  const gens = 1, readable = phone ? 0.8 : 0.72; // generations above the parents; smallest scale to open at
  let open, upOpen, sel = focusId, all = false, pos = {}, T = d3.zoomIdentity;
  const reset = () => {
    open = new Set([focusId]); upOpen = new Set();
    if (focusId === ROOT_ID || (!phone && !direct.has(focusId))) treeKids(focusId).forEach(k => open.add(k));
    // from an ancestor, keep the way down to Dad open
    if (direct.has(focusId)) (function down(id) { open.add(id); treeKids(id).filter(k => direct.has(k)).forEach(down); })(focusId);
  };
  reset();

  const rowOf = (id, cls, extra) => {
    const p = P[id], ln = lineOf(id);
    const sub = p.pet ? '\u{1F43E} ' + p.pet.kind : [lifeYears(p), extra].filter(Boolean).join(' \u00b7 ');
    return `<div class="tp ${cls} ${direct.has(id) ? 'direct' : ''} ${id === focusId ? 'focus' : ''} ${id === sel ? 'sel' : ''}" data-id="${esc(id)}" role="button" tabindex="0" style="--ln:${ln ? `var(--l${ln})` : 'transparent'}">
      ${portrait(p) ? av(p) : ''}<span class="tn"><b>${esc(fanName(p))}</b>${sub ? `<small>${esc(sub)}</small>` : ''}</span></div>`;
  };
  const wed = f => f?.marriage?.date ? 'm. ' + year(f.marriage.date) : '';

  function draw() {
    let html = '', lines = '';
    pos = {};
    const line = (x0, y0, x1, y1, ym, gold, guess) => lines += `<path class="${gold ? 'gold' : ''} ${guess ? 'guess' : ''}" d="M${x0},${y0}V${ym}H${x1}V${y1}"/>`;
    const at = (x, y, w, inner, cls = '') => html += `<div class="tu ${cls}" style="left:${x}px;top:${y}px;width:${w}px">${inner}</div>`;
    const knob = (x, y, act, id, text, aria, cls = '') => html += `<button class="tk ${cls}" style="left:${x}px;top:${y}px" data-${act}="${esc(id)}" aria-label="${esc(aria)}">${text}</button>`;

    // below: one stacked card per person with their spouses
    const down = id => {
      const p = P[id], fams = famIndex().partner[id] || [];
      const withKids = fams.filter(f => (f.children || []).length).length;
      const sp = fams.map(f => ({f, id: f.partners.find(x => x !== id && P[x])})).filter(x => x.id);
      const kids = treeKids(id), isOpen = all || open.has(id);
      return {id, p, sp, kids, withKids, isOpen, h: TH * (1 + sp.length), children: isOpen ? kids.map(down) : []};
    };
    const kidIds = top ? [...new Set(top.f.children.map(c => c.id))].filter(i => P[i]).sort(byBirth) : null;
    const root = d3.hierarchy(top ? {top, h: TH, children: kidIds.map(down)} : down(focusId));
    d3.tree().nodeSize([TW + TGAP, 1]).separation((a, b) => a.parent === b.parent ? 1 : 1.2)(root);
    const rowH = []; root.each(n => rowH[n.depth] = Math.max(rowH[n.depth] || 0, n.data.h));
    const rowY = [0]; rowH.forEach((h, i) => rowY[i + 1] = rowY[i] + h + TROW);
    root.each(n => {
      const y = rowY[n.depth], d = n.data, x = n.x;
      if (d.top) return;
      const c = famIndex().child[d.id];
      const other = n.parent?.data.withKids > 1 && c ? c.f.partners.find(i => i !== n.parent.data.id) : null;
      at(x - TW / 2, y, TW, rowOf(d.id, 'blood', other ? 'with ' + P[other].name.display.split(' ')[0] : '')
        + d.sp.map(s => rowOf(s.id, 'spouse', wed(s.f))).join(''));
      pos[d.id] = [x, y + TH / 2];
      d.sp.forEach((s, i) => {
        pos[s.id] ||= [x, y + TH * (i + 1.5)];
        if (coupleOf(s.id)) knob(x + TW / 2, y + TH * (i + 1.5), 'to', s.id, '\u2191', `Show ${P[s.id].name.display}'s own parents, brothers and sisters`, 'side');
      });
      if (d.kids.length) knob(x, y + d.h + 15, 'down', d.id, d.isOpen ? '\u2212' : `+${d.kids.length}`, `${d.isOpen ? 'Hide' : 'Show'} ${d.kids.length === 1 ? '1 child' : d.kids.length + ' children'} of ${d.p.name.display}`, d.isOpen ? 'on' : '');
      if (n.parent) {
        const pr = n.parent, y0 = pr.data.top ? TH / 2 : rowY[pr.depth] + pr.data.h, ym = y - 22;
        line(pr.x, y0, x, y, ym, direct.has(d.id) && (pr.data.top ? pr.data.top.ids.every(i => direct.has(i)) : direct.has(pr.data.id)), c?.guess);
      }
    });

    // above: parents side by side, then their parents
    if (top) {
      const CW = TW * 2 + 26;
      const up = (cp, child, g) => ({cp, child, children: cp.ids.filter(i => coupleOf(i) && (g < gens || upOpen.has(i))).map(i => up(coupleOf(i), i, g + 1))});
      const ur = d3.hierarchy(up(top, focusId, 0));
      d3.tree().nodeSize([CW + TGAP, 1]).separation(() => 1)(ur);
      ur.each(n => {
        const {cp, child} = n.data, x = n.x - ur.x + root.x, y = -n.depth * (TH + TROW + 6);
        const one = cp.ids.length === 1;
        const cx = i => one ? x : x + (i ? 1 : -1) * (TW / 2 + 13);
        n.px = x; n.py = y;
        if (!one) lines += `<path class="${cp.ids.every(i => direct.has(i)) ? 'gold' : ''}" d="M${x - 20},${y + TH / 2}H${x + 20}"/>`;
        cp.ids.forEach((id, i) => {
          at(cx(i) - TW / 2, y, TW, rowOf(id, 'blood', i ? wed(cp.f) : ''));
          pos[id] = [cx(i), y + TH / 2];
          if (coupleOf(id) && !n.data.children.some(k => k.child === id)) knob(cx(i), y - 13, 'up', id, '\u2191', `Show ${P[id].name.display}'s parents`);
        });
        if (n.parent) {
          const pi = n.parent.data.cp.ids.indexOf(child), po = n.parent.data.cp.ids.length === 1;
          const tx = n.parent.px + (po ? 0 : (pi ? 1 : -1) * (TW / 2 + 13));
          line(x, y + TH / 2, tx, n.parent.py, n.parent.py - 20, direct.has(child) && cp.ids.every(i => direct.has(i)), cp.guess);
          const more = new Set(cp.f.children.map(c => c.id)).size - 1;
          if (more > 0) knob(x, y + TH + 15, 'to', child, `+${more}`, `Show ${P[child].name.display}'s ${more} brothers and sisters`);
        }
      });
    }
    // draw gold lines last so they stay on top where lines share a stretch
    const ls = lines.match(/<path[^>]*>/g) || [];
    world.innerHTML = `<svg class="tlines" width="1" height="1" aria-hidden="true">${ls.filter(l => !l.includes('gold')).join('')}${ls.filter(l => l.includes('gold')).join('')}</svg>${html}`;
  }

  const zoom = d3.zoom().scaleExtent([0.03, 2])
    .filter(e => e.type === 'wheel' ? e.ctrlKey || e.metaKey : !e.button) // plain scrolling still moves the page
    .on('zoom', e => { T = e.transform; world.style.transform = `translate(${T.x}px,${T.y}px) scale(${T.k})`; });
  const bx = d3.select(box).call(zoom).on('dblclick.zoom', null);
  const bounds = () => {
    let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
    world.querySelectorAll('.tu').forEach(e => { x0 = Math.min(x0, e.offsetLeft); y0 = Math.min(y0, e.offsetTop); x1 = Math.max(x1, e.offsetLeft + e.offsetWidth); y1 = Math.max(y1, e.offsetTop + e.offsetHeight); });
    return [x0 - 20, y0 - 34, x1 + 20, y1 + 36];
  };
  function fit(minK = 0.03) {
    const W = box.clientWidth, H = box.clientHeight, [x0, y0, x1, y1] = bounds();
    const k0 = Math.min(W / (x1 - x0), H / (y1 - y0), 1), k = Math.max(k0, minK);
    let x = W / 2 - k * (x0 + x1) / 2, y = H / 2 - k * (y0 + y1) / 2;
    if (k > k0) { // too big to fit at a readable size: center on the person, without leaving empty edges
      const c = [...pos[focusId]], tx = top ? top.ids.reduce((a, i) => a + pos[i][0], 0) / top.ids.length : c[0];
      if (Math.abs(tx - c[0]) * k < W * 0.55) c[0] = (tx + c[0]) / 2; // the parents too, when both fit
      const keep = (t, lo, hi, size) => (hi - lo) * k <= size ? size / 2 - k * (lo + hi) / 2 : Math.min(-lo * k, Math.max(size - hi * k, t));
      x = keep(W / 2 - k * c[0], x0, x1, W); y = keep(H * 0.42 - k * c[1], y0, y1, H);
    }
    bx.call(zoom.transform, d3.zoomIdentity.translate(x, y).scale(k));
  }
  const redrawAt = id => { // keep the tapped box still while the tree changes around it
    const a = pos[id]; draw(); const b = pos[id];
    if (a && b) bx.call(zoom.transform, d3.zoomIdentity.translate(T.x + (a[0] - b[0]) * T.k, T.y + (a[1] - b[1]) * T.k).scale(T.k));
  };
  const showCard = id => personCard(card, id, `${id !== focusId && !P[id].pet ? `<a class="btn" href="#tree-${esc(id)}">Their tree</a>` : ''}`);
  const act = e => {
    const k = e.target.closest('.tk'), b = e.target.closest('.tp');
    if (k) {
      const {down, up, to} = k.dataset;
      if (to) return goTo(to);
      if (up) upOpen.add(up);
      if (down) {
        if (all) { all = false; document.getElementById('tall').setAttribute('aria-pressed', false); world.querySelectorAll('.tk.on').forEach(x => open.add(x.dataset.down)); }
        open.has(down) ? open.delete(down) : open.add(down);
      }
      redrawAt(down || up);
      world.querySelector(`.tk[data-${down ? 'down' : 'up'}="${CSS.escape(down || up)}"]`)?.focus({preventScroll: true});
    } else if (b) {
      sel = b.dataset.id;
      world.querySelectorAll('.tp').forEach(x => x.classList.toggle('sel', x.dataset.id === sel));
      showCard(sel);
    }
  };
  world.onclick = act;
  world.onkeydown = e => { if ((e.key === 'Enter' || e.key === ' ') && e.target.closest('.tp')) { e.preventDefault(); act(e); } };
  // tabbing to a box that is out of sight brings it into view
  box.addEventListener('focusin', e => {
    box.scrollTop = box.scrollLeft = 0;
    if (!e.target.matches(':focus-visible') || !world.contains(e.target)) return;
    const r = e.target.getBoundingClientRect(), o = box.getBoundingClientRect();
    const dx = r.left < o.left ? o.left - r.left + 20 : r.right > o.right ? o.right - r.right - 20 : 0, dy = r.top < o.top ? o.top - r.top + 20 : r.bottom > o.bottom ? o.bottom - r.bottom - 20 : 0;
    if (dx || dy) bx.call(zoom.transform, d3.zoomIdentity.translate(T.x + dx, T.y + dy).scale(T.k));
  });
  document.getElementById('tin').onclick = () => bx.call(zoom.scaleBy, 1.35);
  document.getElementById('tout').onclick = () => bx.call(zoom.scaleBy, 1 / 1.35);
  document.getElementById('tfit').onclick = () => fit();
  document.getElementById('tall').onclick = e => { all = !all; if (!all) reset(); e.currentTarget.setAttribute('aria-pressed', all); draw(); fit(readable); };
  draw();
  fit(readable);
}

/* ---------- person page ----------
   One page per person. The header stays put while the tabs swap what is below it:
   #person-<id> life, #fan-<id> fan chart, #tree-<id> family tree, #clips-<id> clippings and photos. */
const TABS = [['life', 'person', 'Life'], ['fan', 'fan', 'Fan chart'], ['tree', 'tree', 'Tree'], ['clips', 'clips', 'Clippings']];
const tabsOf = p => ({life: true, fan: p.id === ROOT_ID || !!(p.parents || []).some(i => P[i]), tree: !!famIndex().partner[p.id] || !!coupleOf(p.id), clips: imgsOf(p).length});
function imgsOf(p) {
  // only clippings the person is a subject of; build.py leaves out the ones that just name them
  return (p.images || []).map(i => ({...IMG[i.file], file: i.file, link: i.link})).filter(i => i.src);
}
// returns true when only the tab changed, so the page can keep its place
function person(id, tab = 'life') {
  if (P[id]?.pet) return petPage(P[id]);
  const p = P[id];
  if (!p) { view.innerHTML = `<section class="band wrap"><h1>Not found</h1><p><a href="#people">See everyone</a></p></section>`; return; }
  const has = tabsOf(p), same = view.querySelector('.phead')?.dataset.id === id;
  if (!has[tab]) tab = 'life';
  if (!same) view.innerHTML = personHead(p) + `<nav class="ptabs" aria-label="${esc(p.name.display)}"><div>${TABS.filter(([k]) => has[k]).map(([k, h, n]) => `<a href="#${h}-${esc(id)}" data-tab="${k}">${n}${k === 'clips' ? `<small>${has.clips}</small>` : ''}</a>`).join('')}</div></nav><div id="ptab"></div>`;
  view.querySelectorAll('.ptabs a').forEach(a => a.dataset.tab === tab ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  const host = document.getElementById('ptab');
  ({life: () => lifeTab(host, p), fan: () => fanTab(host, id), tree: () => treeTab(host, id), clips: () => clipsTab(host, p)})[tab]();
  personEnd(host, p);
  return same;
}

// the owner first, then their husband or wife
const ownersOf = x => [P[x.owner], ...(P[x.owner]?.spouses || []).map(s => P[s.id])].filter(Boolean);
const petsOf = id => (window.PETS || []).filter(x => ownersOf(x).some(p => p.id === id)).map(x => P[x.id]);
function petPage(p) {
  const pt = portrait(p), clips = Object.entries(IMG).filter(([, i]) => (i.people || []).some(x => x.id === p.id)).map(([file, i]) => ({...i, file, link: 'confirmed'}));
  view.innerHTML = `<section class="phead band" data-id="${esc(p.id)}">
    ${pt ? `<figure class="portrait" style="margin:0"><img src="${esc(pt.src)}" alt="Portrait of ${esc(p.name.display)}"></figure>` : '<div class="portrait mono" aria-hidden="true">\u{1F43E}</div>'}
    <div><h1>${esc(p.name.display)}</h1><div class="life">\u{1F43E} ${esc(p.pet.note)}</div></div>
    <p class="intro"><a class="kinlink" href="#tree-${esc(p.pet.owner)}">See ${esc(p.name.display)} on the family tree</a></p>
  </section>
  <section class="band"><div class="wrap"><div class="pgrid${clips.length ? '' : ' solo'}">
    ${clips.length ? `<div><h3>Photos</h3><div class="wall">${clips.map(clipCard).join('')}</div></div>` : ''}
    <div class="fam"><div><h3>Family</h3><div class="chips">${ownersOf(p.pet).map(x => chip(x)).join('')}</div></div></div>
  </div></div></section>`;
  bindClips();
}

function personHead(p) {
  const pt = portrait(p);
  const b = year(p.birth?.date), d = year(p.death?.date);
  const age = p.death?.age ? +p.death.age : b && d ? d - b - (p.birth.date.length > 4 && p.death.date.length > 4 && p.death.date.slice(5) < p.birth.date.slice(5) ? 1 : 0) : null;
  const parents = (p.parents || []).map(i => P[i]).filter(Boolean);
  const spouses = (p.spouses || []).map(s => [P[s.id], s]).filter(x => x[0]);
  const intro = [
    parents.length ? `${p.sex === 'F' ? 'Daughter' : p.sex === 'M' ? 'Son' : 'Child'} of ${parents.map(fullName).join(' and ')}` : '',
    ...spouses.map(([s, x]) => `married ${fanName(s)}${x.married ? ' in ' + year(x.married) : ''}`),
  ].filter(Boolean).join(', ').replace(/^m/, 'M');
  return `<section class="phead band" data-id="${esc(p.id)}">
    ${pt ? `<figure class="portrait" style="margin:0"><img src="${esc(pt.src)}" alt="Portrait of ${esc(fullName(p))}" title="${esc(pt.caption || '')}"></figure>` : `<div class="portrait mono" aria-hidden="true">${esc(initials(p))}</div>`}
    <div>
      <h1>${esc(fullName(p))}</h1>
      ${nick(p) ? `<div class="nick">\u201c${esc((p.nicknames || []).join('\u201d, \u201c'))}\u201d</div>` : ''}
      <div class="life">${[p.birth?.date && esc(`Born ${fmtDate(p.birth.date)}${p.birth.place ? ' in ' + p.birth.place : ''}`) + evMark(p.birth), p.death?.date && esc(`died ${fmtDate(p.death.date)}${age ? `, age ${age}` : ''}`) + evMark(p.death)].filter(Boolean).join(' \u00b7 ')}</div>
    </div>
    <p class="intro">${intro ? esc(intro).replace(/\.$/, '') + '.' : ''} ${p.statement ? '' : `<a class="kinlink" href="#related-${esc(p.id)}">How is ${esc(kinName(p.id).split(' ').length > 1 && !/^(Fr|Dr|Rev|Capt|Mother|Baby|Infant)/.test(kinName(p.id)) ? kinName(p.id).split(' ')[0] : kinName(p.id))} related to\u2026</a>`} </p>
  </section>`;
}

function clipsTab(host, p) {
  host.innerHTML = `<section class="band alt"><div class="wrap">
    <p class="muted" style="font-size:15px">Clippings, records and photos about ${esc(p.name.display)}. Tap one to read it full size.</p>
    <div class="wall">${imgsOf(p).map(clipCard).join('')}</div></div></section>`;
  bindClips();
}

function lifeTab(host, p) {
  const id = p.id, b = year(p.birth?.date), d = year(p.death?.date);
  const MINY = b && b < 1800 ? 1700 : 1800, MAXY = 2025, pct = y => ((Math.max(MINY, Math.min(MAXY, y)) - MINY) / (MAXY - MINY) * 100).toFixed(1);
  const living = b && !d && b >= 1925, endY = d || (living ? MAXY : b + 60);
  const parents = (p.parents || []).map(i => P[i]).filter(Boolean);
  const kids = (p.children || []).map(i => P[i]).filter(Boolean).sort((a, c) => (year(a.birth?.date) || 9999) - (year(c.birth?.date) || 9999));
  const sibs = (p.siblings || []).map(i => P[i]).filter(Boolean);
  const spouses = (p.spouses || []).map(s => [P[s.id], s]).filter(x => x[0]);

  // timeline with world events slotted in by year
  // some rows keep the event in the Source column ("Death of Father"): show it as the event
  const rows = (p.timeline || []).map(r => r.event ? {...r, kind: 'life'} : {...r, event: r.source, source: null, kind: 'life', fromSrc: true});
  const lo = b || year(rows.find(r => r.date)?.date), hi = d || 2026;
  const world = lo ? S.history.filter(h => year(h.date) >= lo && year(h.date) <= hi) : [];
  const merged = [...rows];
  world.forEach(h => {
    const y = year(h.date);
    const at = merged.findIndex(r => r.kind === 'life' && year(r.date) > y);
    merged.splice(at < 0 ? merged.length : at, 0, {...h, kind: 'world'});
  });
  const tl = merged.map(r => r.kind === 'world'
    ? `<li class="world"><span class="yr">${year(r.date)}</span><div class="ev"><b>In the world</b>${esc(r.event)}</div></li>`
    : `<li><span class="yr">${r.date ? year(r.date) + (r.approx ? '~' : '') : '\u2014'}</span><div class="ev">${r.fromSrc && !r.clips ? srcHtml(r.event) : evText(r)}${evMark(r)}${r.age && /^\d+$/.test(r.age) ? `<span class="age">age ${esc(r.age)}</span>` : ''}</div>${srcLine(r)}</li>`).join('');

  const stars = starsIn(id);
  host.innerHTML = `<section class="band"><div class="wrap">
    ${stars.length ? `<div class="stars">${stars.map(st => `<a class="star" href="#story-${esc(st.id)}"><span class="kind">Read the story</span><b>${esc(st.title)}</b><span>${esc(st.about[id])}</span></a>`).join('')}</div>` : ''}
    <div class="pgrid">
    <div>
      ${p.statement ? `<div class="statement">${p.statement.map(x => `<p>${esc(x)}</p>`).join('')}<div class="src">Source: ${esc(p.statement_source)}</div></div>` : ''}
      ${b ? `<div class="span" role="img" aria-label="Lifespan ${b} to ${d || (living ? 'today' : 'unknown')}"><i class="${d || living ? '' : 'open'}" style="left:${pct(b)}%;width:${(pct(endY) - pct(b)).toFixed(1)}%"></i></div><div class="ticks">${[1700, 1750, 1800, 1850, 1900, 1950, 2000].filter(y => y >= MINY).map(y => `<span style="left:${pct(y)}%">${y}</span>`).join('')}</div>` : ''}
      ${(ls => ls.length ? `<div class="lifesrc">Sources: ${ls.join(' \u00b7 ')}</div>` : '')([['Birth', p.birth], ['Death', p.death]].filter(([, e]) => e?.date && (srcFor(e) || e.clips)).map(([k, e]) => `${k}: ${[srcFor(e), clipLinks(e)].filter(Boolean).join(' \u00b7 ')}`))}
      ${p.bio ? `<div class="bio"><h3>${esc(p.bio.title)}</h3>${p.bio.text.map(x => `<p>${esc(x)}</p>`).join('')}<p class="biosrc">${esc(p.bio.note)}</p></div>` : ''}
      ${p.stub && p.note ? `<p class="muted">${esc(p.note)}</p>` : ''}
      ${rows.length ? `<label class="tlctl"><input type="checkbox" id="worldtoggle" checked> Show world events</label><ol class="tl" id="tl">${tl}</ol>` : ''}
      ${(p.about || []).length ? `<h3 style="margin-top:24px">More about ${esc(p.name.display.split(' ')[0])}</h3><ul class="about">${p.about.map(x => `<li>${evText(x)}${evMark(x)}${srcLine(x)}</li>`).join('')}</ul>` : ''}
      ${sourceList((p.sources || []).map(x => Array.isArray(x) ? x : [x.label || x.title, x.url]))}
    </div>
    <div class="fam">
      ${parents.length ? `<div><h3>Parents</h3><div class="chips">${parents.map(x => chip(x)).join('')}</div></div>` : ''}
      ${spouses.length ? `<div><h3>Married</h3><div class="chips">${spouses.map(([s, x]) => chip(s, x.married ? 'm. ' + fmtDate(x.married) : '')).join('')}</div></div>` : ''}
      ${kids.length ? `<div><h3>Children</h3><div class="chips">${kids.map(x => chip(x)).join('')}</div></div>` : ''}
      ${(l => l.length ? `<div><h3>Pets</h3><div class="chips">${l.map(x => chip(x, x.pet.kind)).join('')}</div></div>` : '')(petsOf(id))}
      ${sibs.length ? `<div><h3>Brothers and sisters</h3><div class="chips">${sibs.map(x => chip(x)).join('')}</div></div>` : ''}
      ${(p.schools || []).length ? `<div><h3>Schools</h3><div class="cards">${p.schools.map(s => `<div class="card"><div class="k">${esc(s.date ? year(s.date) : '\u2014')}</div><p>${esc(s.text)}${(ins => ins ? ` <a href="#inst-${ins.id}">${esc(ins.name)} page \u2192</a>` : '')(INSTS.find(i => instHit(i, s.text + ' ' + (s.source || ''), year(s.date) && year(p.birth?.date) ? year(s.date) - year(p.birth.date) : null)))}</p>${s.source || srcUrl(s) || s.clips ? `<p class="muted">${[s.source || srcUrl(s) ? srcHtml(s.source, srcUrl(s)) : '', clipLinks(s)].filter(Boolean).join(' \u00b7 ')}</p>` : ''}</div>`).join('')}</div></div>` : ''}
      ${storyLinks(storiesOf(id).filter(st => !st.about?.[id]))}
      ${instsOf(id).length ? `<div><h3>Schools, parishes and more</h3><div class="chips">${instsOf(id).map(i => `<a class="chip" style="padding-left:14px" href="#inst-${esc(i.id)}"><span>${esc(i.name)}<small>${esc(i.where)}</small></span></a>`).join('')}</div></div>` : ''}
      ${placesOf(id).length ? `<div><h3>Places</h3><div class="chips">${placesOf(id).map(([pl, roles]) => `<a class="chip" style="padding-left:14px" href="#map-${esc(pl.id)}"><span>${esc(pl.name)}<small>${roles}</small></span></a>`).join('')}</div></div>` : ''}
      ${censusCards(p)}
    </div>
  </div></div></section>`;
  // people known only from the family tree have nothing on the left: let the family fill the row
  const left = host.querySelector('.pgrid > div');
  if (!left.textContent.trim()) { left.parentNode.classList.add('solo'); left.remove(); }
  const t = document.getElementById('worldtoggle');
  if (t) t.onchange = () => document.querySelectorAll('#tl .world').forEach(li => li.hidden = !t.checked);
  openQs(host, p);
}

// Bottom of every person tab: the feedback link and, when there are any, the open review questions.
async function personEnd(host, p) {
  if (p.statement) return;
  const end = document.createElement('section');
  end.className = 'band pend';
  end.innerHTML = `<div class="wrap">${fbLink('Person', fullName(p), 'person-' + p.id, `Know something about ${p.name.display.split(' ').length > 1 && !/^(Fr|Dr|Rev|Capt|Mother|Sister|Baby|Infant)/.test(p.name.display) ? p.name.display.split(' ')[0] : p.name.display}?`, portrait(p)?.src)}</div>`;
  host.append(end);
  try { REVIEW ||= await (await fetch('review/items.json', {cache: 'no-cache'})).json(); } catch { REVIEW = {items: []}; }
  const n = REVIEW.items.filter(i => i.links.some(l => l.href === '#person-' + p.id)).length;
  if (n && end.isConnected) end.firstChild.insertAdjacentHTML('beforeend', ` <a class="oqchip" href="review/#person-${encodeURIComponent(p.id)}">${n} open question${n > 1 ? 's' : ''}</a>`);
}

// "Still being checked": open items from the family review page (review/items.json) that link to this person.
let REVIEW;
async function openQs(host, p) {
  try { REVIEW ||= await (await fetch('review/items.json', {cache: 'no-cache'})).json(); } catch { REVIEW = {items: []}; }
  const qs = REVIEW.items.filter(i => i.links.some(l => l.href === '#person-' + p.id));
  const fam = host.querySelector('.fam');
  if (!qs.length || !fam || !host.isConnected || fam.querySelector('.oq')) return;
  const R = 'review/', who = encodeURIComponent(p.id);
  const box = document.createElement('div');
  box.className = 'oq';
  box.innerHTML = `<h3>Still being checked</h3><p>These are on the family review page. If you know the answer, tap one to reply.</p><ul>${qs.map(i => `<li><b>${esc(i.id.replace(/-.*/, ''))}</b><a href="${R}#${esc(i.id)}">${esc(i.short || i.title)}</a></li>`).join('')}</ul><a class="all" href="${R}#person-${who}">${qs.length > 1 ? `All ${qs.length} on the review page` : 'Open the review page'} \u2192</a>`;
  fam.prepend(box);
}

function placesOf(id) {
  return S.places.map(pl => [pl, pl.people.filter(e => e.id === id)]).filter(x => x[1].length)
    .sort((a, b) => (year(a[1][0].when) || 9999) - (year(b[1][0].when) || 9999))
    .map(([pl, ev]) => [pl, [...new Set(ev.map(e => esc(ROLE[e.role] || e.role) + (e.when ? ' ' + esc(e.when_estimated ? when2(e.when) : year(e.when)) : '') + evMark(e)))].join(', ')]);
}

// a timeline entry that has clippings: its text opens the first one, and a line under it links them all
const clipHref = f => `href="#clip-${esc(f.split('/').pop().replace(/\.\w+$/, ''))}" data-clipfile="${esc(f)}"`;
const evText = r => r.clips ? `<a class="evclip" ${clipHref(r.clips[0])}>${esc(r.event || '')}</a>` : esc(r.event || '(no description)');
const CLIPWORD = {record: 'record', photo: 'photo', yearbook: 'yearbook page'};
function clipLinks(r) {
  const l = (r.clips || []).filter(f => IMG[f]); if (!l.length) return '';
  const word = l.every(f => IMG[f].kind === IMG[l[0]].kind) && CLIPWORD[IMG[l[0]].kind] || 'clipping';
  return l.length === 1 ? `<a class="cliplink" ${clipHref(l[0])}>See the ${word}</a>`
    : `<span class="cliplink">See the ${word}s: ${l.map((f, i) => `<a ${clipHref(f)} aria-label="${esc(word)} ${i + 1}" title="${esc(IMG[f].caption || '')}">${i + 1}</a>`).join(' ')}</span>`;
}
const srcLine = r => (h => h ? `<div class="src">${h}</div>` : '')([srcFor(r), clipLinks(r)].filter(Boolean).join(' \u00b7 '));
// open the clipping over the page, so closing it brings the reader back to the same entry
view.addEventListener('click', e => {
  const a = e.target.closest('[data-clipfile]');
  if (a && IMG[a.dataset.clipfile] && !e.metaKey && !e.ctrlKey && !e.shiftKey) { e.preventDefault(); openLB(a.dataset.clipfile); }
});
function clipCard(i) {
  const who = (i.people || []).map(x => P[x.id]).filter(Boolean);
  return `<figure class="clip" data-file="${esc(i.file)}"><img src="${esc(i.src)}" width="${i.w}" height="${i.h}" loading="lazy" alt="${esc(i.caption || 'Clipping')}">
    <figcaption>${i.kind && i.kind !== 'clipping' ? `<span class="kind">${esc(KINDLABEL[i.kind] || i.kind)}</span>` : ''}<b>${esc(i.paper || i.caption || i.topic || '')}</b>${esc(i.when || (i.date ? fmtDate(i.date) : ''))}${i.link === 'uncertain' ? '<span class="badge uncertain">not certain</span>' : ''}
    ${i.label ? `<div>${esc(i.label)}</div>` : ''}
    ${i.credit ? `<div class="credit">${i.paper ? esc(i.caption) + '. ' : ''}Photo: ${esc(i.credit)}, ${esc(i.doc)}</div>` : ''}
    ${who.length && !i.link ? `<div class="who">${who.map(x => esc(x.name.display)).join(', ')}</div>` : ''}</figcaption></figure>`;
}
function bindClips() {
  view.querySelectorAll('.clip').forEach(f => f.onclick = () => openLB(f.dataset.file));
}
const lb = document.getElementById('lb');
// feedback.js draws the link; a browser holding an older saved index.html may not have loaded it yet
const fbLink = (...a) => window.Fb ? window.Fb.link(...a) : '';
const kindName = i => ({photo: 'Photo', yearbook: 'Yearbook page', record: 'Record', grave: 'Gravestone'}[i.kind] || 'Clipping');
function openLB(file) {
  const i = IMG[file];
  document.getElementById('lb-img').src = i.src;
  const names = ids => ids.filter(x => P[x]).map(x => `<a href="#person-${esc(x)}" style="color:var(--gold)">${esc(P[x].name.display)}</a>`).join(', ');
  const about = (i.people || []).map(x => x.id), who = names(about), also = names((i.named || []).filter(x => !about.includes(x)));
  document.getElementById('lb-cap').innerHTML = `<b>${esc(i.caption || i.topic || '')}</b>${i.when ? ' \u00b7 ' + esc(i.when) : ''}${i.label ? ' \u00b7 ' + esc(i.label) : ''}${who ? '<br>About: ' + who : ''}${also ? `<br>${who ? 'Also named' : 'Names'}: ${also}` : ''}${i.credit ? `<br><span style="opacity:.8">Photo: ${esc(i.credit)}, via <a href="${esc(i.credit_url)}" rel="noopener" target="_blank" style="color:var(--gold)">${esc(i.doc)}</a>${/findagrave/.test(i.credit_url) ? ' (the contributor keeps the copyright)' : ''}</span>` : ''}${i.url ? `<br><span style="opacity:.8">Source: <a href="${esc(i.url)}" rel="noopener" target="_blank" style="color:var(--gold)">${esc(host(i.url))}</a></span>` : ''}<div>${fbLink(kindName(i), i.caption || i.topic || '', 'clip-' + file.split('/').pop().replace(/\.\w+$/, ''), `Know something about this ${kindName(i).toLowerCase()}?`, i.src)}</div><details id="lb-text" hidden><summary>Read the text</summary><p class="ocr"></p><p style="opacity:.6;font-size:14px">Machine-read from the image, so expect some errors.</p></details>`;
  loadText().then(t => { const d = document.getElementById('lb-text'); if (t[file] && d && !lb.hidden) { d.querySelector('.ocr').textContent = t[file]; d.hidden = false; } });
  lb.hidden = false;
  document.getElementById('lb-close').focus();
}
const closeLB = () => { lb.hidden = true; document.getElementById('lb-img').src = ''; };
document.getElementById('lb-close').onclick = closeLB;
lb.onclick = e => { if (e.target === lb || e.target.tagName === 'A') closeLB(); };
addEventListener('keydown', e => { if (e.key === 'Escape' && !lb.hidden) closeLB(); });

function wall() {
  const all = Object.entries(IMG).map(([file, i]) => ({...i, file}));
  const dec = i => year(i.date) ? Math.floor(year(i.date) / 10) * 10 : null;
  const decades = [...new Set(all.map(dec).filter(Boolean))].sort();
  const papers = Object.entries(all.reduce((a, i) => (i.paper && (a[i.paper] = (a[i.paper] || 0) + 1), a), {})).filter(x => x[1] > 2).sort((a, c) => c[1] - a[1]);
  view.innerHTML = `<section class="band ph"><div class="wrap"><h1>Newspaper wall</h1>
    <p>Every clipping, photo and record gathered so far, oldest first. Search any name or word in the clipping text, filter by decade or paper, and tap one to read it full size.</p></div></section>
    <section class="band"><div class="wrap">
    <div class="filters">
      <input id="wq" type="search" placeholder="Search names and clipping text" aria-label="Search clippings" value="${esc(wallState.q)}">
      <select id="wk" aria-label="Kind">${KINDS.map(([k, n]) => `<option value="${k}" ${wallState.kind === k ? 'selected' : ''}>${n} (${k ? all.filter(i => i.kind === k).length : all.length})</option>`).join('')}</select>
      <select id="wp" aria-label="Newspaper"><option value="">All papers</option>${papers.map(([n, c]) => `<option ${wallState.paper === n ? 'selected' : ''} value="${esc(n)}">${esc(n)} (${c})</option>`).join('')}</select>
      <span class="muted" id="wcount"></span>
    </div>
    <div class="decades" role="group" aria-label="Decade"><button data-d="" aria-pressed="${!wallState.decade}">All</button>${decades.map(d => `<button data-d="${d}" aria-pressed="${wallState.decade === d}">${d}s<small>${all.filter(i => dec(i) === d).length}</small></button>`).join('')}</div>
    <div class="wall" id="wall" style="margin-top:16px"></div>
    <p style="text-align:center"><button id="more">Show more</button></p></div></section>`;
  const render = () => {
    const q = wallState.q.toLowerCase();
    const pn = id => P[id] ? fullName(P[id]) + ' ' + fanName(P[id]) + ' ' + (P[id].nicknames || []).join(' ') : '';
    const list = all.filter(i => (!wallState.decade || dec(i) === wallState.decade) && (!wallState.paper || i.paper === wallState.paper) && (!wallState.kind || i.kind === wallState.kind)
      && (!q || [i.caption, i.label, ...(i.people || []).map(x => pn(x.id)), ...(i.named || []).map(pn), TEXT?.[i.file]].join(' ').toLowerCase().includes(q)))
      .sort((a, c) => (a.date || '9999').localeCompare(c.date || '9999'));
    document.getElementById('wall').innerHTML = list.slice(0, wallState.shown).map(clipCard).join('');
    document.getElementById('wcount').textContent = `${list.length} item${list.length === 1 ? '' : 's'}${wallState.q && !TEXT ? ' (loading text\u2026)' : ''}`;
    document.getElementById('more').hidden = list.length <= wallState.shown;
    bindClips();
  };
  document.getElementById('wq').oninput = e => { wallState.q = e.target.value; wallState.shown = 48; if (TEXT) render(); else loadText().then(render); };
  document.getElementById('wk').onchange = e => { wallState.kind = e.target.value; wallState.shown = 48; render(); };
  document.getElementById('wp').onchange = e => { wallState.paper = e.target.value; wallState.shown = 48; render(); };
  view.querySelectorAll('.decades button').forEach(b => b.onclick = () => {
    wallState.decade = b.dataset.d ? +b.dataset.d : null; wallState.shown = 48;
    view.querySelectorAll('.decades button').forEach(x => x.setAttribute('aria-pressed', x === b)); render();
  });
  document.getElementById('more').onclick = () => { wallState.shown += 48; render(); };
  render();
}

// #clip-<file name without ending> opens the wall at that decade with the clipping on top, so one clipping can be shared
function oneClip(name) {
  const file = Object.keys(IMG).find(f => f.split('/').pop().replace(/\.\w+$/, '') === name);
  if (file && year(IMG[file].date)) wallState = {decade: Math.floor(year(IMG[file].date) / 10) * 10, paper: '', kind: '', q: '', shown: 48};
  wall();
  if (file) openLB(file);
}

function people() {
  const groups = {};
  S.people.forEach(p => { const k = p.stub ? 'Named in the notes' : (p.family || 'Other').split(' / ')[0]; (groups[k] ||= []).push(p); });
  const order = ['Schmidt', 'Wenning', 'Bruhl', "O'Shaughnessy", 'Uihlein', 'Named in the notes'];
  const keys = Object.keys(groups).sort((a, c) => (order.indexOf(a) + 99) % 99 - (order.indexOf(c) + 99) % 99);
  view.innerHTML = `<section class="band ph"><div class="wrap"><h1>Everyone</h1><p>${S.people.length} people. Those with a research page come first, by family line, then everyone else.</p></div></section>
  <section class="band"><div class="wrap"><div class="filters"><input id="pq" type="search" placeholder="Find a person" aria-label="Find a person" style="width:min(100%,360px)"></div><div id="plist"></div></div></section>`;
  const render = q => {
    q = q.toLowerCase();
    document.getElementById('plist').innerHTML = keys.map(k => {
      const l = groups[k].filter(p => !q || (fullName(p) + ' ' + (p.nicknames || []).join(' ') + ' ' + (p.also_known_as || []).join(' ')).toLowerCase().includes(q))
        .sort((a, c) => (year(a.birth?.date) || 9999) - (year(c.birth?.date) || 9999));
      return l.length ? `<h2 style="margin-top:24px">${esc(k)}</h2><div class="plist">${l.map(p => chip(p, nick(p) ? `\u201c${nick(p)}\u201d` : '')).join('')}</div>` : '';
    }).join('') || '<p class="muted">No one matches.</p>';
  };
  document.getElementById('pq').oninput = e => render(e.target.value);
  render('');
}

const xavier = () => inst('xavier');

/* ---------- schools, parishes and institutions ---------- */
const INSTS = window.INST || [], STORIES = window.STORIES || [];
const IGROUPS = [['school', 'Schools'], ['parish', 'Parishes'], ['religious', 'Jesuit houses and convents'], ['care', 'Hospitals and charities']];
const ROLEWORD = {funeral: /funeral|mass/i, burial: /buri/i, marriage: /marri|wed/i, death: /died|death/i, birth: /born|birth/i};
const rowText = r => (r.event || '') + ' ' + (r.source || '');
const instHit = (ins, txt, age) => ins.test ? !!ins.test(txt, age) : ins.rx.test(txt) && !(ins.not && ins.not.test(txt));
const _irows = {};
function instRows(ins) {
  if (_irows[ins.id]) return _irows[ins.id];
  const rows = [];
  // someone whose page opens with a statement is told about there, not in lists that would leave it out
  S.people.filter(p => !p.statement).forEach(p => (p.timeline || []).forEach(r => { const age = year(r.date) && year(p.birth?.date) ? year(r.date) - year(p.birth.date) : null; if (instHit(ins, rowText(r), age)) rows.push({p, date: r.date, event: r.event || r.source, source: r.event ? r.source : null, url: srcUrl(r), links: r.links, clips: r.clips}); }));
  (ins.places || []).forEach(pid => {
    const pl = S.places.find(x => x.id === pid);
    (pl?.people || []).forEach(e => {
      const p = P[e.id]; if (!p) return;
      const w = ROLEWORD[e.role];
      if (rows.some(r => r.p === p && (!w || w.test(r.event || '')))) return;
      rows.push({p, date: e.when, event: `${ROLE[e.role] || e.role}: ${pl.name}`, source: null});
    });
  });
  rows.sort((a, b) => (year(a.date) || 9999) - (year(b.date) || 9999));
  return (_irows[ins.id] = rows);
}
function instImgs(ins, text) {
  return Object.entries(IMG).filter(([f, i]) => ins.img ? ins.img(f, i, text) : (ins.docs || []).includes(i.doc) || (ins.paper && ins.paper.test(i.paper || '')) || (ins.ocr && text && ins.ocr.test(text[f] || '')))
    .map(([file, i]) => ({...i, file}));
}
const instsOf = id => INSTS.filter(ins => instRows(ins).some(r => r.p.id === id));
const starsIn = id => STORIES.filter(st => st.about?.[id]); // stories about this person, not just naming them
const storiesOf = id => STORIES.filter(st => st.people.includes(id));
const rowLi = (r, who = true) => `<li><span class="yr">${r.date ? year(r.date) : '\u2014'}</span><div class="ev">${who ? `<a href="#person-${esc(r.p.id)}"><b>${esc(r.p.name.display)}</b></a> ` : ''}${evText(r)}</div>${srcLine(r)}</li>`;
function peopleChips(rows) {
  const by = new Map();
  rows.forEach(r => by.set(r.p, (by.get(r.p) || 0) + 1));
  return [...by].sort((a, b) => (year(a[0].birth?.date) || 9999) - (year(b[0].birth?.date) || 9999))
    .map(([p, n]) => chip(p, `${n} record${n > 1 ? 's' : ''}`)).join('');
}
const storyLinks = list => list.length ? `<div><h3>Stories</h3><div class="chips">${list.map(st => `<a class="chip storychip" href="#story-${esc(st.id)}"><span>${esc(st.title)}<small>${esc(st.years)}</small></span></a>`).join('')}</div></div>` : '';

function schools() {
  view.innerHTML = `<section class="band ph"><div class="wrap"><h1>Schools, parishes and more</h1>
    <p>The schools the family went to, the parishes where they were married and buried, the Jesuit houses and convents where priests and a Mother Provincial spent their lives, and the hospitals and charities they supported.</p></div></section>
  <section class="band"><div class="wrap">${IGROUPS.map(([g, t]) => `<h2>${t}</h2><div class="views instgrid">${INSTS.filter(i => i.group === g).map(ins => {
      const rows = instRows(ins), n = new Set(rows.map(r => r.p)).size, img = ins.pic && IMG[ins.pic]?.src;
      return `<a class="view" href="#inst-${esc(ins.id)}" style="grid-template-rows:${img ? '150px ' : ''}auto">${img ? `<span class="pic" style="background-image:url('${esc(img)}')"></span>` : ''}<div class="t"><h3>${esc(ins.name)}</h3><p>${esc(ins.where)}</p><p style="color:var(--link);margin-top:6px">${n} ${n === 1 ? 'person' : 'people'}, ${rows.length} record${rows.length === 1 ? '' : 's'}</p></div></a>`;
    }).join('')}</div>`).join('')}
    <h2>Other churches on the map</h2>
    <p class="muted">Churches where one or two family members were married or buried. Each opens on the map.</p>
    <div class="chips">${S.places.filter(pl => ['church', 'religious', 'cemetery'].includes(pl.kind) && !INSTS.some(i => (i.places || []).includes(pl.id))).sort((a, b) => a.name.localeCompare(b.name))
      .map(pl => `<a class="chip" style="padding-left:14px" href="#map-${esc(pl.id)}"><span>${esc(pl.name)}<small>${pl.people.length} record${pl.people.length > 1 ? 's' : ''}</small></span></a>`).join('')}</div>
  </div></section>`;
}

async function inst(id) {
  const ins = INSTS.find(i => i.id === id);
  if (!ins) return schools();
  const rows = instRows(ins);
  const hist = ins.hist ? S.history.filter(h => ins.hist.test(h.event)) : [];
  const tl = [...rows.map(r => ({...r, k: 'f'})), ...hist.map(h => ({...h, k: 'w'}))].sort((a, b) => (year(a.date) || 9999) - (year(b.date) || 9999));
  const img = ins.pic && IMG[ins.pic]?.src;
  const pls = (ins.places || []).map(pid => S.places.find(x => x.id === pid)).filter(Boolean);
  const sts = STORIES.filter(st => st.insts.includes(id));
  const tlHtml = list => `<ol class="tl">${list.map(r => r.k === 'w' ? `<li class="world"><span class="yr">${year(r.date)}</span><div class="ev"><b>At the school</b>${esc(r.event)}</div></li>` : rowLi(r)).join('')}</ol>`;
  const body = ins.houses
    ? ins.houses.map(([h, d, rx]) => { const sub = rows.filter(r => rx.test(rowText(r))); return sub.length ? `<h3 style="margin-top:22px">${esc(h)}</h3><p class="muted" style="margin:0 0 6px">${esc(d)}</p><ol class="tl">${sub.map(r => rowLi(r)).join('')}</ol>` : ''; }).join('')
    : tlHtml(tl);
  view.innerHTML = `<section class="band ph"><div class="wrap ${img ? 'soon' : ''}"><div>
      <p class="kicker"><a href="#schools">Schools, parishes and more</a></p>
      <h1>${esc(ins.name)}</h1><p style="color:#dfe5dd;margin-top:-6px">${esc(ins.where)}</p>
      ${ins.about.map(a => `<p>${a}</p>`).join('')}
      <p style="color:var(--gold);font-weight:600">${new Set(rows.map(r => r.p)).size} people, ${rows.length} record${rows.length === 1 ? '' : 's'} so far.</p>${ins.sources ? `<p class="lifesrc">History from ${ins.sources.map(([t, u]) => lnk(u, t)).join(', ')}.</p>` : ''}</div>
      ${img ? `<div class="soonpic" style="background-image:url('${esc(img)}')" role="img" aria-label="${esc(ins.name)}"></div>` : ''}</div></section>
  <section class="band"><div class="wrap pgrid">
    <div><h2>Through the years</h2>${rows.length ? body : ''}</div>
    <div class="fam">
      ${storyLinks(sts)}
      ${rows.length ? `<div><h3>Family here</h3><div class="chips">${peopleChips(rows)}</div></div>` : ''}
      ${pls.length ? `<div><h3>On the map</h3><div class="chips">${pls.map(pl => `<a class="chip" style="padding-left:14px" href="#map-${esc(pl.id)}"><span>${esc(pl.name)}<small>${esc(pl.area || '')}</small></span></a>`).join('')}</div></div>` : ''}
    </div></div></section>
  <section class="band alt" id="instclips" hidden><div class="wrap"><div class="sechead"><h2>Clippings, yearbooks and photos</h2><span class="muted" id="instn"></span></div><div class="wall"></div></div></section>`;
  const text = (ins.ocr || ins.img ? await loadText() : null);
  if (location.hash.slice(1) !== 'inst-' + id && !(id === 'xavier' && location.hash === '#xavier')) return;
  const clips = instImgs(ins, text).sort((a, b) => (year(a.date) || 9999) - (year(b.date) || 9999));
  if (clips.length) {
    const sec = document.getElementById('instclips');
    sec.hidden = false; sec.querySelector('.wall').innerHTML = clips.map(clipCard).join('');
    document.getElementById('instn').textContent = `${clips.length} item${clips.length > 1 ? 's' : ''}, oldest first`;
    bindClips();
  }
}

/* ---------- stories ---------- */
function storyMd(s) {
  return s.replace(/\[\[([a-z0-9-]+)\|([^\]]+)\]\]/g, (m, id, t) => P[id] ? `<a href="#person-${id}">${t}</a>` : t)
    .replace(/\{\{([a-z0-9-]+)\|([^}]+)\}\}/g, (m, id, t) => `<a href="#inst-${id}">${t}</a>`)
    .replace(/<<([a-z0-9-]+)\|([^>]+)>>/g, (m, id, t) => `<a href="#story-${id}">${t}</a>`);
}
function stories() {
  view.innerHTML = `<section class="band ph"><div class="wrap"><h1>Stories</h1><p>Longer pieces drawn from the clippings and notes. Each one links to the people, places and papers it comes from.</p></div></section>
  <section class="band"><div class="wrap"><div class="views">${STORIES.map(st => `<a class="view" href="#story-${esc(st.id)}"><span class="pic" style="background-image:url('${esc(st.pic || IMG[st.hero]?.src || '')}')${st.heroPos ? `;background-position:${esc(st.heroPos)}` : ''}"></span><div class="t"><h3>${esc(st.title)}</h3><p>${esc(st.dek)}</p><p style="color:var(--link);margin-top:6px">${esc(st.years)}</p></div></a>`).join('')}</div>
  </div></section>`;
}
function sourceList(list) {
  const seen = new Set(), items = list.filter(([t, u]) => (t || u) && !seen.has(u || t) && seen.add(u || t));
  return items.length ? `<div class="sources"><h3>Sources</h3><ul>${items.map(([t, u]) => `<li>${srcHtml(t, u)}</li>`).join('')}</ul></div>` : '';
}
function story(id) {
  const st = STORIES.find(s => s.id === id);
  if (!st) return stories();
  const shown = new Set(st.chapters.flatMap(c => c.imgs || []));
  const ids = new Set(st.people);
  // a story can caption its own pictures (captions) and pick its own extra clippings (more)
  const cap = f => (st.captions || {})[f] || IMG[f].caption || '';
  const more = Object.entries(IMG).filter(([f, i]) => !shown.has(f) && (st.more ? st.more.includes(f) : (i.people || []).some(x => ids.has(x.id) && x.link === 'confirmed')))
    .map(([file, i]) => ({...i, file})).filter(i => st.id !== 'philosopher-and-builder' || (i.people || []).some(x => ['fr-robert-schmidt-sj', 'fr-william-schmidt-sj'].includes(x.id)))
    .sort((a, b) => (year(a.date) || 9999) - (year(b.date) || 9999));
  const fig = f => IMG[f] ? `<figure class="clip storyfig" data-file="${esc(f)}"><img src="${esc(IMG[f].src)}" width="${IMG[f].w}" height="${IMG[f].h}" loading="lazy" alt="${esc(cap(f))}"><figcaption>${esc(cap(f))}</figcaption></figure>` : '';
  view.innerHTML = `<section class="band ph storyhead"><div class="wrap">
      <p class="kicker"><a href="#stories">Stories</a> \u00b7 ${esc(st.years)}</p>
      <h1>${esc(st.title)}</h1><p class="dek">${esc(st.dek)}</p>
      <div class="chips">${st.people.map(pid => chip(P[pid])).join('')}</div></div></section>
  <section class="band"><div class="wrap story">
    ${st.maps ? `<div class="storymaps">${st.maps.map(([src, t, alt]) => `<figure><img src="${esc(src)}" alt="${esc(alt)}"><figcaption>${esc(t)}</figcaption></figure>`).join('')}</div>${st.mapNote ? `<p class="muted tournote">${esc(st.mapNote)}</p>` : ''}` : ''}
    ${st.chapters.map(c => `<div class="chapter"><div class="prose"><h2>${esc(c.h)}</h2>${c.text.map(t => `<p>${storyMd(t)}</p>`).join('')}</div><div class="figs">${(c.imgs || []).map(fig).join('')}</div></div>`).join('')}
    <div class="storyend"><p>Did someone in your family tell this differently?</p>${fbLink('Story', st.title, 'story-' + st.id, 'Know something about this story?', IMG[st.hero]?.src)}</div>
    <div class="fam" style="margin-top:28px">${st.insts.length ? `<div><h3>Schools, parishes and more</h3><div class="chips">${st.insts.map(i => INSTS.find(x => x.id === i)).filter(Boolean).map(i => `<a class="chip" style="padding-left:14px" href="#inst-${esc(i.id)}"><span>${esc(i.name)}<small>${esc(i.where)}</small></span></a>`).join('')}</div></div>` : ''}
    ${storyLinks(STORIES.filter(s => s !== st))}</div>
    ${sourceList([...new Set(st.chapters.flatMap(c => c.imgs || []))].filter(f => IMG[f]).map(f => [f, IMG[f]]).map(([f, i]) => [cap(f) || [i.paper, i.date].filter(Boolean).join(' '), i.credit_url]).concat(st.sources || []))}
  </div></section>
  ${more.length ? `<section class="band alt"><div class="wrap"><div class="sechead"><h2>More from the files</h2><span class="muted">${more.length} clippings and records about the people in this story, oldest first</span></div><div class="wall">${more.map(clipCard).join('')}</div></div></section>` : ''}`;
  bindClips();
}

/* ---------- Bill's family (shown under his fan chart) ---------- */
/* Bill's descendants drawn as a tree with roots under the ancestor fan */
function rootsHtml() {
  const {root, wife, kids} = familyOf();
  const ws = root.spouses?.[0];
  const node = (p, sub = '', cls = '') => p ? `<button class="rn ${cls}" data-id="${esc(p.id)}"><b>${esc(fanName(p))}</b>${sub ? `<small>${esc(sub)}</small>` : ''}</button>` : '';
  const pets = k => (window.PETS || []).filter(x => x.owner === k.id).map(x => P[x.id]).filter(Boolean);
  return `<div class="roots" id="roots"><svg class="rootlines" aria-hidden="true"></svg>
    <div class="trunk">${node(root, '', 'r0')}<span class="amp">&amp;</span>${node(wife, '', 'r0')}</div>
    ${ws?.married ? `<div class="wed">married ${esc(year(ws.married))}</div>` : ''}
    <div class="rrow">${kids.map(({k, sp, gk}) => `<div class="rcol">${node(k, sp.map(([s]) => '& ' + s.name.display.split(' ')[0]).join(', '), 'r1')}
      <div class="rrow gk">${[...gk.map(c => node(c, '', 'r2')), ...pets(k).map(x => node(x, '\u{1F43E} ' + x.pet.kind, 'r2'))].join('')}</div></div>`).join('')}</div></div>`;
}
function drawRoots(pick, sel) {
  const box = document.getElementById('roots'); if (!box) return;
  const svg = box.querySelector('.rootlines'), B = box.getBoundingClientRect();
  const pt = (el, top) => { const r = el.getBoundingClientRect(); return [r.left + r.width / 2 - B.left, (top ? r.top : r.bottom) - B.top]; };
  const curve = ([x0, y0], [x1, y1], w) => `<path d="M${x0},${y0} C${x0},${(y0 + y1) / 2} ${x1},${(y0 + y1) / 2 - 6} ${x1},${y1}" stroke-width="${w}"/>`;
  const trunk = box.querySelector('.trunk'), tb = pt(box.querySelector('.wed') || trunk, false), tt = pt(trunk, true);
  const wt = pt(box.querySelector('.wed') || trunk, true);
  let d = `<path d="M${tt[0]},0 L${tt[0]},${wt[1] + 2}" stroke-width="7"/>`;
  box.querySelectorAll(':scope > .rrow > .rcol').forEach(col => {
    const k = col.querySelector('.r1'); d += curve([tb[0], tb[1]], pt(k, true), 6);
    col.querySelectorAll('.r2').forEach(g => { d += curve(pt(k, false), pt(g, true), 3.5); });
  });
  svg.setAttribute('width', B.width); svg.setAttribute('height', B.height);
  svg.innerHTML = d;
  box.querySelectorAll('.rn').forEach(b => { b.classList.toggle('on', b.dataset.id === sel); b.onclick = () => pick(b.dataset.id); });
}
function familyOf() {
  const root = P[ROOT_ID];
  const wife = (root.spouses || []).map(x => P[x.id]).find(Boolean);
  const byAge = (a, b) => (a.birth?.date || '9').localeCompare(b.birth?.date || '9');
  const kids = (root.children || []).map(id => P[id]).filter(Boolean).sort(byAge).map(k => ({k,
    sp: (k.spouses || []).map(x => [P[x.id], x]).filter(x => x[0]),
    gk: (k.children || []).map(id => P[id]).filter(Boolean).sort(byAge)}));
  return {root, wife, kids};
}
function famSection() {
  const {kids} = familyOf();
  return `<section class="band"><div class="wrap">
    <p style="max-width:44em">Everything else on this site looks back. This part looks forward: William J. Schmidt II, known as Bill, his wife Marybeth, their three daughters, and the ${kids.reduce((n, b) => n + b.gk.length, 0)} grandchildren.</p>
    <h2>Their daughters</h2>
    <div class="branches">    ${kids.map(({k, sp, gk}) => `<div class="branch"><h3><a href="#person-${esc(k.id)}">${esc(k.name.display)}</a></h3>
      <div class="muted">${esc([k.birth?.date && 'Born ' + fmtDate(k.birth.date), ...sp.map(([s, x]) => `married ${s.name.display}${x.married ? ' in ' + year(x.married) : ''}`)].filter(Boolean).join(' \u00b7 '))}</div>
      <div class="chips">${sp.map(([s]) => chip(s, 'son-in-law')).join('')}${gk.map(c => chip(c)).join('')}${(window.PETS || []).filter(x => x.owner === k.id).map(x => chip(P[x.id], x.note)).join('')}</div></div>`).join('')}
  </div></div></section>`;
}

/* ---------- map ---------- */
const PKIND = {home: ['Homes', '#e3ad3b'], church: ['Churches', '#7fb6d1'], cemetery: ['Cemeteries', '#b99acb'], hospital: ['Hospitals', '#e39a7c'], school: ['Schools', '#9cc788'], other: ['Towns and areas', '#cfc8b4']};
const kindOf = pl => ({residence: 'home', church: 'church', religious: 'church', cemetery: 'cemetery', hospital: 'hospital', school: 'school'}[pl.kind] || 'other');
const ROLE = {census: 'Census', residence: 'Lived here', funeral: 'Funeral', burial: 'Buried', marriage: 'Married', death: 'Died', birth: 'Born', office: 'Worked'};
const MAPVIEWS = {
  local: {name: 'Cincinnati area', box: [[-84.92, 38.98], [-84.25, 39.27]]},
  us: {name: 'United States', box: [[-94.5, 27], [-71.5, 46.5]]},
  europe: {name: 'Ireland and Germany', box: [[-10.2, 49.6], [11.5, 55.2]]},
};
// [name, lng, lat, dx, dy]: offsets keep the three river towns apart
const TOWNS = [['Cincinnati', -84.512, 39.1031, -46, -14], ['Covington', -84.5086, 39.0837, -34, 22], ['Newport', -84.4958, 39.0914, 38, 18], ['Lawrenceburg', -84.8499, 39.0909],
  ['Fort Thomas', -84.4472, 39.0751, 50, 22], ['Milford', -84.2944, 39.1753], ['Greendale', -84.8641, 39.1126], ['Memphis', -90.049, 35.1495], ['Chicago', -87.6298, 41.8781],
  ['Tullamore', -7.4889, 53.2739], ['Hannover', 9.732, 52.3759, 14, -14], ['Altenberge', 7.465, 52.0453], ['Herdorf', 7.9542, 50.7767], ['Lexington', -84.5037, 38.0406], ['Zanesville', -82.0132, 39.9403]];
// Cincinnati neighborhoods, labeled once the map is zoomed in: [name, lng, lat]
const HOODS = [['Downtown', -84.5115, 39.1005], ['Over-the-Rhine', -84.516, 39.1125], ['West End', -84.531, 39.1135], ['Clifton', -84.519, 39.150], ['Camp Washington', -84.540, 39.137],
  ['Walnut Hills', -84.485, 39.126], ['Avondale', -84.494, 39.148], ['Hyde Park', -84.443, 39.139], ['Mt. Lookout', -84.428, 39.1295], ['Price Hill', -84.588, 39.1115], ['Westwood', -84.600, 39.146],
  ['Pleasant Ridge', -84.427, 39.182], ['College Hill', -84.547, 39.202], ['Bond Hill', -84.468, 39.175], ['St. Bernard', -84.4985, 39.167], ['White Oak', -84.599, 39.211], ['Kenwood', -84.376, 39.204]];
let BASE = null, mapState = {view: 'local', decade: null, kinds: new Set(), sel: null}; // empty kinds = everything
const loadScript = src => new Promise((ok, no) => { if (window.d3) return ok(); const e = document.createElement('script'); e.src = src; e.onload = ok; e.onerror = no; document.head.append(e); });
const MINDEC = 1820, MAXDEC = 2020, MAXZOOM = 400;

async function map(selId) {
  view.innerHTML = `<section class="band ph mapband"><div class="wrap">
    <div class="sechead" style="margin:0"><h1 style="margin:0">Where they lived</h1><span id="mapcount" style="color:#dfe5dd"></span></div>
    <div class="mapctl">
      <div class="seg" role="group" aria-label="Map area">${Object.entries(MAPVIEWS).map(([k, v]) => `<button data-v="${k}" aria-pressed="${k === mapState.view}">${v.name}</button>`).join('')}</div>
    </div>
    <div class="maplayout"><div><div class="mapbox"><svg id="mapsvg" role="img" aria-label="Map of family places"><text x="20" y="40" fill="#dfe5dd">Loading the map\u2026</text></svg>
      <div class="zoombtns"><button id="zin" aria-label="Zoom in">+</button><button id="zout" aria-label="Zoom out">\u2212</button></div></div>
      <div class="decbar">
        <button id="play" aria-label="Play through the decades">\u25B6 Play</button>
        <button id="allyears" aria-pressed="true">All years</button>
        <input type="range" id="dec" min="${MINDEC}" max="${MAXDEC}" step="10" value="${mapState.decade || 1900}" aria-label="Decade">
        <b id="declabel"></b>
      </div>
      <div class="kindchips" role="group" aria-label="Show"><button data-k="" id="kall">All kinds</button>${Object.entries(PKIND).map(([k, [n, c]]) => `<button data-k="${k}"><i style="background:${c}"></i>${n}</button>`).join('')}</div>
      </div>
      <aside class="fancard mappanel" id="mappanel" aria-live="polite"></aside></div>
    <p class="mapnote">Homes, churches, cemeteries and hospitals are pinned at their street address where the records give one that can still be found. Pins with a dashed edge are approximate: the street, neighborhood or town only. Tap a numbered pin to zoom in on the places inside it. Base map: US Census Bureau and Natural Earth.${S.places.some(p => p.geo === 'osm') ? ' Some positions \u00a9 <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap contributors</a>.' : ''}</p>
  </div></section>`;
  try {
    await loadScript('vendor/d3.min.js');
    BASE ||= await (await fetch('data/basemap.json')).json();
  } catch (e) { view.querySelector('#mapsvg').innerHTML = `<text x="20" y="40" fill="#fff">Could not load the map.</text>`; return; }
  if (!view.querySelector('#mapsvg')) return;
  mapState.want = selId;
  if (selId) {
    const pl = S.places.find(p => p.id === selId);
    if (pl) { mapState.sel = `${pl.lat.toFixed(3)},${pl.lng.toFixed(3)}`; mapState.decade = null; mapState.kinds.clear(); mapState.view = pl.lng > -20 ? 'europe' : (pl.lng > -85.2 && pl.lng < -84 && pl.lat > 38.8 && pl.lat < 39.5) ? 'local' : 'us'; }
    view.querySelectorAll('.seg button').forEach(x => x.setAttribute('aria-pressed', x.dataset.v === mapState.view));
  }
  drawMap();
}

// Places grouped by pin position, keeping only the records that pass the kind and decade filters.
function mapGroups() {
  const d = mapState.decade, ks = mapState.kinds;
  const g = {};
  S.places.forEach(pl => {
    if (ks.size && !ks.has(kindOf(pl))) return;
    const ev = pl.people.filter(e => !d || (year(e.when) >= d && year(e.when) < d + 10));
    if (!ev.length) return;
    const key = `${pl.lat.toFixed(3)},${pl.lng.toFixed(3)}`;
    (g[key] ||= {key, lat: pl.lat, lng: pl.lng, places: []}).places.push({pl, ev});
  });
  return Object.values(g).map(x => {
    const kinds = {};
    x.places.forEach(({pl, ev}) => kinds[kindOf(pl)] = (kinds[kindOf(pl)] || 0) + ev.length);
    return {...x, people: new Set(x.places.flatMap(p => p.ev.map(e => e.id))), kind: Object.entries(kinds).sort((a, b) => b[1] - a[1])[0][0]};
  }).sort((a, b) => b.people.size - a.people.size);
}

// Pins closer together than a fingertip share one numbered pin; zooming in splits them up.
function clusterPins(groups, proj, k, gap) {
  const out = [];
  groups.forEach(gr => {
    const [x, y] = proj([gr.lng, gr.lat]);
    const near = out.find(c => Math.hypot(c.x - x, c.y - y) * k < gap);
    if (near) near.groups.push(gr); else out.push({x, y, groups: [gr]});
  });
  return out.map(c => {
    if (c.groups.length === 1) return {...c.groups[0], keys: [c.groups[0].key], groups: c.groups};
    const n = {};
    c.groups.forEach(g => n[g.kind] = (n[g.kind] || 0) + g.people.size);
    return {key: c.groups[0].key, lat: c.groups[0].lat, lng: c.groups[0].lng, keys: c.groups.map(g => g.key), groups: c.groups,
      places: c.groups.flatMap(g => g.places), people: new Set(c.groups.flatMap(g => [...g.people])), kind: Object.entries(n).sort((a, b) => b[1] - a[1])[0][0]};
  });
}
// "646 Riddle Road", just "Riddle Road" when one pin holds several houses there, or nothing for a mix of places
function pinName(gr) {
  const ns = gr.places.map(p => p.pl.name.split(',')[0]), st = new Set(ns.map(n => n.replace(/^\d+\w? /, '')));
  return ns.length === 1 ? ns[0] : st.size === 1 ? [...st][0] : '';
}
const KINDONE = {home: 'Home', church: 'Church', cemetery: 'Cemetery', hospital: 'Hospital', school: 'School', other: 'Town or area'};
const APPROX = {street: 'pinned on the street, not the exact house', neighborhood: 'pinned at the neighborhood', town: 'pinned at the town', county: 'pinned at the county', state: 'pinned at the state', region: 'pinned at the region'};

let mapCtx = null;
function drawMap() {
  const svgEl = document.getElementById('mapsvg');
  if (!svgEl) return;
  const W = svgEl.parentElement.clientWidth, H = Math.round(W < 600 ? W * 1.2 : Math.min(620, W * 0.68));
  const svg = d3.select(svgEl).attr('viewBox', `0 0 ${W} ${H}`).attr('height', H);
  svg.selectAll('*').remove();
  const v = MAPVIEWS[mapState.view];
  const proj = d3.geoMercator().fitExtent([[8, 8], [W - 8, H - 8]], {type: 'MultiPoint', coordinates: v.box});
  const path = d3.geoPath(proj);
  const root = svg.append('g');
  root.append('rect').attr('x', -5 * W).attr('y', -5 * H).attr('width', 11 * W).attr('height', 11 * H).attr('class', 'water');
  root.append('g').selectAll('path').data(BASE.europe.features).join('path').attr('d', path).attr('class', 'land');
  root.append('g').selectAll('path').data(BASE.states.features).join('path').attr('d', path).attr('class', 'land');
  if (mapState.view === 'local') root.append('g').selectAll('path').data(BASE.counties.features).join('path').attr('d', path).attr('class', 'county');
  root.append('path').datum(BASE.river).attr('d', path).attr('class', 'river');
  const labels = root.append('g').attr('class', 'labels');
  const pinLayer = root.append('g'); // above the labels, so a name never covers a pin's number
  if (mapState.view === 'local') labels.selectAll('text.cty').data(BASE.counties.features).join('text').attr('class', 'cty')
    .attr('transform', f => `translate(${path.centroid(f)})`).text(f => f.properties.name + ' Co.');
  labels.selectAll('text.town').data(TOWNS).join('text').attr('class', 'town').attr('transform', t => `translate(${proj([t[1], t[2]])})`).text(t => t[0]);
  if (mapState.view === 'local') labels.selectAll('text.hood').data(HOODS).join('text').attr('class', 'hood').attr('transform', t => `translate(${proj([t[1], t[2]])})`).text(t => t[0]);
  const riverAt = mapState.view === 'local' ? proj([-84.66, 39.075]) : mapState.view === 'us' ? proj([-87.2, 37.75]) : null;
  if (riverAt) labels.append('text').attr('class', 'rivlab').attr('transform', `translate(${riverAt})`).text('Ohio River');

  let k = 1, drawnK = 1, groups = [];
  mapCtx = null;
  const sizeLabels = () => labels.selectAll('text')
    .attr('font-size', function () { return (this.classList.contains('cty') ? 13 : 14) / k; })
    .attr('dx', function (t) { return this.classList.contains('town') ? (t[3] || 0) / k : 0; })
    .attr('dy', function (t) { return this.classList.contains('town') ? (t[4] ?? -14) / k : 0; })
    .attr('opacity', function () { return this.classList.contains('cty') ? (k > 2.5 ? 0 : 1) : this.classList.contains('hood') ? (k < 3 ? 0 : 1) : 1; });
  const placePins = () => pinLayer.selectAll('g.pin').attr('transform', gr => `translate(${proj([gr.lng, gr.lat])}) scale(${1 / k})`);
  const zoom = d3.zoom().scaleExtent([1, MAXZOOM]).on('zoom', e => { k = e.transform.k; root.attr('transform', e.transform); placePins(); sizeLabels(); if (mapCtx && Math.abs(Math.log(k / drawnK)) > 0.05) drawPins(); });
  svg.call(zoom).on('dblclick.zoom', null);
  sizeLabels();
  document.getElementById('zin').onclick = () => svg.transition().duration(250).call(zoom.scaleBy, 1.8);
  document.getElementById('zout').onclick = () => svg.transition().duration(250).call(zoom.scaleBy, 1 / 1.8);

  function pick(gr) {
    if (gr.keys.length > 1) {
      // several spots under one pin: zoom until they separate, and list them beside the map
      const pts = gr.groups.map(g => proj([g.lng, g.lat])), xs = pts.map(q => q[0]), ys = pts.map(q => q[1]);
      const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
      const to = Math.min(MAXZOOM, Math.max(k * 1.8, 0.7 * Math.min(W / Math.max(x1 - x0, 1e-6), H / Math.max(y1 - y0, 1e-6))));
      mapState.sel = null;
      showCluster(gr);
      svg.transition().duration(500).call(zoom.transform, d3.zoomIdentity.translate(W / 2, H / 2).scale(to).translate(-(x0 + x1) / 2, -(y0 + y1) / 2));
      return;
    }
    mapState.sel = gr.key; drawPins(); showPlace(gr, true);
  }
  function drawPins() {
    drawnK = k;
    const rad = gr => Math.min(24, 4 + 2.4 * Math.sqrt(gr.people.size));
    const pts = pinLayer.selectAll('g.pin').data(clusterPins(groups, proj, k, 24), gr => gr.key).join(enter => {
      const g = enter.append('g').attr('class', 'pin').attr('tabindex', 0).attr('role', 'button');
      g.append('circle'); g.append('text').attr('class', 'n').attr('dy', '0.35em'); g.append('text').attr('class', 'pl').attr('dy', '0.35em');
      return g;
    });
    pts.attr('aria-label', gr => gr.places.length > 6 ? `${gr.places.length} places, zoom in` : gr.places.map(p => p.pl.name).join('; '))
      .classed('sel', gr => gr.keys.includes(mapState.sel)).classed('approx', gr => gr.places.every(p => APPROX[p.pl.precision]));
    pts.select('circle').attr('r', rad).attr('fill', gr => PKIND[gr.kind][1]);
    pts.select('text.n').text(gr => gr.places.length > 1 ? gr.places.length : '');
    // zoomed in: name the pins, leaving out any name that would run into another pin or name
    const spots = pts.data().map(gr => { const [x, y] = proj([gr.lng, gr.lat]), q = rad(gr); return {gr, q, x: x * k, y: y * k}; });
    const taken = spots.map(o => [o.x - o.q, o.y - o.q, o.x + o.q, o.y + o.q, o.gr.key]), names = {};
    if (k >= 5) spots.forEach(o => {
      if (o.gr.keys.length > 1) return;
      const t = pinName(o.gr);
      if (!t) return;
      const box = [o.x + o.q + 2, o.y - 9, o.x + o.q + 8 + t.length * 7.4, o.y + 9];
      if (taken.some(b => b[4] !== o.gr.key && b[0] < box[2] && b[2] > box[0] && b[1] < box[3] && b[3] > box[1])) return;
      taken.push(box); names[o.gr.key] = t;
    });
    pts.select('text.pl').attr('x', gr => rad(gr) + 5).text(gr => names[gr.key] || '');
    pts.on('click', (e, gr) => pick(gr))
      .on('keydown', (e, gr) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(gr); } });
    placePins();
  }
  function render() {
    groups = mapGroups();
    drawPins();

    const d = mapState.decade;
    const nPlaces = groups.reduce((a, g) => a + g.places.length, 0), nPeople = new Set(groups.flatMap(g => [...g.people])).size;
    document.getElementById('mapcount').textContent = `${nPlaces} place${nPlaces === 1 ? '' : 's'}, ${nPeople} ${nPeople === 1 ? 'person' : 'people'}${d ? ` in the ${d}s` : ''}`;
    document.getElementById('declabel').textContent = d ? `${d}s` : 'All years';
    document.getElementById('allyears').setAttribute('aria-pressed', !d);
    document.getElementById('dec').classList.toggle('idle', !d);
    view.querySelectorAll('.kindchips button').forEach(b => b.setAttribute('aria-pressed', b.dataset.k ? mapState.kinds.has(b.dataset.k) : !mapState.kinds.size));
    const sel = groups.find(g => g.key === mapState.sel);
    if (sel) showPlace(sel); else if (d) decadeSummary(groups); else mapIntro();
    return groups;
  }
  mapCtx = {render};
  render();
  const sel0 = mapGroups().find(g => g.key === mapState.sel);
  if (sel0 && mapState.view !== 'europe') svg.call(zoom.transform, d3.zoomIdentity.translate(W / 2, H / 2).scale(mapState.view === 'local' ? 8 : 60).translate(...proj([sel0.lng, sel0.lat]).map(x => -x)));

  view.querySelectorAll('.seg button').forEach(b => b.onclick = () => { mapState.view = b.dataset.v; mapState.sel = null; view.querySelectorAll('.seg button').forEach(x => x.setAttribute('aria-pressed', x === b)); drawMap(); });
  // Kinds: first tap shows only that kind, later taps add or remove; "All kinds" (or removing the last) shows everything.
  view.querySelectorAll('.kindchips button').forEach(b => b.onclick = () => {
    const kd = b.dataset.k;
    if (!kd) mapState.kinds.clear();
    else if (mapState.kinds.has(kd)) mapState.kinds.delete(kd);
    else mapState.kinds.add(kd);
    render();
  });
  const range = document.getElementById('dec');
  range.oninput = () => { stopPlay(); mapState.decade = +range.value; render(); };
  document.getElementById('allyears').onclick = () => { stopPlay(); mapState.decade = null; render(); };
  document.getElementById('play').onclick = playDecades;
}

let playTimer = null;
function stopPlay() {
  if (playTimer) { clearInterval(playTimer); playTimer = null; }
  const b = document.getElementById('play');
  if (b) b.textContent = '\u25B6 Play';
}
function playDecades() {
  if (playTimer) { stopPlay(); return; }
  const btn = document.getElementById('play'), range = document.getElementById('dec');
  // only decades that have dated records
  const ds = [...new Set(S.places.flatMap(pl => pl.people.map(e => year(e.when)).filter(Boolean).map(y => Math.floor(y / 10) * 10)))].filter(x => x >= MINDEC && x <= MAXDEC).sort();
  let i = mapState.decade ? Math.max(0, ds.indexOf(mapState.decade) + 1) : 0;
  if (i >= ds.length) i = 0;
  btn.textContent = '\u275A\u275A Pause';
  const step = () => {
    if (!document.getElementById('dec')) { stopPlay(); return; }
    if (i >= ds.length) { stopPlay(); mapState.decade = null; mapCtx.render(); return; } // finished: back to all years
    mapState.decade = ds[i++]; mapState.sel = null; range.value = mapState.decade; mapCtx.render();
  };
  step(); playTimer = setInterval(step, 1600);
}

function mapIntro() {
  const top = [...S.places].sort((a, b) => new Set(b.people.map(e => e.id)).size - new Set(a.people.map(e => e.id)).size).slice(0, 8);
  const n = S.places.reduce((a, p) => a + p.people.length, 0);
  document.getElementById('mappanel').innerHTML = `<h3 style="margin-top:0">${S.places.length} places, ${n} records</h3>
    <p style="font-size:15px">Tap a pin to see who was born, married, lived, worshipped or was buried there. Pick a decade, or press Play to step through them and see where the family was at each point.</p>
    <h3 class="sub">Named most often</h3>
    <ul class="plainlist">${top.map(p => `<li><a href="#map-${esc(p.id)}">${esc(p.name)}</a> <span class="muted">${new Set(p.people.map(e => e.id)).size} people</span></li>`).join('')}</ul>`;
}

function decadeSummary(groups) {
  const d = mapState.decade;
  const rows = groups.flatMap(g => g.places.flatMap(({pl, ev}) => ev.map(e => ({e, pl})))).filter(r => P[r.e.id])
    .sort((a, b) => (a.e.when || '').localeCompare(b.e.when || ''));
  document.getElementById('mappanel').innerHTML = `<h3 style="margin-top:0">The ${d}s</h3>
    ${rows.length ? `<ul class="plainlist">${rows.map(({e, pl}) => `<li><b>${esc(year(e.when))}</b> <a href="#person-${esc(e.id)}">${esc(P[e.id].name.display)}</a> <span class="muted">${esc((ROLE[e.role] || e.role).toLowerCase())}, ${esc(pl.name)}</span>${evMark(e)}</li>`).join('')}</ul>`
      : '<p style="font-size:15px">No dated records in this decade.</p>'}
    <p class="muted" style="font-size:14px;margin-top:10px">Records without a date only show under All years.</p>`;
}

function showCluster(gr) {
  document.getElementById('mappanel').innerHTML = `<h3 style="margin-top:0">${gr.places.length} places here</h3>
    <ul class="plainlist">${gr.places.map(({pl, ev}) => { const n = new Set(ev.map(e => e.id)).size; return `<li><a href="#map-${esc(pl.id)}">${esc(pl.name)}</a> <span class="muted">${n} ${n === 1 ? 'person' : 'people'}</span></li>`; }).join('')}</ul>
    <p style="margin:10px 0 0"><button id="mapback">${mapState.decade ? `Back to the ${mapState.decade}s` : 'All places'}</button></p>`;
  document.getElementById('mapback').onclick = () => { mapState.sel = null; mapCtx.render(); };
}

function showPlace(gr, scroll) {
  const panel = document.getElementById('mappanel');
  panel.innerHTML = [...gr.places].sort((a, b) => (b.pl.id === mapState.want) - (a.pl.id === mapState.want)).map(({pl, ev}) => {
    ev = [...ev].sort((a, b) => (year(a.when) || 9999) - (year(b.when) || 9999));
    return `<div class="placeblock"><h3 style="margin:0 0 2px">${esc(pl.name)}</h3>
      <div class="muted" style="font-size:14px">${esc(pl.kind === 'office' ? 'Office' : KINDONE[kindOf(pl)])}${pl.area ? ' \u00b7 ' + esc(pl.area) : ''}${APPROX[pl.precision] && pl.kind !== 'area' ? ' \u00b7 ' + APPROX[pl.precision] : ''}${['address', 'landmark', 'street'].includes(pl.precision) ? ` \u00b7 <a href="https://www.openstreetmap.org/?mlat=${pl.lat}&amp;mlon=${pl.lng}#map=17/${pl.lat}/${pl.lng}" target="_blank" rel="noopener">street map</a>` : ''}</div>
      ${pl.geonote ? `<p class="muted" style="font-size:14px;margin:4px 0 0">${esc(pl.geonote)}</p>` : ''}
      ${INSTS.filter(i => (i.places || []).includes(pl.id)).map(i => `<p style="margin:6px 0 0"><a href="#inst-${esc(i.id)}">${esc(i.name)} page \u2192</a></p>`).join('')}
      <ul class="plainlist">${ev.map(e => P[e.id] ? `<li><a href="#person-${esc(e.id)}">${esc(P[e.id].name.display)}</a> <span class="muted">${esc(ROLE[e.role] || e.role)}${e.when ? ' ' + esc(fmtDate(e.when)) : ''}</span>${evMark(e)}</li>` : '').join('')}</ul></div>`;
  }).join('') + `<p style="margin:10px 0 0"><button id="mapback">${mapState.decade ? `Back to the ${mapState.decade}s` : 'All places'}</button></p>`;
  document.getElementById('mapback').onclick = () => { mapState.sel = null; mapCtx.render(); };
  if (scroll && innerWidth < 900) panel.scrollIntoView({behavior: 'smooth', block: 'nearest'});
}

/* ---------- census snapshots ---------- */
const HOUSES = window.CENSUS || [], CYEARS = window.CENSUS_YEARS || {};
const CLINES = ['Schmidt', 'Wenning', 'Bruhl', 'O\u2019Shaughnessy', 'Uihlein'];
let censusLine = '';
const censusRows = p => (p.timeline || []).filter(r => /^1[89]\d0$/.test(r.date || '') && /census/i.test(r.source || ''));
// 1920 was counted on January 1, 1910 on April 15, 1930-1950 on April 1, the earlier ones on June 1
const CENSUSDAY = {1910: '04-15', 1920: '01-01', 1930: '04-01', 1940: '04-01', 1950: '04-01'};
function ageAt(p, y) {
  const b = p.birth?.date, by = year(b);
  if (!by) return null;
  return y - by - (b.length === 10 && b.slice(5) > (CENSUSDAY[y] || '06-01') ? 1 : 0);
}
// the name they went by at the time: no "Fr." or "Dr." on a child, and the surname from before the marriage
function censusName(p, h) {
  const y = h.y, sp = p.spouses || [];
  const wed = sp.some(s => h.m.some(m => m[0] === s.id)) || sp.some(s => year(s.married) && year(s.married) <= y)
    || (p.children || []).some(c => year(P[c]?.birth?.date) <= y && P[c]?.birth?.date);
  let n = (window.CENSUS_NAMES || {})[p.id];
  n = n ? n + ' ' + ((!wed && p.name.birth_surname) || p.name.married_surname || p.name.birth_surname) : wed ? p.name.display : fanName(p);
  return ageAt(p, y) !== null && ageAt(p, y) < 24 ? n.replace(/^(Dr|Fr|Rev|Capt|Mother|Sister)\.? /, '') : n;
}
function censusMember([id, text, flag], h) {
  const y = h.y;
  const p = P[id];
  if (!p) return `<li><span class="av" aria-hidden="true">${esc(id[0])}</span><div><b>${esc(id)}</b>${text ? `<p>${esc(text)}</p>` : ''}</div></li>`;
  const raw = flag ? null : censusRows(p).find(r => r.date === String(y))?.age?.replace('?', '');
  const calc = ageAt(p, y), exact = (p.birth?.date || '').length === 10 && !p.birth.approx;
  const off = raw && /^\d+$/.test(raw) && calc !== null && Math.abs(raw - calc) >= (exact ? 2 : 4);
  // an age quoted in a relative's row ("Age given as 19") beats one worked out from the birth date
  const quoted = /^Age given as (\d+)(?:, )?/.exec(text);
  if (quoted) { text = text.slice(quoted[0].length); text = text && text[0].toUpperCase() + text.slice(1); }
  const age = raw ? raw.replace('<', 'under ') : quoted ? quoted[1] : flag && calc !== null ? (calc < 1 ? 'under 1' : (exact ? '' : 'about ') + calc) : '';
  return `<li class="${flag === 'x' ? 'guess' : ''}"><a href="#person-${esc(id)}">${av(p)}<div><b>${esc(censusName(p, h))}</b>${age ? `<span class="age">${esc(age)}</span>` : ''}${off ? `<span class="off">by birth date, ${calc}</span>` : ''}${text ? `<p>${esc(text)}</p>` : ''}</div></a></li>`;
}
function censusHouse(h) {
  const others = HOUSES.filter(o => o.f === h.f).map(o => o.y);
  const facts = [h.own, h.val, h.radio && 'Has a radio', h.help].filter(Boolean);
  const raw = h.m.flatMap(([id, , flag]) => flag || !P[id] ? [] : censusRows(P[id]).filter(r => r.date === String(h.y)).map(r => [P[id], r]));
  return `<article class="house" id="house-${esc(h.f)}" tabindex="-1">
    <div class="hline">${esc(h.line)} line</div>
    <h3>${esc(h.t)}</h3>
    ${h.a ? `<p class="haddr">${h.pl && S.places.some(x => x.id === h.pl) ? `<a href="#map-${esc(h.pl)}">${esc(h.a)}</a>` : esc(h.a)}</p>` : ''}
    ${facts.length ? `<ul class="hfacts">${facts.map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}
    <ul class="hpeople">${h.m.map(m => censusMember(m, h)).join('')}</ul>
    ${h.n ? `<p class="hnote">${esc(h.n)}</p>` : ''}
    ${h.img ? `<p class="hpage">${h.img.map((f, i) => `<a href="#clip-${esc(f)}" data-clip="${esc(f)}">${i ? 'and the next page' : 'See the census page'}</a>`).join(' ')}</p>` : ''}
    ${raw.length ? `<details><summary>The family notes, word for word</summary>${raw.map(([p, r]) => `<p><b>${esc(p.name.display)}</b> ${esc(r.event || '(no details)')} <span class="muted">${srcFor(r)}</span></p>`).join('')}</details>` : ''}
    ${others.length > 1 ? `<div class="hyears"><span>This household in</span>${others.map(y => y === h.y ? `<b>${y}</b>` : `<a href="#census-${y}-${esc(h.f)}">${y}</a>`).join('')}</div>` : ''}
  </article>`;
}
function census(y, house) {
  const years = Object.keys(CYEARS).map(Number);
  y = years.includes(+y) ? +y : 1940;
  const all = HOUSES.filter(h => h.y === y), info = CYEARS[y];
  if (house) censusLine = '';
  const lines = CLINES.filter(l => all.some(h => h.line === l));
  if (!lines.includes(censusLine)) censusLine = '';
  const n = new Set(all.flatMap(h => h.m.map(m => m[0]))).size, i = years.indexOf(y);
  view.innerHTML = `<section class="band ph censushead"><div class="wrap"><h1>Census snapshots</h1>
    <p>Every ten years a census taker knocked on the door. Pick a year to see who was in each house, what they did, and what the home was like.</p></div></section>
  <nav class="cyears" aria-label="Census year"><div>${years.map(v => `<a href="#census-${v}" ${v === y ? 'aria-current="page"' : ''}>${v}</a>`).join('')}</div></nav>
  <section class="band censusband"><div class="wrap">
    <div class="cintro"><div><h2>${y}</h2><p class="ccount">${all.length} household${all.length === 1 ? '' : 's'}, ${n} people</p><p class="muted">${esc(info.asked)}</p></div>
      <ul>${info.points.map(x => `<li>${esc(x)}</li>`).join('')}</ul></div>
    ${lines.length > 1 ? `<div class="decades clines" role="group" aria-label="Family line">${['', ...lines].map(l => `<button data-l="${esc(l)}" aria-pressed="${l === censusLine}">${l ? esc(l) : 'All families'}<small>${l ? all.filter(h => h.line === l).length : all.length}</small></button>`).join('')}</div>` : ''}
    <div class="houses" id="houses"></div>
    <div class="cnext">${i > 0 ? `<a class="btn" href="#census-${years[i - 1]}">\u2190 ${years[i - 1]}</a>` : '<span></span>'}${i < years.length - 1 ? `<a class="btn" href="#census-${years[i + 1]}">${years[i + 1]} \u2192</a>` : ''}</div>
    <div class="ckey"><h3>How to read this</h3>
      <p>Households are pieced together from the census rows in the family notes. Where we have a picture of the census page, the card links to it. A name with a <span class="guess">dashed ring</span> isn\u2019t in the notes or on a census page we have for that year. It is placed there because of birth, marriage and death dates.</p>
      <p>Ages are the ones in the notes, and can be a year off. Where one is far from the birth date, both are shown.</p></div>
  </div></section>`;
  // open the census page over this one, so closing it brings the reader back to the same house
  document.getElementById('houses').onclick = e => {
    const a = e.target.closest('[data-clip]');
    const file = a && Object.keys(IMG).find(f => f.endsWith('/' + a.dataset.clip + '.png'));
    if (file && !e.metaKey && !e.ctrlKey) { e.preventDefault(); openLB(file); }
  };
  const render = () => { document.getElementById('houses').innerHTML = all.filter(h => !censusLine || h.line === censusLine).map(censusHouse).join(''); };
  view.querySelectorAll('.clines button').forEach(b => b.onclick = () => {
    censusLine = b.dataset.l;
    view.querySelectorAll('.clines button').forEach(x => x.setAttribute('aria-pressed', x === b));
    render();
  });
  render();
  const bar = view.querySelector('.cyears div'), on = bar.querySelector('[aria-current]');
  const center = () => { bar.scrollLeft = on.offsetLeft - (bar.clientWidth - on.offsetWidth) / 2; };
  center(); document.fonts?.ready.then(center);
  if (house) requestAnimationFrame(() => { const el = document.getElementById('house-' + house); if (el) { el.classList.add('sel'); el.scrollIntoView({block: 'start'}); el.focus({preventScroll: true}); } });
}
function censusCards(p) {
  const rows = censusRows(p);
  const link = y => HOUSES.find(h => h.y === y && h.m.some(m => m[0] === p.id));
  const extra = HOUSES.filter(h => h.m.some(m => m[0] === p.id && m[2]));
  if (!rows.length && !extra.length) return '';
  const cards = [...rows.map(r => ({y: +r.date, t: `${r.age ? `Age ${r.age}. ` : ''}${r.event || ''}`})), ...extra.map(h => ({y: h.y, t: `${h.m.find(m => m[0] === p.id)[2] === 'x' ? 'Probably' : 'Listed'} with ${h.t}.`}))].sort((a, b) => a.y - b.y);
  return `<div><h3>In the census</h3><div class="cards">${cards.map(c => `<div class="card"><div class="k">${c.y}</div><p>${esc(c.t)}</p>${link(c.y) ? `<p><a href="#census-${c.y}-${esc(link(c.y).f)}">See the household \u2192</a></p>` : ''}</div>`).join('')}</div></div>`;
}

/* ---------- how are they related ----------
   Two name boxes, the answer in words, and a chart of the path between them. The working out is in kin.js. */
const KIN_ALIAS = {[ROOT_ID]: 'Bill Papa Dad', 'mary-beth-braeuning-schmidt': 'Beth Marybeth Mom'}; // also found by these names
const KIN_FIRST = [ROOT_ID, 'mary-beth-braeuning-schmidt', 'laura-schmidt', 'jim-landers', 'jack-landers', 'quincy-landers', 'kristen-schmidt', 'patrick-oelrich',
  'juliane-schmidt', 'larry-brown', 'connor-brown', 'hannah-brown', 'elliot-brown', 'thomas-j-schmidt', 'rosemary-oshaughnessy-schmidt'];
const KIN_TRY = [['jack-landers', 'connor-brown'], ['laura-schmidt', 'gustavus-bruhl'], [ROOT_ID, 'eleanore-tobin-bender'], ['jim-landers', 'mother-celeste-oshaughnessy'], ['mary-ann-matuska-braeuning', 'thomas-j-schmidt']];
let KINSHIP = null;
const kinName = id => id === ROOT_ID ? 'Bill Schmidt' : P[id].name.display;
const poss = s => s + (/s$/i.test(s) ? '\u2019' : '\u2019s');
const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f\u2019'.]/g, '').toLowerCase();
const kinHash = (a, b) => `#related-${a || ''}${b ? '--' + b : ''}`;
// years if we have them, else whose child or spouse they are, to tell apart people with the same name
function kinHint(p) {
  const par = (p.parents || []).filter(i => P[i]), sp = (p.spouses || []).find(s => P[s.id]);
  return [nick(p) && p.id !== ROOT_ID && !/^(Mom|Dad)/.test(nick(p)) ? `\u201c${nick(p)}\u201d` : '', lifeYears(p) || (par.length ? `child of ${par.map(kinName).join(' and ')}` : sp ? `married ${kinName(sp.id)}` : '')].filter(Boolean).join(' \u00b7 ');
}
// "Laura Landers's grandfather"; long words like "first cousin once removed" read better as "the wife of ..."
function kinPhrase(name, terms) {
  let s = name, easy = true;
  terms.forEach(t => { s = easy ? `${poss(s)} ${t}` : `the ${t} of ${s}`; easy = easy && !/ removed$/.test(t); });
  return s;
}
function related(a, b) {
  a = a === undefined ? ROOT_ID : a;
  if (!P[a] || P[a].pet) a = '';
  if (!P[b] || P[b].pet) b = '';
  const names = [a, b].map(i => i ? kinName(i) : '');
  if (a && b && a !== b && names[0] === names[1]) [a, b].forEach((i, n) => { names[n] = fullName(P[i]) + (lifeYears(P[i]) ? ` (${lifeYears(P[i])})` : ''); });
  view.innerHTML = `<section class="band ph"><div class="wrap"><h1>How are they related?</h1>${a && b ? '' : '<p>Pick any two people in the family to see how they are connected.</p>'}
    <div class="kinpick">${kinBox(0, a, 'First person')}<button id="kinswap" aria-label="Swap the two people" title="Swap"${a || b ? '' : ' disabled'}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h15m-4-4 4 4-4 4M20 16H5m4-4-4 4 4 4"/></svg></button>${kinBox(1, b, 'Second person')}</div></div></section>
  <section class="band"><div class="wrap" id="kinout">${a && b ? kinAnswer(a, b, names) : ''}
    <div class="kintry"><h3>${a && b ? 'Try another pair' : 'Or try one of these'}</h3><div class="chips">${KIN_TRY.filter(([x, y]) => P[x] && P[y] && !(x === a && y === b)).map(([x, y]) => `<a class="chip" href="${kinHash(x, y)}"><span>${esc(kinName(x))} and ${esc(kinName(y))}</span></a>`).join('')}</div></div></div></section>`;
  document.getElementById('kinswap').onclick = () => { location.hash = kinHash(b, a); };
  [a, b].forEach((id, n) => bindKinBox(n, id, pick => { location.hash = n ? kinHash(a, pick) : kinHash(pick, b); }));
  const box = document.getElementById('kinchart');
  if (box) { const r = kinRelate(a, b); observe([box], () => drawKin(box, r)); }
}
const kinRelate = (a, b) => (KINSHIP ||= window.KIN(S.families, P)).relate(a, b);

function kinBox(n, id, label) {
  return `<div class="kinbox"><label for="kin${n}">${label}</label>
    <div class="kinfield">${id ? av(P[id]) : '<span class="av" aria-hidden="true">?</span>'}<input id="kin${n}" type="text" role="combobox" aria-expanded="false" aria-controls="kinlist${n}" aria-autocomplete="list" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="Type a name" value="${id ? esc(kinName(id)) : ''}"></div>
    <ul class="kinlist" id="kinlist${n}" role="listbox" aria-label="${label}" hidden></ul></div>`;
}
function bindKinBox(n, id, done) {
  const input = document.getElementById('kin' + n), list = document.getElementById('kinlist' + n);
  const all = S.people.map(p => ({p, words: norm([kinName(p.id), fullName(p), p.name.display, p.name.birth_surname, ...(p.nicknames || []), ...(p.also_known_as || []), KIN_ALIAS[p.id]].filter(Boolean).join(' ')).split(/[\s,()"-]+/)}))
    .sort((x, y) => (KIN_FIRST.indexOf(x.p.id) + 999) % 999 - (KIN_FIRST.indexOf(y.p.id) + 999) % 999 || fullName(x.p).localeCompare(fullName(y.p)));
  let hits = [], at = -1;
  const mark = i => { at = i; [...list.children].forEach((li, j) => li.setAttribute('aria-selected', j === i)); const li = list.children[i];
    if (li?.id) { input.setAttribute('aria-activedescendant', li.id); list.scrollTop = Math.min(li.offsetTop, Math.max(list.scrollTop, li.offsetTop + li.offsetHeight - list.clientHeight)); } else input.removeAttribute('aria-activedescendant'); };
  const show = q => {
    const want = norm(q).split(/\s+/).filter(Boolean);
    hits = all.filter(x => want.every(w => x.words.some(v => v.startsWith(w)))).map(x => x.p);
    list.innerHTML = hits.map((p, i) => `<li role="option" id="kin${n}-${i}" data-i="${i}">${av(p)}<span>${esc(p.id === ROOT_ID ? 'Bill (William J.) Schmidt II' : fullName(p))}<small>${esc(kinHint(p))}</small></span></li>`).join('') || '<li class="none">No one by that name</li>';
    list.hidden = false; list.scrollTop = 0; input.setAttribute('aria-expanded', 'true');
    mark(want.length && hits.length ? 0 : -1);
  };
  const close = () => { list.hidden = true; input.setAttribute('aria-expanded', 'false'); input.removeAttribute('aria-activedescendant'); input.value = id ? kinName(id) : ''; };
  const take = p => { if (!p) return; const same = p.id === id; close(); input.blur(); if (!same) { kinPicked = true; done(p.id); } };
  input.onfocus = () => { input.select(); show('');
    if (innerWidth <= 700) scrollTo(0, input.closest('.kinbox').getBoundingClientRect().top + scrollY - document.querySelector('.top').offsetHeight - 8); }; // room for the list above the keyboard
  input.onclick = () => { if (list.hidden) show(''); };
  input.oninput = () => show(input.value);
  input.onblur = close;
  input.onkeydown = e => {
    if (e.key === 'Escape') close();
    else if (e.key === 'Enter') { e.preventDefault(); if (!list.hidden) take(hits[at]); }
    else if (/^Arrow(Down|Up)$/.test(e.key)) { e.preventDefault(); if (list.hidden) show(''); else if (hits.length) mark((at + (e.key === 'ArrowDown' ? 1 : at < 0 ? 0 : -1) + hits.length) % hits.length); }
  };
  list.onmousedown = e => e.preventDefault(); // keep the box focused, so the list is still there for the click
  list.onclick = e => take(hits[e.target.closest('[data-i]')?.dataset.i]);
}
let kinPicked = false; // someone was just chosen, so read the answer out

function kinAnswer(a, b, [na, nb]) {
  const r = kinRelate(a, b), link = id => `<a href="#person-${esc(id)}">${esc(kinName(id))}</a>`;
  if (r.kind === 'same') return `<div class="kinsay"><h2 tabindex="-1">That\u2019s the same person twice</h2><p>Pick someone else in one of the boxes.</p></div>`;
  if (r.kind === 'none') return `<div class="kinsay"><h2 tabindex="-1">No connection found</h2><p>Nothing in the family records links ${link(a)} and ${link(b)}.</p></div>`;
  const wed = r.kind === 'marriage', maybe = r.guesses.length ? 'probably ' : '', there = kinPhrase(na, r.terms), back = kinPhrase(nb, r.back);
  const short = r.terms.length <= 3 && there.length <= 62;
  const say = [];
  if (short && r.back.length === 1 && r.back[0] !== r.terms[0]) say.push(`The other way round, ${esc(na)} is ${maybe}${esc(back)}.`);
  const direct = r.segs.length === 1 && r.segs[0].type === 'marriage';
  if (wed && !direct) {
    say.push('They are related by marriage, not by blood.');
    say.push(r.segs.map(s => s.type === 'marriage' ? `${link(s.from)} married ${link(s.to)}.` : `${link(s.to)} is ${esc(poss(kinName(s.from)))} ${KINSHIP.termOf(s)}.`).join(' '));
  }
  const g = r.segs[0];
  if (!wed && g.up && g.down) {
    const who = g.shared.map(link).join(' and '), one = g.shared.length < 2, up = [KINSHIP.ancestorTerm(g.up, g.shared), KINSHIP.ancestorTerm(g.down, g.shared)];
    say.push(`The closest ${one ? 'ancestor' : 'ancestors'} they share ${one ? 'is' : 'are'} ${who}, ${up[0] === up[1] ? `${up[0]} to both` : `${esc(poss(na))} ${up[0]} and ${esc(poss(nb))} ${up[1]}`}.`);
    const off = Math.abs(g.up - g.down);
    if (/removed/.test(r.terms[0])) say.push(`\u201cRemoved\u201d means they are not in the same generation. Here they are ${['', 'one generation', 'two generations', 'three generations', 'four generations', 'five generations'][off] || off + ' generations'} apart.`);
  }
  const doubts = [...r.guesses.map(x => `Whether ${link(x.parent)} was ${esc(poss(kinName(x.child)))} ${sexWord(x.parent)} is a best guess, not a proven fact.`),
    ...r.maybeHalf.map(x => `Who ${esc(poss(kinName(x.id)))} mother was is a best guess, so this could be a half relation.`),
    ...r.otherMother.map(x => `Who ${esc(poss(kinName(x.id)))} mother was is a best guess.`)];
  return `<div class="kinsay"><h2 tabindex="-1">${short ? `${esc(nb)} is ${maybe}${esc(there)}` : `${esc(na)} and ${esc(nb)} are ${maybe}connected by marriage`}</h2>
    ${say.map(x => `<p>${x}</p>`).join('')}${doubts.length ? `<div class="kindoubt"><b>Not certain</b>${[...new Set(doubts)].map(x => `<p>${x}</p>`).join('')}</div>` : ''}</div>
    <div id="kinchart" class="kinchart"></div>`;
}
const sexWord = id => ({M: 'father', F: 'mother'}[P[id].sex] || 'parent');

// The other parent of the child this step of the path runs through: {id, unsure}, or null
function kinMate(path, i) {
  const s = path[i], up = s.by === 'up', next = path[i + 1], fam = up ? s.fam : next?.by === 'down' ? next.fam : null;
  const id = fam && fam.partners.find(x => x !== s.id && P[x]), kid = up ? path[i - 1].id : next?.id;
  return id ? {id, unsure: P[id].sex === 'F' && famIndex().child[kid].guess === 'mother'} : null;
}
// One column per stretch of the path, one row per generation. Shared ancestors sit side by side. Any other parent on the
// path is a card for the couple: the one the line runs through on top and highlighted, the other parent plain below.
function drawKin(box, r) {
  const W = box.clientWidth, spots = [], lines = [], last = r.path.length - 1;
  let col = 0, row = 0;
  r.path.forEach((s, i) => {
    const next = r.path[i + 1], prev = r.path[i - 1];
    if (s.by === 'marriage') col++;
    if (s.by === 'up') row--;
    if (s.by === 'down') row++;
    const top = s.by === 'up' && next?.by === 'down';
    if (s.by === 'down' && prev.by === 'up') col++; // down the other side
    const spot = {id: s.id, col, row, end: !i || i === last};
    if (top) {
      const mate = next.fam === s.fam && s.fam.partners.find(x => x !== s.id && P[x]);
      if (mate) spots.push({id: mate, col: col + 1, row}); else spot.col += .5;
      spot.apex = {mate: !!mate};
    } else spot.other = kinMate(r.path, i);
    spots.push(spot);
    if (i) lines.push({from: spots.find(x => x.id === prev.id), to: spot, by: s.by, guess: s.guess});
  });
  const cols = Math.max(...spots.map(s => Math.ceil(s.col))) + 1, gap = W < 600 ? 14 : 34, w = Math.min(210, (W - gap * (cols - 1)) / cols);
  if (w < 100) { // too wide for this screen: the same path as a list, one step at a time
    box.className = 'kinchart steps';
    box.innerHTML = `<ol>${r.path.map((s, i) => `<li>${i ? `<span class="by${s.guess ? ' guess' : ''}">${esc(poss(kinName(r.path[i - 1].id)))} ${s.by === 'marriage' ? ({M: 'husband', F: 'wife'}[P[s.id].sex] || 'spouse') : s.by === 'up' ? sexWord(s.id) : ({M: 'son', F: 'daughter'}[P[s.id].sex] || 'child')}</span>` : ''}${chip(P[s.id]).replace('class="chip"', `class="chip${!i || i === last ? ' end' : ''}"`)}${(m => m ? `<span class="with">Other parent: ${m.unsure ? 'probably ' : ''}<a href="#person-${esc(m.id)}">${esc(kinName(m.id))}</a></span>` : '')(kinMate(r.path, i))}</li>`).join('')}</ol>`;
    return;
  }
  const slim = w < 135, h = slim ? 84 : 64, h2 = slim ? 66 : 48, vgap = 36, minRow = Math.min(...spots.map(s => s.row)), rows = Math.max(...spots.map(s => s.row)) - minRow + 1;
  const tall = s => h + (s.other ? h2 : 0), tops = [2]; // each row is as tall as its tallest card
  for (let i = 0; i < rows; i++) tops.push(tops[i] + Math.max(...spots.filter(s => s.row - minRow === i).map(tall)) + vgap);
  const total = cols * w + (cols - 1) * gap, H = tops[rows] - vgap + 2;
  const X = s => s.col * (w + gap), Y = s => tops[s.row - minRow], mid = s => X(s) + w / 2;
  let d = '';
  const seg = (path, cls) => { d += `<path d="${path}" class="${cls}"/>`; };
  spots.filter(s => s.apex?.mate).forEach(s => seg(`M${X(s) + w} ${Y(s) + h / 2}h${gap}`, 'wed'));
  lines.forEach(({from, to, by, guess}) => {
    if (by === 'marriage') return seg(`M${X(from) + w} ${Y(from) + h / 2}H${X(to)}`, 'wed');
    const [par, kid] = by === 'up' ? [to, from] : [from, to];
    const px = par.apex?.mate ? X(par) + w + gap / 2 : mid(par), py = par.apex?.mate ? Y(par) + h / 2 : Y(par) + tall(par), my = Y(kid) - vgap / 2;
    seg(`M${px} ${py}V${my}H${mid(kid)}V${Y(kid)}`, guess ? 'guess' : '');
  });
  box.className = 'kinchart';
  box.innerHTML = `<div class="kinmap" style="width:${total}px;height:${H}px"><svg width="${total}" height="${H}" aria-hidden="true">${d}</svg>${[...spots].sort((x, y) => x.row - y.row || x.col - y.col).map(s => `<div class="kc${s.end ? ' end' : ''}" style="left:${X(s)}px;top:${Y(s)}px;width:${w}px;height:${tall(s)}px"><a href="#person-${esc(s.id)}" class="kp" style="height:${h}px"><b>${esc(kinName(s.id))}</b><small>${esc(lifeYears(P[s.id]))}</small></a>${s.other ? `<a href="#person-${esc(s.other.id)}" class="kp other" style="height:${h2}px"><span>${s.other.unsure ? 'and probably' : 'and'} ${esc(kinName(s.other.id))}</span><small>${esc(lifeYears(P[s.other.id]))}</small></a>` : ''}</div>`).join('')}</div>
    <p class="kinkey">${spots.some(s => s.other) ? '<span><i class="on"></i>The line runs through this person</span><span><i class="off"></i>The other parent</span>' : ''}${spots.some(s => s.apex?.mate) || lines.some(l => l.by === 'marriage') ? '<span><i class="wed"></i>Married</span>' : ''}<span><i></i>Parent and child</span>${lines.some(l => l.guess) ? '<span><i class="guess"></i>Best guess</span>' : ''}</p>`;
}

function later() {
  const faces = [...new Set([...FEATURED, ...Object.keys(S.portraits)])].map(id => P[id]).filter(p => p && portrait(p)).slice(0, 6);
  const pic = f => `<span class="pic" style="background-image:url('${esc(IMG[f]?.src || '')}')"></span>`;
  const cards = [
    ['#census', 'Census snapshots', 'Who lived in each house, what they did and what the home was worth, every ten years from 1850 to 1950.', pic('images/book-pages/book-pages-04.png')],
    ['#schools', 'Schools and parishes', 'St. X, Xavier University, Sacred Heart, the Jesuit houses, St. Anne Convent and more.', pic('images/st-x-church-and-college/st-x-church-and-college-01.png')],
    ['#related', 'How are they related?', 'Pick any two people and see how they are connected, by blood or by marriage.', '<span class="pic" style="background-image:url(cards/related.jpg)"></span>'],
    ['#people', 'Everyone A to Z', `Find any of the ${S.people.length} people by name.`, `<span class="pic facepic">${faces.map(p => av(p)).join('')}</span>`],
  ];
  view.innerHTML = `<section class="band ph"><div class="wrap"><h1>More</h1></div></section>
  <section class="band"><div class="wrap"><div class="views ways">${cards.map(([h, t, d, img]) => `<a class="view" href="${h}">${img}<div class="t"><h3>${t}</h3><p>${d}</p></div></a>`).join('')}</div></div></section>`;
}

const MOVED = {'story-jesuits': 'story-philosopher-and-builder'}; // old addresses that were shared
function route() {
  if (MOVED[location.hash.slice(1)]) return location.replace('#' + MOVED[location.hash.slice(1)]);
  const h = decodeURIComponent(location.hash.slice(1)) || 'home';
  if (!lb.hidden) closeLB(); // the Back button also leaves an open clipping
  let nav = h.split('-')[0], keep = false;
  const tab = /^(person|fan|tree|clips)-(.+)$/.exec(h);
  if (tab) { keep = person(tab[2], tab[1] === 'person' ? 'life' : tab[1]); nav = 'family'; }
  else if (h.startsWith('clip-')) { oneClip(h.slice(5)); nav = 'wall'; }
  else if (h.startsWith('map-')) { map(h.slice(4)); nav = 'map'; }
  else if (h.startsWith('inst-')) { inst(h.slice(5)); nav = 'schools'; }
  else if (h.startsWith('story-')) { story(h.slice(6)); nav = 'stories'; }
  else if (h === 'census' || h.startsWith('census-')) { census(...h.split('-').slice(1)); nav = 'later'; }
  else if (h === 'related' || h.startsWith('related-')) { related(...(h === 'related' ? [] : h.slice(8).split('--'))); nav = 'later'; }
  else if (/^(fan|family|notes|note-.*)$/.test(h)) { keep = person(ROOT_ID, 'fan'); nav = 'family'; }
  else if (h === 'tree') { keep = person(ROOT_ID, 'tree'); nav = 'family'; }
  else ({home, people, wall, map: () => map(), xavier, schools, stories, later}[h] || home)();
  if (['schools', 'xavier', 'people'].includes(nav)) nav = 'later';
  document.querySelectorAll('[data-nav]').forEach(a => a.classList.toggle('on', a.dataset.nav === nav));
  const it = h.startsWith('inst-') && INSTS.find(i => i.id === h.slice(5)), sy = h.startsWith('story-') && STORIES.find(i => i.id === h.slice(6));
  const name = nav === 'family' ? (P[tab?.[2]] || P[ROOT_ID]).name.display : it ? it.name : sy ? sy.title : h.startsWith('census') ? 'Census snapshots' : h.startsWith('related') ? 'How are they related?' : h === 'xavier' ? 'Xavier University' : ({people: 'Everyone', wall: 'Newspaper wall', map: 'Map', schools: 'Schools and parishes', stories: 'Stories', later: 'More'}[h] || {map: 'Map', wall: 'Newspaper wall'}[nav]);
  document.title = name && nav !== 'home' ? `${name} \u00b7 Schmidt family history` : 'Schmidt family history';
  // switching tabs keeps the header where it was, or tucks it away if it had been scrolled past
  const host = keep && document.getElementById('ptab');
  scrollTo(0, host ? Math.min(scrollY, host.offsetTop - view.querySelector('.ptabs').offsetHeight - document.querySelector('.top').offsetHeight) : 0);
  if (kinPicked) { kinPicked = false; view.querySelector('.kinsay h2')?.focus({preventScroll: true}); }
}

async function load() {
  const res = await fetch('data/site.json');
  LOADED = Date.parse(res.headers.get('Last-Modified')) || 0;
  const total = +res.headers.get('Content-Length') || 0;
  const reader = res.body.getReader(), chunks = [];
  let got = 0;
  for (;;) {
    const {done, value} = await reader.read();
    if (done) break;
    chunks.push(value); got += value.length;
    view.querySelector('.loading') && (view.querySelector('.loading').textContent = `Loading the family\u2026 ${Math.round(got / 1024)} KB${total ? ' of ' + Math.round(total / 1024) + ' KB' : ''}`);
  }
  S = JSON.parse(new TextDecoder().decode(await new Blob(chunks).arrayBuffer()));
  S.people.forEach(p => P[p.id] = p);
  (window.PETS || []).forEach(x => { P[x.id] = {id: x.id, pet: x, name: {display: x.name}, stub: false}; });
  IMG = Object.fromEntries(Object.entries(S.images));
  addEventListener('hashchange', route);
  let rt; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { if (document.getElementById('mapsvg') && window.d3 && BASE) drawMap(); }, 200); });
  route();
}
// Browsers can keep showing an old copy of the site, or a tab left open for days. Every publish gives all files a
// new date, so when a page opens or is come back to, compare dates and reload if the site is newer than this copy.
let LOADED = 0, checking = false;
async function checkForUpdate() {
  if (!LOADED || checking || document.hidden) return;
  checking = true;
  try {
    const head = await fetch('data/site.json', {method: 'HEAD', cache: 'no-store'});
    const live = head.ok && Date.parse(head.headers.get('Last-Modified')) || 0;
    if (live > LOADED && sessionStorage.getItem('updated') !== String(live)) {
      // refresh the browser's saved copies first, or the reload could bring the old ones back
      const got = await Promise.all(['./', 'index.html', 'style.css', 'content.js', 'census.js', 'kin.js', 'feedback.js', 'feedback.css', 'app.js', 'data/site.json'].map(f => fetch(f, {cache: 'reload'}).then(async r => (await r.arrayBuffer(), r.ok))));
      if (got.every(Boolean)) { sessionStorage.setItem('updated', live); location.reload(); return; } // once per version, so it can never loop
    }
  } catch { /* offline or storage blocked: keep showing this copy */ }
  checking = false;
}
document.addEventListener('visibilitychange', checkForUpdate);
addEventListener('pageshow', e => { if (e.persisted) checkForUpdate(); });
load().then(checkForUpdate).catch(e => { view.innerHTML = `<p class="band">Could not load the family data (${esc(e.message)}).</p>`; });
}
