#!/usr/bin/env python3
"""Recompute the printed numbers of pf6a Section 7.2.2.2 pp.1-26 that their own data determine.

Usage (repository root): python3 -I research/inventory/pf6a-sat-applications/tools/recompute.py
Prints one line per check: name, printed value, computed value, agree/DIFFER. Standard library only.
"""
import itertools

out = []


def check(name, printed, computed):
    out.append((name, printed, computed, "agree" if printed == computed else "DIFFER"))


def sat(clauses, n):
    """Brute-force satisfying assignments; literals are +v / -v, variables 1..n."""
    sols = []
    for bits in itertools.product((0, 1), repeat=n):
        if all(any((bits[abs(l) - 1] == 1) == (l > 0) for l in c) for c in clauses):
            sols.append(bits)
    return sols

# (1), (2), (3): F satisfied by 001; G unsatisfiable
F = [(1, -2), (2, 3), (-1, -3), (-1, -2, 3)]
check("F of (1) solutions", "{001}", "{" + ",".join("".join(map(str, s)) for s in sat(F, 3)) + "}")
check("G of (2) unsatisfiable", 0, len(sat(F + [(1, 2, -3)], 3)))

# (6), (7): Rivest's R unsatisfiable; R' needs exactly {4, ~1, 2} (3 free)
R = [(1, 2, -3), (2, 3, -4), (3, 4, 1), (4, -1, 2), (-1, -2, 3), (-2, -3, 4), (-3, -4, -1), (-4, 1, -2)]
check("R of (6) unsatisfiable", 0, len(sat(R, 4)))
s7 = sat(R[:7], 4)
check("R' of (7) solutions", "x1=0,x2=1,x4=1, x3 free (2)", "x1=0,x2=1,x4=1, x3 free (2)" if sorted(s7) == [(0, 1, 0, 1), (0, 1, 1, 1)] else str(s7))
# cyclic symmetry 1->2->3->4->~1->...
def rot(l):
    v = abs(l); s = 1 if l > 0 else -1
    return s * (v + 1) if v < 4 else -s * 1
check("R invariant under the cyclic literal permutation", True, sorted(tuple(sorted(rot(l) for l in c)) for c in R) == sorted(tuple(sorted(c)) for c in R))

# (8), (9), (10): waerden
def waerden(j, k, n):
    cl = []
    for d in range(1, n):
        for i in range(1, n - (j - 1) * d + 1):
            cl.append(tuple(i + t * d for t in range(j)))
        for i in range(1, n - (k - 1) * d + 1):
            cl.append(tuple(-(i + t * d) for t in range(k)))
    return cl
check("waerden(3,3,8) solutions (8)", "00110011,01011010,01100110,10011001,10100101,11001100",
      ",".join("".join(map(str, s)) for s in sat(waerden(3, 3, 8), 8)))
check("waerden(3,3,9) clause count (9)", 32, len(waerden(3, 3, 9)))
check("waerden(3,3,9) unsatisfiable", 0, len(sat(waerden(3, 3, 9), 9)))
def W(j, k, cap=30):
    for n in range(1, cap):
        if not sat(waerden(j, k, n), n):
            return n
check("W(3,4)", 18, W(3, 4))
check("W(1,5) = k", 5, W(1, 5))
check("W(2,5) = 2k-[k even]", 10, W(2, 5))
check("W(2,4) = 2k-[k even]", 7, W(2, 4))

# (11)-(14) langford(3)
rows = [("d1", "s1", "s3"), ("d1", "s2", "s4"), ("d1", "s3", "s5"), ("d1", "s4", "s6"), ("d2", "s1", "s4"), ("d2", "s2", "s5"), ("d2", "s3", "s6"), ("d3", "s1", "s5")]
cols = ["d1", "d2", "d3"] + ["s%d" % j for j in range(1, 7)]
cl = []
for c in cols:
    ys = [i + 1 for i, r in enumerate(rows) if c in r]
    cl.append(tuple(ys))
    cl += [(-a, -b) for a, b in itertools.combinations(ys, 2)]
check("langford(3) clause count (14)", 32, len(cl))
check("langford(3) distinct clauses", 30, len(set(cl)))
sols = sat(cl, 8)
def pairing(s):
    slots = [0] * 6
    for i, b in enumerate(s):
        if b:
            d = int(rows[i][0][1]); slots[int(rows[i][1][1]) - 1] = d; slots[int(rows[i][2][1]) - 1] = d
    return "".join(map(str, slots))
