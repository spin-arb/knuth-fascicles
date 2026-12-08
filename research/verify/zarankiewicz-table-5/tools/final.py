"""Merge the runs into one verdict per Table 5 entry, re-checking every witness.

Usage: python3 final.py   (run from the investigation directory)
Reads data/printed-pf6a.tsv, data/m2-results.tsv, data/m2-constructions.tsv,
data/m2b-unsat.tsv, data/m3-anneal.tsv, data/oeis-pin.tsv. Writes data/results.tsv and
data/witnesses.tsv.

Lower bound: a witness matrix (M2 SAT or M3 annealing, tools/anneal.c), re-checked here without any SAT code (pairwise
row intersections of size <= 1, and its number of ones).
Upper bound (maximum <= L): either the counting bound (zsat.counting_upper),
or an UNSAT verdict at L + 1 from zcols (M2, split by column sizes) or ztypes
(M2b, split by column sizes and row types). Where both M2 and M2b proved the
same bound, both are named.
"""
import csv
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from zsat import counting_upper  # noqa: E402
from compare import quad_free_ones, oeis_square, oeis_diag  # noqa: E402


def tsv(path):
    return list(csv.DictReader(open(path), delimiter='\t'))


def main():
    P = {(int(r['m']), int(r['n'])): int(r['printed'])
         for r in tsv('data/printed-pf6a.tsv')}
    lower, upper = {}, {}

    def add_lower(k, r, w, src):
        q = quad_free_ones(w)
        assert q is not None and q == (r, k[0], k[1]), (k, r, src)
        if k not in lower or r > lower[k][0]:
            lower[k] = (r, [src], w)
        elif r == lower[k][0] and src not in lower[k][1]:
            lower[k][1].append(src)

    def add_upper(k, L, src):
        if k not in upper or L < upper[k][0]:
            upper[k] = (L, [src])
        elif L == upper[k][0] and src not in upper[k][1]:
            upper[k][1].append(src)

    for k in P:
        add_upper(k, counting_upper(*k), 'counting')
    for r in tsv('data/m2-results.tsv'):
        k = (int(r['m']), int(r['n']))
        if r['sat_verdict'] == 'SAT':
            add_lower(k, int(r['sat_at']), r['witness'], 'M2')
        if r['unsat_verdict'] == 'UNSAT':
            add_upper(k, int(r['unsat_at']) - 1, 'M2')
    hdr = ['tag', 'm', 'n', 'r', 'verdict', 'cases', 'seconds', 'witness']
    for line in open('data/m2-constructions.tsv'):
        r = dict(zip(hdr, line.rstrip('\n').split('\t')))
        if r['verdict'] == 'SAT':
            add_lower((int(r['m']), int(r['n'])), int(r['r']), r['witness'], 'M2')
    for line in open('data/m2b-unsat.tsv'):
        r = dict(zip(hdr, line.rstrip('\n').split('\t')))
        if r['verdict'] == 'UNSAT':
            add_upper((int(r['m']), int(r['n'])), int(r['r']) - 1, 'M2b')
    for r in tsv('data/m3-anneal.tsv'):
        if r['verdict'] == 'SAT':
            add_lower((int(r['m']), int(r['n'])), int(r['r']), r['witness'], 'M3')
    pins = {r['id']: r['data'] for r in tsv('data/oeis-pin.tsv')}
    sq, dg = oeis_square(pins['A376167']), oeis_diag(pins['A001197'])
    with open('data/results.tsv', 'w') as f, open('data/witnesses.tsv', 'w') as g:
        f.write('m\tn\tprinted_Z\tcounting_max\tlower_max\tupper_max\tupper_by\t'
                'computed_Z\tA376167\tA001197\tverdict\n')
        g.write('m\tn\tones\trows\n')
        for k in sorted(P):
            lo = lower.get(k)
            up = upper[k]
            ext = [x for x in (sq.get(k), dg.get(k)) if x is not None]
            if lo and lo[0] == up[0]:
                cz = lo[0] + 1
                v = 'agrees' if cz == P[k] else 'disagrees'
                if any(x != cz for x in ext):
                    v += '; OEIS differs'
            else:
                cz, v = '-', 'infeasible within budget'
            f.write('\t'.join(map(str, [k[0], k[1], P[k], counting_upper(*k),
                                        lo[0] if lo else '-', '+'.join(lo[1]) if lo else '-', up[0],
                                        '+'.join(up[1]), cz,
                                        sq.get(k, '-'), dg.get(k, '-'), v]))
                    + '\n')
            if lo:
                g.write(f'{k[0]}\t{k[1]}\t{lo[0]}\t{lo[2]}\n')


if __name__ == '__main__':
    main()
