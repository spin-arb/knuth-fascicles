#!/usr/bin/env python3
"""Independent re-implementations of pre-fascicle 4a's main algorithms, as a check on the
condensations (not a transcription: written from our own reading of each step's role).

Checks, for small n: Algorithms P, B, N, L generate C_n distinct objects; N changes one z_j by
1 or 2 per step; L changes three links per step; O generates A000081(n+1) oriented forests;
U unranks P's order; R's 4n+2 choices reach every decorated tree once; the Christmas tree
pattern has properties (i)-(iii) and M_n rows; Hansel's relative complement lies in an earlier
row (41)-(42); eq. (16), (20), (57) numerically.  Prints a TSV of check, n, result.
"""
from math import comb, factorial, pi, sqrt
from fractions import Fraction
from decimal import Decimal, getcontext
getcontext().prec = 60
from itertools import product
import random


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def alg_P(n):
    a = [')'] + ['(', ')'] * n
    m = 2 * n - 1
    out = []
    while True:
        out.append(''.join(a[1:]))
        a[m] = ')'
        if a[m - 1] == ')':
            a[m - 1] = '('; m -= 1; continue
        j, k = m - 1, 2 * n - 1
        while a[j] == '(':
            a[j] = ')'; a[k] = '('; j -= 1; k -= 2
        if j == 0:
            return out
        a[j] = '('; m = 2 * n - 1


def alg_B(n):
    l = [0] * (n + 2); r = [0] * (n + 2)
    for k in range(1, n):
        l[k] = k + 1
    l[n + 1] = 1
    out = []
    while True:
        out.append((tuple(l[1:n + 1]), tuple(r[1:n + 1])))
        j = 1
        while l[j] == 0:
            r[j] = 0; l[j] = j + 1; j += 1
        if j > n:
            return out
        y = l[j]; k = 0
        while r[y] > 0:
            k = y; y = r[y]
        if k > 0:
            r[k] = 0
        else:
            l[j] = 0
        r[y] = r[j]; r[j] = y


def alg_N(n):
    z = [0] + [2 * j - 1 for j in range(1, n + 1)]
    g = [0] + [2 * j - 2 for j in range(1, n + 1)]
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
            t += 2 * (t < z[j - 1]) + 1
        z[j] = t


def alg_L(n):
    l = [0] * (n + 1); r = [0] * (n + 1); k = [0] * (n + 1); o = [0] * (n + 1)
    for j in range(1, n):
        l[j] = 0; r[j] = j + 1; k[j] = j - 1; o[j] = -1
    l[0] = o[0] = 1; l[n] = r[n] = 0; k[n] = n - 1; o[n] = -1
    out = []
    while True:
        out.append((tuple(l), tuple(r[1:])))
        j, p = n, 0
        while True:
            if o[j] > 0:
                m = l[j]
                if m != 0:
                    # L5 rotate right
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
            if j < 0:
                return out


def alg_O(n):
    p = [k - 1 for k in range(n + 1)]
    p[0] = -1  # nonzero sentinel
    out = []
    while True:
        out.append(tuple(p[1:]))
        if p[n] > 0:
            p[n] = p[p[n]]; continue
        k = n - 1
        while k > 0 and p[k] == 0:
            k -= 1
        if k == 0:
            return out
        j = p[k]; d = k - j
        while True:
            if p[k - d] == p[j]:
                p[k] = p[j]
            else:
                p[k] = p[k - d] + d
            if k == n:
                break
            k += 1


def alg_U(n, N):
    q = n; m = p = c = 1
    while p < n:
        p += 1; c = ((4 * p - 2) * c) // (p + 1)
    a = []
    while q:
        while True:
            c1 = ((q + 1) * (q - p) * c) // ((q + p) * (q - p + 1))
            if N <= c1:
                q -= 1; c = c1; a.append(')'); break
            p -= 1; c -= c1; N -= c1; a.append('(')
    return ''.join(a)


def remy_all(N):
    """Apply every X sequence of Algorithm R; return multiset of decorated trees."""
    from collections import Counter
    res = Counter()
    def rec(n, L):
        if n == N:
            res[tuple(L)] += 1; return
        for X in range(4 * n + 2):
            M = L + [0, 0]
            m = n + 1; b = X % 2; k = X // 2
            M[2 * m - b] = 2 * m; M[2 * m - 1 + b] = M[k]; M[k] = 2 * m - 1
            rec(m, M)
    rec(0, [0])
    return res


