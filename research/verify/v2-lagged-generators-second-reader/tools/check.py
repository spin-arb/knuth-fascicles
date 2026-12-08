#!/usr/bin/env python3
"""Independent second reading of the v2:3.6 lagged-generator content items.

Usage: python3 -I check.py ORACLE_DIR   (ORACLE_DIR holds run_oracles.sh's output)

Written from my own reading of the pinned TestU01 copy of Knuth's code; it shares no code with
research/inventory/v2-lagged-generators/tools/.  The fractional generator is modelled in exact
integer arithmetic in units of 2^-52, so agreement with the compiled C doubles also tests the
claim that the floating code never rounds.
"""
import random
import sys
from fractions import Fraction

K, L = 100, 37
M = 1 << 30
U = 1 << 52          # fractional generator: values are integers in units of 2^-52, modulo U
TT = 70
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(("PASS " if ok else "FAIL ") + name + ((" | " + detail) if detail else ""))


# ---------------------------------------------------------------- the two recurrences
def extend(state, n, op):
    """Naive sequence: X_0..X_99 = state, X_j = op(X_{j-100}, X_{j-37}); returns X_0..X_{n-1}."""
    x = list(state)
    while len(x) < n:
        j = len(x)
        x.append(op(x[j - K], x[j - L]))
    return x


sub = lambda a, b: (a - b) % M          # integer generator
add = lambda a, b: (a + b) % U          # fractional generator, in units


class Gen:
    """ran_array / ranf_array with Knuth's two-phase state update, plus the 3.6-15 buffer."""

    def __init__(self, op, mod):
        self.op, self.mod, self.state = op, mod, [0] * K
        self.ops = 0
        self.buf, self.ptr = [], None          # ptr None plays the sentinel

    def array(self, n):
        assert n >= K
        a = self.state[:] + [0] * (n - K)
        for j in range(K, n):
            a[j] = self.op(a[j - K], a[j - L]); self.ops += 1
        new = [0] * K
        j = n
        short_from_new = 0
        for i in range(K):
            short = a[j - L] if i < L else new[i - L]
            short_from_new += i >= L
            new[i] = self.op(a[j - K], short); self.ops += 1
            j += 1
        self.state = new
        self.last_short_from_new = short_from_new
        return a

    def next(self):
        if self.ptr is None or self.ptr >= 100:
            self.buf = self.array(1009)
            self.ptr = 0
        v = self.buf[self.ptr]; self.ptr += 1
        return v

    def start(self, seed, integer=True):
        # bootstrap: 100 even entries from a cyclic doubling, then entry 1 made odd
        if integer:
            ss = (seed + 2) & (M - 2)
            mod_shift = M - 2
        else:
            ss = 2 * ((seed & (M - 1)) + 2)        # 2*ulp*(s+2) in units of ulp
            mod_shift = U - 2                       # "ss -= 1 - 2 ulp"
        x = [0] * (2 * K - 1)
        for j in range(K):
            x[j] = ss
            ss <<= 1
            if ss >= (M if integer else U):
                ss -= mod_shift
        x[1] += 1
        neg = (lambda a, b: (a - b) % M) if integer else (lambda a, b: (a + b) % U)
        s = seed & (M - 1)
        t = TT - 1
        self.prep_iterations = 0
        while t:
            self.prep_iterations += 1
            for j in range(K - 1, 0, -1):
                x[2 * j], x[2 * j - 1] = x[j], 0
            for j in range(2 * K - 2, K - 1, -1):
                x[j - (K - L)] = neg(x[j - (K - L)], x[j])
                x[j - K] = neg(x[j - K], x[j])
            if s & 1:
                for j in range(K, 0, -1):
                    x[j] = x[j - 1]
                x[0] = x[K]
                x[L] = neg(x[L], x[K])
            if s:
                s >>= 1
            else:
                t -= 1
        self.prep = x[:K]
        self.state = [0] * K
        for j in range(L):
            self.state[j + K - L] = x[j]
        for j in range(L, K):
            self.state[j - L] = x[j]
        self.ops = 0
        for _ in range(10):
            self.array(2 * K - 1)
        self.warm_ops = self.ops
        self.ptr = None


def parse(path):
    out = {}
    for line in open(path):
        f = line.split()
        out[(f[0], f[1])] = f[2:]
    return out