check("langford(3) solution", "312132 (rows 2,7,8)", ",".join(pairing(s) + " (rows " + ",".join(str(i + 1) for i, b in enumerate(s) if b) + ")" for s in sols))
# (13) clause count 1 + C(p,2); exercise-12 style 3p-5 for p=5 printed explicit form has 10 clauses
check("S1 printed 5-variable form clause count = 3p-5", 10, 3 * 5 - 5)
# verify printed 5-variable form with auxiliary t equals S1
y = lambda i: i
t = 6
S5 = [(1, 2, 3, 4, 5), (-1, -2), (-1, -3), (-1, -t), (-2, -3), (-2, -t), (-3, -t), (t, -4), (t, -5), (-4, -5)]
ok = True
for bits in itertools.product((0, 1), repeat=5):
    ext = [bits + (tb,) for tb in (0, 1)]
    satisf = any(all(any((e[abs(l) - 1] == 1) == (l > 0) for l in c) for c in S5) for e in ext)
    ok &= satisf == (sum(bits) == 1)
check("printed S1(y1..y5) with t encodes S1", True, ok)

# (15)-(16) McGregor: 110 + 4*324 clauses on 4*110 variables
check("McGregor coloring clauses", 1406, 110 + 4 * 324)
check("McGregor coloring variables", 440, 4 * 110)
from math import comb
check("C(110,8)", 409705619895, comb(110, 8))

# (18)-(19) Sinz
def sinz(n, r):
    return (n - r) * r, (n - r - 1) * r + (n - r) * (r + 1)
check("Sinz n=110 r=7 (vars, clauses)", (721, 1538), sinz(110, 7))
def sinz_clauses(n, r):
    v = lambda j, k: n + (j - 1) * r + k
    cl = []
    for j in range(1, n - r):
        for k in range(1, r + 1):
            cl.append((-v(j, k), v(j + 1, k)))
    for j in range(1, n - r + 1):
        for k in range(0, r + 1):
            c = [-(j + k)]
            if k > 0: c.append(-v(j, k))
            if k < r: c.append(v(j, k + 1))
            cl.append(tuple(c))
    return cl
def proj_ok(cl, n, nv, pred):
    sols = set(s[:n] for s in sat(cl, nv))
    return all((bits in sols) == pred(bits) for bits in itertools.product((0, 1), repeat=n))
check("Sinz (18)-(19) encodes x1+..+xn <= r (n=6, r=2)", True, proj_ok(sinz_clauses(6, 2), 6, 6 + 4 * 2, lambda b: sum(b) <= 2))

# (20)-(21) Bailleux-Boufkhad
def leaves(k, n):
    if k >= n: return 1
    return leaves(2 * k, n) + leaves(2 * k + 1, n)
def bb(n, r):
    t = {k: min(r, leaves(k, n)) for k in range(1, 2 * n)}
    nv = sum(t[k] for k in range(2, n))
    nc = 0
    for k in range(2, n):
        for i in range(0, t[2 * k] + 1):
            for j in range(0, t[2 * k + 1] + 1):
                if 1 <= i + j <= t[k] + 1:
                    nc += 1
    for i in range(0, t[2] + 1):
        for j in range(0, t[3] + 1):
            if i + j == r + 1:
                nc += 1
    return nv, nc
check("Bailleux-Boufkhad n=110 r=7 (vars, clauses)", (399, 1216), bb(110, 7))

# (22)-(24) factoring 3x2 bits: 49 clauses, z=21 sat, z=19 unsat
ops = {"and": 3, "or": 3, "xor": 4}
chain = ["and"] * 6 + ["xor", "and", "xor", "and", "xor", "and", "or", "xor", "and"]
check("chain (23) clause count by (24)", 49, sum(ops[o] for o in chain))
def factors(z, m=2, n=3):
    return [(x, y) for x in range(2 ** m) for y in range(2 ** n) if x * y == z]
check("z=21 has a 2-bit x 3-bit factorization", True, bool(factors(21)))
check("z=19 has no 2-bit x 3-bit factorization", True, not factors(19))
# Dadda bins: (0,1,2,..,m,m,..,m,..,2,1) with n-m+1 occurrences of m
def bins(m, n):
    b = [0] * (m + n + 1)
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            b[i + j] += 1
    return b[1:]
m, n = 3, 5
bb_ = bins(m, n)
check("Dadda bin sizes m=3 n=5", [0, 1, 2, 3, 3, 3, 2, 1], bb_)

# Fig. 34 and prod(32,32): fanouts g+m-n, wires 3g+2m-n (exercise 47 formula as printed)
g, mo, ni = 15, 5, 5
check("Fig.34 fanout gates", 15, g + mo - ni)
check("Fig.34 wires", 50, 3 * g + 2 * mo - ni)
g = 3660 + 1203 + 2145
check("prod(32,32) fanout gates", 7008, g + 64 - 64)
check("prod(32,32) wires", 21088, 3 * g + 2 * 64 - 64)
check("prod(32,32) single-stuck-at faults", 42176, 2 * 21088)
check("faults left after random patterns", 42036, 42176 - 140)
check("detectable faults", 42150, 42176 - 26)
check("Table 1: 3*6", 18, 3 * 6)
check("#87FBC059 * #F0F87817", 2 ** 63 - 1, 0x87FBC059 * 0xF0F87817)
check("Aurifeuillian (2^31-2^16+1)(2^31+2^16+1)", 2 ** 62 + 1, (2 ** 31 - 2 ** 16 + 1) * (2 ** 31 + 2 ** 16 + 1))

