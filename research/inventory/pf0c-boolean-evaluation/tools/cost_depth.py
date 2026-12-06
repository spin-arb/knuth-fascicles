#!/usr/bin/env python3
"""Independent result (not in pf0c): for every one of the 222 classes of 4-variable functions,
the least depth achievable by a chain of minimum cost C(f), against the minimum depth D(f).
Inputs: n4.json (analyse_n4.py; depths at cost <= 6 from the chain enumeration of chains4.c)
and sat_depth.json (sat_depth.py; the 12 classes with C = 7). Writes a TSV, one row per class.
Usage: cost_depth.py WORKDIR OUT.tsv
"""
import sys, json
from collections import Counter
sys.path.insert(0, __import__('os').path.dirname(__file__))
from sat_depth import chain_exists


def main():
    d = json.load(open(sys.argv[1] + '/n4.json'))
    sat = {r: dd for r, _, dd in json.load(open(sys.argv[1] + '/sat_depth.json'))}
    C, D, L, rep, dac = d['C'], d['D'], d['L'], d['rep'], d['depth_at_cost']
    size = Counter(rep)
    rows = ['class_rep_hex\tclass_size\tC\tL\tD\tleast_depth_at_cost_C\tpenalty\tleast_cost_at_depth_D\tsource']
    extra = Counter()
    pen = Counter(); penf = Counter()
    for r in sorted(size):
        ld = dac[r][C[r]] if C[r] <= 6 else sat[r]
        src = 'enumeration (chains4.c)' if C[r] <= 6 else 'SAT (sat_depth.py)'
        cd = next((c for c in range(C[r], 7) if dac[r][c] <= D[r]), None)
        if cd is None and C[r] == 7:
            assert ld == D[r]  # C = 7 classes: minimum depth reached at minimum cost (SAT)
            cd = C[r]
        elif cd is None:  # no chain of <= 6 steps reaches depth D: ask SAT for 7, 8, ... steps
            cd = 7
            while not chain_exists(r, cd, D[r]):
                cd += 1
            src += '; least cost at depth D by SAT'
        extra[cd - C[r]] += 1
        rows.append('%04x\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s' % (r, size[r], C[r], L[r], D[r], ld, ld - D[r], cd, src))
        pen[ld - D[r]] += 1; penf[ld - D[r]] += size[r]
    open(sys.argv[2], 'w').write('\n'.join(rows) + '\n')
    print('classes by depth penalty of minimum-cost chains:', dict(pen), 'functions:', dict(penf))
    print('classes by extra cost needed to reach minimum depth:', dict(extra))
    byc = Counter(C[r] for r in size if (dac[r][C[r]] if C[r] <= 6 else sat[r]) > D[r])
    print('penalised classes by cost:', dict(sorted(byc.items())))


if __name__ == '__main__':
    main()
