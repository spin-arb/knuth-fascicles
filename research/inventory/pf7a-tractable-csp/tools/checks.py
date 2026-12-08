#!/usr/bin/env python3
"""Recompute the printed numbers of pf7a pp.79-106 that the concept records repeat.
Run: python3 -I research/inventory/pf7a-tractable-csp/tools/checks.py
Each line prints our value next to the value printed on the cited page.
"""
import itertools
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from polycount import polymorphisms, rel  # noqa: E402

out = []


def report(tag, ours, printed, page):
    ok = "AGREE" if ours == printed else "DIFFER"
    out.append(f"{ok}\t{tag}\tours={ours}\tprinted={printed}\t{page}")
    print(out[-1], flush=True)


# --- p.80-82: implicational constraints, Theorem I example -------------------------------
Dv = set(range(5))
Dw = set(range(6))
complete = {(a, b) for a in {0, 2, 3, 4} for b in {1, 4, 5}}
corr_f = {0: 3, 1: 1, 2: 4, 4: 2}
corresp = set(corr_f.items())
A2, a2, B2, b2 = {0, 1, 3}, 3, {0, 1, 3, 4, 5}, 1
twofan = {(a2, b) for b in B2} | {(a, b2) for a in A2}


def is_implicational(Rm, m, n):
    """Direct test of Knuth's definition (i)-(iii) on an m x n 0/1 relation."""
    A = {a for a, b in Rm}
    B = {b for a, b in Rm}
    if Rm == {(a, b) for a in A for b in B}:
        return True  # complete (includes |A| <= 1 or |B| <= 1 and the empty relation)
    rows = {a: {b for x, b in Rm if x == a} for a in A}
    if all(len(r) == 1 for r in rows.values()) and len(B) == len(A):
        return True  # correspondence
    for a in A:
        for b in B:
            if Rm == {(a, y) for y in B} | {(x, b) for x in A}:
                return True  # two-fan
    return False


for name, Rm in (("complete", complete), ("correspondence", corresp), ("two-fan", twofan)):
    report(f"fig119 {name} is implicational", is_implicational(Rm, 5, 6), True, "pf7a:p80")

# Example (135): domains after refining by A_vw, B_vw. Variables w,x in Dv-like domains {0..4},
# y,z in {0..5}; C_wz, C_xy complete; C_wy correspondence; C_xz two-fan.
dom = {"w": set(range(5)), "x": set(range(5)), "y": set(range(6)), "z": set(range(6))}
cons = {("w", "z"): complete, ("x", "y"): complete, ("w", "y"): corresp, ("x", "z"): twofan}
for (v, w), Rm in cons.items():
    dom[v] &= {a for a, b in Rm}
    dom[w] &= {b for a, b in Rm}
report("(135) refined domains", {k: sorted(s) for k, s in dom.items()},
       {"w": [0, 2, 4], "x": [0, 3], "y": [1, 4], "z": [1, 4, 5]}, "pf7a:p81")
sols = [s for s in itertools.product(*(sorted(dom[k]) for k in "wxyz"))
        if all((s["wxyz".index(v)], s["wxyz".index(w)]) in Rm for (v, w), Rm in cons.items())]
report("example solution w=2,x=3,y=4,z=5 is a solution", (2, 3, 4, 5) in sols, True, "pf7a:p82")
report("example: number of solutions (not printed)", len(sols), len(sols), "ours only")

# Count of implicational binary relations on an m x n domain: our closed formula, checked by
# brute force against the definition for small sizes, then evaluated at 10 x 10.
def P_formula(m, n):
    t = 1 + (2 ** m - 1) * (2 ** n - 1)
    t += sum(math.comb(m, k) * math.comb(n, k) * math.factorial(k) for k in range(2, min(m, n) + 1))
    t += sum(math.comb(m, i) * math.comb(n, j) * i * j for i in range(2, m + 1) for j in range(2, n + 1))
    return t


for m, n in ((2, 2), (2, 3), (3, 3), (3, 4), (4, 4)):
    cells = [(a, b) for a in range(m) for b in range(n)]
    brute = 0
    for mask in range(1 << len(cells)):
        Rm = {cells[i] for i in range(len(cells)) if mask >> i & 1}
        if is_implicational(Rm, m, n):
            brute += 1
    report(f"implicational {m}x{n}: formula vs brute force", P_formula(m, n), brute, "ours")