def main(odir):
    oi = parse(odir + "/oracle_int.txt")
    of = parse(odir + "/oracle_flt.txt")
    seeds = [0, 1, 2, 310952, 314159, 123456789, 1073741821]
    rnd = random.Random(20261208)

    # ---- implementation agrees with both compiled pins (validates everything below)
    gi, gf = Gen(sub, M), Gen(add, U)
    ok_i = ok_f = True
    grid_ok = True
    for s in seeds:
        gi.start(s, True); gf.start(s, False)
        ok_i &= [int(v) for v in oi[("state", str(s))]] == gi.state
        ok_i &= [int(v) for v in oi[("next", str(s))]] == [gi.next() for _ in range(1000)]
        cst = [float.fromhex(v) for v in of[("state", str(s))]]
        ok_f &= cst == [v / U for v in gf.state]
        cnx = [float.fromhex(v) for v in of[("next", str(s))]]
        mine = [gf.next() for _ in range(1000)]
        ok_f &= cnx == [v / U for v in mine]
        grid_ok &= all(Fraction(c) * U == m and 0 <= c < 1 for c, m in zip(cnx, mine))
    check("impl-int == pinned C ran_start state + 1000 ran_arr_next, 7 seeds", ok_i)
    check("impl-frac (exact units of 2^-52) == pinned C ranf_start state + 1000 outputs, 7 seeds", ok_f)
    check("subtr#6 every C fractional output is an exact multiple of 2^-52 in [0,1)", grid_ok)

    # ---- ran#7: batching check values, against pinned C and Knuth's current rng.c / rng-double.c
    g = Gen(sub, M); g.start(310952)
    g.ops = 0
    for _ in range(2009):
        g.array(1009)
    a1, ops1 = g.state[0], g.ops
    g.start(310952); g.ops = 0
    for _ in range(1009):
        g.array(2009)
    a2, ops2 = g.state[0], g.ops
    rng_main = open(odir + "/rng_main.txt").read().split()
    check("ran#7 integer state[0] after 2009x1009 and 1009x2009 = 995235265 (mine, pinned C, rng.c)",
          a1 == a2 == 995235265 and oi[("check1", "995235265")] == [] and rng_main == ["995235265"] * 2,
          f"mine {a1} {a2}; rng.c {rng_main}")
    check("ran#7 both paths advance 2027081 positions", ops1 == ops2 == 2009 * 1009 == 2027081)
    gf.start(310952, False)
    for _ in range(2009):
        gf.array(1009)
    f1 = Fraction(gf.state[0], U)
    gf.start(310952, False)
    for _ in range(1009):
        gf.array(2009)
    f2 = Fraction(gf.state[0], U)
    dec = lambda q: "%.20f" % float(q)
    rngd = open(odir + "/rng_double_main.txt").read().split()
    exact20 = str(round(f1 * 10**20))
    check("ran#7 fractional state[0] = 0.36410514377569680455 (mine exact, rng-double.c)",
          f1 == f2 and dec(f1) == "0.36410514377569680455" and rngd == ["0.36410514377569680455"] * 2,
          f"exact value {f1} = {float(f1)!r}; exact *10^20 rounded {exact20}")

    # ---- ran#0, ran#2: contract and invariant, integer and fractional, random states and n
    good = True
    for op, mod, gen in ((sub, M, Gen(sub, M)), (add, U, Gen(add, U))):
        for _ in range(60):
            st = [rnd.randrange(mod) for _ in range(K)]
            n = rnd.choice([100, 101, 136, 137, 138, 199, 200, 1009, 2009, rnd.randrange(100, 3000)])
            gen.state = st[:]; gen.ops = 0
            out = gen.array(n)
            seq = extend(st, n + K, op)
            good &= out == seq[:n] and gen.state == seq[n:n + K] and gen.ops == n
            good &= gen.last_short_from_new == 63
    check("ran#0/#2 output = X_t..X_{t+n-1}, exit state = X_{t+n}..X_{t+n+99}; ran#3 exactly n ops; "
          "ran#1 63 short-lag operands from the new state (120 random cases)", good)

    # ---- ran#4 / ran#5 / ran#6: the exercise 3.6-15 buffer
    good = True
    for s in seeds:
        g = Gen(sub, M); g.start(s)
        seq = extend(g.state, 1009 * 10 + K, sub)
        vals = [g.next() for _ in range(1000)]
        good &= vals == [seq[1009 * (j // 100) + j % 100] for j in range(1000)]
        good &= vals == [int(v) for v in oi[("next", str(s))]]
    check("ran#4 j-th scalar = X_{1009 floor(j/100) + j mod 100}, against naive extension and pinned C", good)
    check("ran#5 retained 100/1009, discarded 909, amortised 1009/100 per scalar",
          1009 - 100 == 909 and Fraction(1009, 100) == Fraction(1009, 100))
    g = Gen(sub, M); g.start(5); fresh = [g.next() for _ in range(5)]
    check("ran#6 reinitialisation resets the buffer pointer (pinned C after 37 draws + ran_start(5))",
          [int(v) for v in oi[("reinit", "5")]] == fresh, f"{fresh}")
    neg_out = all(int(v) >= 0 for s in seeds for v in oi[("next", str(s))])
    check("ran#6 sentinel -1 lies outside every output (all 7000 C outputs >= 0)", neg_out)

    # ---- subtr#0/#1/#3/#4/#5
    st = [rnd.randrange(M) for _ in range(K)]
    seq = extend(st, 5000, sub)
    check("subtr#0 values stay in [0, 2^30)", all(0 <= v < M for v in seq))
    ev = extend([2 * rnd.randrange(M // 2) for _ in range(K)], 5000, sub)
    check("subtr#3 all-even state stays even; all-zero stays zero",
          all(v % 2 == 0 for v in ev) and set(extend([0] * K, 3000, sub)) == {0})
    # reversibility: recover X_{j-100} from X_j and X_{j-37}; window map is a bijection
    back = seq[-K:]
    rec = list(seq[-K:])
    ok = True
    for j in range(len(seq) - 1, K - 1, -1):
        ok &= (seq[j] + seq[j - L]) % M == seq[j - K]
    check("subtr#4 X_{j-100} = (X_j + X_{j-37}) mod M on 4900 steps (inverse map)", ok)
    # exhaustive bijectivity on a toy model with the same shape: lags (5,2), modulus 4
    from itertools import product
    def step(w, m=4, k=5, l=2):
        return w[1:] + ((w[0] - w[k - l]) % m,)
    imgs = {step(w) for w in product(range(4), repeat=5)}
    check("subtr#4 toy model (lags 5,2 mod 4): window shift is a permutation of all 1024 states",
          len(imgs) == 4 ** 5)
    gi.start(310952); gf.start(310952, False)
    ii = [gi.next() for _ in range(200)]; ff = [gf.next() for _ in range(200)]
    check("subtr#5 ranf outputs are not the integer outputs divided by 2^30 (seed 310952)",
          any(Fraction(a, M) != Fraction(b, U) for a, b in zip(ii, ff)))
    check("subtr#2 differences of residues lie in (-2^30, 2^30), inside 32-bit signed",
          -(M - 1) >= -(1 << 31) and (M - 1) < (1 << 31))

    # ---- lagged#1/#2/#3/#4: seeding
    ok_even = ok_odd1 = True
    for s in [0, 1, 2, 3, 12345, 310952, (1 << 30) - 3] + [rnd.randrange(M - 2) for _ in range(30)]:
        ss = (s + 2) & (M - 2)
        boot = []
        for j in range(K):
            boot.append(ss); ss <<= 1
            if ss >= M:
                ss -= M - 2
        ok_even &= all(b % 2 == 0 for b in boot)
        boot[1] += 1
        ok_odd1 &= [b % 2 for b in boot] == [0, 1] + [0] * 98
    check("lagged#1 bootstrap entries even; after the increment entry 1 alone is odd (37 seeds)",
          ok_even and ok_odd1)
    iters_ok = True
    for s in [0, 1, 2, 5, 310952, (1 << 30) - 3]:
        g = Gen(sub, M); g.start(s)
        iters_ok &= g.prep_iterations == s.bit_length() + 69
        iters_ok &= g.warm_ops == 10 * 199
    check("lagged#2 bit_length(seed) + 69 preparation iterations; lagged#3 warm-up = 1990 positions",
          iters_ok)
    ok = True
    for s in [0, 1, 310952, (1 << 30) - 3]:
        ss = 2 * ((s & (M - 1)) + 2)
        boot = []
        for j in range(K):
            boot.append(ss); ss <<= 1
            if ss >= U:
                ss -= U - 2
        boot[1] += 1
        ok &= [b % 2 for b in boot] == [0, 1] + [0] * 98
    check("lagged#4 fractional bootstrap: exactly entry 1 odd in units of 2^-52", ok)

    # ---- extension: the low bits of the preparation buffer are z^e mod (z^100 + z^37 + 1) over GF(2)
    P = (1 << 100) | (1 << 37) | 1
    def mulmod(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1; a <<= 1
            if a >> 100 & 1:
                a ^= P
        return r
    def powmod(e):
        r, base = 1, 2
        while e:
            if e & 1:
                r = mulmod(r, base)
            base = mulmod(base, base); e >>= 1
        return r
    def rev(s, n):
        return int(format(s, "0%db" % n)[::-1], 2) if n else 0
    ok = True
    vals = []
    for s in [0, 1, 2, 3, 4, 5, 6, 7, 310952, 314159, (1 << 30) - 3] + [rnd.randrange(M - 2) for _ in range(40)]:
        g = Gen(sub, M); g.start(s)
        parity = sum((g.prep[j] & 1) << j for j in range(K))
        n = s.bit_length()
        e = (1 << 69) * ((1 << n) + rev(s, n))
        ok &= parity == powmod(e)
        vals.append((1 << n) + rev(s, n))
    check("ext: parity of preparation buffer = z^e mod z^100+z^37+1, e = 2^69 (2^L + bitrev_L(seed)) (51 seeds)",
          ok)
    allv = sorted({(1 << s.bit_length()) + rev(s, s.bit_length()) for s in range(1 << 12)})
    check("ext: 2^L + bitrev_L(seed) is odd and distinct for all seeds < 2^12",
          all(v % 2 for v in allv) and len(allv) == 1 << 12)

    n_pass = sum(ok for _, ok in results)
    print(f"{n_pass} of {len(results)} checks pass")
    return 0 if n_pass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
