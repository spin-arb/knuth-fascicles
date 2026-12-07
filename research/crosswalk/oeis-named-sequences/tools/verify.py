"""Re-verify every OEIS facet of data/facets.tsv: quoted run in the concept text, contiguous in
the pinned entry data at the stated index, pinned file digest as recorded, facet present in the
concept record. Exit 1 on any failure."""
import csv, hashlib, json, os, re, sys, tomllib
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
pins = {r['file']: r['sha256'] for r in csv.DictReader(open(os.path.join(D, 'authorities.tsv')), delimiter='\t')}
bad = 0
for r in csv.DictReader(open(os.path.join(D, 'data', 'facets.tsv')), delimiter='\t'):
    f = 'data/oeis/' + r['file']
    body = open(os.path.join(D, f), 'rb').read()
    ok_pin = hashlib.sha256(body).hexdigest() == pins[f]
    res = json.loads(body); res = res if isinstance(res, list) else res['results']
    ent = [e for e in res if 'A%06d' % e['number'] == r['code']]
    terms = [int(x) for x in ent[0]['data'].split(',')] if ent else []
    q = [int(x) for x in r['quoted'].split(',')]
    pos = [i for i in range(len(terms) - len(q) + 1) if terms[i:i+len(q)] == q]
    ok_idx = True
    if r['first_index'] != '-':
        off = int(ent[0]['offset'].split(',')[0])
        ok_idx = (int(r['first_index']) - off) in pos
    c = tomllib.load(open(f"inventory/concepts/{r['concept']}.toml", 'rb'))
    txt = re.sub(r'[\s,]', '', ' '.join([c.get('summary', '')] + [x.get('text', '') for x in c.get('content', [])]))
    ok_txt = ''.join(map(str, q)) in txt
    ok_fac = any(x['scheme'] == 'oeis' and x['code'] == r['code'] and x['match'] == r['match'] for x in c.get('facets', []))
    ok = ok_pin and bool(pos) and ok_idx and ok_txt and ok_fac
    bad += not ok
    print('PASS' if ok else 'FAIL', r['concept'], r['code'], f'pin={ok_pin} contiguous={bool(pos)} index={ok_idx} text={ok_txt} facet={ok_fac}')
for r in csv.DictReader(open(os.path.join(D, 'data', 'verdicts.tsv')), delimiter='\t'):
    if r['verdict'] != 'sequence: no OEIS entry found':
        continue
    for name in re.findall(r'\bs-[\w-]+', r['detail']):
        res = json.loads(open(os.path.join(D, 'data', 'oeis', name + '.json'), 'rb').read() or b'null')
        res = res if isinstance(res, list) else (res or {}).get('results') or []
        ok = not res
        bad += not ok
        print('PASS' if ok else 'FAIL', r['concept'], name, 'no results' if ok else f'{len(res)} results')
sys.exit(1 if bad else 0)