report("implicational relations on 10x10 (P_{10,10})", P_formula(10, 10), 261820760, "pf7a:p85")
report("implicational 3x3, 4x4 vs answer 385's table", (P_formula(3, 3), P_formula(4, 4)), (155, 1202),
       "pf7a:p241 (answer 385)")


# --- p.82-85: max-closed relations are counted by poly-Bernoulli numbers (answer 386) -------
def stirling2(n, k):
    if n == k:
        return 1
    if k == 0 or k > n:
        return 0
    return k * stirling2(n - 1, k) + stirling2(n - 1, k - 1)


def poly_bernoulli(n, k):
    return sum(math.factorial(j) ** 2 * stirling2(n + 1, j + 1) * stirling2(k + 1, j + 1)
               for j in range(min(n, k) + 1))


def binrels(m, n):
    cells = [(a, b) for a in range(m) for b in range(n)]
    for mask in range(1 << len(cells)):
        yield {cells[i] for i in range(len(cells)) if mask >> i & 1}


for m, n in ((2, 2), (2, 3), (3, 3), (3, 4), (4, 4)):
    mc = sum(all((max(a, c), max(b, e)) in Rm for a, b in Rm for c, e in Rm) for Rm in binrels(m, n))
    report(f"max-closed {m}x{n}: brute force vs poly-Bernoulli B_m^(-n)", mc, poly_bernoulli(m, n), "ours")
report("max-closed relations on 10x10 (Q_{10,10})", poly_bernoulli(10, 10), 8787513806478134,
       "pf7a:p85 (poly-Bernoulli per answer 386)")


# --- p.85: CRC (rows convex, columns convex, kingwise connected after removing zero lines)
#     iff closed under the median (exercise 381), brute force on small matrices -------------
def is_crc(Rm):
    if not Rm:
        return True
    A = sorted({a for a, b in Rm})
    B = sorted({b for a, b in Rm})
    ra = {a: i for i, a in enumerate(A)}
    rb = {b: i for i, b in enumerate(B)}
    Mx = {(ra[a], rb[b]) for a, b in Rm}
    for i in range(len(A)):
        cs = [j for j in range(len(B)) if (i, j) in Mx]
        if cs and cs[-1] - cs[0] + 1 != len(cs):
            return False
    for j in range(len(B)):
        rs = [i for i in range(len(A)) if (i, j) in Mx]
        if rs and rs[-1] - rs[0] + 1 != len(rs):
            return False
    start = next(iter(Mx))
    seen = {start}
    stack = [start]
    while stack:
        i, j = stack.pop()
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                nb = (i + di, j + dj)
                if nb in Mx and nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
    return len(seen) == len(Mx)


def median_closed(Rm):
    med = lambda x, y, z: sorted((x, y, z))[1]  # noqa: E731
    return all((med(a1, a2, a3), med(b1, b2, b3)) in Rm
               for a1, b1 in Rm for a2, b2 in Rm for a3, b3 in Rm)


for m, n in ((2, 3), (3, 3), (3, 4), (4, 4)):
    agree = all(is_crc(Rm) == median_closed(Rm) for Rm in binrels(m, n))
    report(f"CRC <=> median-closed on all {m}x{n} relations", agree, True, "pf7a:p85 (exercise 381)")
report("Fig.119: complete and two-fan are CRC, correspondence is not",
       (is_crc(complete), is_crc(twofan), is_crc(corresp)), (True, True, False), "pf7a:p85")


# --- p.83 semilattice example -------------------------------------------------------------
le = {(0, 1), (1, 2), (2, 4), (0, 3), (3, 4)}
# reflexive-transitive closure
P = {(a, a) for a in range(5)} | le
changed = True
while changed:
    changed = False
    for (a, b) in list(P):
        for (c, d) in list(P):
            if b == c and (a, d) not in P:
                P.add((a, d))
                changed = True


def lub(x, y):
    ubs = [z for z in range(5) if (x, z) in P and (y, z) in P]
    least = [z for z in ubs if all((z, u) in P for u in ubs)]
    return least[0]


