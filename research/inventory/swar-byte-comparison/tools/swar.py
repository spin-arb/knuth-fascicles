#!/usr/bin/env python3
"""Executable readback of the SWAR arithmetic and byte-comparison formulas of pre-fascicle 1a.

Every formula below is our own executable rendering of a formula printed in
  pf1a  = sources/registry.tsv:fasc1a.ps.gz (draft of Section 7.1.3, 22 Dec 2008), pp.19-21,
          exercises 88-98 (pp.59-60) and answers 88-98 (pp.85-87);
  a4pre = sources/registry.tsv:all4a-pre.ps.gz (Volume 4A changes before 2022), the 30 Jun 2016
          replacement for (93) (Vol. 4A p.153) and new answers 96 and 98 (Vol. 4A p.598).
Functions marked OURS are derivations of this investigation, not Knuth's.

Words are generalised to n fields of b bits (Knuth: b = 8, n = 8), so that formulas whose
borrows/carries cross fields can be checked exhaustively in a reduced radix (b = 4, n = 3 and
b = 8, n = 2) and randomly at 64 bits. Usage: swar.py [--quick]; prints one line per check and
exits non-zero if any check fails.
"""
import random
import sys
from fractions import Fraction

import numpy as np

U = np.uint64


class W:
    """Word geometry: n fields of b bits, with Knuth's constants h (field high bits), l (field 1s)."""

    def __init__(self, b, n):
        self.b, self.n, self.N = b, n, b * n
        self.M = (1 << self.N) - 1
        self.l = sum(1 << (b * j) for j in range(n))
        self.h = self.l << (b - 1)
        self.hbar = self.M ^ self.h
        self.lbar = self.M ^ self.l

    def u(self, v):
        return U(v & self.M) if isinstance(v, int) else v

    def fields(self, x):
        b = self.b
        return [(x >> (b * j)) & ((1 << b) - 1) for j in range(self.n)]

    def pack(self, fs):
        return sum(int(f) << (self.b * j) for j, f in enumerate(fs))


def med(x, y, z):
    return (x & y) | (y & z) | (x & z)


# ---------------------------------------------------------------- Knuth's formulas (observed)
# All operate on numpy uint64 arrays holding N-bit words; M masks the result to N bits.

def add_87(w, x, y):            # pf1a p.19 (87): z_j = (x_j + y_j) mod 2^b
    M, h, hb = U(w.M), U(w.h), U(w.hbar)
    z = (x ^ y) & h
    return (((x & hb) + (y & hb)) ^ z) & M


def sub_ans88(w, x, y):         # pf1a answer 88 (p.85): z_j = (x_j - y_j) mod 2^b
    M, h, hb = U(w.M), U(w.h), U(w.hbar)
    z = (x ^ ~y) & h
    return (((x | h) - (y & hb)) ^ z) & M


def avg_88(w, x, y):            # pf1a p.19 (88), Dietz: z_j = floor((x_j + y_j)/2)
    M, lb = U(w.M), U(w.lbar)
    z = ((x ^ y) & lb) >> U(1)
    return ((x & y) + z) & M


def avg_ceil_ans92(w, x, y):    # pf1a answer 92: second line changed to z <- (x | y) - z
    M, lb = U(w.M), U(w.lbar)
    z = ((x ^ y) & lb) >> U(1)
    return ((x | y) - z) & M


def avg_odd_ans90(w, x, y):     # pf1a answer 90: insert z <- z | ((x xor y) & l): round to odd
    M, l, lb = U(w.M), U(w.l), U(w.lbar)
    z = ((x ^ y) & lb) >> U(1)
    z = (x & y) + z
    return (z | ((x ^ y) & l)) & M


def lt_93_2008(w, x, y):        # pf1a p.21 (93): t = h & ~<x ybar z>, z = (x | h) - (y & hbar)
    M, h, hb = U(w.M), U(w.h), U(w.hbar)
    z = ((x | h) - (y & hb)) & M
    return h & ~med(x, ~y & M, z)


def lt_ans96_2008(w, x, y):     # pf1a answer 96, first form: t = h & <xbar y z>, z = (xbar & hbar) + (y & hbar)
    M, h, hb = U(w.M), U(w.h), U(w.hbar)
    xb = ~x & M
    z = (xb & hb) + (y & hb)
    return h & med(xb, y, z)


