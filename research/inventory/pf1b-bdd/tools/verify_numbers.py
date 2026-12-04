#!/usr/bin/env python3
"""Independent recomputation of small numbers that pre-fascicle 1b (Section 7.1.4) reports.

Works only from definitions as stated in the draft (beads, zeads, subtables, profiles), on truth
tables built here from each function's own definition; it never reads the draft. Each check prints
the draft locator, the draft's value and ours. Exit status 1 if any check disagrees.

Usage: verify_numbers.py
"""
import itertools
import sys

FAIL = []


def check(loc, what, draft, ours):
    ok = draft == ours
    print(("ok   " if ok else "FAIL ") + f"{loc}: {what}: draft {draft}, recomputed {ours}")
    if not ok:
        FAIL.append(loc)


def tt(f, n):
    """Truth table string, x1 most significant, as in the draft (f(0..0) first)."""
    return "".join(str(int(bool(f([(i >> (n - 1 - j)) & 1 for j in range(n)])))) for i in range(2 ** n))


def subtables(t):
    out, level = [], [t]
    while True:
        out.append(sorted(set(level)))
        if len(level[0]) == 1:
            return out
        h = len(level[0]) // 2
        level = [s[:h] for s in level] + [s[h:] for s in level]


def root_bead(s):
    while len(s) > 1 and s[: len(s) // 2] == s[len(s) // 2:]:
        s = s[: len(s) // 2]
    return s


def root_zead(s):
    while len(s) > 1 and set(s[len(s) // 2:]) == {"0"}:
        s = s[: len(s) // 2]
    return s


def profile(tables, n, root):
    """Nodes are the closure of the roots under halving: node ab -> root(a), root(b).
    (For beads this equals the set of root beads of all subtables; for zeads it does not,
    because a zero right half is never pointed to.)"""
    nodes, todo = set(), [root(t) for t in tables]
    while todo:
        s = todo.pop()
        if s in nodes:
            continue
        nodes.add(s)
        if len(s) > 1:
            todo += [root(s[: len(s) // 2]), root(s[len(s) // 2:])]
    return [sum(1 for b in nodes if len(b) == 2 ** (n - k)) for k in range(n + 1)]


def subtables_multi(tables):
    levels = None
    for t in tables:
        st = subtables(t)
        levels = st if levels is None else [sorted(set(a) | set(b)) for a, b in zip(levels, st)]
    return levels


def B(tables, n):
    return sum(profile(tables, n, root_bead))


def Z(tables, n):
    return sum(profile(tables, n, root_zead))


def permuted(f, perm):
    """f^pi(x1..xn) = f(x_{1 pi}, ..., x_{n pi}) with perm 1-based (Eq. (91))."""
    return lambda x: f([x[p - 1] for p in perm])


def main():
    # p.2: beads of order 2; p.1-3: median and the 'more-or-less random' function
    beads2 = [format(i, "04b") for i in range(16) if root_bead(format(i, "04b")) == format(i, "04b")]
    check("pf1b p.2 (3)", "number of beads of order 2", 12, len(beads2))
    med = tt(lambda x: x[0] + x[1] + x[2] >= 2, 3)
    check("pf1b p.2", "truth table of <x1x2x3>", "00010111", med)
    check("pf1b p.3", "B(<x1x2x3>)", 6, B([med], 3))
    check("pf1b p.3 (6)", "B(1100100100001111)", 9, B(["1100100100001111"], 4))
    check("pf1b p.33 (82)", "QDD size of <x1x2x3>", 8, sum(len(l) for l in subtables(med)))

    # p.6-7, p.47-48: cycle C6 independent sets and kernels; counts, z-profiles (122)
    def ind(x, n):
        return all(not (x[i] and x[(i + 1) % n]) for i in range(n))

    def ker(x, n):
        return ind(x, n) and all(x[i] or x[(i - 1) % n] or x[(i + 1) % n] for i in range(n))

    I6, K6 = tt(lambda x: ind(x, 6), 6), tt(lambda x: ker(x, 6), 6)
    check("pf1b p.6 (13)", "independent sets of C6", 18, I6.count("1"))
    check("pf1b p.6 (13)", "kernels of C6", 5, K6.count("1"))
    check("pf1b p.48", "z-profile of C6 independent-set function", [1, 1, 2, 2, 2, 1, 1], profile([I6], 6, root_zead))
    check("pf1b p.48", "z-profile of C6 kernel function", [1, 1, 2, 2, 1, 1, 2], profile([K6], 6, root_zead))

    # p.9 (19): connected spanning subgraphs of P3 x P3 and their generating function
    V = [(i, j) for i in range(3) for j in range(3)]
    E = [(a, b) for a in V for b in V if a < b and abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1]
    gf = {}
    for mask in range(1 << len(E)):
        par = {v: v for v in V}

        def find(v):
            while par[v] != v:
                v = par[v]
            return v
        for k, (a, b) in enumerate(E):
            if mask >> k & 1:
                par[find(a)] = find(b)
        if len({find(v) for v in V}) == 1:
            e = bin(mask).count("1")
            gf[e] = gf.get(e, 0) + 1
    check("pf1b p.9", "connected spanning subgraphs of P3xP3", 431, sum(gf.values()))
    check("pf1b p.9 (19)", "G(z) coefficients z^8..z^12", [192, 164, 62, 12, 1], [gf.get(e, 0) for e in range(8, 13)])

    # p.11-12: symmetric functions O(n^2); lexicographic threshold has n+2 nodes when tn = 1
    for n, t in ((6, "101101"), (8, "01100111")):
        tv = int(t, 2)
        f = tt(lambda x: int("".join(map(str, x)), 2) >= tv, n)
        check("pf1b p.12 (29)", f"B([x >= ({t})_2]), n={n}", n + 2, B([f], n))
    # p.12 (30): B(M_m) = 2^{m+1} + 1 in the standard order; p.33 (87): 511 in the perverse order
    for m in (2, 3):
        n = m + 2 ** m
        f = tt(lambda x: x[m + int("".join(map(str, x[:m])), 2)], n)
        check("pf1b p.12", f"B(M_{m})", 2 ** (m + 1) + 1, B([f], n))
    f78 = "".join(format(i, "08b") for i in range(256))
    check("pf1b p.32 (77)", "profile of (78)", [1, 2, 4, 8, 16, 32, 64, 128, 240, 12, 2, 2], profile([f78], 11, root_bead))
    m3p = tt(lambda x: x[int("".join(map(str, x[8:11])), 2)], 11)
    check("pf1b p.33 (87)", "M3 with perverse order has truth table (78)", True, m3p == f78)

    # p.32 (79): U_n by the sum and by the closed form, n = 11
    def U(n):
        return 2 + sum(min(2 ** k, 2 ** (2 ** (n - k)) - 2 ** (2 ** (n - k - 1))) for k in range(n))
    check("pf1b p.32 (79)", "U_11", 511, U(11))
    lam = lambda v: v.bit_length() - 1
    closed = [2 ** (n - lam(n - lam(n))) + 2 ** (2 ** lam(n - lam(n))) - 1 for n in range(2, 25)]
    check("pf1b p.32 (79)", "sum form equals closed form 2^{n-lam(n-lam n)} + 2^{2^{lam(n-lam n)}} - 1, n=2..24", closed, [U(n) for n in range(2, 25)])

    # p.13 (32)-(34): three-in-a-row; draft says B(f) < 9n
    for n in range(6, 13):
        f = tt(lambda x: any(x[i] and x[(i + 1) % n] and x[(i + 2) % n] for i in range(n)), n)
        b = B([f], n)
        check("pf1b p.13", f"B(three-in-a-row), n={n} below 9n", True, b < 9 * n)

    # p.14 (36): BDD base of n+1 sum bits, interleaved order, has 9n-5 nodes for n > 1
    for n in range(2, 6):
        def bit(j):
            def g(x):
                a = int("".join(map(str, x[0::2])), 2)
                b = int("".join(map(str, x[1::2])), 2)
                return (a + b) >> (j - 1) & 1
            return g
        base = [tt(bit(j), 2 * n) for j in range(1, n + 2)]
        check("pf1b p.14", f"B(f1..f{n + 1}) for {n}-bit addition", 9 * n - 5, B(base, 2 * n))
    base4 = [tt(bit(j), 8) for j in range(1, 6)]
    check("pf1b p.38", "profile of the (4+4)-bit addition base", [2, 4, 3, 6, 3, 6, 3, 2, 2], profile(base4, 8, root_bead))

    # p.33-34 (88)-(89): hidden weighted bit
    def h(x):
        s = sum(x)
        return x[s - 1] if s else 0
    check("pf1b p.33", "truth table of h4", "0000011110011011", tt(h, 4))
    p11 = profile([tt(h, 11)], 11, root_bead)
    check("pf1b p.34 (89)", "profile of h11", [1, 2, 4, 8, 15, 27, 46, 40, 18, 7, 2, 2], p11)
    check("pf1b p.34", "B(h11)", 172, sum(p11))
    fib = [0, 1]
    while len(fib) < 40:
        fib.append(fib[-1] + fib[-2])
    check("pf1b p.34", "b_k = F_{k+4} - k - 2 for k < 11/2", [fib[k + 4] - k - 2 for k in range(6)], p11[:6])

    # p.34 (92): B(f) = 10, B(f^pi) = 6
    def f92(x):  # overbars read on the page image (lost in the text layer): (x3 v (x1 ^ x4)) ^ (~x2 v ~x4)
        return (x[2] or (x[0] and x[3])) and ((not x[1]) or (not x[3]))
    check("pf1b p.34 (92)", "B(f)", 10, B([tt(f92, 4)], 4))
    check("pf1b p.34 (92)", "B(f^pi), pi = (3,2,4,1)", 6, B([tt(permuted(f92, (3, 2, 4, 1)), 4)], 4))

    # p.37 (100)-(101): subset function n+2; organ-pipe 2^{n/2+1}
    n = 8
    sub = tt(lambda x: all((not x[i]) or x[i + 1] for i in range(0, n, 2)), n)
    check("pf1b p.37 (100)", "B(subset function), n=8", n + 2, B([sub], n))
    org = tt(lambda x: all((not x[i]) or x[n - 1 - i] for i in range(n // 2)), n)
    check("pf1b p.37 (101)", "B in organ-pipe order, n=8", 2 ** (n // 2 + 1), B([org], n))

    # p.36: Theorem K bound and exercise-184 upper bound for P_3, standard order
    m = 3
    def perm_matrix(x):
        rows = all(sum(x[i * m:(i + 1) * m]) == 1 for i in range(m))
        cols = all(sum(x[j::m]) == 1 for j in range(m))
        return rows and cols
    bp = B([tt(perm_matrix, m * m)], m * m)
    check("pf1b p.36", "m 2^{m-1} < B(P_3) - 2 (non-sink nodes) and B(P_3) < m 2^{m+1}", True, m * 2 ** (m - 1) <= bp - 2 and bp < m * 2 ** (m + 1))

    # p.44 (114)-(115): read-once u_m, v_m in the natural order (operators read on the page image)
    def uv(m):
        if m == 0:
            return (lambda x: x[0]), (lambda x: x[0])
        u, v = uv(m - 1)
        h = 2 ** (m - 1)
        return (lambda x: v(x[:h]) and v(x[h:])), (lambda x: u(x[:h]) ^ u(x[h:]))
    for m in range(1, 5):
        u, v = uv(m)
        n = 2 ** m
        k = m // 2
        if m % 2 == 0:
            wu, wv = 2 ** k * fib[2 * k + 2] + 2, 2 ** k * fib[2 * k + 2] + 2
        else:
            wu, wv = 2 ** (k + 1) * fib[2 * k + 2] + 2, 2 ** k * fib[2 * k + 4] + 2
        check("pf1b p.44 (115)", f"B(u_{m}), B(v_{m})", [wu, wv], [B([tt(u, n)], n), B([tt(v, n)], n)])

    # p.47: Bmin(Z_n) for n <= 4 over all orderings of the 2n variables (middle bit z_n)
    def Zn(n):
        def g(x):
            a = int("".join(map(str, x[:n][::-1])), 2)
            b = int("".join(map(str, x[n:][::-1])), 2)
            return (a * b) >> (n - 1) & 1
        return g
    want = {1: 4, 2: 8, 3: 14, 4: 31}
    for n in range(1, 5):
        g = Zn(n)
        best = min(B([tt(permuted(g, p), 2 * n)], 2 * n) for p in itertools.permutations(range(1, 2 * n + 1)))
        check("pf1b p.47", f"Bmin(Z_{n})", want[n], best)

    # p.21-22: number of monotone functions (solutions of mu_n) for n = 2, 3
    for n, ded in ((2, 6), (3, 20)):
        N = 2 ** n
        cnt = 0
        for i in range(2 ** N):
            x = [(i >> (N - 1 - j)) & 1 for j in range(N)]
            if all(x[a] <= x[b] for a in range(N) for b in range(N) if a & b == a):
                cnt += 1
        check("pf1b p.21 (48)", f"solutions of mu_{n} (monotone functions)", ded, cnt)

    # p.7: kernels of C100 = Perrin(100); independent sets of C6 = Lucas(6)
    per = [3, 0, 2]
    for k in range(3, 101):
        per.append(per[k - 2] + per[k - 3])
    check("pf1b p.7", "kernels of C100 (Perrin recurrence)", 1630580875002, per[100])

    print(f"{len(FAIL)} disagreement(s)")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