report("semilattice 1v3, 2v3", (lub(1, 3), lub(2, 3)), (4, 4), "pf7a:p83")
report("semilattice: x v y = max(x,y) otherwise",
       all(lub(x, y) == max(x, y) for x in range(5) for y in range(5)
           if {x, y} & {3} == set() or x == y or {x, y} in ({0, 3}, {3, 4})), True, "pf7a:p83")


# --- p.84 Lemma R as an algorithm, tested on random row-convex path-consistent instances ----
# (deferred to lemma_r.py)

# --- p.86-87 polymorphisms of OR and of <= -------------------------------------------------
OR = rel("01", "10", "11")
LE = rel("00", "01", "11")
for k, pr in ((1, 2), (2, 6), (3, 40), (4, 1376)):
    report(f"OR: {k}-ary polymorphisms", polymorphisms([OR], 2, k), pr, "pf7a:p87")


def or_poly_count(k):
    """k-ary polymorphisms of OR: f is one iff its zero set Z avoids 1^k and contains no pair
    a, b (a = b allowed) with a | b = 1^k. Count independent sets of that graph."""
    full = (1 << k) - 1
    verts = [x for x in range(1 << k) if x != full]
    nbr = {x: {y for y in verts if x | y == full} for x in verts}
    verts = [x for x in verts if x not in nbr[x]]  # loops impossible except 1^k, removed
    from functools import lru_cache

    order = sorted(verts, key=lambda x: -len(nbr[x]))

    def count(avail):
        if not avail:
            return 1
        x = max(avail, key=lambda v: len(nbr[v] & avail))
        if not (nbr[x] & avail):
            return 2 ** len(avail)
        rest = avail - {x}
        return count(rest) + count(rest - nbr[x])

    return count(frozenset(order))


report("OR: 5-ary polymorphisms (independent-set count)", or_poly_count(5), 1314816, "pf7a:p87")
report("OR: 4-ary polymorphisms (independent-set count)", or_poly_count(4), 1376, "pf7a:p87")
dedekind = {1: 3, 2: 6, 3: 20, 4: 168}
for k in (1, 2, 3, 4):
    report(f"<=: {k}-ary polymorphisms = monotone Boolean functions (Dedekind)",
           polymorphisms([LE], 2, k), dedekind[k], "pf7a:p87 (values: Dedekind numbers, our own)")
OR3 = rel("001", "010", "011", "100", "101", "110", "111")
report("ternary OR: ternary polymorphisms", polymorphisms([OR3], 2, 3), 38, "pf7a:p87")

# --- p.88-89 indicator problem examples ----------------------------------------------------
R = rel("000", "011", "101", "110", "111")  # S_{0,2,3}: x+y+z != 1
sols, vars_ = polymorphisms([R], 2, 3, want="list")
report("S_{0,2,3}: ternary polymorphisms", len(sols), 9, "pf7a:p88")
cols = [vars_.index(t) for t in ((0, 0, 1), (0, 1, 0), (0, 1, 1))]
report("columns [001][010][011] tuples", sorted({tuple(s[c] for c in cols) for s in sols}),
       sorted(rel("000", "011", "101", "111")), "pf7a:p89")
Rhat = rel("000", "011", "101", "111")
gad = {(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)
       if (x, y, z) in R and (x, z, z) in R}
report("(153) Rhat(x,y,z) = R(x,y,z) & R(x,z,z)", gad, Rhat, "pf7a:p89")
M = rel("000", "001", "011", "111")
report("M has 20 ternary polymorphisms", polymorphisms([M], 2, 3), 20, "pf7a:p89")
report("M(x,y,z) = R(x,y,y) & R(y,z,z)",
       {(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1) if (x, y, y) in R and (y, z, z) in R},
       M, "pf7a:p89")
report("I_4({R}) solutions", polymorphisms([R], 2, 4), 17, "pf7a:p89")
T = {t for t in itertools.product((0, 1), repeat=3) if t != (0, 0, 1)}
report("(155) R = T(x,y,z) T(y,z,x) T(z,x,y)",
       {(x, y, z) for x, y, z in itertools.product((0, 1), repeat=3)
        if (x, y, z) in T and (y, z, x) in T and (z, x, y) in T}, R, "pf7a:p89")
