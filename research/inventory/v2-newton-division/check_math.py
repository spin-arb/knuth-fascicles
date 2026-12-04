"""Exact arithmetic checks for the independently derived identities.

These verify algebra and illustrative finite cases, not source provenance,
roundoff correctness, asymptotic hypotheses, or global convergence by testing.
"""
from fractions import Fraction as F


def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i+j] += a*b
    return r


def residual(correction):
    r = mul([F(1), F(1)], mul(correction, correction))
    r[0] -= 1
    return r


assert residual([F(1), -F(1, 2)]) == [0, 0, -F(3, 4), F(1, 4)]
assert residual([F(1), -F(1, 2), F(3, 8)]) == [0, 0, 0, F(5, 8), -F(15, 64), F(9, 64)]

cases = 0
for a in (F(-7, 3), F(-1), F(1, 8), F(1), F(3), F(17, 2)):
    for e in (F(-3, 4), F(-1, 4), F(0), F(1, 4), F(3, 4)):
        x = (1-e)/a
        assert 1-a*x*(2-a*x) == e*e
        for delta, eta in ((F(1, 1024), F(-1, 2048)), (F(-1, 512), F(1, 4096))):
            got = 1-a*(x+x*(e+delta)+eta)
            assert got == e*e-a*x*delta-a*eta
            assert abs(got) <= e*e+abs(a*x)*abs(delta)+abs(a)*abs(eta)
            cases += 1
x = F(1, 4)
assert 1-3*x == F(1, 4)
x *= 2-3*x
assert x == F(5, 16)
x *= 2-3*x
assert x == F(85, 256)
assert 1-3*x == F(1, 256)
assert (1+F(1, 2))/(1-F(1, 2)) == 3
assert (2+F(1, 3)+F(2, 3))/(1-F(1, 3)) == F(9, 2)
print(f"PASS: 2 polynomial residual identities, {cases} exact perturbation cases, reciprocal example and 2 cost constants")
