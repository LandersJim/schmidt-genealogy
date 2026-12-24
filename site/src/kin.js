/* How two people are related, worked out from the families in data/site.json. No page code in here: app.js draws it.
   KIN(families, P).relate(a, b) finds the closest link, blood before marriage, and puts it in words.
   A path is a list of steps: {id, by: 'start' | 'up' | 'down' | 'marriage', fam, guess}. */
window.KIN = (families, P) => {
  const child = {}, partner = {};
  families.forEach(f => {
    const ids = f.partners.filter(i => P[i]);
    (f.children || []).forEach(c => { if (P[c.id]) child[c.id] = {f, ids, guess: c.guess || f.guess || ''}; });
    ids.forEach(i => (partner[i] ||= []).push({f, ids}));
  });
  const sex = id => P[id].sex;
  const word = (id, m, f, n) => sex(id) === 'M' ? m : sex(id) === 'F' ? f : n;
  // Some guesses are only about who the mother was. The link to the father is then certain.
  // (If the wording in the data changes, both links count as guesses, which is the safe side.)
  const motherOnly = g => /mother not stated|as Kittie's son/i.test(g);
  const edgeGuess = (kid, parent) => { const g = child[kid].guess; return g && !(motherOnly(g) && sex(parent) !== 'F') ? g : ''; };

  // Closest path. Fewest marriages first, then fewest generations, then fewest guesses.
  // Going up again after coming down is not allowed without a marriage, so a path with no marriage is a blood link.
  function path(a, b) {
    const best = {[a + '|up']: {cost: 0, id: a, dir: 'up', by: 'start', prev: null}}, open = [best[a + '|up']];
    while (open.length) {
      let at = 0;
      open.forEach((s, i) => { if (s.cost < open[at].cost) at = i; });
      const s = open.splice(at, 1)[0];
      if (s.done) continue;
      s.done = true;
      if (s.id === b) { const out = []; for (let x = s; x; x = x.prev) out.unshift({id: x.id, by: x.by, fam: x.fam, guess: x.guess || ''}); return out; }
      const go = (id, dir, by, cost, fam, guess) => {
        const k = id + '|' + dir, c = s.cost + cost + (guess ? 1 : 0);
        if (best[k] && best[k].cost <= c) return;
        open.push(best[k] = {cost: c, id, dir, by, fam, guess, prev: s});
      };
      const c = child[s.id];
      if (s.dir === 'up' && c) [...c.ids].sort((x, y) => (sex(x) === 'F') - (sex(y) === 'F')).forEach(i => go(i, 'up', 'up', 10, c.f, edgeGuess(s.id, i)));
      (partner[s.id] || []).forEach(({f, ids}) => {
        (f.children || []).forEach(k => P[k.id] && go(k.id, 'down', 'down', 10, f, edgeGuess(k.id, s.id)));
        ids.forEach(i => i !== s.id && go(i, 'up', 'marriage', 10000, f, ''));
      });
    }
    return null;
  }
  const flip = p => p.map((s, i) => { const n = p[i + 1]; return {id: s.id, by: n ? {up: 'down', down: 'up', marriage: 'marriage'}[n.by] : 'start', fam: n?.fam, guess: n?.guess || ''}; }).reverse();

  // Cut a path into blood stretches (up generations, then down) and marriages
  function segments(p) {
    const segs = [];
    p.forEach((s, i) => {
      if (!i) return;
      const last = segs.at(-1), from = p[i - 1].id;
      if (s.by === 'marriage') segs.push({type: 'marriage', from, to: s.id, fam: s.fam});
      else {
        const g = last?.type === 'blood' ? last : (segs.push({type: 'blood', from, up: 0, down: 0}), segs.at(-1));
        g[s.by]++; g.to = s.id;
        if (s.by === 'up') { g.top = s.id; g.topFam = s.fam; g.topKid = from; }
        if (s.by === 'down' && g.up && g.down === 1) {
          g.half = g.topFam !== s.fam;
          g.shared = g.half ? [g.top] : s.fam.partners.filter(x => P[x]);
          // same father, but the mother of one of them is a guess: they may be half
          g.maybeHalf = !g.half && [g.topKid, s.id].filter(k => child[k].guess && motherOnly(child[k].guess));
        }
      }
    });
    return segs;
  }

  const NTH = ['', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth'];
  const TIMES = ['', 'once', 'twice', 'three times', 'four times', 'five times', 'six times', 'seven times', 'eight times'];
  const great = n => n < 1 ? '' : n < 3 ? 'great-'.repeat(n) : `${['three', 'four', 'five', 'six', 'seven', 'eight'][n - 3] || n}-times-great-`;
  function blood(up, down, id, half) { // what `id` is to someone who goes `up` to the shared ancestor
    const h = half ? 'half-' : '';
    if (!up) return down === 1 ? word(id, 'son', 'daughter', 'child') : great(down - 2) + word(id, 'grandson', 'granddaughter', 'grandchild');
    if (!down) return up === 1 ? word(id, 'father', 'mother', 'parent') : great(up - 2) + word(id, 'grandfather', 'grandmother', 'grandparent');
    if (up === 1 && down === 1) return h + word(id, 'brother', 'sister', 'sibling');
    if (down === 1) return h + great(up - 2) + word(id, 'uncle', 'aunt', 'aunt or uncle');
    if (up === 1) return h + great(down - 2) + word(id, 'nephew', 'niece', 'niece or nephew');
    const off = Math.abs(up - down);
    return `${h}${NTH[Math.min(up, down) - 1]} cousin${off ? ` ${TIMES[off]} removed` : ''}`;
  }
  function spouse(m) {
    const w = word(m.to, 'husband', 'wife', 'spouse');
    const all = (partner[m.from] || []).filter(x => x.ids.length > 1).map(x => x.f).sort((a, b) => (a.order || 9) - (b.order || 9));
    return all.length > 1 ? `${NTH[all.indexOf(m.fam) + 1]} ${w}` : w;
  }
  const later = (fam, than) => (fam.order || 0) > (than?.order || 0); // was this marriage after that one?
  const inLaw = g => (g.up === 1 && g.down < 2);
  function terms(segs) { // relation words, each one relative to the person before it
    const [x, y] = segs;
    if (segs.length === 2 && x.type !== y.type) {
      const g = x.type === 'blood' ? x : y, m = g === x ? y : x, id = y.to, wed = g === x;
      if (inLaw(g) && !(wed && g.down === 0)) return [blood(g.up, g.down, id) + '-in-law'];
      if (wed && !g.up && g.down === 1) return [blood(0, 1, id) + '-in-law'];
      if (wed && g.up === 1 && !g.down && later(m.fam, child[g.from].f)) return [word(id, 'stepfather', 'stepmother', 'stepparent')];
      if (!wed && !g.up && g.down === 1 && later(m.fam, child[g.to].f)) return [word(id, 'stepson', 'stepdaughter', 'stepchild')];
      if (wed ? g.up > 1 && g.down === 1 : g.up === 1 && g.down > 1) return [blood(g.up, g.down, id, g.half) + ' by marriage'];
    }
    return segs.map(s => s.type === 'marriage' ? spouse(s) : blood(s.up, s.down, s.to, s.half));
  }

  return {
    relate(a, b) {
      if (a === b) return {kind: 'same', path: [{id: a, by: 'start'}], segs: []};
      const p = path(a, b);
      if (!p) return {kind: 'none', path: [], segs: []};
      const segs = segments(p), back = segments(flip(p));
      return {kind: segs.some(s => s.type === 'marriage') ? 'marriage' : 'blood', path: p, segs, terms: terms(segs), back: terms(back),
        guesses: p.map((s, i) => s.guess && {child: s.by === 'up' ? p[i - 1].id : s.id, parent: s.by === 'up' ? s.id : p[i - 1].id, why: s.guess}).filter(Boolean),
        maybeHalf: segs.flatMap(s => s.maybeHalf || []).map(id => ({id, why: child[id].guess})),
        // the link runs through the father to one of his other marriages, but who the mother was is a guess
        otherMother: p.map((s, i) => { const [k, f, w] = s.by === 'up' ? [p[i - 1].id, s.id, p[i + 1]] : [s.id, p[i - 1]?.id, p[i - 1]?.by === 'marriage' && p[i - 1]];
          return i && s.by !== 'marriage' && sex(f) === 'M' && motherOnly(child[k].guess) && (w === p[i + 1] ? w?.by === 'marriage' : w) && {id: k, why: child[k].guess}; }).filter(Boolean)};
    },
    termOf: s => s.type === 'marriage' ? spouse(s) : blood(s.up, s.down, s.to, s.half),
    ancestorTerm: (n, ids) => blood(n, 0, ids[0]) && great(n - 2) + (n > 1 ? 'grand' : '') + (ids.length > 1 ? 'parents' : word(ids[0], 'father', 'mother', 'parent')),
  };
};