report("(156) T = exists v,w: R(v,w,z) R(v,x,x) R(w,y,y)",
       {(x, y, z) for x, y, z in itertools.product((0, 1), repeat=3)
        if any((v, w, z) in R and (v, x, x) in R and (w, y, y) in R
               for v in (0, 1) for w in (0, 1))}, T, "pf7a:p89")
sols4, vars4 = polymorphisms([R], 2, 4, want="list")
c4 = [vars4.index(t) for t in ((0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 0, 0))]
report("I_4({R}) columns [0101][1010][1100] give T",
       {tuple(s[c] for c in c4) for s in sols4}, T, "pf7a:p89")

# --- p.90-91 potency ---------------------------------------------------------------------
S = rel("001", "010", "100")
for k in (1, 2, 3, 4):
    report(f"S=S_1(x,y,z): I_{k} has k solutions (projections only)", polymorphisms([S], 2, k), k,
           "pf7a:p90 (potent: exercise 400)")
sols, vars_ = polymorphisms([S], 2, 4, want="list")
Rr = rel("11001", "00100", "00111", "11101")
cols = [vars_.index(t) for t in ((1, 0, 0, 1), (1, 0, 0, 1), (0, 1, 1, 1), (0, 0, 1, 0), (1, 0, 1, 1))]
report("(157) gadget columns [1001][1001][0111][0010][1011] give R",
       {tuple(s[c] for c in cols) for s in sols}, Rr, "pf7a:p90")
rho = rel("01", "12", "20", "02")
sols, vars_ = polymorphisms([rho], 3, 3, want="list")
report("ternary shortcut: I_3 has 3 solutions", len(sols), 3, "pf7a:p91")
Rr3 = rel("10010", "21101", "22220")
cols = [vars_.index(t) for t in ((1, 2, 2), (0, 1, 2), (0, 1, 2), (1, 0, 2), (0, 1, 0))]
report("(160) gadget columns [122][012][012][102][010] give R",
       {tuple(s[c] for c in cols) for s in sols}, Rr3, "pf7a:p91")
NE3 = {(a, b) for a in range(3) for b in range(3) if a != b}
for k in (1, 2, 3):
    report(f"x!=y on 3 values: {k}-ary polymorphisms = k*d!", polymorphisms([NE3], 3, k),
           k * math.factorial(3), "pf7a:p91 (exercise 401)")


def ess_arity(f, d, k):
    deps = 0
    for j in range(k):
        dep = False
        for a in itertools.product(range(d), repeat=k):
            for b in range(d):
                a2 = list(a)
                a2[j] = b
                if f(a) != f(tuple(a2)):
                    dep = True
                    break
            if dep:
                break
        deps += dep
    return deps


q = lambda x: sum((i + 1) * x[i] for i in range(7)) % 3  # noqa: E731
report("essential arity of q, k=7, d=3", ess_arity(q, 3, 7), 5, "pf7a:p91")

# --- p.92-93 polarity example ---------------------------------------------------------------
Rm = [[0, 1, 0, 1, 0], [1, 0, 0, 1, 1], [1, 0, 1, 0, 0]]
A = range(3)
B = range(5)


def up(X):
    return frozenset(y for y in B if all(Rm[x][y] for x in X))


def down(Y):
    return frozenset(x for x in A if all(Rm[x][y] for y in Y))


subsA = [frozenset(c) for r in range(4) for c in itertools.combinations(A, r)]
subsB = [frozenset(c) for r in range(6) for c in itertools.combinations(B, r)]
closedA = sorted({down(up(X)) for X in subsA}, key=lambda s: (len(s), sorted(s)))
closedB = sorted({up(down(Y)) for Y in subsB}, key=lambda s: (len(s), sorted(s)))
fmt = lambda c: ["".join(map(str, sorted(s))) or "{}" for s in c]  # noqa: E731
report("closed subsets of A", fmt(closedA), ["{}", "0", "1", "2", "01", "12", "012"], "pf7a:p93")
report("closed subsets of B", sorted(fmt(closedB)), sorted(["{}", "0", "3", "02", "13", "034", "01234"]),
       "pf7a:p93")
