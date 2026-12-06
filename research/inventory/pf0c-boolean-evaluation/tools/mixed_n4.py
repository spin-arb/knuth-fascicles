#!/usr/bin/env python3
"""pf0c p.7-8: chains built recursively from top-down constructions (f = g op h, costs adding plus
one) and bottom-up constructions (f = g(..., xj op xk, ...), cost plus one) give C(f) for every
4-variable class except one, whose cost-6 chains are all 'special' (case iii); it is typified by
(<x1x2x3> or x4) xor (x1 x2 x3). This recomputes the mixed bound M(f) >= C(f) for every function
and compares it with the exact C of analyse_n4.py. Usage: mixed_n4.py WORKDIR
"""
import sys, json
from collections import Counter
sys.path.insert(0, __import__('os').path.dirname(__file__))
from analyse_n4 import X, OPS, FULL, subst_tables


def main():
    d = json.load(open(sys.argv[1] + '/n4.json'))
    C, rep = d['C'], d['rep']
    M = [None] * (1 << 15)
    lists = [[0] + list(X)]
    for f in lists[0]:
        M[f] = 0
    r = 0
    while any(m is None for m in M):
        r += 1
        new = []
        def put(f):
            if f < (1 << 15) and M[f] is None:
                M[f] = r; new.append(f)
        for j in range(r):
            k = r - 1 - j
            if j > k:
                break
            for gi, g in enumerate(lists[j]):
                for h in (lists[k][gi + 1:] if j == k else lists[k]):
                    for op in OPS:
                        put(op(g, h))
        for g in lists[r - 1]:
            for f in subst_tables(g):
                put(f)
        lists.append(new)
    Mf = M + [M[f ^ FULL] for f in range(1 << 15, 1 << 16)]
    gap = sorted({rep[f] for f in range(1 << 16) if Mf[f] != C[f]})
    print('classes where top-down + bottom-up exceeds C:', len(gap),
          [('%04x' % g, C[g], Mf[g]) for g in gap])
    f19 = 0
    for x in range(16):
        a, b, c, e = [(x >> (3 - i)) & 1 for i in range(4)]
        if (int(a + b + c >= 2) | e) ^ (a & b & c):
            f19 |= 1 << (15 - x)
    ok = len(gap) == 1 and gap[0] == rep[f19] and C[f19] == 6 and Mf[f19] == 7
    print('matches the text (one class, that of (19), C = 6 but 7 without special chains):', ok)


if __name__ == '__main__':
    main()
