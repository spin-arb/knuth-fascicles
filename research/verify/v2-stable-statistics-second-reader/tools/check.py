#!/usr/bin/env python3
"""Independent second-reading checks for the v2 stable-statistics records.

Written from the items' own wording (data/items.tsv); shares no code with
research/inventory/v2-stable-statistics/. Run: python3 -I tools/check.py
Exact arithmetic via fractions.Fraction; binary64 via Python floats, with
float(Fraction) (correctly rounded, ties-to-even) as the nearest-rounding oracle.
"""
import itertools
import math
import random
import sys
from fractions import Fraction as F

random.seed(20261208)
results = []


def report(tag, ok, detail):
    results.append((tag, ok))
    print(f"{'PASS' if ok else 'FAIL'} {tag}: {detail}")


def info(tag, detail):
    print(f"INFO {tag}: {detail}")


def rand_frac():
    return F(random.randint(-10**6, 10**6), random.randint(1, 1000))


def welford_exact(xs):
    M = F(0); S = F(0); out = []
    for k, x in enumerate(xs, 1):
        d = x - M
        Mn = M + d / k
        S = S + d * (x - Mn)
        M = Mn
        out.append((M, S))
    return out


# ---------------- online-mean-and-variance ----------------
# O1 (#0, #4): exact recurrence keeps k*Mk = sum and Sk = sum (xi - Mk)^2 >= 0; M1 = x1, S1 = 0.
n_vec = 0; ok = True
for trial in range(400):
    n = random.randint(1, 30)
    xs = [rand_frac() for _ in range(n)]
    for k, (M, S) in enumerate(welford_exact(xs), 1):
        pre = xs[:k]
        if not (k * M == sum(pre) and S == sum((x - M) ** 2 for x in pre) and S >= 0):
            ok = False
    M1, S1 = welford_exact(xs[:1])[0]
    ok &= (M1 == xs[0] and S1 == 0)
    n_vec += 1
report("O1 invariant (#0,#4)", ok, f"{n_vec} random rational streams, every prefix; M1=x1, S1=0")

# O2 (#3): delta*(xk - Mk) == (k-1)*delta^2/k exactly; and the two float evaluation orders differ somewhere.
ok = True
for trial in range(5000):
    k = random.randint(1, 50)
    Mo = rand_frac(); x = rand_frac(); d = x - Mo; Mn = Mo + d / k
    ok &= (d * (x - Mn) == (k - 1) * d * d / k) and (Mn - Mo == d / k)
report("O2 exact increment identity (#3)", ok, "5000 random rational (k, M_{k-1}, x_k)")
diff = 0; tried = 0; ex = None
for trial in range(20000):
    k = random.randint(2, 1000)
    Mo = random.uniform(-1e3, 1e3); x = random.uniform(-1e3, 1e3)
    d = x - Mo; Mn = Mo + d / k
    a = d * (x - Mn)
    b = (k - 1) * d * d / k
    tried += 1
    if a != b:
        diff += 1
        ex = ex or (k, Mo, x, a, b)
report("O3 float orders differ (#3 'need not survive')", diff > 0,
       f"{diff}/{tried} binary64 trials give fl(d*(x-Mk)) != fl((k-1)*d*d/k); first {ex}")

# O4 (#5): residual-shift proof, step by step, exact.
ok = True
for trial in range(400):
    k = random.randint(2, 25)
    xs = [rand_frac() for _ in range(k)]
    Mo = sum(xs[:-1]) / (k - 1); d = xs[-1] - Mo; Mn = Mo + d / k
    r_old = [x - Mo for x in xs[:-1]]
    r_new = [x - Mn for x in xs[:-1]]
    ok &= sum(r_old) == 0
    ok &= all(rn == ro - d / k for rn, ro in zip(r_new, r_old))
    ok &= sum(r * r for r in r_new) - sum(r * r for r in r_old) == (k - 1) * d * d / k ** 2
    ok &= xs[-1] - Mn == (k - 1) * d / k
    ok &= (k - 1) * d * d / k ** 2 + ((k - 1) * d / k) ** 2 == (k - 1) * d * d / k
