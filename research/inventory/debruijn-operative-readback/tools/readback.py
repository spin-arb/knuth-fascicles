#!/usr/bin/env python3
"""Operative readback check for the de Bruijn neighbourhood of pf2a Section 7.2.1.1.

Executes the constructions as condensed in the inventory records (our own code, written from
the records' content entries, not transcribed from the source) and compares every result with a
value printed in pf2a (sources/registry.tsv:fasc2a.ps.gz). Each check prints PASS/FAIL with the
printed locator it is compared against. Pure standard library; no source text is read here.

Usage: python3 -I readback.py
"""
import itertools
import math

RESULTS = []


def check(name, at, ok, detail=""):
    RESULTS.append((name, at, ok))
    print(("PASS" if ok else "FAIL"), "|", name, "|", at, "|", detail)


def is_debruijn(seq, m, n):
    L = len(seq)
    if L != m ** n:
        return False
    seen = {tuple(seq[(i + j) % L] for j in range(n)) for i in range(L)}
    return len(seen) == m ** n


def is_prime_string(a):
    return len(a) > 0 and all(a < a[i:] for i in range(1, len(a)))


# ---- Algorithm F (preprimes in increasing order, with prime-prefix length j) ----
def alg_F(m, n):
    a = [-1] + [0] * n          # a[0] = -1 sentinel so the scan stops at j = 0
    j = 1
    while True:
        yield tuple(a[1:]), j
        j = n
        while a[j] == m - 1:
            j -= 1
        if j == 0:
            return
        a[j] += 1
        for k in range(j + 1, n + 1):
            a[k] = a[k - j]


def fkm_cycle(m, n):
    out = []
    for a, j in alg_F(m, n):
        if n % j == 0:
            out.extend(a[:j])
    return out


def mobius(k):
    r, p, kk = 1, 2, k
    while p * p <= kk:
        if kk % p == 0:
            kk //= p
            if kk % p == 0:
                return 0
            r = -r
        p += 1
    return -r if kk > 1 else r


