"""Look up coordinates for gazetteer places and store them in geocode_cache.json.

Usage: python3 -I geocode.py   (run next to places_curated.py)
- Street addresses: US Census Bureau geocoder (no key); falls back to OpenStreetMap Nominatim.
- Streets and landmarks: Nominatim (1 request per second, generic User-Agent).
Only the place query is sent: no names or personal details.
"""
import json, os, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import places_curated as G

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'geocode_cache.json')
UA = 'genealogy-site-geocoder/1.0'
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def census(q):
    url = ('https://geocoding.geo.census.gov/geocoder/locations/onelineaddress?' +
           urllib.parse.urlencode(dict(address=q, benchmark='Public_AR_Current', format='json')))
    m = get(url)['result']['addressMatches']
    if m:
        c = m[0]['coordinates']
        return dict(lat=round(c['y'], 6), lng=round(c['x'], 6), match=m[0]['matchedAddress'], source='US Census geocoder',
                    precision='address')


def nominatim(q, precision):
    time.sleep(1.1)
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(dict(q=q, format='json', limit=1))
    r = get(url)
    if r:
        return dict(lat=round(float(r[0]['lat']), 6), lng=round(float(r[0]['lon']), 6), match=r[0]['display_name'],
                    source='OpenStreetMap Nominatim', precision=precision, osm_type=r[0].get('type'))


done = 0
for pid, g in G.P.items():
    q = g.get('q')
    if not q or q in cache:
        continue
    hit = None
    try:
        if g['target'] == 'address' and re.match(r'^\d', q):
            hit = census(q)
            if not hit:
                hit = nominatim(q, 'address')
        else:
            hit = nominatim(q, g['target'])
            if not hit and g['target'] == 'street':
                hit = nominatim(re.sub(r'^\S+ ', '', q, count=0), 'street')
    except Exception as e:  # keep going; record the failure
        hit = dict(lat=None, lng=None, error=str(e)[:200])
    cache[q] = hit or dict(lat=None, lng=None, error='no match')
    done += 1
    print(pid, '->', (hit or {}).get('match') or (hit or {}).get('error') or 'no match')
    json.dump(cache, open(CACHE, 'w'), indent=1, ensure_ascii=False)
print(done, 'looked up')