report("O4 proof steps (#5)", ok, "400 random streams: zero residual sum, shift -d/k, norm increase (k-1)d^2/k^2, new residual (k-1)d/k, total (k-1)d^2/k")

# O5 (#6, #7): merge identity, exact; singleton block recovers sequential update.
ok = True; ok7 = True
for trial in range(1000):
    n = random.randint(1, 15); m = random.randint(1, 15)
    X = [rand_frac() for _ in range(n)]; Y = [rand_frac() for _ in range(m)]
    A = sum(X) / n; B = sum(Y) / m
    SA = sum((x - A) ** 2 for x in X); SB = sum((y - B) ** 2 for y in Y)
    U = X + Y; Mu = sum(U) / (n + m); Su = sum((u - Mu) ** 2 for u in U)
    d = B - A
    ok &= Mu == A + m * d / (n + m) and Su == SA + SB + n * m * d * d / (n + m)
    # proof: each block adds count*(shift)^2
    ok7 &= sum((x - Mu) ** 2 for x in X) == SA + n * (A - Mu) ** 2
    ok7 &= sum((y - Mu) ** 2 for y in Y) == SB + m * (B - Mu) ** 2
    ok7 &= n * (A - Mu) ** 2 + m * (B - Mu) ** 2 == n * m * d * d / (n + m)
    # singleton block = sequential step
    (Mseq, Sseq) = welford_exact(X + Y[:1])[-1]
    Bs = Y[0]; ds = Bs - A
    ok &= Mseq == A + ds / (n + 1) and Sseq == SA + n * ds * ds / (n + 1)
report("O5 merge identity (#6)", ok, "1000 random block pairs (n,m<=15); singleton block = sequential recurrence")
report("O6 merge proof (#7)", ok7, "each block's centered sum about the union mean = own sum + count*shift^2; shifts sum to nm d^2/(n+m)")

# O7 (#8): shifted formula, exact, for any c.
ok = True
for trial in range(600):
    n = random.randint(1, 20); xs = [rand_frac() for _ in range(n)]; c = rand_frac()
    ys = [x - c for x in xs]; M = sum(xs) / n
    ok &= M == c + sum(ys) / n and sum((x - M) ** 2 for x in xs) == sum(y * y for y in ys) - sum(ys) ** 2 / n
report("O7 shifted formula (#8)", ok, "600 random streams and shifts c")
# ... 'not a rounding-error guarantee': with a bad shift (c far from data) the binary64 shifted formula still cancels.
xs = [1e12 + i for i in (1, 2, 3, 4)]
c_far = -1e12
ys = [x - c_far for x in xs]
bad = sum(y * y for y in ys) - sum(ys) ** 2 / 4
ys2 = [x - 1e12 for x in xs]
good = sum(y * y for y in ys2) - sum(ys2) ** 2 / 4
report("O8 shift is not a guarantee (#8)", bad != 5.0 and good == 5.0,
       f"binary64 shifted formula on the #9 data: c=1e12 gives {good}, c=-1e12 gives {bad} (exact 5)")

# O9 (#9): the binary64 example.
xs = [1e12 + 1, 1e12 + 2, 1e12 + 3, 1e12 + 4]
exact_in = all(F(x) == F(10**12 + i) for x, i in zip(xs, (1, 2, 3, 4)))
M = 0.0; S = 0.0
for k, x in enumerate(xs, 1):
    d = x - M; Mn = M + d / k; S = S + d * (x - Mn); M = Mn
direct = sum(x * x for x in xs) - sum(xs) ** 2 / 4
direct_l2r = (((xs[0] * xs[0] + xs[1] * xs[1]) + xs[2] * xs[2]) + xs[3] * xs[3]) - ((((xs[0] + xs[1]) + xs[2]) + xs[3]) ** 2) / 4
ex = sum((F(10**12 + i) - F(10**12 * 4 + 10, 4)) ** 2 for i in (1, 2, 3, 4))
report("O9 binary64 example (#9)", exact_in and ex == 5 and S == 5.0 and direct == 0.0 and direct_l2r == 0.0,
       f"inputs exact={exact_in}; exact S={ex}; corrected update S={S!r}; direct={direct!r} (explicit left-to-right {direct_l2r!r})")

