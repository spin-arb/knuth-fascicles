#!/usr/bin/env python3
"""Readback (journal 2026-12-04 'operative extraction'): use the integrated records alone.

Each function below was written from the `content` statements of the named concept record in
inventory/concepts/ (the 'Operative form', 'example' and 'invariant' statements tagged
'readback R2'), not from the draft or from tools/reproduce.py. Each is then checked against
facts stated elsewhere in the records (counts, Table rows, A000081, uniformity), so a gap in a
record shows up as a failure or as a guess listed in GUESSES.

Prints check, n, result; exit status 1 if any check fails.
"""
import random
import sys
from fractions import Fraction
from itertools import product
from math import comb, factorial

GUESSES = [
    "N: z_0 is taken as 0 (record states it as an assumption from eq. (8)).",
    "B, L, N, O: 'visit' happens before the first update; the start state is the first output.",
    "H: rows are ordered as the growth rule (36) emits them, children of row i before row i+1 (record: 'in the order produced by growth rule (36)'); the order of the two child rows is taken from (36) as written in christmas-tree-pattern.",
    "W: after emitting '(' the next draw happens without re-testing q = 0 (q is unchanged, so the test is vacuous).",
]


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def alg_B(n):  # algorithm-7-2-1-6b, Operative form
    l = [0] * (n + 2); r = [0] * (n + 1)
    for k in range(1, n):
        l[k] = k + 1
    l[n + 1] = 1
    out = []
    while True:
        out.append(("".join(map(str, l[1:n + 1])), "".join(map(str, r[1:n + 1]))))
        j = 1
        while l[j] == 0:
            r[j] = 0; l[j] = j + 1; j += 1
        if j > n:
            return out
        y = l[j]; k = 0
        while r[y] != 0:
            k = y; y = r[y]
        if k != 0:
            r[k] = 0
        else:
            l[j] = 0
        r[y] = r[j]; r[j] = y


def alg_N(n):  # algorithm-7-2-1-6n, Operative form
    z = [0] * (n + 1); g = [0] * (n + 1)
    for j in range(1, n + 1):
        z[j] = 2 * j - 1; g[j] = 2 * j - 2
    out = []
    while True:
        out.append(tuple(z[1:]))
        j = n
        while z[j] == g[j]:
            g[j] ^= 1; j -= 1
        if (g[j] - z[j]) % 2 == 0:
            z[j] += 2; continue
        t = z[j] - 2
        if t < 0:
            return out
        if t <= z[j - 1]:
            t = t + 2 * (t < z[j - 1]) + 1
        z[j] = t


def alg_L(n):  # algorithm-7-2-1-6l, Operative form
    l = [0] * (n + 1); r = [0] * (n + 1); k = [0] * (n + 1); o = [0] * (n + 1)
    for j in range(1, n):
        l[j], r[j], k[j], o[j] = 0, j + 1, j - 1, -1
    l[0] = o[0] = 1; l[n] = r[n] = 0; k[n] = n - 1; o[n] = -1
    out = []
    while True:
        out.append(("".join(map(str, l)), "".join(map(str, r[1:]))))
        j, p = n, 0
        while True:
            if o[j] > 0:
                m = l[j]
                if m != 0:
                    if j == 0:
                        return out
                    l[j] = r[m]; r[m] = j; k[j] = m; x = k[m]
                    if x == 0:
                        l[p] = m
                    else:
                        r[x] = m
                    break
            else:
                m = k[j]
                if m != 0:
                    r[m] = l[j]; l[j] = m; x = k[m]; k[j] = x
                    if x == 0:
                        l[p] = j
                    else:
                        r[x] = j
                    break
                p = j
            o[j] = -o[j]; j -= 1


def alg_O(n):  # algorithm-7-2-1-6o, Operative form
    p = [k - 1 for k in range(n + 1)]
    out = []
    while True:
        out.append(tuple(p[1:]))
        if p[n] > 0:
            p[n] = p[p[n]]; continue
        k = max((i for i in range(1, n) if p[i] != 0), default=0)
        if k == 0:
            return out
        j = p[k]; d = k - j
        for kk in range(k, n + 1):
            p[kk] = p[j] if p[kk - d] == p[j] else p[kk - d] + d


def christmas(n):  # christmas-tree-pattern, construction (36)
    rows = [["0", "1"]]
    for _ in range(n - 1):
        new = []
        for row in rows:
            if len(row) > 1:
                new.append([x + "0" for x in row[1:]])
            new.append([row[0] + "0"] + [x + "1" for x in row])
        rows = new
    return rows


