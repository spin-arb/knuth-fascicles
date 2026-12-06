#!/usr/bin/env python3
"""Recompute pf0b Tables 3-5 (7.1.1, p.33) and display (95) (p.32) for n <= 4 from definitions.

Reference implementation in plain Python, independent of tools/boolcount.c (which covers n = 5).
Every class is tested from its definition as stated in pf0b, never from a printed count:

  self-dual   f(x complemented) = complement of f(x)                (46), p.17
  monotone    f(x) <= f(y) whenever x <= y bitwise                  p.9
  Horn        true set closed under bitwise AND                     Theorem H (33), p.11
  Krom        true set closed under bitwise median                  Theorem S (68), p.26
  threshold   f(x) = [w.x >= t] for some integer w, t               (75), p.29
  symmetric   f depends only on x1 + ... + xn                       p.31
  canalizing  n = 0, or some cofactor f|xj=c is constant            p.32

Horn and Krom are tested through the closure characterisations, which the draft proves are
equivalent to CNF expressibility (Theorems H and S); a second, independent check below builds the
Krom and Horn functions of n <= 3 directly as conjunctions of clauses and compares the sets.
Threshold is decided twice: by LP feasibility with margin 1 (scipy HiGHS) and by enumerating all
integer weights |wj| <= 3 with every threshold; the two sets must coincide.

Table 4 counts orbits under permutations of variables; Table 5 under permutations, complementing
individual variables and complementing the function. Output: one line per printed value with the
printed number, the recomputed one, and ok/DIFF.

Usage: tables_small.py [NMAX]   (default 4; n = 5 here is slow and is done by boolcount.c)
"""
import itertools
import sys

from scipy.optimize import linprog

PRINTED = {  # pf0b p.33 Tables 3, 4, 5, columns n = 0..6 (read on the page; 'None' = no entry)
    3: {"arbitrary": [2, 4, 16, 256, 65536, 4294967296, 18446744073709551616],
        "self-dual": [0, 2, 4, 16, 256, 65536, 4294967296],
        "monotone": [2, 3, 6, 20, 168, 7581, 7828354],
        "both": [0, 1, 2, 4, 12, 81, 2646],
        "Horn": [2, 4, 14, 122, 4960, 2771104, 151947502948],
        "Krom": [2, 4, 16, 166, 4170, 224716, 24445368],
        "threshold": [2, 4, 14, 104, 1882, 94572, 15028134],
        "symmetric": [2, 4, 8, 16, 32, 64, 128],
        "canalizing": [2, 4, 14, 120, 3514, 1292276, 103071426294]},
    4: {"arbitrary": [2, 4, 12, 80, 3984, 37333248, 25626412338274304],
        "self-dual": [0, 2, 2, 8, 32, 1088, 6385408],
        "monotone": [2, 3, 5, 10, 30, 210, 16353],
        "both": [0, 1, 1, 2, 3, 7, 30],
        "Horn": [2, 4, 10, 38, 368, 29328, 216591692],
        "Krom": [2, 4, 12, 48, 308, 3028, 49490],
        "threshold": [2, 4, 10, 34, 178, 1720, 590440],
        "canalizing": [2, 4, 10, 38, 294, 15774, 149325022]},
    5: {"arbitrary": [1, 2, 4, 14, 222, 616126, 200253952527184],
        "self-dual": [0, 1, 1, 3, 7, 83, 109950],
        "threshold": [1, 2, 3, 6, 15, 63, 567],
        "both": [0, 1, 1, 2, 3, 7, 21],
        "canalizing": [1, 2, 3, 6, 22, 402, 1228158]},
}

# Display (95), p.32: the 14 classes of 3-variable functions under complementation/permutation,
# as (class size) multiset; representatives are identified below by computing each class.
PRINTED_95_SIZES = sorted([2, 6, 24, 6, 16, 2, 48, 24, 24, 24, 48, 8, 8, 16])


def tt(f, n):
    """Truth table of a Python predicate on bit tuples x = (x1..xn); point index (x1..xn)_2."""
    t = 0
    for i in range(1 << n):
        x = tuple((i >> (n - 1 - j)) & 1 for j in range(n))
        if f(x):
            t |= 1 << i
    return t


def points(t, n):
    return [i for i in range(1 << n) if (t >> i) & 1]


def self_dual(t, n):
    N = (1 << n) - 1
    return n > 0 and all(((t >> i) & 1) != ((t >> (N ^ i)) & 1) for i in range(1 << n))


def monotone(t, n):
    return all(not ((t >> i) & 1) or ((t >> (i | (1 << j))) & 1)
               for i in range(1 << n) for j in range(n))


def and_closed(t, n):
    P = points(t, n)
    return all((t >> (a & b)) & 1 for a in P for b in P)


def median_closed(t, n):
    P = points(t, n)
    return all((t >> ((a & b) | (b & c) | (a & c))) & 1 for a in P for b in P for c in P)


def symmetric(t, n):
    val = {}
    for i in range(1 << n):
        k = bin(i).count("1")
        if val.setdefault(k, (t >> i) & 1) != (t >> i) & 1:
            return False
    return True


