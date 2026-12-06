#!/usr/bin/env python3
"""Orbit counts for pf0b Tables 3-5 (p.33) up to n = 6 by Burnside's lemma, plus the n = 6
monotone and monotone-self-dual counts by decomposition on the last variable.

Rows recomputed here, each from its definition, without enumerating the 2^(2^n) functions:
  arbitrary   Tables 3, 4, 5
  self-dual   Tables 3, 4, 5      (46) p.17: f(~x) = ~f(x)
  canalizing  Tables 3, 4, 5      p.32: n = 0, or some cofactor f|xj=c is constant
  monotone    Table 3, n = 6      f = (f0 when x6 = 0, f1 when x6 = 1) is monotone iff f0, f1 are
                                  monotone and f0 <= f1
  both        Table 3, n = 6      a self-dual f has f1 = dual(f0); so count monotone f0 <= dual(f0)

Burnside: the number of orbits is the average over the group of the number of functions fixed.
A group element is a point map g (permute variables, then complement some) and, for Table 5, an
output complement e; it fixes f when f(g x) = f(x) xor e for every point x. All constraints in
play (this one, self-duality f(~x) = f(x) xor 1, and "f is constant on the subcube xj = c") are
parity equations between points, so the number of functions meeting a set of them is 2^(number of
components) when a parity union-find finds no contradiction, and 0 otherwise. Canalizing
functions are a union of the 2n events "f constant on subcube (j, c)", counted by
inclusion-exclusion over the 2^(2n) - 1 nonempty sets of events.

Fixed counts depend only on the conjugacy class, so the sum runs over one representative per
class: cycle types for S_n (Table 4), signed cycle types for the hyperoctahedral group (Table 5).
"""
import itertools
import math
import sys
from fractions import Fraction


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield []
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield [k] + rest


def perm_classes(n):
    """(variable permutation, flip mask, class size) for each cycle type of S_n."""
    for lam in partitions(n):
        perm, pos = [0] * n, 0
        for L in lam:
            for i in range(L):
                perm[pos + i] = pos + (i + 1) % L
            pos += L
        cent = 1
        for L in set(lam):
            m = lam.count(L)
            cent *= math.factorial(m) * L ** m
        yield perm, 0, math.factorial(n) // cent


def signed_classes(n):
    """(perm, flip mask, class size) for each signed cycle type of the hyperoctahedral group."""
    for lam in partitions(n):
        lengths = sorted(set(lam), reverse=True)
        # choose, for each length L with multiplicity m, how many of its cycles are negative
        for negs in itertools.product(*[range(lam.count(L) + 1) for L in lengths]):
            perm, flip, pos = [0] * n, 0, 0
            cent = 1
            for L, k in zip(lengths, negs):
                m = lam.count(L)
                cent *= math.factorial(k) * math.factorial(m - k) * (2 * L) ** m
                for c in range(m):
                    for i in range(L):
                        perm[pos + i] = pos + (i + 1) % L
                    if c < k:
                        flip |= 1 << pos  # one complemented variable makes the cycle negative
                    pos += L
            yield perm, flip, (2 ** n) * math.factorial(n) // cent


def point_map(perm, flip, n):
    out = []
    for i in range(1 << n):
        j = 0
        for v in range(n):
            if (i >> v) & 1:
                j |= 1 << perm[v]
        out.append(j ^ flip)
    return out


class PUF:
    """Union-find with parity; returns None from count() on contradiction."""

    def __init__(self, N):
        self.p = list(range(N)); self.r = [0] * N; self.ok = True; self.N = N

    def find(self, x):
        if self.p[x] == x:
            return x, 0
        r, par = self.find(self.p[x])
        self.r[x] ^= par
        self.p[x] = r
        return r, self.r[x]

    def union(self, a, b, d):
        (ra, pa), (rb, pb) = self.find(a), self.find(b)
        if ra == rb:
            if pa ^ pb != d:
                self.ok = False
            return
        self.p[ra] = rb; self.r[ra] = pa ^ pb ^ d

    def count(self):
        if not self.ok:
            return 0
        return 2 ** sum(1 for x in range(self.N) if self.p[x] == x)


def fixed(n, g, e, selfdual, cubes):
    N = 1 << n
    U = PUF(N)
    for x in range(N):
        U.union(x, g[x], e)
        if selfdual:
            U.union(x, (N - 1) ^ x, 1)
    for cube in cubes:
        for x in cube[1:]:
            U.union(cube[0], x, 0)
    return U.count()


def subcubes(n):
    return [[i for i in range(1 << n) if ((i >> j) & 1) == c] for j in range(n) for c in (0, 1)]


_LABELS = {}