def le_ans96_2008(w, x, y):     # pf1a answer 96: [x_j <= y_j]: t = h & <xbar y zbar>, z = (x & hbar) + (ybar & hbar)
    M, h, hb = U(w.M), U(w.h), U(w.hbar)
    xb, yb = ~x & M, ~y & M
    z = (x & hb) + (yb & hb)
    return h & med(xb, y, ~z & M)


def lt_93_juffa(w, x, y):       # a4pre (Vol. 4A p.153, 2016) new (93), Juffa 2013: 6 steps
    M, h, hb = U(w.M), U(w.h), U(w.hbar)
    xb = ~x & M
    return ((xb & y) + (((xb ^ y) >> U(1)) & hb)) & h


def juffa_inner(w, x, y):       # a4pre answer 96: before the final '& h', floor((xbar_j + y_j + 1)/2)?
    M, hb = U(w.M), U(w.hbar)   # (the text says this of the [x <= y] formula; see check below)
    xb = ~x & M
    return ((xb | y) - (((xb ^ y) >> U(1)) & hb)) & M


def le_ans96_juffa(w, x, y):    # a4pre new answer 96: t = ((xbar | y) - (((xbar xor y) >> 1) & hbar)) & h
    return juffa_inner(w, x, y) & U(w.h)


def spread(w, t):               # flags at field high bits -> all-ones fields: (t << 1) - (t >> (b-1))
    return ((t << U(1)) - (t >> U(w.b - 1))) & U(w.M)


def maxmin_ans98_2008(w, x, y):  # pf1a answer 98 (14 steps, footprint median)
    M, h, hb = U(w.M), U(w.h), U(w.hbar)
    u = x ^ y
    z = ((~x & M) & hb) + (y & hb)
    t = h & (x ^ (u | (x ^ z)))
    v = spread(w, t) & u
    return x ^ v, y ^ v


def maxmin_ans98_juffa(w, x, y):  # a4pre new answer 98 (13 steps)
    M, h, hb = U(w.M), U(w.h), U(w.hbar)
    xb = ~x & M
    t = ((xb & y) + (((xb ^ y) >> U(1)) & hb)) & h
    t = ((t - (t >> U(w.b - 1))) + t) & M
    v = (x ^ y) & t
    return x ^ v, y ^ v


def borrow_test_90(w, x, L):    # pf1a (90) with the constant l replaced by an arbitrary L (answer 94, 2nd para; p.21)
    M = U(w.M)
    return U(w.h) & ((x - U(L)) & M) & ~x


def exact_test_91(w, x, L):     # pf1a (91) with l replaced by L = c*l (p.21)
    M, h = U(w.M), U(w.h)
    return h & ~(x | (((x | h) - U(L)) & M)) & M


def lamport_ans97(w, x, y, star):  # pf1a answer 97 (Lamport 1975), 20 steps
    M, h, l = U(w.M), U(w.h), U(w.l)
    S = U(star * w.l)
    def nz(v):
        return v | (((v | h) - l) & M)
    xp, yp = x ^ S, x ^ y
    t = h & nz(x) & nz(yp)
    m = spread(w, t)
    t = t & nz(xp)
    z = (m & S) | ((~m & M) & y)
    return t, z


def distinct_ans95(x):          # pf1a answer 95, 64-bit only: all eight bytes distinct?
    M = (1 << 64) - 1
    l = 0x0101010101010101
    h = 0x8080808080808080
    def t(v):
        return ((v - l) & M) & (~v & M)
    acc = 0
    for s in (8, 16, 24, 32):
        acc |= t(x ^ (((x >> s) + (x << (64 - s))) & M))
    return (h & acc) == 0


def index_94_injective():       # pf1a p.21 (94): j = table[((a*t) mod 2^64) >> 56], a = (2^56-1)/(2^7-1)
    a = ((1 << 56) - 1) // ((1 << 7) - 1)
    assert a * ((1 << 7) - 1) == (1 << 56) - 1
    keys = {}
    for s in range(256):
        t = sum(1 << (8 * j + 7) for j in range(8) if s >> j & 1)
        keys.setdefault(((a * t) % (1 << 64)) >> 56, []).append(s)
    return len(keys), a


# ---------------------------------------------------------------- OURS: exact characterisations