def alg_H(n, f):  # algorithm-7-2-1-6h, Operative form; returns thresholds and evaluation count
    rows = christmas(n)
    rowof = {x: i for i, row in enumerate(rows) for x in row}
    t, evals = [None] * len(rows), 0

    def chi(m, k):
        s = len(rows[m]); return rows[m][k - (n + 1 - s) // 2]

    def F(x):
        nonlocal evals
        evals += 1
        return f(x)
    for m, row in enumerate(rows):
        s = len(row); a = (n + 1 - s) // 2; z = (n - 1 + s) // 2
        while z > a + 1:
            k = (a + z) // 2
            sig = "".join(str(int(x) ^ int(y) ^ int(w)) for x, y, w in zip(chi(m, k - 1), chi(m, k), chi(m, k + 1)))
            if k >= t[rowof[sig]]:
                z = k
            else:
                a = k
        if F(chi(m, a)) == 1:
            t[m] = a
        elif a == z:
            t[m] = a + 1
        else:
            t[m] = z + 1 - F(chi(m, z))
    return t, rowof, evals


def alg_W_probabilities(n):  # algorithm-7-2-1-6w: exact output distribution
    dist = {}

    def walk(p, q, s, pr):
        if q == 0:
            dist[s] = dist.get(s, 0) + pr; return
        tot = (q + p) * (q - p + 1); up = (q + 1) * (q - p)
        if up:
            walk(p, q - 1, s + ")", pr * Fraction(up, tot))
        if tot - up:
            walk(p - 1, q, s + "(", pr * Fraction(tot - up, tot))
    walk(n, n, "", Fraction(1))
    return dist


def main():
    res = []
    for n in range(2, 9):
        B = alg_B(n); N = alg_N(n); L = alg_L(n)
        res.append(("B outputs C_n distinct trees", n, len(set(B)) == len(B) == catalan(n)))
        res.append(("N outputs C_n distinct z-codes, legal (8), one z_j moves by 1 or 2", n,
                    len(set(N)) == len(N) == catalan(n) and all(all(z[i - 1] < z[i] < 2 * i + 1 for i in range(1, n)) for z in [(0,) + x for x in N])
                    and all(sum(a != b for a, b in zip(u, v)) == 1 and max(abs(a - b) for a, b in zip(u, v)) <= 2 for u, v in zip(N, N[1:]))))
        res.append(("L outputs C_n distinct trees", n, len(set(L)) == len(L) == catalan(n)))
    res.append(("B matches Table 2 example rows (n=4)", 4, alg_B(4)[:5] == [("2340", "0000"), ("0340", "2000"), ("2040", "0300"), ("2040", "3000"), ("0040", "2300")] and alg_B(4)[-1] == ("0000", "2340")))
    res.append(("L matches Table 3 example rows (n=4)", 4, alg_L(4)[:5] == [("10000", "2340"), ("10003", "2400"), ("10002", "4300"), ("40001", "2300"), ("40021", "3000")] and alg_L(4)[-1] == ("40102", "0300")))
    res.append(("N matches the n=4 order in the record", 4, ["".join(map(str, z)) for z in alg_N(4)] == "1357 1356 1346 1345 1347 1247 1245 1246 1236 1234 1235 1237 1257 1256".split()))
    A = [1, 1, 2, 4, 9, 20, 48, 115, 286, 719]
    for n in range(1, 9):
        res.append(("O count = A_{n+1} from oriented-forest data", n, len(set(alg_O(n))) == len(alg_O(n)) == A[n]))
    rng = random.Random(1)
    for n in range(1, 7):
        ok, maxev = True, 0
        for _ in range(60):
            gens = [tuple(rng.random() < 0.5 for _ in range(n)) for _ in range(rng.randint(0, 3))]
            f = lambda x, gens=gens: int(any(all(x[i] == "1" for i in range(n) if g[i]) for g in gens))  # noqa: E731
            t, rowof, ev = alg_H(n, f)
            ok &= all((x.count("1") >= t[rowof[x]]) == bool(f(x)) for x in ("".join(b) for b in product("01", repeat=n)))
            maxev = max(maxev, ev)
        res.append(("H learns random monotone f; evaluations <= M_{n+1}", n, ok and maxev <= comb(n + 1, (n + 1) // 2)))
    for n in range(1, 7):
        d = alg_W_probabilities(n)
        res.append(("W exact distribution uniform on C_n nested strings", n, len(d) == catalan(n) and set(d.values()) == {Fraction(1, catalan(n))}))
    bad = [r for r in res if not r[2]]
    for r in res:
        print("%s\t%s\t%s" % r)
    for g in GUESSES:
        print("GUESS\t" + g)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
