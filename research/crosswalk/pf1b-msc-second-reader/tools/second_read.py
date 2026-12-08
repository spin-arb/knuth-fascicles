#!/usr/bin/env python3
"""Second reading of msc2020 facets: mechanical code/label check, then apply frozen verdicts.

Usage: second_read.py MSC_2020.csv VERDICTS.tsv CONCEPT.toml...  (writes data/mechanical.tsv to
stdout; with --apply, rewrites each facet line in place per its verdict)
"""
import csv, re, sys, tomllib

apply = '--apply' in sys.argv
args = [a for a in sys.argv[1:] if a != '--apply']
msc_path, verdict_path, files = args[0], args[1], args[2:]
msc = {}
with open(msc_path, encoding='latin-1', newline='') as f:
    r = csv.reader(f, delimiter='\t'); next(r)
    for row in r:
        msc[row[0]] = row[1]
verdicts = {}
with open(verdict_path, newline='') as f:
    for row in csv.DictReader(f, delimiter='\t'):
        verdicts[(row['concept'], row['code'])] = row
EV = "second reading 2026-12-07 (research/crosswalk/pf1b-msc-second-reader): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed"
print('concept\tcode\tmatch\tlabel_in_record\ttext_in_file\tcode_ok\tlabel_ok\tverdict')
seen = set()
for p in files:
    d = tomllib.load(open(p, 'rb'))
    lines = open(p, encoding='utf-8').read().split('\n')
    for f in d.get('facets', []):
        if f['scheme'] != 'msc2020' or f.get('standing') == 'observed':
            continue
        code = f['code']
        m = re.search(r"code and label '([^']*)'", f.get('evidence', ''))
        lab = m.group(1) if m else ''
        v = verdicts.get((d['id'], code))
        if v is None:
            sys.exit(f'no verdict for {d["id"]} {code}')
        seen.add((d['id'], code))
        print('\t'.join([d['id'], code, f['match'], lab, msc.get(code, 'MISSING'),
                         str(code in msc), str(lab == msc.get(code)), v['verdict']]))
        if not apply:
            continue
        pat = re.compile(r'(\{ scheme = "msc2020", code = "' + re.escape(code) + r'".*?standing = ")provisional(", evidence = ")([^"]*)(" \})')
        hits = [i for i, l in enumerate(lines) if pat.search(l)]
        if len(hits) != 1:
            sys.exit(f'{p} {code}: {len(hits)} facet lines')
        i = hits[0]
        if v['verdict'] == 'agree':
            assert code in msc and lab == msc[code]
            lines[i] = pat.sub(lambda m: m.group(1) + 'observed' + m.group(2) + m.group(3) + '; ' + EV + m.group(4), lines[i])
        elif v['verdict'] == 'dispute':
            note = '; second reading 2026-12-07 disputes the scope: ' + v['reason'] + ' (research/crosswalk/pf1b-msc-second-reader); left provisional'
            lines[i] = pat.sub(lambda m: m.group(1) + 'provisional' + m.group(2) + m.group(3) + note + m.group(4), lines[i])
        else:
            sys.exit('bad verdict ' + v['verdict'])
    if apply:
        open(p, 'w', encoding='utf-8').write('\n'.join(lines))
        tomllib.load(open(p, 'rb'))
missing = set(verdicts) - seen
if missing:
    sys.exit(f'verdicts without facets: {sorted(missing)}')
