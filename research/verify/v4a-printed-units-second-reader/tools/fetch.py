"""Fetch OEIS search results for Volume 4A citation phrases (resumable; OEIS rate-limits).
Usage: python3 -I tools/fetch.py OUTDIR  -- raw responses go to OUTDIR, digests to data/oeis-responses.tsv."""
import datetime, hashlib, json, os, subprocess, sys, time, urllib.parse
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# OEIS refuses result offsets >= 120 (HTTP 403, observed 2026-12-07), so the broad phrase is also
# split by section number and by the other spellings; the union is deduplicated by A-number.
SECTIONS = ['7', '7.1', '7.1.1', '7.1.2', '7.1.3', '7.1.4', '7.2', '7.2.1', '7.2.1.1', '7.2.1.2', '7.2.1.3',
            '7.2.1.4', '7.2.1.5', '7.2.1.6', '7.2.1.7']
PHRASES = ['"Vol. 4A"', '"Volume 4A"', '"Vol 4A"'] + [f'"Vol. 4A" "{s}"' for s in SECTIONS] + ['"Vol. 4A" "Table"']
def fname(phrase, page):
    return phrase.replace('"', '').replace(' ', '_').replace('.', '') + f'_{page:02d}.json'
def get(url):
    for attempt in range(6):
        r = subprocess.run(['curl', '-s', '-A', 'research-client', '--max-time', '60', '-w', '\n%{http_code}', url], capture_output=True)
        body, _, code = r.stdout.rpartition(b'\n')
        if code == b'200':
            return body
        time.sleep(60 * (attempt + 1))
    raise SystemExit('failed ' + url)
for phrase in PHRASES:
    for page in range(12):
        path = os.path.join(out, fname(phrase, page))
        if not os.path.exists(path):
            url = 'https://oeis.org/search?' + urllib.parse.urlencode({'q': phrase, 'fmt': 'json', 'start': page * 10})
            open(path, 'wb').write(get(url))
            time.sleep(15)
        body = open(path, 'rb').read()
        data = json.loads(body) if body.strip() not in (b'', b'null') else None
        if not data or len(data) < 10:
            break
with open(os.path.join(here, 'data', 'oeis-responses.tsv'), 'w') as f:
    f.write('file\turl\tsha256\tbytes\tretrieved\n')
    for phrase in PHRASES:
        for page in range(12):
            path = os.path.join(out, fname(phrase, page))
            if not os.path.exists(path):
                break
            body = open(path, 'rb').read()
            url = 'https://oeis.org/search?' + urllib.parse.urlencode({'q': phrase, 'fmt': 'json', 'start': page * 10})
            f.write(f'{fname(phrase, page)}\t{url}\t{hashlib.sha256(body).hexdigest()}\t{len(body)}\t{datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()}\n')
print('done')