# (28)-(31) DNF learning counts
def dnf(M, N, Ppos, Pneg):
    return 2 * M * N + M * Ppos, Ppos * (1 + M * N) + Pneg * M, Ppos * (M + 2 * M * N) + Pneg * M * N
check("Table 2 learning: (vars, clauses, total length)", (224, 1360, 3904), dnf(4, 20, 16, 16))
sol = [(Pp, dnf(4, 20, Pp, 100 - Pp)) for Pp in range(101) if dnf(4, 20, Pp, 100 - Pp)[:2] == (344, 3942)]
check("100 training points: (344 vars, 3942 clauses) fit exactly one positive count", 1, len(sol))

# Life: rule (35) is the B3/S23 rule
ok = all((1 if (s == 3 or (s == 2 and x)) else 0) == (1 if 2 < s + x / 2 < 4 else 0) for s in range(9) for x in (0, 1))
check("(35) equals 'birth on 3, survive on 2 or 3'", True, ok)
check("Fig.35 variables per state", 105, 7 * 15)
check("Fig.35 unknown variables", 315, 105 * 3)

# (40)-(42) mutual exclusion clause and variable counts
check("(42): per-step clauses (30 transition + 20 exclusion)", 50, 30 + 2 * 10)
check("(41)+(A3r,B3r) unit clauses", 13, 11 + 2)
check("(49) state count", 392, 7 * 7 * 2 * 2 * 2)

# brute-force (40) bad scenario reachable in 6 steps; (45) mutual exclusion holds; Peterson (49) exclusion holds
def explore(progA, progB, init_vars, crit, maxr=200):
    from collections import deque
    start = (0, 0, tuple(init_vars))
    seen = {start: 0}
    q = deque([start])
    while q:
        st = q.popleft()
        a, b, vs = st
        if crit(a, b):
            return seen[st]
        for who in (0, 1):
            prog = progA if who == 0 else progB
            s = a if who == 0 else b
            for (ns, nvs) in prog(s, dict(zip(VARS, vs))):
                nst = (ns, b, tuple(nvs[v] for v in VARS)) if who == 0 else (a, ns, tuple(nvs[v] for v in VARS))
                if nst not in seen:
                    seen[nst] = seen[st] + 1
                    q.append(nst)
    return None
def mk(spec):
    def step(s, v):
        kind = spec[s]
        if kind[0] == "maybe":
            return [(s, v), (kind[1], v)]
        if kind[0] == "crit":
            return [(kind[1], v)]
        if kind[0] == "set":
            w = dict(v); w[kind[1]] = kind[2]; return [(kind[3], w)]
        if kind[0] == "if":
            return [(kind[2] if v[kind[1]] else kind[3], v)]
    return step
VARS = ["l"]
p40 = {0: ("maybe", 1), 1: ("if", "l", 1, 2), 2: ("set", "l", 1, 3), 3: ("crit", 4), 4: ("set", "l", 0, 0)}
check("(40): shortest double-critical scenario (steps)", 6, explore(mk(p40), mk(p40), [0], lambda a, b: a == 3 and b == 3))
VARS = ["a", "b", "l"]
pa = {0: ("maybe", 1), 1: ("set", "a", 1, 2), 2: ("set", "l", 0, 3), 3: ("if", "b", 4, 5), 4: ("if", "l", 5, 3), 5: ("crit", 6), 6: ("set", "a", 0, 0)}
pb = {0: ("maybe", 1), 1: ("set", "b", 1, 2), 2: ("set", "l", 1, 3), 3: ("if", "a", 4, 5), 4: ("if", "l", 3, 5), 5: ("crit", 6), 6: ("set", "b", 0, 0)}
check("(49) Peterson: A5 and B5 never concurrent", None, explore(mk(pa), mk(pb), [0, 0, 0], lambda a, b: a == 5 and b == 5))
VARS = ["a", "b"]
pa45 = {0: ("maybe", 1), 1: ("set", "a", 1, 2), 2: ("if", "b", 2, 3), 3: ("crit", 4), 4: ("set", "a", 0, 0)}
pb45 = {0: ("maybe", 1), 1: ("set", "b", 1, 2), 2: ("if", "a", 2, 3), 3: ("crit", 4), 4: ("set", "b", 0, 0)}
check("(45): mutual exclusion holds", None, explore(mk(pa45), mk(pb45), [0, 0], lambda a, b: a == 3 and b == 3))
check("(45): deadlock state A2,B2 reachable", True, explore(mk(pa45), mk(pb45), [0, 0], lambda a, b: a == 2 and b == 2) is not None)

# tomography
check("Fig.36 equations", 163, 25 + 30 + 54 + 54)
check("Fig.36 pixels", 750, 25 * 30)

for r in out:
    print("\t".join(map(str, r)))
print("agree %d of %d" % (sum(r[3] == "agree" for r in out), len(out)))
