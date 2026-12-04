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
    "S: arcs of each edge are numbered from the first even index after the n headers so that mates differ in the last bit; edges join lists in input order.",
    "S: the depth-first initial tree follows answer 94 only in outline (arcs taken in list order).",
    "S: the trees are compared as sets of edges (arc >> 1), so the visit order is not checked against the text's illustrative order for (48).",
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


def graph_arcs(n, edges):
    """Representation of algorithm-7-2-1-6s (construction statement): headers v-1, mated arcs."""
    base = n + (n % 2)
    N = base + 2 * len(edges)
    t = [0] * N; nx = [0] * N; pv = [0] * N; d = [0] * (n + 1); name = [None] * N
    lists = {v: [] for v in range(1, n + 1)}
    for i, (u, v, nm) in enumerate(edges):
        a = base + 2 * i
        t[a], t[a + 1] = v, u
        name[a] = name[a + 1] = nm
        lists[u].append(a); lists[v].append(a + 1)
        d[u] += 1; d[v] += 1
    for v in range(1, n + 1):
        ring = [v - 1] + lists[v]
        for i, a in enumerate(ring):
            nx[a] = ring[(i + 1) % len(ring)]; pv[a] = ring[i - 1]
    return t, nx, pv, d, name


def alg_S(n, t, nx, pv, d):  # algorithm-7-2-1-6s, Operative form statements
    N = len(t)
    l = [0] * N
    a = [0] * (n + 1); s = [0] * (n + 1)

    def delete(x):
        nx[pv[x]] = nx[x]; pv[nx[x]] = pv[x]

    def undelete(x):
        pv[nx[x]] = x; nx[pv[x]] = x
    # initial tree by depth-first search (answer 94 as condensed)
    b = [0] * (n + 1); b[1] = 1; v = w = 1; k = n - 1
    while k:
        e = nx[v - 1]
        while t[e] != 0 and k:
            u = t[e]
            if b[u] == 0:
                b[u] = w; w = u; a[k] = e; k -= 1
                break
            e = nx[e]
        else:
            if w == 1:
                raise ValueError("disconnected")
            v = w; w = b[w]; continue
        v = w
    out = []
    x = 0; lev = 1; s[1] = 0

    def bridge(e, u, v):
        seen = {u}; q = [u]
        while q:
            y = q.pop()
            f = nx[y - 1]
            while t[f] != 0:
                if f not in (e, e ^ 1) and t[f] not in seen:
                    if t[f] == v:
                        return False
                    seen.add(t[f]); q.append(t[f])
                f = nx[f]
        return True
    if n == 2:
        v = 1; e = nx[0]; state = "visit"
    else:
        state = "descend"
    while True:
        if state == "descend":
            e = a[lev + 1]; u = t[e]; v = t[e ^ 1]
            if d[u] > d[v]:
                u, v = v, u; e ^= 1
            k = d[u] + d[v]; f = nx[u - 1]; g = 0
            while t[f] != 0:
                if t[f] == v:
                    delete(f); delete(f ^ 1); k -= 2; l[f] = g; g = f
                else:
                    t[f ^ 1] = v
                f = nx[f]
            l[e] = g; d[v] = k
            hv = v - 1  # splice u's remaining block right after v's header
            first, last = nx[f], pv[f]
            if first != f:
                nx[last] = nx[hv]; pv[nx[hv]] = last; pv[first] = hv; nx[hv] = first
            a[lev] = e
            lev += 1
            if lev < n - 1:
                s[lev] = 0; continue
            e = nx[v - 1]; state = "visit"
        if state == "visit":
            while True:
                a[n - 1] = e
                out.append(tuple(sorted(x2 >> 1 for x2 in a[1:n])))
                x = e; e = nx[e]
                if t[e] == 0:
                    break
            state = "ascend"
        if state == "ascend":
            lev -= 1
            if lev == 0:
                return out
            e = a[lev]; u = t[e]; v = t[e ^ 1]
            hu, hv = u - 1, v - 1
            first, last = nx[hu], pv[hu]
            if first != hu:
                nx[hv] = nx[last]; pv[nx[hv]] = hv; nx[last] = hu; pv[first] = hu
            f = pv[hu]
            while t[f] != 0:
                t[f ^ 1] = u; f = pv[f]
            f = l[e]; k = d[v]
            while f != 0:
                k += 2; undelete(f ^ 1); undelete(f); f = l[f]
            d[v] = k - d[u]
            if bridge(e, u, v):
                f = s[lev]
                while f != 0:
                    uu, vv = t[f], t[f ^ 1]
                    d[uu] += 1; d[vv] += 1; undelete(f ^ 1); undelete(f); f = l[f]
                continue
            x = e; l[e] = s[lev]; s[lev] = e; delete(e); delete(e ^ 1)
            d[u] -= 1; d[v] -= 1
            state = "descend"


