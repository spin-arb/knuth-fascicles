"""Fetch OEIS search/entry JSON into data/oeis/ and append the pin to authorities.tsv.

usage: fetch.py NAME QUERY   (QUERY is the q= value, e.g. '1,4,22,113,571' or 'id:A000170')
"""
import hashlib, json, os, sys, time, urllib.parse, urllib.request, datetime
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
name, q = sys.argv[1], sys.argv[2]
url = 'https://oeis.org/search?' + urllib.parse.urlencode({'q': q, 'fmt': 'json'})
req = urllib.request.Request(url, headers={'User-Agent': 'inventory-crosswalk/1.0'})
body = urllib.request.urlopen(req, timeout=60).read()
path = os.path.join(root, 'data', 'oeis', name + '.json')
os.makedirs(os.path.dirname(path), exist_ok=True)
open(path, 'wb').write(body)
sha = hashlib.sha256(body).hexdigest()
auth = os.path.join(root, 'authorities.tsv')
if not os.path.exists(auth):
    open(auth, 'w').write('scheme\tfile\turl\tsha256\tretrieved\tquery\n')
open(auth, 'a').write(f'oeis\tdata/oeis/{name}.json\t{url}\t{sha}\t{datetime.date.today()}\t{q}\n')
res = json.loads(body) if body.strip() not in (b'null', b'') else None
res = res if isinstance(res, list) else (res or {}).get('results') or []
for r in res[:8]:
    print(f"A{r['number']:06d}", r['name'][:110], '|', r['data'][:90])
if not res:
    print('no results')
time.sleep(1.2)