def borrow_flags_ours(w, x, L):
    """OURS. Flags of h & (x - L) & ~x: field j is flagged iff x_j < 2^(b-1) and
    0 < L_j - X_j <= 2^(b-1) * 2^(b j), where X_j = x mod 2^(b(j+1)), L_j = L mod 2^(b(j+1))."""
    out = []
    for j in range(w.n):
        m = 1 << (w.b * (j + 1))
        xj = (x >> (w.b * j)) & ((1 << w.b) - 1)
        d = (L % m) - (x % m)
        out.append(xj < (1 << (w.b - 1)) and 0 < d <= (1 << (w.b - 1)) << (w.b * j))
    return out


def knuth_clause_ans94(w, x, L):
    """pf1a answer 94, second paragraph, as printed: t_j != 0 iff X_j < L_j and x_j < 128."""
    out = []
    for j in range(w.n):
        m = 1 << (w.b * (j + 1))
        xj = (x >> (w.b * j)) & ((1 << w.b) - 1)
        out.append((x % m) < (L % m) and xj < (1 << (w.b - 1)))
    return out


def clause_safe_ours(w, L):
    """OURS. Knuth's clause is right for every x iff each field l_j < 2^(b-1), or
    l_j = 2^(b-1) with all lower fields of L zero."""
    fs = w.fields(L)
    half = 1 << (w.b - 1)
    return all(f < half or (f == half and L % (1 << (w.b * j)) == 0) for j, f in enumerate(fs))


def false_leftmost_prob_ours(R, n):
    """OURS. For a uniform word of n radix-R digits, the probability that the leftmost flag of
    (90) (L = l) is not the leftmost zero digit: sum_{i=0}^{n-2} R^-2 ((R-1)/R)^i."""
    return sum(Fraction(1, R * R) * Fraction(R - 1, R) ** i for i in range(n - 1))


# ---------------------------------------------------------------- harness

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (": " + detail if detail else ""))


def all_words(w):
    return np.arange(1 << w.N, dtype=U)


def pairs(w):
    a = all_words(w)
    return np.repeat(a, a.size), np.tile(a, a.size)


def ref_fields(w, x, y, f):
    """Reference: apply f field by field to numpy arrays of words."""
    b, mask = w.b, (1 << w.b) - 1
    out = np.zeros_like(x)
    for j in range(w.n):
        xj = (x >> U(b * j)) & U(mask)
        yj = (y >> U(b * j)) & U(mask)
        out |= (f(xj.astype(np.int64), yj.astype(np.int64)).astype(U) & U(mask)) << U(b * j)
    return out


def flag_word(w, cond):
    """cond(j) -> bool array; returns the word with field high bit set where cond holds."""
    out = None
    for j in range(w.n):
        v = cond(j).astype(U) << U(w.b * j + w.b - 1)
        out = v if out is None else out | v
    return out


