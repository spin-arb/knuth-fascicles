#!/usr/bin/env python3
"""Apply the frozen incorporation rule (LOG.md 10:40Z, 11:05Z) to inventory/errata/err2-2e.ps.gz.

T1 outcome (data/t1.tsv): err2-2e 3 determinate test rows, all listed, 0 contradictions -> R1
applies; err3-1e 5 test rows (by topic), 1 absent (20% > 10%) -> R1 not applied (no change).
R1: bug/amendment rows with incorporated 'unknown' get the class value; T1-listed rows get their
Appendix C reading instead. Plans unchanged (T2, T3 decided none). Only `incorporated` changes.
Writes data/changes.tsv. Usage (repo root): apply.py [--apply]
"""
import csv, glob, sys
D = 'research/errata/v2e2-v3e1-incorporation/'
R1 = ("v2 3rd ed. (Knuth's catalogue note: taocp.html lists this file as the main changes "
      "between the 2nd and 3rd editions; not checked row by row)")
T1 = {
    'err2-2e.ps.gz:164': "v2 3rd ed. (I2: its Appendix C lists Definition 3.5P, Lemmas 3.5P1-P4, "
                         "Algorithm 3.5L and Theorems 3.5G and 3.5P, pp.171-175, which this new "
                         "subsection introduces)",
    'err2-2e.ps.gz:639': "v2 3rd ed. (I2: its Appendix C lists Algorithm 4.5.4L on answer pages "
                         "667-668, the algorithm of this new answer 42)",
}
changes = []
for p in sorted(glob.glob('inventory/errata/err2-2e.ps.gz/*.tsv')):
    with open(p) as fh:
        rd = csv.DictReader(fh, delimiter='\t')
        hdr, rows = rd.fieldnames, list(rd)
    for r in rows:
        if r['incorporated'] == 'unknown' and r['kind'] in ('bug', 'amendment'):
            new = T1.get(r['id'], R1)
            changes.append((r['id'], r['kind'], 'T1' if r['id'] in T1 else 'R1', new))
            r['incorporated'] = new
    if '--apply' in sys.argv:
        with open(p, 'w', newline='') as fh:
            w = csv.DictWriter(fh, hdr, delimiter='\t', lineterminator='\n')
            w.writeheader(); w.writerows(rows)
with open(D + 'data/changes.tsv', 'w') as fh:
    fh.write('id\tkind\tbasis\tincorporated\n')
    for c in changes:
        fh.write('\t'.join(c) + '\n')
print(len(changes), 'rows;', sum(c[2] == 'T1' for c in changes), 'by T1')