# O10 (#11): overflow in x_k - M_{k-1}; order dependence of the float recurrence.
x1, x2 = -1.5e308, 1.5e308
M = 0.0; S = 0.0
with_inf = None
for k, x in enumerate([x1, x2], 1):
    d = x - M
    if math.isinf(d) and with_inf is None:
        with_inf = (k, M, x, d)
    Mn = M + d / k; S = S + d * (x - Mn); M = Mn
report("O10 overflow in x_k - M_{k-1} (#11)", with_inf is not None and math.isfinite(x1) and math.isfinite(x2),
       f"finite inputs {x1!r}, {x2!r}: step {with_inf}")


def welford_float(xs):
    M = 0.0; S = 0.0
    for k, x in enumerate(xs, 1):
        d = x - M; Mn = M + d / k; S = S + d * (x - Mn); M = Mn
    return M, S


od = 0; first = None
for trial in range(2000):
    xs = [random.uniform(0, 1) + 1e6 for _ in range(7)]
    a = welford_float(xs); b = welford_float(list(reversed(xs)))
    if a != b:
        od += 1; first = first or (a, b)
report("O11 order dependence (#11)", od > 0, f"{od}/2000 random 7-sample streams give different (M,S) forward vs reversed; e.g. {first}")

# O12 (#1): S_n/(n-1) unbiased for iid with finite variance (exact expectation over enumerated distributions).
ok = True; cases = 0
dists = [
    [(F(0), F(1, 2)), (F(1), F(1, 2))],
    [(F(-2), F(1, 3)), (F(5), F(1, 6)), (F(7, 2), F(1, 2))],
    [(F(1), F(1, 10)), (F(2), F(2, 10)), (F(10), F(7, 10))],
]
for dist in dists:
    mu = sum(v * p for v, p in dist); var = sum((v - mu) ** 2 * p for v, p in dist)
    for n in range(2, 6):
        E = F(0); Epop = F(0)
        for combo in itertools.product(dist, repeat=n):
            p = math.prod(c[1] for c in combo); xs = [c[0] for c in combo]
            S = welford_exact(xs)[-1][1]
            E += p * S / (n - 1); Epop += p * S / n
        ok &= (E == var) and (var == 0 or Epop != var)
        cases += 1
report("O12 unbiasedness (#1)", ok, f"{cases} (distribution, n) cases, n=2..5: E[S_n/(n-1)] = Var exactly; S_n/n biased")
# k=1: S1/(k-1) is a division by zero; S1/1 defined.
report("O13 sample variance needs k>=2 (#1,#4)", welford_exact([F(3)])[-1][1] == 0, "S1 = 0, so S1/(1-1) is 0/0; S1/1 = 0")

# O14 (#10): operation count per sample of the corrected update, counted from err2 (15)-(16): ominus x2, oslash 1, oplus 2, otimes 1.
info("O14 operation count (#10), read from err2 2.232 (15)-(16)",
     "(15) ominus, oslash, oplus = 3; (16) ominus, ominus, otimes, oplus = 4; 7 per sample, 6 if x_k ominus M_(k-1) is shared; state k, M, S; not a computation")

# ---------------- floating-point-rounding ----------------


def model_values(b, p, emin, emax):
    vals = set([F(0)])
    for e in range(emin, emax + 1):
        for m in range(b ** (p - 1), b ** p):
            v = F(m) * F(b) ** (e - p + 1)
            vals.add(v); vals.add(-v)
    return sorted(vals)


