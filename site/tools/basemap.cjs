// Build the map's base layers from the us-atlas and world-atlas npm packages
// (US Census and Natural Earth data). Usage:
//   node tools/basemap.cjs <us-atlas dir> <world-atlas dir> <topojson-client.js> <out dir>
const fs = require('fs'), path = require('path');
const [usDir, worldDir, tjPath, out] = process.argv.slice(2);
const topojson = require(path.resolve(tjPath));
const r = x => Math.round(x * 1000) / 1000;
const round = g => JSON.parse(JSON.stringify(g, (k, v) => typeof v === 'number' && k !== 'id' ? r(v) : v));
const inBox = (f, [w, s, e, n]) => {
  let hit = false;
  JSON.stringify(f.geometry.coordinates, (k, v) => { if (Array.isArray(v) && typeof v[0] === 'number' && v[0] > w && v[0] < e && v[1] > s && v[1] < n) hit = true; return v; });
  return hit;
};
const us = JSON.parse(fs.readFileSync(path.join(usDir, 'counties-10m.json')));
const counties = topojson.feature(us, us.objects.counties).features
  .filter(f => /^(39|21|18)/.test(f.id) && inBox(f, [-85.4, 38.6, -83.7, 39.6]));
const states = topojson.feature(us, us.objects.states);
const river = topojson.mesh(us, us.objects.states, (a, b) => a !== b && [a.id, b.id].includes('21') && [a.id, b.id].some(i => ['39', '18', '17', '54'].includes(i)));
const world = JSON.parse(fs.readFileSync(path.join(worldDir, 'countries-50m.json')));
const europe = topojson.feature(world, world.objects.countries).features.filter(f => inBox(f, [-11, 46, 16, 56]));
const data = {
  source: 'US Census Bureau cartographic boundaries (us-atlas 3.0.1) and Natural Earth (world-atlas 2.0.2)',
  counties: round({type: 'FeatureCollection', features: counties}),
  states: round(states), river: round(river),
  europe: round({type: 'FeatureCollection', features: europe}),
};
fs.mkdirSync(path.join(out, 'data'), {recursive: true});
fs.writeFileSync(path.join(out, 'data/basemap.json'), JSON.stringify(data));
console.log(counties.length, 'counties,', europe.length, 'European countries');
