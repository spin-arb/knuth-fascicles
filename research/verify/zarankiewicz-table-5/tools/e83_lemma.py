"""Second, SAT-free method for err4b.textxt:83: no quad-free 13 x 22 matrix has 70 ones.

Argument (README, 'E83 by hand'): with 70 ones in 22 columns, sum C(c_j,2) <= C(13,2) = 78
forces column sizes 3^18 4^4 with equality, so every pair of the 13 rows lies in
exactly one column. A row lying in a_i size-4 columns then lies in (12 - 3 a_i)/2
size-3 columns, so every a_i is even. This script checks the two finite facts the
argument uses, by brute force:
  (1) the only multiset of 22 column sizes with sum 70 and sum C(c,2) <= 78;
  (2) no 4 four-element subsets of a 13-set pairwise meet in at most one point
      while every point lies in an even number of them.
Then 70 is impossible, and the 69-one witness in m2-results.tsv (checked by
compare.py) gives maximum 69, i.e. Z(13,22) = 70.
"""
from itertools import combinations


def c2(k):
    return k * (k - 1) // 2


def sizes():
    out = []

    def rec(pref, left, cols, mx):
        if cols == 0:
            if left == 0 and sum(c2(c) for c in pref) <= 78:
                out.append(tuple(pref))
            return
        for c in range(min(mx, left), -1, -1):
            rec(pref + [c], left - c, cols - 1, c)

    rec([], 70, 22, 13)
    return out


def quads():
    # Point relabelling is a symmetry, so the first block may be {0,1,2,3}.
    blocks = [frozenset(b) for b in combinations(range(13), 4)]
    first = frozenset(range(4))
    ok = [b for b in blocks if b != first and len(b & first) <= 1]
    found = 0
    for i, b2 in enumerate(ok):
        for j in range(i + 1, len(ok)):
            b3 = ok[j]
            if len(b2 & b3) > 1:
                continue
            for k in range(j + 1, len(ok)):
                b4 = ok[k]
                if len(b2 & b4) > 1 or len(b3 & b4) > 1:
                    continue
                deg = [0] * 13
                for b in (first, b2, b3, b4):
                    for p in b:
                        deg[p] += 1
                if all(d % 2 == 0 for d in deg):
                    found += 1
    return found


if __name__ == '__main__':
    s = sizes()
    print('admissible column-size multisets for 70 ones:', s)
    print('even-degree packings of four 4-sets in 13 points:', quads())