ok0 = True; ok3 = True; ok4 = True; okgap = True; pts = 0; models = 0
for b in (2, 3, 10):
    for p in (1, 2, 3, 4):
        if b == 10 and p == 4:
            continue
        emin, emax = -2, 2
        V = model_values(b, p, emin, emax)
        pos = [v for v in V if v > 0]
        eps0 = F(b) ** (1 - p); u = eps0 / 2
        models += 1
        # #0: spacing within each binade [b^e, b^(e+1)) is b^(e-p+1)
        for e in range(emin, emax + 1):
            inb = [v for v in pos if F(b) ** e <= v < F(b) ** (e + 1)]
            gaps = {c - a for a, c in zip(inb, inb[1:])}
            ok0 &= gaps == {F(b) ** (e - p + 1)} or (p == 1 and len(inb) == b - 1 and (b == 2 or gaps == {F(b) ** (e - p + 1)}))
            ok0 &= len(inb) == (b - 1) * b ** (p - 1)
        # #3: adjacent positive a<c inside the normal range have c - a <= eps0*a
        for a, c in zip(pos, pos[1:]):
            okgap &= (c - a) <= eps0 * a
            # test x across [a, c] incl. midpoint, both tie choices
            for t in range(0, 41):
                x = a + (c - a) * F(t, 40)
                da, dc = x - a, c - x
                choices = [a] if da < dc else [c] if dc < da else [a, c]
                for r in choices:
                    for s in (1, -1):
                        X, R = s * x, s * r
                        err = abs(X - R)
                        ok3 &= err <= u * min(abs(X), abs(R))
                        # #4
                        dl = (R - X) / X; et = (X - R) / R
                        ok4 &= abs(dl) <= u and abs(et) <= u
                        pts += 1
report("F1 model and binade spacing (#0)", ok0, f"{models} models (b in 2,3,10; p<=4), exponents -2..2: binade [b^e,b^(e+1)) has (b-1)b^(p-1) values spaced b^(e-p+1)")
report("F2 adjacent gap <= eps0*a (#3)", okgap, "every adjacent positive pair in every model, incl. exponent boundaries")
report("F3 corrected bound |x-round(x)| <= (eps0/2) min(|x|,|round x|) (#3, source 2.234)", ok3,
       f"{pts} (x, chosen neighbour) points, 41 per gap incl. midpoint, both tie choices, both signs")
report("F4 round(x)=x(1+delta), x=r(1+eta), |delta|,|eta|<=u (#4)", ok4, "same points")
# midpoint is the worst case relative to min: check equality is attained at a binade-bottom midpoint.
b, p = 2, 3; a = F(4); c = F(5); x = (a + c) / 2; u = F(2) ** (1 - p) / 2
report("F5 midpoint attains bound at binade bottom (#3)", abs(x - a) == u * a and abs(x - a) <= u * min(x, a),
       f"b=2,p=3: x=9/2 between 4 and 5, error 1/2 = u*4 with u=1/8")

# F6 (#5): |prod(1+d_i)-1| <= (1+u)^n - 1 <= n u/(1-n u), exact on grid; reciprocals need separate accounting.
ok = True; okrecip_note = None
for k in range(1, 60):
    u = F(1, 2 ** k) if k < 30 else F(1, 10 ** (k - 28))
    for n in (1, 2, 3, 5, 10, 50, 1000):
        if n * u >= 1:
            continue
        upper = (1 + u) ** n - 1 if n <= 50 else None
        if upper is not None:
            ok &= upper <= n * u / (1 - n * u)
            ok &= 1 - (1 - u) ** n <= upper
            for trial in range(5):
                ds = [u * F(random.randint(-1000, 1000), 1000) for _ in range(n)]
                ok &= abs(math.prod(1 + d for d in ds) - 1) <= upper