def canalizing(t, n):
    if n == 0:
        return True
    for j in range(n):
        for c in (0, 1):
            vals = {(t >> i) & 1 for i in range(1 << n) if ((i >> j) & 1) == c}
            if len(vals) == 1:
                return True
    return False


def threshold_lp(t, n):
    # variables w1..wn, t; constraints: true points  -w.x + t <= 0 ; false points  w.x - t <= -1
    A, b = [], []
    for i in range(1 << n):
        x = [(i >> j) & 1 for j in range(n)]
        if (t >> i) & 1:
            A.append([-v for v in x] + [1]); b.append(0)
        else:
            A.append(x + [-1]); b.append(-1)
    r = linprog([0] * (n + 1), A_ub=A, b_ub=b, bounds=[(None, None)] * (n + 1), method="highs")
    return r.status == 0


def threshold_by_weights(n, B=3):
    out = set()
    for w in itertools.product(range(-B, B + 1), repeat=n):
        sums = [sum(w[j] for j in range(n) if (i >> j) & 1) for i in range(1 << n)]
        for th in range(min(sums), max(sums) + 2):
            out.add(sum(1 << i for i in range(1 << n) if sums[i] >= th))
    return out


def transforms(n, npn):
    """All point maps (as index lists) for the group; with npn, also flags for output complement."""
    out = []
    for p in itertools.permutations(range(n)):
        for flip in (range(1 << n) if npn else [0]):
            m = []
            for i in range(1 << n):
                j = 0
                for a in range(n):
                    if (i >> a) & 1:
                        j |= 1 << p[a]
                m.append(j ^ flip)
            out.append(m)
    return out


def orbits(funcs, n, npn):
    full = (1 << (1 << n)) - 1
    T = transforms(n, npn)
    seen, count, sizes = set(), 0, []
    for t in sorted(funcs):
        if t in seen:
            continue
        orb = set()
        for m in T:
            u = 0
            for i in range(1 << n):
                if (t >> i) & 1:
                    u |= 1 << m[i]
            orb.add(u)
            if npn:
                orb.add(u ^ full)
        seen |= orb
        count += 1
        sizes.append(len(orb))
    return count, sizes


def classes(n):
    allf = range(1 << (1 << n))
    C = {"arbitrary": set(allf)}
    C["self-dual"] = {t for t in allf if self_dual(t, n)}
    C["monotone"] = {t for t in allf if monotone(t, n)}
    C["both"] = C["self-dual"] & C["monotone"]
    C["Horn"] = {t for t in allf if and_closed(t, n)}
    C["Krom"] = {t for t in allf if median_closed(t, n)}
    C["symmetric"] = {t for t in allf if symmetric(t, n)}
    C["canalizing"] = {t for t in allf if canalizing(t, n)}
    lp = {t for t in allf if threshold_lp(t, n)}
    wt = threshold_by_weights(n)
    assert lp == wt, ("threshold methods disagree", n, len(lp), len(wt))
    C["threshold"] = lp
    return C


def clause_closure_check(n):
    """Second method for n <= 3: every conjunction of Krom (resp. Horn) clauses, as a set."""
    lits = [(j, s) for j in range(n) for s in (0, 1)]
    def clause_tt(c):
        return sum(1 << i for i in range(1 << n)
                   if any(((i >> (n - 1 - j)) & 1) == s for j, s in c))
    full = (1 << (1 << n)) - 1
    krom_clauses = [clause_tt(c) for k in (1, 2) for c in itertools.combinations(lits, k)]
    horn_clauses = [clause_tt(c) for k in range(1, n + 1) for c in itertools.combinations(lits, k)
                    if sum(s for _, s in c) <= 1 and len({j for j, _ in c}) == k]
    def conj(cls):
        out = set()
        for k in range(len(cls) + 1):
            for sub in itertools.combinations(cls, k):
                t = full
                for c in sub:
                    t &= c
                out.add(t)
        return out
    return conj(krom_clauses), conj(horn_clauses)


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    bad = 0
    for n in range(nmax + 1):
        C = classes(n)
        for tab in (3, 4, 5):
            for name, row in PRINTED[tab].items():
                if tab == 3:
                    got = len(C[name])
                else:
                    got, _ = orbits(C[name], n, npn=(tab == 5))
                ok = got == row[n]
                bad += not ok
                print(f"{'ok  ' if ok else 'DIFF'} Table {tab} {name:10s} n={n}: printed {row[n]}, recomputed {got}")
        if 1 <= n <= 3:
            krom, horn = clause_closure_check(n)
            for name, s in (("Krom", krom), ("Horn", horn)):
                ok = s == C[name]
                bad += not ok
                print(f"{'ok  ' if ok else 'DIFF'} n={n}: {name} closure set equals set of clause conjunctions ({len(s)})")
        if n == 3:
            cnt, sizes = orbits(C["arbitrary"], 3, npn=True)
            ok = sorted(sizes) == PRINTED_95_SIZES
            bad += not ok
            print(f"{'ok  ' if ok else 'DIFF'} (95) p.32: class sizes of the 14 NPN classes, n=3: printed {PRINTED_95_SIZES}, recomputed {sorted(sizes)}")
    print(f"{bad} disagreement(s)")


if __name__ == "__main__":
    main()
