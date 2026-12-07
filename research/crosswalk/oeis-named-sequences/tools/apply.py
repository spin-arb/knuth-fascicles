"""Append the OEIS facets of data/facets.tsv to the concept records (facets array only)."""
import csv, json, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
pins = {r['file']: r for r in csv.DictReader(open(os.path.join(D, 'authorities.tsv')), delimiter='\t')}
for r in csv.DictReader(open(os.path.join(D, 'data', 'facets.tsv')), delimiter='\t'):
    p = f"inventory/concepts/{r['concept']}.toml"
    lines = open(p).read().split('\n')
    if any(f'code = "{r["code"]}"' in l for l in lines):
        continue
    pin = pins['data/oeis/' + r['file']]
    res = json.load(open(os.path.join(D, 'data/oeis', r['file'])))
    res = res if isinstance(res, list) else res['results']
    name = [e for e in res if 'A%06d' % e['number'] == r['code']][0]['name']
    name = name if len(name) <= 90 else name[:87] + '...'
    ev = (f"entry name '{name}'; quoted terms compared with the entry data in research/crosswalk/oeis-named-sequences/"
          f"{'data/oeis/' + r['file']} (oeis.org JSON, sha256 {pin['sha256'][:12]}…, {pin['retrieved']}): {r['why']}; match strength is a classification judgement")
    ev = ev.replace('\\', '\\\\').replace('"', '\\"')
    line = f'  {{ scheme = "oeis", code = "{r["code"]}", match = "{r["match"]}", standing = "observed", evidence = "{ev}" }}'
    i = lines.index('facets = [')
    j = next(k for k in range(i, len(lines)) if lines[k] == ']')
    if j > i + 1 and not lines[j-1].rstrip().endswith(','):
        lines[j-1] = lines[j-1].rstrip() + ','
    lines.insert(j, line)
    open(p, 'w').write('\n'.join(lines))
    print('added', r['concept'], r['code'])