def run_binary_checks(w, x, y, label):
    B = 1 << w.b
    half = B >> 1
    eq = lambda a, c: bool(np.array_equal(a, c))
    check(f"(87) add [{label}]", eq(add_87(w, x, y), ref_fields(w, x, y, lambda a, c: (a + c) % B)))
    check(f"answer 88 subtract [{label}]", eq(sub_ans88(w, x, y), ref_fields(w, x, y, lambda a, c: (a - c) % B)))
    check(f"(88) floor average [{label}]", eq(avg_88(w, x, y), ref_fields(w, x, y, lambda a, c: (a + c) // 2)))
    check(f"answer 92 ceil average [{label}]", eq(avg_ceil_ans92(w, x, y), ref_fields(w, x, y, lambda a, c: (a + c + 1) // 2)))
    odd = lambda a, c: np.where((a + c) % 2 == 1, ((a + c) // 2) | 1, (a + c) // 2)
    check(f"answer 90 round-to-odd average [{label}]", eq(avg_odd_ans90(w, x, y), ref_fields(w, x, y, odd)))
    lt = lambda a, c: (a < c) * half
    le = lambda a, c: (a <= c) * half
    check(f"(93) 2008 median form [x<y] [{label}]", eq(lt_93_2008(w, x, y), ref_fields(w, x, y, lt)))
    check(f"answer 96 2008 first form [x<y] [{label}]", eq(lt_ans96_2008(w, x, y), ref_fields(w, x, y, lt)))
    check(f"answer 96 2008 [x<=y] [{label}]", eq(le_ans96_2008(w, x, y), ref_fields(w, x, y, le)))
    check(f"(93) 2016 Juffa [x<y] [{label}]", eq(lt_93_juffa(w, x, y), ref_fields(w, x, y, lt)))
    check(f"answer 96 2016 [x<=y] [{label}]", eq(le_ans96_juffa(w, x, y), ref_fields(w, x, y, le)))
    inner = juffa_inner(w, x, y)
    rnd_up = ref_fields(w, x, y, lambda a, c: (((B - 1 - a) + c + 1) // 2))
    check(f"answer 96 2016 inner word = floor((xbar_j+y_j+1)/2) [{label}]", eq(inner, rnd_up))
    mx = ref_fields(w, x, y, lambda a, c: np.maximum(a, c))
    mn = ref_fields(w, x, y, lambda a, c: np.minimum(a, c))
    z, v = maxmin_ans98_2008(w, x, y)
    check(f"answer 98 2008 max/min [{label}]", eq(z, mx) and eq(v, mn))
    z, v = maxmin_ans98_juffa(w, x, y)
    check(f"answer 98 2016 max/min [{label}]", eq(z, mx) and eq(v, mn))
    hb = U(w.hbar)
    xb = ~x & U(w.M)
    check(f"a4pre note: ((xbar^y)>>1)&hbar == ((xbar^y)&lbar)>>1 [{label}]",
          eq(((xb ^ y) >> U(1)) & hb, ((xb ^ y) & U(w.lbar)) >> U(1)))
    check(f"(89) x+y = (x^y) + ((x&y)<<1) [{label}]", eq((x + y) & U(w.M), ((x ^ y) + ((x & y) << U(1))) & U(w.M)))
    check(f"answer 93 x-y = (x^y) - ((xbar&y)<<1) [{label}]",
          eq((x - y) & U(w.M), ((x ^ y) - ((xb & y) << U(1))) & U(w.M)))


def main(quick=False):
    rng = np.random.default_rng(20261206)
    # 1. Field-wise formulas: exhaustive in radix 16 with 3 fields (2^24 pairs) ...
    w = W(4, 3)
    x, y = pairs(w)
    run_binary_checks(w, x, y, "b=4 n=3 exhaustive, 2^24 pairs")
    # ... every byte pair in every byte position of a 64-bit word with random context ...
    w8 = W(8, 8)
    a = np.arange(256, dtype=U)
    xb, yb = np.repeat(a, 256), np.tile(a, 256)
    reps = 4 if quick else 16
    for pos in range(8):
        for _ in range(reps):
            cx = U(int(rng.integers(0, 2**63)) * 2 + int(rng.integers(0, 2)))
            cy = U(int(rng.integers(0, 2**63)) * 2 + int(rng.integers(0, 2)))
            keep = ~(U(0xff) << U(8 * pos))
            xs = (cx & keep) | (xb << U(8 * pos))
            ys = (cy & keep) | (yb << U(8 * pos))
            run_binary_checks_silent(w8, xs, ys)
    check(f"all 65536 byte pairs x every byte position x {reps} random contexts (64-bit)", all(SILENT))
    # ... and random 64-bit words.
    xr = rng.integers(0, 2**64, size=200000, dtype=U)
    yr = rng.integers(0, 2**64, size=200000, dtype=U)
    run_binary_checks(w8, xr, yr, "64-bit, 2*10^5 random pairs")

    # 2. Lamport (answer 97), exhaustive b=8 per byte with random context + random.
    star = ord('*')
    SILENT.clear()
    for pos in range(8):
        for _ in range(reps):
            cx = U(int(rng.integers(0, 2**63)) * 2)
            cy = U(int(rng.integers(0, 2**63)) * 2 + 1)
            keep = ~(U(0xff) << U(8 * pos))
            xs = (cx & keep) | (xb << U(8 * pos))
            ys = (cy & keep) | (yb << U(8 * pos))
            t, z = lamport_ans97(w8, xs, ys, star)
            for j in range(8):
                X = (xs >> U(8 * j)) & U(255)
                Y = (ys >> U(8 * j)) & U(255)
                T = (t >> U(8 * j)) & U(255)
                Z = (z >> U(8 * j)) & U(255)
                want_t = (X != 0) & (X != star) & (X != Y)
                want_z = np.where(X == 0, Y, np.where((X != star) & (X != Y), U(star), X))
                SILENT.append(bool(np.array_equal(T != 0, want_t)) and bool(np.array_equal(Z, want_z)))
    check("answer 97 (Lamport) t and z, all byte pairs x positions x contexts", all(SILENT))

    # 3. Answer 95: distinct bytes.
    pyr = random.Random(7)
    ok = True
    for _ in range(20000 if quick else 100000):
        bs = pyr.sample(range(256), 8)
        xv = sum(c << (8 * j) for j, c in enumerate(bs))
        ok &= distinct_ans95(xv)
        i, k = pyr.sample(range(8), 2)
        bs[k] = bs[i]
        ok &= not distinct_ans95(sum(c << (8 * j) for j, c in enumerate(bs)))
    for _ in range(20000):
        xv = pyr.getrandbits(64)
        ok &= distinct_ans95(xv) == (len(set(W(8, 8).fields(xv))) == 8)
    check("answer 95 distinct-bytes test (planted equal pairs at every distance, random words)", ok)

    # 4. (94): the multiply-and-shift index is injective on the 256 flag words.
    k, a = index_94_injective()
    check("(94) ((a*t) mod 2^64) >> 56 distinguishes all 256 flag words", k == 256, f"a = #{a:x}, {k} distinct keys")

    # 5. OURS: borrow test with an arbitrary constant L (answer 94 general clause).
    for (b, n) in ((4, 3), (3, 3), (8, 2)):
        if quick and b == 8:
            continue
        w = W(b, n)
        xs = all_words(w)
        bad_knuth, bad_ours, safe_mismatch, exist_bad = 0, 0, 0, set()
        first_cex = None
        for L in range(1 << w.N):
            t = borrow_test_90(w, xs, L)
            got = [((t >> U(b * j + b - 1)) & U(1)).astype(bool) for j in range(n)]
            m_all = [1 << (b * (j + 1)) for j in range(n)]
            Xj = [(xs % U(m)).astype(np.int64) for m in m_all]
            Lj = [L % m for m in m_all]
            xj = [((xs >> U(b * j)) & U((1 << b) - 1)).astype(np.int64) for j in range(n)]
            half = 1 << (b - 1)
            ours = [(xj[j] < half) & (Lj[j] - Xj[j] > 0) & (Lj[j] - Xj[j] <= (half << (b * j))) for j in range(n)]
            knuth = [(Xj[j] < Lj[j]) & (xj[j] < half) for j in range(n)]
            nb_o = sum(int(np.count_nonzero(got[j] != ours[j])) for j in range(n))
            nb_k = sum(int(np.count_nonzero(got[j] != knuth[j])) for j in range(n))
            bad_ours += nb_o
            bad_knuth += nb_k
            if (nb_k == 0) != clause_safe_ours(w, L):
                safe_mismatch += 1
            if nb_k and first_cex is None:
                for j in range(n):
                    idx = np.nonzero(got[j] != knuth[j])[0]
                    if idx.size:
                        first_cex = (L, int(xs[idx[0]]), j)
                        break
            # existence: t != 0 iff some field x_j < l_j
            lf = w.fields(L)
            any_lt = np.zeros(xs.size, dtype=bool)
            for j in range(n):
                any_lt |= xj[j] < lf[j]
            if not np.array_equal(t != 0, any_lt):
                exist_bad.add(L)
        w_ = W(b, n)
        exist_pred = {L for L in range(1 << w.N) if any(f > (1 << (b - 1)) for f in w_.fields(L))}
        lab = f"b={b} n={n}, all {1 << w.N} x all {1 << w.N} L"
        check(f"OURS flag characterisation of h&(x-L)&~x [{lab}]", bad_ours == 0, f"{bad_ours} field mismatches")
        check(f"answer 94 general-L clause as printed is refuted [{lab}]", bad_knuth > 0,
              f"{bad_knuth} field mismatches; first counterexample (L, x, field) = {first_cex}")
        t = borrow_test_90(w, xs, w.l)
        kn = knuth_clause_ans94
        ok_l = all(((int(tv) >> (b * j + b - 1)) & 1 == 1) == kn(w, int(xv), w.l)[j]
                   for xv, tv in zip(xs, t) for j in range(n))
        check(f"answer 94 first paragraph (L = l): t_j != 0 iff X_j < (1...1) [{lab}]", ok_l)
        check(f"OURS: clause exact for all x iff every l_j < 2^(b-1) or (l_j = 2^(b-1), lower L zero) [{lab}]",
              safe_mismatch == 0, f"{safe_mismatch} L disagree")
        check(f"OURS: existence test (t != 0 iff some x_j < l_j) right iff every l_j <= 2^(b-1) [{lab}]",
              exist_bad == exist_pred, f"{len(exist_bad)} constants fail")

    # 6. The 64-bit counterexamples, executed at Knuth's width.
    w8 = W(8, 8)
    M = (1 << 64) - 1
    def t90(x, L):
        return 0x8080808080808080 & ((x - L) & M) & (~x & M)
    L = 0x8080808080808080      # c*l with c = 128, allowed by p.21
    x = 0
    tv = t90(x, L)
    check("64-bit counterexample: x = 0, L = 128*l gives t = #0000000000000080 (only byte 0 flagged)",
          tv == 0x80, f"t = #{tv:016x}; the printed clause predicts all 8 bytes flagged")
    L = 0x0000000000008101       # l_1 = 129 > 128: existence test misses x_1 = 0 < 129
    x = 0xffffffffffff0001
    tv = t90(x, L)
    check("64-bit: L = #8101 (l_1 = 129), x = #ffffffffffff0001 has x_1 = 0 < 129 but t = 0", tv == 0, f"t = #{tv:016x}")
    # (91) with L = c*l: exact for every c <= 128, inexact for c = 129 somewhere.
    xs8 = np.arange(256, dtype=U)
    ok91 = True
    for c in range(1, 129):
        Lc = c * w8.l
        for pos in range(8):
            ctx = rng.integers(0, 2**64, size=256, dtype=U)
            keep = ~(U(0xff) << U(8 * pos))
            xx = (ctx & keep) | (xs8 << U(8 * pos))
            t = exact_test_91(w8, xx, Lc)
            for j in range(8):
                f = ((xx >> U(8 * j)) & U(255)) < U(c)
                ok91 &= bool(np.array_equal(((t >> U(8 * j + 7)) & U(1)).astype(bool), f))
    check("(91) with l -> c*l flags exactly the bytes x_j < c, every c in 1..128 (all byte values x positions)", ok91)
    t = exact_test_91(w8, np.array([0x0000000000000000], dtype=U), 129 * w8.l)
    check("(91) with c = 129 fails: x = 0 gives t != h", int(t[0]) != w8.h, f"t = #{int(t[0]):016x}")

    # 7. OURS: probability that (90)'s leftmost flag misses the leftmost zero (L = l), exhaustive.
    for (b, n) in ((2, 4), (3, 4), (4, 4), (2, 8)):
        w = W(b, n)
        xs = all_words(w)
        t = borrow_test_90(w, xs, w.l)
        xj = [((xs >> U(b * j)) & U((1 << b) - 1)) for j in range(n)]
        has0 = np.zeros(xs.size, dtype=bool)
        lead_t = np.full(xs.size, -1)
        lead_0 = np.full(xs.size, -1)
        for j in range(n):
            lead_t = np.where(((t >> U(b * j + b - 1)) & U(1)) == 1, j, lead_t)
            lead_0 = np.where(xj[j] == 0, j, lead_0)
        wrong = int(np.count_nonzero(lead_t != lead_0))
        want = false_leftmost_prob_ours(1 << b, n) * (1 << w.N)
        check(f"OURS P[leftmost flag of (90) != leftmost zero] [b={b} n={n} exhaustive]",
              Fraction(wrong) == want, f"{wrong} of {1 << w.N} words; formula gives {want}")
    p = false_leftmost_prob_ours(256, 8)
    print(f"INFO OURS P for 8 uniform bytes = {p} ~= {float(p):.6e}")

    safe = 0
    for L in range(1 << 16):
        safe += clause_safe_ours(W(8, 2), L)
    print(f"INFO OURS: {safe} of 65536 two-byte constants L make the printed clause exact for every x")
    print(f"{sum(RESULTS)} of {len(RESULTS)} checks pass")
    return all(RESULTS)


SILENT = []


def run_binary_checks_silent(w, x, y):
    global RESULTS
    saved = RESULTS
    RESULTS = []
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        run_binary_checks(w, x, y, "")
    SILENT.append(all(RESULTS))
    RESULTS = saved


if __name__ == "__main__":
    sys.exit(0 if main("--quick" in sys.argv) else 1)