# reciprocal: 1/(1-u) - 1 = u/(1-u) > u, so one reciprocal factor exceeds the per-factor bound u.
u = F(1, 2 ** 53)
okrecip = 1 / (1 - u) - 1 > u
report("F6 product bound (#5)", ok and okrecip, "exact grid u in {2^-k, 10^-j}, n<=50 with n u<1: (1+u)^n-1 <= nu/(1-nu), lower side 1-(1-u)^n also covered, random |d_i|<=u; 1/(1-u)-1 > u so reciprocals need own accounting")
# binary64 empirical: products of random floats vs exact product
worst = F(0); n = 20; ok = True; u = F(1, 2 ** 53)
for trial in range(2000):
    fs = [random.uniform(0.5, 2) for _ in range(n)]
    acc = fs[0]
    for f in fs[1:]:
        acc = acc * f
    exact = math.prod(F(f) for f in fs)
    rel = abs(F(acc) / exact - 1)
    worst = max(worst, rel)
    ok &= rel <= (1 + u) ** (n - 1) - 1
report("F7 binary64 product chains within bound (#5)", ok, f"2000 chains of 19 multiplications: worst relative error {float(worst):.3e} <= (1+u)^19-1 = {float((1+u)**19-1):.3e}")

# F8 (#6): cancellation: perturbed operands within u|a|, u|b| give large relative error in a-b.
ok = True; maxrel = 0.0
for trial in range(5000):
    a = F(random.randint(10**8, 10**9), 10**random.randint(1, 9))
    b = a * (1 + F(random.randint(1, 1000), 10**12))
    fa, fb = F(float(a)), F(float(b))
    ok &= abs(fa - a) <= F(1, 2 ** 53) * abs(a) and abs(fb - b) <= F(1, 2 ** 53) * abs(b)
    pre = abs((fa - fb) - (a - b))
    ok &= pre <= F(1, 2 ** 53) * (abs(a) + abs(b))
    maxrel = max(maxrel, float(pre / abs(a - b)))
    # the subtraction of the two floats is exact here (Sterbenz), so all error is from operand rounding
    ok &= F(float(fa) - float(fb)) == fa - fb
report("F8 cancellation (#6)", ok and maxrel > 1e-4,
       f"5000 near-equal decimal pairs: operand-rounding contribution <= u(|a|+|b|) always; rounded subtraction itself exact (Sterbenz); relative error of a-b up to {maxrel:.3e} vs u={2**-53:.3e}")

# F9 (#7, #1): binary64 parameters, normal-range relative bound, subnormal failure.
ok = sys.float_info.mant_dig == 53 and sys.float_info.epsilon == 2.0 ** -52 and sys.float_info.radix == 2
worst = F(0)
for trial in range(20000):
    x = F(random.randint(1, 10**30), random.randint(1, 10**30)) * F(2) ** random.randint(-1000, 1000)
    r = F(float(x))
    if r == 0 or math.isinf(float(x)) or abs(float(x)) < sys.float_info.min:
        continue
    q = abs(x - r) / min(abs(x), abs(r))
    worst = max(worst, q)
ok &= worst <= F(1, 2 ** 53)
x = F(3, 2) * F(2) ** -1074
r = F(float(x))
sub_rel = abs(x - r) / min(x, r)
report("F9 binary64 eps0=2^-52, u=2^-53 (#7)", ok, f"radix 2, 53 digits, epsilon 2^-52; 20000 random normal-range rationals: worst |x-round x|/min = {float(worst):.4e} <= 2^-53")
report("F10 subnormals outside the relative bound (#1, #7)", sub_rel > F(1, 2 ** 53),
       f"x = 1.5*2^-1074 rounds to {float(r)!r}: relative error {float(sub_rel)} >> 2^-53")
# #1 overflow: nearest-value rounding is not defined past the largest finite; float() raises/inf
big = F(2) ** 1024 * F(3, 4) * 3
try:
    float(big); ovf = "no error"
except OverflowError as e:
    ovf = f"OverflowError ({e})"
info("F11 overflow (#1)", f"float(1.125*2^1025) -> {ovf}; the model is stated away from overflow")

fails = [t for t, ok in results if not ok]
print(f"SUMMARY {len(results) - len(fails)} of {len(results)} checks pass" + (f"; FAIL {fails}" if fails else ""))
sys.exit(1 if fails else 0)
