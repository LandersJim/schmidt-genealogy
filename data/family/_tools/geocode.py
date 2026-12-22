"""Look up coordinates for gazetteer places and store them in geocode_cache.json.

Usage: python3 -I geocode.py   (run next to places_curated.py)
- Street addresses: US Census Bureau geocoder (no key); falls back to OpenStreetMap Nominatim.
- Streets and landmarks: Nominatim (1 request per second, generic User-Agent).
Only the place query is sent: no names or personal details.
A hit farther than MAXKM from the place's town, or an address hit without the right house number,
is not trusted: the first is dropped, the second counts as street level. Hand-checked positions go in
places_curated.PINS, which wins over this cache.
"""
import json, math, os, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import places_curated as G

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'geocode_cache.json')
UA = 'genealogy-site-geocoder/1.0'
MAXKM = 25
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def km(a, b, c, d):
    return math.hypot((a - c) * 111.2, (b - d) * 111.2 * math.cos(math.radians(a)))


def census(q, near):
    url = ('https://geocoding.geo.census.gov/geocoder/locations/onelineaddress?' +
           urllib.parse.urlencode(dict(address=q, benchmark='Public_AR_Current', format='json')))
    for m in get(url)['result']['addressMatches']:
        lat, lng = m['coordinates']['y'], m['coordinates']['x']
        if m['matchedAddress'].split()[0] == q.split()[0] and km(lat, lng, *near) < MAXKM:
            return dict(lat=round(lat, 6), lng=round(lng, 6), match=m['matchedAddress'], source='US Census geocoder', precision='address')


def nominatim(q, precision, near):
    time.sleep(1.1)
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(dict(q=q, format='jsonv2', limit=5, addressdetails=1))
    for r in get(url):
        lat, lng = float(r['lat']), float(r['lon'])
        if km(lat, lng, *near) > MAXKM:
            continue
        if precision == 'address' and r.get('address', {}).get('house_number') != q.split()[0]:
            precision = 'street'
        return dict(lat=round(lat, 6), lng=round(lng, 6), match=r['display_name'], source='OpenStreetMap Nominatim',
                    precision=precision, osm_type='%s/%s' % (r.get('category'), r.get('type')))


done = 0
for pid, g in G.P.items():
    q = g.get('q')
    if not q or (q in cache and 'error' not in cache[q]):
        continue
    near = G.TOWNS[g['area']][1:3]
    try:
        hit = None
        if g['target'] == 'address':
            hit = census(q, near) or nominatim(q, 'address', near) or nominatim(re.sub(r'^\d+\w* ', '', q), 'street', near)
        else:
            hit = nominatim(q, g['target'], near)
        hit = hit or dict(lat=None, lng=None, error='no match')
    except Exception as e:  # keep going; record the failure (tried again next run)
        hit = dict(lat=None, lng=None, error=str(e)[:200])
    cache[q] = hit
    done += 1
    print(pid, '->', hit.get('precision'), hit.get('osm_type') or '', hit.get('lat'), hit.get('lng'), hit.get('match') or hit.get('error'))
    json.dump(cache, open(CACHE, 'w'), indent=1, ensure_ascii=False)
print(done, 'looked up')