def spanning_checks():
    from itertools import combinations
    res = []

    def brute(n, edges):
        cnt = 0
        for c in combinations(range(len(edges)), n - 1):
            par = list(range(n + 1))
            def fd(x):
                while par[x] != x:
                    x = par[x]
                return x
            ok = True
            for i in c:
                ru, rv = fd(edges[i][0]), fd(edges[i][1])
                if ru == rv:
                    ok = False; break
                par[ru] = rv
            cnt += ok
        return cnt
    g48 = [(1, 2, "p"), (1, 3, "q"), (2, 3, "r"), (2, 4, "s"), (3, 4, "t")]
    tests = [("graph (48)", 4, g48, 8),
             ("K4", 4, [(i, j, "") for i in range(1, 5) for j in range(i + 1, 5)], 16),
             ("K5", 5, [(i, j, "") for i in range(1, 6) for j in range(i + 1, 6)], 125),
             ("cycle C10", 10, [(i, i % 10 + 1, "") for i in range(1, 11)], 10),
             ("path P10", 10, [(i, i + 1, "") for i in range(1, 10)], 1),
             ("3x3 grid", 9, [(r * 3 + c + 1, r * 3 + c + 2, "") for r in range(3) for c in range(2)] + [(r * 3 + c + 1, r * 3 + c + 4, "") for r in range(2) for c in range(3)], 192),
             ("4x4 grid", 16, [(r * 4 + c + 1, r * 4 + c + 2, "") for r in range(4) for c in range(3)] + [(r * 4 + c + 1, r * 4 + c + 5, "") for r in range(3) for c in range(4)], 100352),
             ("multigraph: triangle with doubled edge", 3, [(1, 2, ""), (1, 2, ""), (2, 3, ""), (1, 3, "")], 5)]
    for nm, n, edges, expect in tests:
        t, nx, pv, d, name = graph_arcs(n, edges)
        before = (list(t), list(nx), list(pv), list(d))
        out = alg_S(n, t, nx, pv, d)
        ok = len(out) == len(set(out)) == expect
        ok &= all(len(set(u) & set(v)) == n - 2 for u, v in zip(out, out[1:]))
        if n <= 9:
            ok &= expect == brute(n, edges)
        res.append(("S: %s gives %d distinct trees in revolving-door order" % (nm, expect), n, ok))
        res.append(("S: %s graph restored on termination (answer 93)" % nm, n, (list(t), list(nx), list(pv), list(d)) == before))
    t = [0, 0, 0, 0, 1, 2, 1, 3, 2, 3, 2, 4, 3, 4]
    nx = [5, 4, 6, 10, 9, 7, 8, 0, 13, 11, 12, 1, 3, 2]
    pv = [7, 11, 13, 12, 1, 0, 2, 5, 6, 4, 3, 9, 10, 8]
    d = [0, 2, 3, 3, 2]
    before = (list(t), list(nx), list(pv), list(d))
    nm = {2: "p", 3: "q", 4: "r", 5: "s", 6: "t"}
    out = ["".join(sorted(nm[e] for e in tr)) for tr in alg_S(4, t, nx, pv, d)]
    res.append(("S on the printed arc table of (48): prt prs qrs qrt qst pqt pqs pst, graph restored", 4,
                out == "prt prs qrs qrt qst pqt pqs pst".split() and (t, nx, pv, d) == before))
    return res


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
    res += spanning_checks()
    bad = [r for r in res if not r[2]]
    for r in res:
        print("%s\t%s\t%s" % r)
    for g in GUESSES:
        print("GUESS\t" + g)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
