#!/usr/bin/env python3
"""Compute, from each record's own stated definition, the first terms of the sequence it states,
for comparison with OEIS (tools/compare_oeis.py). Usage: terms.py > data/terms.tsv
concept<TAB>name<TAB>offset<TAB>terms (comma-separated).
"""
from itertools import combinations_with_replacement
from math import comb

N = 30


def series_prod(factors, n=N):
    """Coefficients of prod over (exponent-set) factors, each factor a dict exp->coef."""
    c = [1] + [0] * n
    for f in factors:
        d = [0] * (n + 1)
        for i, a in enumerate(c):
            if a:
                for e, b in f.items():
                    if i + e <= n:
                        d[i + e] += a * b
        c = d
    return c


def inv_prod(parts, n=N):
    """[z^k] 1 / prod_{p in parts} (1 - z^p)."""
    c = [1] + [0] * n
    for p in parts:
        for i in range(p, n + 1):
            c[i] += c[i - p]
    return c


def ordered_factorizations(m):
    if m == 1:
        return 1
    return sum(ordered_factorizations(m // d) for d in range(2, m + 1) if m % d == 0)


def graphical(d):
    n = len(d)
    if sum(d) % 2:
        return False
    for k in range(1, n + 1):
        if sum(d[:k]) > k * (k - 1) + sum(min(x, k) for x in d[k:]):
            return False
    return True


def landau(m):
    """Nonincreasing score vectors s_1>=...>=s_m summing to C(m,2) with the sum of the k smallest >= C(k,2)."""
    cnt = 0
    for s in combinations_with_replacement(range(m), m):  # nondecreasing
        if sum(s) != comb(m, 2):
            continue
        if all(sum(s[:k]) >= comb(k, 2) for k in range(1, m + 1)):
            cnt += 1
    return cnt


rows = []
# distinct-part-partition: q(n), generating function prod (1 + z^k)
rows.append(("distinct-part-partition", "q(n) = [z^n] prod_k (1+z^k)", 0, series_prod([{0: 1, k: 1} for k in range(1, N + 1)])))
rows.append(("euler-distinct-odd-partition-theorem", "partitions into odd parts = [z^n] 1/prod_k (1-z^(2k-1))", 0, inv_prod(range(1, N + 1, 2))))
# self-conjugate-partition: generating function (1+z)(1+z^3)(1+z^5)...
rows.append(("self-conjugate-partition", "[z^n] prod_k (1+z^(2k-1))", 0, series_prod([{0: 1, k: 1} for k in range(1, N + 1, 2)])))
# binary-partition: partitions of n into powers of 2
rows.append(("binary-partition", "[z^n] 1/prod_j (1-z^(2^j))", 0, inv_prod([1, 2, 4, 8, 16])))
# perfect-partition: perfect partitions of n = ordered factorizations of n+1 (answer 67)
rows.append(("perfect-partition", "ordered factorizations of n+1 (into factors >= 2)", 0, [ordered_factorizations(n + 1) for n in range(N + 1)]))
# jacobi-cube-identity: coefficients of prod (1-z^k)^3
rows.append(("jacobi-cube-identity", "[z^n] prod_k (1-z^k)^3", 0, series_prod([{0: 1, k: -3, 2 * k: 3, 3 * k: -1} for k in range(1, N + 1)])))
# sum-of-divisors-function: sigma(n)
rows.append(("sum-of-divisors-function", "sigma(n)", 1, [sum(d for d in range(1, n + 1) if n % d == 0) for n in range(1, N + 1)]))
# graphical-degree-sequence: graphical nonincreasing sequences of length n with entries < n (zeros allowed)
g = []
for n in range(0, 10):
    g.append(sum(graphical(list(reversed(s))) for s in combinations_with_replacement(range(n), n)) if n else 1)
rows.append(("graphical-degree-sequence", "graphical nonincreasing d_1..d_n, 0 <= d_k < n (Erdos-Gallai)", 0, g))
# landau-tournament-theorem: score vectors of tournaments on m players
rows.append(("landau-tournament-theorem", "score vectors of m-player tournaments (Landau's criterion)", 0, [1] + [landau(m) for m in range(1, 11)]))

for c, name, off, t in rows:
    print(c, name, off, ",".join(map(str, t)), sep="\t")
# Cross-check against the record: n <= 9, all-zero sequences excluded
total = sum(comb(2 * n - 1, n) for n in range(1, 10)) - 9
print("#check graphical-degree-sequence: sequences n=1..9 minus 9 all-zero =", total, "; graphical minus 9 =", sum(g[1:]) - 9)