def L(m, n):  # eq. (60)
    return sum(mobius(d) * m ** (n // d) for d in range(1, n + 1) if n % d == 0) // n


# ---- Duval factorization as Algorithm B steps B4-B5 (answer 106) applied repeatedly ----
def first_prime_factor_len(a):
    j, k = 1, 2
    n = len(a)
    while k <= n:
        if a[k - j - 1] > a[k - 1]:
            break
        if a[k - j - 1] < a[k - 1]:
            j = k
        k += 1
    # a[:k-1] is the (k-1)-extension of the prime a[:j]; that prime repeats floor((k-1)/j) times
    return j, (k - 1) // j


def factor(a):
    out = []
    while a:
        j, q = first_prime_factor_len(a)
        out.extend([a[:j]] * q)
        a = a[j * q:]
    return out


# ---- Algorithm B (answer 106): preprimes in decreasing order ----
def alg_B(m, n):
    a = [None] + [m - 1] * n + [-1]
    j = 1
    while True:
        yield tuple(a[1:n + 1]), j
        if a[j] == 0:
            return
        a[j] -= 1
        for k in range(j + 1, n + 1):
            a[k] = m - 1
        j, k = 1, 2
        while True:
            if a[k - j] > a[k]:
                break
            if a[k - j] < a[k]:
                j = k
            k += 1


# ---- Coroutines: Algorithms R and D as Python generators ----
def cyc(seq):
    while True:
        for d in seq:
            yield d


def alg_R(f, m, n, trace=None):
    x, t, y = 0, 0, 0
    state = "R1"
    while True:
        if state == "R1":
            yield x
            if trace is not None:
                trace.append(("x", x))
            if x != 0 and t >= n:
                state = "R3"
            else:
                state = "R2"
        if state == "R2":
            y = next(f)
            if trace is not None:
                trace.append(("y", y))
            state = "R3"
        if state == "R3":
            t = t + 1 if y == 1 else 0
            if trace is not None:
                trace.append(("t", t))
            if t == n and x != 0:
                state = "R2"
                continue
            x = (x + y) % m
            state = "R1"


def alg_D(f, f2, m, n, r):
    x = x2 = m
    t = t2 = 0
    y = y2 = None
    state = "D1"
    while True:
        if state == "D1":
            if t != n or x >= r:
                y = next(f)
            if x != y:
                x, t = y, 1
            else:
                t += 1
            state = "D3"
        if state == "D3":
            yield x
            state = "D4"
        if state == "D4":
            y2 = next(f2)
            if x2 != y2:
                x2, t2 = y2, 1
            else:
                t2 += 1
            if t2 == n and x2 < r and (t < n or x2 < x):
                state = "D4"
                continue
            if t2 == n and x2 < r and x2 == x:
                state = "D3"
                continue
            yield x2
            state = "D3" if (t2 == n and x2 < r) else "D1"


def take(g, k):
    return [next(g) for _ in range(k)]


# ---- Algorithm A (almost-linear bit shift, Case 1 / Case 2) ----
def alg_A(n, s, t=None):
    x = [1] + [0] * (n - 1)
    k, j = 0, s
    if t is not None:
        i, h = t, s + t
    r = 0
    out = []
    while True:
        out.append(tuple(x[(k - 1 - q) % n] for q in range(n)))
        if x[k] != 0:
            r = 0
        else:
            r += 1
            if r == n - 1:
                out.append(tuple([0] * n))
                return out
        k, j = (k - 1) % n, (j - 1) % n
        if t is not None:
            i, h = (i - 1) % n, (h - 1) % n
            x[k] ^= x[j] ^ x[i] ^ x[h]
        else:
            x[k] ^= x[j]


def digits(s):
    return [int(c) for c in s]


def main():
    # Definition P examples (pf2a p.25)
    check("01101 not prime, 01102 prime", "pf2a:p25", not is_prime_string("01101") and is_prime_string("01102"))
    # (59)/(60) against brute-force prime counts
    ok = all(sum(1 for w in itertools.product(range(m), repeat=n) if is_prime_string(w)) == L(m, n)
             for m in range(2, 5) for n in range(1, 8 if m == 2 else 6))
    check("L_m(n) by (60) equals brute-force prime count", "pf2a:p26 eq.(60)", ok)
    ok = all(sum(d * L(m, d) for d in range(1, n + 1) if n % d == 0) == m ** n for m in range(2, 6) for n in range(1, 9))
    check("sum_{d|n} d L_m(d) = m^n", "pf2a:p26 eq.(59)", ok)
    # Algorithm F on m=3,n=4: 32 preprimes (61), and visited strings are exactly the preprimes
    vis = list(alg_F(3, 4))
    check("Algorithm F visits 32 ternary preprimes for n=4", "pf2a:p27 (61)", len(vis) == 32, str(len(vis)))
    pre = {w for w in itertools.product(range(3), repeat=4)
           if any(is_prime_string(w[:k]) and all(w[i] == w[i % k] for i in range(4)) for k in range(1, 5))}
    check("visited set = n-extensions of primes of length <= n (Theorem Q), increasing", "pf2a:p26-27 Thm Q",
          [v for v, _ in vis] == sorted(pre) and all(is_prime_string(v[:j]) for v, j in vis))
    marked = "".join("".join(map(str, v[:j])) + "^" + "".join(map(str, v[j:])) for v, j in vis[:6])
    check("first visits of (61) with prime prefix marks", "pf2a:p27 (61)",
          marked == "0^0000001^0002^001^00011^0012^", marked + " (61) is printed column-major: column 1 = 0^000, 0001^, 0002^, 001^0")
    # (62): the 81-digit cycle
    c62 = "0 0001 0002 0011 0012 0021 0022 01 0102 0111 0112 0121 0122 02 0211 0212 0221 0222 1 1112 1122 12 1222 2".replace(" ", "")
    got = fkm_cycle(3, 4)
    check("primes with length | n concatenated = (62)", "pf2a:p27 (62)", got == digits(c62))
    check("(62) is a ternary de Bruijn cycle of order 4", "pf2a:p27; ex.108", is_debruijn(got, 3, 4))
    ok = all(is_debruijn(fkm_cycle(m, n), m, n) for m in range(2, 6) for n in range(1, 7) if m ** n <= 20000)
    check("FKM concatenation is de Bruijn for m=2..5, n=1..6", "ex.108 (pf2a:p38)", ok)
    martin = "".join(str(2 - d) for d in got)
    check("Martin's cycle = 2 - (62) digitwise, starts 2222122202211, ends 10000", "pf2a:p27",
          martin.startswith("2222122202211") and martin.endswith("10000"))
    # (53) and (54)
    s53 = "00000100011001010011101011011111"
    check("(53) is a binary de Bruijn cycle of order 5", "pf2a:p22 (53)", is_debruijn(digits(s53), 2, 5))
    check("(53) equals FKM cycle for m=2,n=5", "pf2a:p22 (53) vs p27", fkm_cycle(2, 5) == digits(s53))
    def seq54(m):
        out = [0]
        for k in range(1, m):
            for j in range(k):
                out += [j, k]
            out.append(k)
        return out  # (54) read as 0 | 01 1 | 02 12 2 | 03 13 23 3 | ...
    ok = "".join(map(str, seq54(5))) == "0011021220313233041424344" and all(is_debruijn(seq54(m), m, 2) for m in range(2, 12))
    check("(54) first m^2 digits are de Bruijn for n=2", "pf2a:p22 (54)", ok)
    # Algorithm R: m=3, n=2 from (57)
    trace = []
    xs = take(alg_R(cyc(digits("001102122")), 3, 2, trace), 27)
    check("Algorithm R output x on (57)", "pf2a:p24", "".join(map(str, xs)) == "000110102220120020211122121", "".join(map(str, xs)))
    check("Algorithm R 27-cycle is de Bruijn (m=3,n=3)", "pf2a:p24; ex.93", is_debruijn(xs, 3, 3))
    ok = True
    for m in range(2, 7):
        for base_n in (2, 3):
            base = fkm_cycle(m, base_n)
            out = take(alg_R(cyc(base), m, base_n), m ** (base_n + 1))
            ok &= is_debruijn(out, m, base_n + 1)
    check("Algorithm R lifts FKM base cycles (n=2,3; m=2..6)", "ex.93 (pf2a:p37, ans p58)", ok)
    ok_n1 = {m: is_debruijn(take(alg_R(cyc(list(range(m))), m, 1), m * m), m, 2) for m in range(2, 11)}
    check("Algorithm R with n=1 valid iff m mod 4 != 2", "ans.93 (pf2a:p58)",
          all(ok_n1[m] == (m % 4 != 2) for m in ok_n1), str(ok_n1))
    # Algorithm D: (57) twice, r=1 -> 81-cycle starting 00001011012 and ending 2222
    ds = take(alg_D(cyc(digits("001102122")), cyc(digits("001102122")), 3, 2, 1), 81)
    s = "".join(map(str, ds))
    check("Algorithm D 81-cycle prefix/suffix", "pf2a:p25", s.startswith("00001011012") and s.endswith("2222"), s[:12] + "..." + s[-6:])
    check("Algorithm D 81-cycle is de Bruijn (m=3,n=4)", "pf2a:p25; ex.95", is_debruijn(ds, 3, 4))
    d94 = take(alg_D(cyc([0, 1, 2, 3, 4]), cyc([0, 1, 2, 3, 4]), 5, 1, 3), 25)
    check("exercise 94: D with m=5,n=1,r=3", "ans.94 (pf2a:p58)", "".join(map(str, d94)) == "0010203041121314223243344")
    # R&D family for m = 2 (exercise 97(a)); r = 2 for even m (p.24)
    f2 = digits("0011")
    def gen(n):
        if n == 2:
            return cyc(f2)
        if n % 2 == 1:
            return alg_R(gen(n - 1), 2, n - 1)
        return alg_D(gen(n // 2), gen(n // 2), 2, n // 2, 2)
    want = {3: "00011101", 4: "0000101001111011", 5: "00000110001011011111001110101001"}
    ok = all("".join(map(str, take(gen(n), 2 ** n))) == want[n] for n in want)
    check("R&D binary cycles n=3,4,5", "ans.97(a) (pf2a:p59)", ok)
    ok = all(is_debruijn(take(gen(n), 2 ** n), 2, n) for n in range(2, 15))
    check("R&D binary family de Bruijn for n=2..14", "pf2a:p25; ex.96", ok)
    # Algorithm A, Table 1 Case 1 and Case 2 entries visit all 2^n vectors
    table1 = {3: (1,), 4: (1,), 5: (2,), 6: (1,), 7: (1,), 8: (1, 5), 9: (4,), 10: (3,), 11: (2,), 12: (3, 4),
              13: (1, 3), 14: (1, 11), 15: (1,), 16: (2, 3), 17: (3,), 18: (7,)}
    ok = True
    for n, st in table1.items():
        vs = alg_A(n, *st)
        ok &= len(vs) == 2 ** n and len(set(vs)) == 2 ** n
    check("Algorithm A with Table 1 parameters, n=3..18", "pf2a:p23 Table 1", ok)
    # err4f2.textxt:27: Table 1's n = 22 entry should read 1 only, not 1, 7 as printed in pf2a
    v1 = alg_A(22, 1)
    v17 = alg_A(22, 1, 7)
    check("n=22: s=1 (Case 1) visits all 2^22 vectors", "pf2a:p23 Table 1; err4f2.textxt:27",
          len(v1) == 2 ** 22 and len(set(v1)) == 2 ** 22, str(len(v1)))
    check("n=22: printed (s,t)=(1,7) (Case 2) fails to visit all 2^22 vectors", "err4f2.textxt:27",
          not (len(v17) == 2 ** 22 and len(set(v17)) == 2 ** 22), "period-limited run length %d" % len(v17))
    # (55)/(56): almost-linear recurrence for prime m; count valid coefficient vectors vs phi(m^n-1)/n
    def phi(k):
        return sum(1 for i in range(1, k + 1) if math.gcd(i, k) == 1)
    def seq55(m, n, c):
        w = [0] * n
        out = []
        for _ in range(m ** n):
            out.append(w[0])
            if all(v == 0 for v in w):
                nd = c[0]
            elif w[0] == 1 and all(v == 0 for v in w[1:]):
                nd = 0
            else:
                nd = sum(ci * xi for ci, xi in zip(c, w)) % m
            w = w[1:] + [nd]
        return out
    ok, detail = True, []
    for m, n in ((2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (3, 4), (5, 2), (5, 3), (7, 2)):
        good = sum(1 for c in itertools.product(range(m), repeat=n) if is_debruijn(seq55(m, n, list(c)), m, n))
        detail.append("m=%d n=%d: %d vs %d" % (m, n, good, phi(m ** n - 1) // n))
        ok &= good == phi(m ** n - 1) // n
    check("(55) gives de Bruijn cycles for exactly phi(m^n-1)/n coefficient vectors", "pf2a:p23 eqs.(55),(56)", ok, "; ".join(detail))
    # Duval factorization (answer 106 B4-B5) and exercise 101(e)
    pi = "3141592653589793238462643383279502884197"
    fs = ["".join(map(str, p)) for p in factor(tuple(int(c) for c in pi))]
    check("101(e): prime factors of the pi digits", "ans.101(e) (pf2a:p61)",
          fs == ["3", "1415926535897932384626433832795", "02884197"], " | ".join(fs))
    ok = True
    for w in itertools.product(range(3), repeat=7):
        fs = factor(w)
        ok &= all(is_prime_string(p) for p in fs) and all(fs[i] >= fs[i + 1] for i in range(len(fs) - 1)) \
            and tuple(itertools.chain(*fs)) == w
    check("factorization into nonincreasing primes, all ternary 7-strings", "ex.101(b,c)", ok)
    # Algorithm B is Algorithm F reversed
    ok = all(list(alg_B(m, n)) == list(alg_F(m, n))[::-1] for m in range(2, 5) for n in range(1, 7))
    check("Algorithm B (answer 106) visits F's (string, j) in reverse", "ans.106 (pf2a:p62)", ok)
    # exercise 108(d): locations of six 6-digit strings, m = 10, n = 6
    c = fkm_cycle(10, 6)
    primes = [a[:j] for a, j in alg_F(10, 6) if 6 % j == 0]
    pos, off = {}, 0
    for p in primes:
        pos[off] = p
        off += len(p)
    s = "".join(map(str, c))
    s2 = s + s[:6]
    claims = {"899135": "135899135914", "997879": "787899787979", "913131": "12999913131314",
              "090909": "09090911", "909090": "0899990909091" "1", "911911": "118999119119122"}
    ok = True
    for w, ctx in claims.items():
        ok &= w in ctx and ctx in s2 and w in s2
    check("108(d) occurrences lie within the stated consecutive primes", "ans.108(d) (pf2a:p62)", ok)
    check("FKM decimal cycle n=6 is de Bruijn", "ex.108", is_debruijn(c, 10, 6))
    # (59)-length check of the cycle for 2.3.4.2-23 count formula (only the count is stated)
    n_fail = sum(1 for r in RESULTS if not r[2])
    print("\n%d checks, %d failed" % (len(RESULTS), n_fail))


if __name__ == "__main__":
    main()