def christmas(n):
    rows = [['0', '1']]
    for _ in range(n - 1):
        new = []
        for row in rows:
            s = len(row)
            if s > 1:
                new.append([x + '0' for x in row[1:]])
            new.append([row[0] + '0'] + [x + '1' for x in row])
        rows = new
    return rows


def main():
    rows = []
    for n in range(2, 9):
        P = alg_P(n); B = alg_B(n); Nz = alg_N(n); L = alg_L(n)
        C = catalan(n)
        rows.append(("P,B,N,L count = C_n", n, len(set(P)) == len(P) == C and len(set(B)) == len(B) == C and len(set(Nz)) == len(Nz) == C and len(set(L)) == len(L) == C))
        rows.append(("N one z_j changes by 1 or 2", n, all(sum(x != y for x, y in zip(u, v)) == 1 and max(abs(x - y) for x, y in zip(u, v)) <= 2 for u, v in zip(Nz, Nz[1:]))))
        ch = [sum(x != y for x, y in zip(u[0] + u[1], v[0] + v[1])) for u, v in zip(L, L[1:])]
        rows.append(("L at most three links per step", n, max(ch) <= 3))
        rows.append(("U unranks P", n, all(alg_U(n, i + 1) == P[i] for i in range(C))))
        rows.append(("P4 changes total = C_{n-1}+...+C_1", n, None))
    A81 = [1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842]
    for n in range(1, 10):
        O = alg_O(n)
        rows.append(("O count = A000081(n+1)", n, len(set(O)) == len(O) == A81[n]))
    for N in range(1, 5):
        r = remy_all(N)
        rows.append(("R: each decorated tree once, D_N=(2N)!/N!", N, len(r) == factorial(2 * N) // factorial(N) and set(r.values()) == {1}))
    for n in range(1, 11):
        T = christmas(n)
        flat = [x for row in T for x in row]
        ok = sorted(flat) == sorted(''.join(b) for b in product('01', repeat=n))
        ok &= len(T) == comb(n, n // 2)
        ok &= all(all(a.count('1') + 1 == b.count('1') and all(not (x == '1' and y == '0') for x, y in zip(a, b)) for a, b in zip(row, row[1:])) for row in T)
        col = {}
        for row in T:
            s = len(row); start = (n + 1 - s) // 2
            for i, x in enumerate(row):
                col.setdefault(x.count('1'), set()).add(start + i)
        ok &= all(v == {k} for k, v in col.items())
        where = {x: i for i, row in enumerate(T) for x in row}
        hz = True
        for i, row in enumerate(T):
            for a, b, c in zip(row, row[1:], row[2:]):
                d = ''.join(str(int(x) ^ int(y) ^ int(z)) for x, y, z in zip(a, b, c))
                hz &= where[d] < i and d.count('1') == b.count('1')
        rows.append(("Christmas tree (i)-(iii), M_n rows, columns", n, ok))
        rows.append(("Hansel (41)-(42): relative complement in earlier row, same column", n, hz))
    for n in (50, 100, 1000):
        ser = Fraction(1) - Fraction(9, 8 * n) + Fraction(145, 128 * n ** 2) - Fraction(1155, 1024 * n ** 3) + Fraction(36939, 32768 * n ** 4)
        PI = Decimal('3.14159265358979323846264338327950288419716939937510582097494')
        ratio = Decimal(catalan(n)) * PI.sqrt() * Decimal(n) ** Decimal('1.5') / Decimal(4) ** n
        err = abs(ratio / (Decimal(ser.numerator) / Decimal(ser.denominator)) - 1)
        rows.append(("(16) remainder below 2 n^-5", n, err * Decimal(n) ** 5 < 2))
    for n in (100, 1000):
        s = sum(catalan(k) for k in range(1, n))
        rows.append(("(20) sum/C_n vs (1+2/n)/3 within 5/n^2", n, abs(Fraction(s, catalan(n)) - Fraction(n + 2, 3 * n)) < Fraction(5, n ** 2)))
    def cube(n):
        v = 2 ** (2 ** n - n - 1)
        for k in range(1, n + 1):
            v *= k ** comb(n, k)
        return v
    rows.append(("(57) 4-cube = 42,467,328 (Table 5)", 4, cube(4) == 42467328))
    for r in rows:
        if r[2] is not None:
            print("%s\t%s\t%s" % r)


if __name__ == "__main__":
    main()