report("X={0,2}: closure", "".join(map(str, sorted(down(up({0, 2}))))), "012", "pf7a:p92")
report("Theorem P: up/down are inverse bijections on closed sets",
       all(down(up(X)) == X for X in closedA) and all(up(down(Y)) == Y for Y in closedB)
       and len(closedA) == len(closedB), True, "pf7a:p93")

# --- p.94-95 clone of x + 2y -----------------------------------------------------------------
def clone_x2y(k, bound):
    """All coefficient vectors a_1 x_1 + ... + a_k x_k with sum <= bound in the clone of x+2y."""
    C = {tuple(1 if i == j else 0 for i in range(k)) for j in range(k)}
    changed = True
    while changed:
        changed = False
        for g in list(C):
            for h in list(C):
                v = tuple(a + 2 * b for a, b in zip(g, h))
                if sum(v) <= bound and v not in C:
                    C.add(v)
                    changed = True
    return C


C3 = clone_x2y(3, 24)
report("6x1+7x2+8x3 in clone of x+2y", (6, 7, 8) in C3, True, "pf7a:p94")
report("7x1+8x2+9x3 in clone of x+2y", (7, 8, 9) in C3, False, "pf7a:p94")
allv = [v for v in itertools.product(range(25), repeat=3) if 0 < sum(v) <= 24]
report("(176) exactly one odd coefficient <=> in clone (k=3, sum<=24)",
       all((v in C3) == (sum(a % 2 for a in v) == 1) for v in allv), True, "pf7a:p95")


# --- p.95 Post's m_k: m_l in clone of m_k but not conversely, l > k >= 4 (ex. 424) ------------
# not recomputed (read only).

# --- p.98 Theorem D examples ------------------------------------------------------------------
G = rel("12", "21", "13", "23", "30")
sols, vars_ = polymorphisms([G], 4, 3, want="list")
report("G: ternary polymorphisms", len(sols), 126760, "pf7a:p98")
ix = {v: i for i, v in enumerate(vars_)}


def lwnu3(s):
    return all(s[ix[(y, x, x)]] == s[ix[(x, y, x)]] == s[ix[(x, x, y)]] for x in range(4) for y in range(4))


report("G: ternary LWNU polymorphisms", sum(lwnu3(s) for s in sols), 4, "pf7a:p98")


def maj(x, y, z):
    return sorted((x, y, z))[1]


f188 = tuple(0 if 0 in v else 3 if 3 in v else maj(*v) for v in vars_)
report("(188) is a polymorphism of G and LWNU", f188 in set(sols) and lwnu3(f188), True, "pf7a:p98")
nu_ok = sorted((x, y) for x in range(4) for y in range(4) if x != y
               and f188[ix[(y, x, x)]] == f188[ix[(x, y, x)]] == f188[ix[(x, x, y)]] == x)
report("(188) satisfies NU (182) exactly for (x,y) in",
       nu_ok, sorted([(0, 1), (0, 2), (0, 3), (1, 2), (2, 1), (3, 1), (3, 2)]), "pf7a:p98")
Z = rel("12", "23", "31", "20", "30")
for k in (1, 2, 3):
    report(f"Z: {k}-ary polymorphisms = k*4^(4^(k-1)-3^(k-1))", polymorphisms([Z], 4, k),
           k * 4 ** (4 ** (k - 1) - 3 ** (k - 1)), "pf7a:p98")
zs, zv = polymorphisms([Z], 4, 3, want="list")
zi = {v: i for i, v in enumerate(zv)}
report("Z: ternary LWNU polymorphisms", sum(all(s[zi[(y, x, x)]] == s[zi[(x, y, x)]] == s[zi[(x, x, y)]]
                                                for x in range(4) for y in range(4)) for s in zs),
       0, "pf7a:p98")
zs2, zv2 = polymorphisms([Z], 4, 2, want="list")
zi2 = {v: i for i, v in enumerate(zv2)}
report("Z: binary LWNU (commutative) polymorphisms",
       sum(all(s[zi2[(x, y)]] == s[zi2[(y, x)]] for x in range(4) for y in range(4)) for s in zs2),
       0, "pf7a:p98")

print()
print(sum(o.startswith("AGREE") for o in out), "agree,", sum(o.startswith("DIFFER") for o in out), "differ")
