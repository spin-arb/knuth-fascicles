#!/usr/bin/env python3
"""H5 (frozen in ../LOG.md 13:01Z): recent vs older old-list amendments against early new-edition bugs.
Usage: h5.py REPO OUTDIR. Reads OUTDIR/sections.tsv from rewrite.py. Read-only, standard library."""
import csv, os, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rewrite import VOLS, rows_of, spans, perm_test, stat

repo, outdir = sys.argv[1], sys.argv[2]
table = list(csv.DictReader(open(os.path.join(outdir, 'sections.tsv')), delimiter='\t'))
rec = defaultdict(lambda: [0, 0])
cut = {}
for vol, c in VOLS.items():
    _, oans = spans(os.path.join(repo, c['old_contents']))
    rows = rows_of(repo, c['old_list'])
    last = max(r['date'] for r in rows if r['date'][:1].isdigit())
    cut[vol] = f'{int(last[:4]) - 3}{last[4:]}'
    for r in rows:
        if r['kind'] != 'amendment' or not r['page'].isdigit() or int(r['page']) >= oans:
            continue
        if not r['unit'].startswith(c['old'] + ':') or not r['date'][:1].isdigit():
            continue
        rec[(vol, r['unit'].split(':', 1)[1])][r['date'] > cut[vol]] += 1
x_rec, x_old, y, z, vols = [], [], [], [], []
with open(os.path.join(outdir, 'h5.tsv'), 'w') as f:
    f.write('volume\tsection\tnew_pages\trecent_amend\tolder_amend\tbug_early\tbug_old\n')
    for t in table:
        o, n = rec[(t['volume'], t['section'])]
        pn = int(t['new_pages'])
        x_rec.append(n / pn); x_old.append(o / pn)
        y.append(float(t['bug_early'])); z.append(float(t['bug_old'])); vols.append(t['volume'])
        f.write(f"{t['volume']}\t{t['section']}\t{pn}\t{n}\t{o}\t{t['bug_early']}\t{t['bug_old']}\n")
out = [f'cutoffs {cut}', f'recent amendments {sum(v[1] for v in rec.values())}, older {sum(v[0] for v in rec.values())}']
for name, x in (('recent', x_rec), ('older', x_old)):
    rho, ph, pl = perm_test(x, y, z, vols)
    per = ' '.join(f"v{v}={stat([x[i] for i in range(len(x)) if vols[i]==v], [y[i] for i in range(len(x)) if vols[i]==v], [z[i] for i in range(len(x)) if vols[i]==v], None):.3f}" for v in '123')
    out.append(f'H5-{name}\tbug_early~{name}|bug_old\trho={rho:.3f}\tp_pos={ph:.4f}\tp_neg={pl:.4f}\t{per}')
open(os.path.join(outdir, 'h5.txt'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
