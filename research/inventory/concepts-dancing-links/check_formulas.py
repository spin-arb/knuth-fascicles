"""Reproduce the pf5c 7.2.2.1 values whose PDF text layer is garbled (see LOG.md, Attempt 1).

Reading aid only: it recomputes what Knuth's draft prints, so a record can state the formula
it read. Standard library only. Run: python3 -I check_formulas.py
"""
from fractions import Fraction as F
from math import comb, factorial, sqrt

# Doomsday function, pp.35-36; zero-multiplicity terms contribute 0.
D = {0: 1, 1: 1}
def term(c, n):
    if c == 0:
        return 0
    return None if n < 0 else c * D[n]
argmax = {}
for n in range(2, 40):
    best, arg = None, []
    for t in range(1, n):
        for tp in range(t + 1):
            parts = [1, term(t, n - t - 1)] if tp == 0 else [tp, term(tp, n - t - tp + 1), term(t - tp, n - t - tp - 1)]
            if None in parts:
                continue
            v = sum(parts)
            if best is None or v > best:
                best, arg = v, [(t, tp)]
            elif v == best:
                arg.append((t, tp))
    D[n], argmax[n] = best, arg
printed = [1, 1, 2, 4, 5, 6, 10, 13, 17, 22, 31, 41, 53, 69, 94, 125, 165, 213, 283, 377, 501, 661]
assert [D[n] for n in range(22)] == printed
assert all(argmax[n] == [(4, 0)] for n in range(19, 40))
c = [F(x, 96) for x in (188, 248, 320, 425, 566)]
assert all(D[5 * k + r] == 4 ** k * c[r] - F(1, 3) for k in range(3, 7) for r in range(5) if 5 * k + r < 40)
print("D(n) table, t=4 argmax and answer-181 closed form: ok")

# Extreme exact cover problem, pp.37-38.
N = 16
def solve(v):
    x = []
    for n in range(N):
        x.append(v(n) + sum(comb(n - 1, k) * x[n - 1 - k] for k in range(n)))
    return x
d = lambda a, b: int(a == b)
bell = solve(lambda n: d(n, 0)); gould = solve(lambda n: d(n, 1))
assert bell[:8] == [1, 1, 2, 5, 15, 52, 203, 877] and gould[:8] == [0, 1, 1, 3, 9, 31, 121, 523]
v = lambda n: F((9*n - 27) * 4**n - (8*n - 32) * 3**n + (36*n - 36) * 2**n + 72 - 41 * d(n, 0), 72)
x = solve(v)
closed = lambda n: 22*bell[n] + 12*gould[n] - (F(2, 3)*n - 1) * 3**n - F(5, 2)*n*2**n - 12*n - 5 - 12*d(n, 1) - 18*d(n, 0)
assert all(x[n] == closed(n) for n in range(N))
print("extreme problem: x_n closed form with 2/3 coefficient: ok; x_15/Bell_15 =", round(float(x[15] / bell[15]), 3))

# Matching recurrences, p.39.
U = {1: 1}
for q in range(1, 60):
    U[2*q + 1] = 1 + 2*q + 4*q*q + 2*q*U[2*q - 1]
W = {0: 0}
for q in range(1, 60):
    W[2*q] = 1 - 2*q + 4*q*q + (2*q - 1) * W[2*q - 2]
odd = max(U[2*q + 1] / (2**q * factorial(q)) for q in range(1, 59))
dfact = lambda q: factorial(2*q) // (2**q * factorial(q))
even = max(W[2*q] / dfact(q) for q in range(1, 59))
assert odd < 8.244 and even < 10.054
assert dfact(8) == 2027025 and dfact(16) == 191898783962510625
print("matching ratios", round(odd, 4), round(even, 4), ": ok")

# Algorithm Z on K_N, pp.57-58.
fib = [0, 1]
for _ in range(40):
    fib.append(fib[-1] + fib[-2])
for n_, zz in ((8, 99), (16, 10228)):
    assert sum(comb(n_ - l, l) for l in range(n_ + 1)) == fib[n_ + 1]
    assert sum(max(n_ - 1 - 2*l, 0) * comb(n_ - l, l) for l in range(n_ + 1)) + 2 == zz
z32 = sum(max(31 - 2*l, 0) * comb(32 - l, l) for l in range(33)) + 2
print("ZDD sizes 99, 10228 and", z32, "(N=32); (N/sqrt5)F_{N+1} for N=32:", round(32 / sqrt(5) * fib[33]))
assert sum(1 + j for j in range(4)) == comb(5, 2)
print("all checks passed")