def cube_labels(n, cubes_all):
    """For every nonempty set S of subcube events: point -> component label of the union of S."""
    key = n
    if key not in _LABELS:
        m, N = len(cubes_all), 1 << n
        out = []
        for mask in range(1, 1 << m):
            U = PUF(N)
            for k in range(m):
                if (mask >> k) & 1:
                    c = cubes_all[k]
                    for x in c[1:]:
                        U.union(c[0], x, 0)
            roots = [U.find(x)[0] for x in range(N)]
            ids = {r: i for i, r in enumerate(dict.fromkeys(roots))}
            out.append((1 if bin(mask).count("1") % 2 else -1, [ids[r] for r in roots], len(ids)))
        _LABELS[key] = out
    return _LABELS[key]


def canal_fixed(n, g, e, cubes_all):
    if n == 0:
        return fixed(n, g, e, False, [])  # every 0-ary function is canalizing by definition
    total = 0
    for sign, lab, k in cube_labels(n, cubes_all):
        U = PUF(k)
        for x in range(1 << n):
            U.union(lab[x], lab[g[x]], e)
            if not U.ok:
                break
        total += sign * U.count()
    return total


def orbit_count(n, classes, with_neg, counter):
    order = (2 ** n if with_neg else 1) * math.factorial(n)
    s = 0
    for perm, flip, size in classes:
        g = point_map(perm, flip, n)
        for e in ((0, 1) if with_neg else (0,)):
            s += size * counter(g, e)
    q = Fraction(s, order * (2 if with_neg else 1))
    assert q.denominator == 1
    return int(q)


def monotone_list(n):
    if n == 0:
        return [0, 1]
    prev = monotone_list(n - 1)
    h = 1 << (n - 1)
    return [f0 | (f1 << h) for f0 in prev for f1 in prev if f0 & ~f1 == 0]


def dual(t, n):
    N = 1 << n
    return sum(1 << i for i in range(N) if not (t >> ((N - 1) ^ i)) & 1)


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    printed = {
        ("arbitrary", 3): [2, 4, 16, 256, 65536, 4294967296, 18446744073709551616],
        ("arbitrary", 4): [2, 4, 12, 80, 3984, 37333248, 25626412338274304],
        ("arbitrary", 5): [1, 2, 4, 14, 222, 616126, 200253952527184],
        ("self-dual", 3): [0, 2, 4, 16, 256, 65536, 4294967296],
        ("self-dual", 4): [0, 2, 2, 8, 32, 1088, 6385408],
        ("self-dual", 5): [0, 1, 1, 3, 7, 83, 109950],
        ("canalizing", 3): [2, 4, 14, 120, 3514, 1292276, 103071426294],
        ("canalizing", 4): [2, 4, 10, 38, 294, 15774, 149325022],
        ("canalizing", 5): [1, 2, 3, 6, 22, 402, 1228158],
    }
    bad = 0
    for n in range(nmax + 1):
        ident = list(range(1 << n))
        cubes = subcubes(n)
        got = {}
        got[("arbitrary", 3)] = fixed(n, ident, 0, False, [])
        got[("self-dual", 3)] = fixed(n, ident, 0, True, [])
        got[("canalizing", 3)] = canal_fixed(n, ident, 0, cubes)
        P, B = list(perm_classes(n)), list(signed_classes(n))
        assert sum(c[2] for c in P) == math.factorial(n) and sum(c[2] for c in B) == 2 ** n * math.factorial(n)
        for tab, cls, neg in ((4, P, False), (5, B, True)):
            got[("arbitrary", tab)] = orbit_count(n, cls, neg, lambda g, e: fixed(n, g, e, False, []))
            got[("self-dual", tab)] = orbit_count(n, cls, neg, lambda g, e: fixed(n, g, e, True, []))
            got[("canalizing", tab)] = orbit_count(n, cls, neg, lambda g, e: canal_fixed(n, g, e, cubes))
        for key in sorted(got):
            ok = got[key] == printed[key][n]
            bad += not ok
            print(f"{'ok  ' if ok else 'DIFF'} Table {key[1]} {key[0]:10s} n={n}: printed {printed[key][n]}, recomputed {got[key]}", flush=True)
    if nmax >= 6:
        import numpy as np
        m5 = np.array(monotone_list(5), dtype=np.uint64)
        pairs = int(((m5[:, None] & ~m5[None, :]) & np.uint64(0xFFFFFFFF) == 0).sum())
        d5 = np.array([dual(int(t), 5) for t in m5], dtype=np.uint64)
        both = int(((m5 & ~d5) & np.uint64(0xFFFFFFFF) == 0).sum())
        for name, val, pr in (("monotone", pairs, 7828354), ("both", both, 2646)):
            ok = val == pr
            bad += not ok
            print(f"{'ok  ' if ok else 'DIFF'} Table 3 {name:10s} n=6: printed {pr}, recomputed {val}")
    print(f"{bad} disagreement(s)")


if __name__ == "__main__":
    main()
