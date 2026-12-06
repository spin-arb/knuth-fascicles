#!/usr/bin/env python3
"""Executable readback of the broadword repertoire of pre-fascicle 1a (Section 7.1.3, rev. 6, 2008).

Every formula is restated from the source in our own notation (sources/registry.tsv:fasc1a.ps.gz;
printed page and equation/answer number on each check) and executed at the stated width. Values
computed here that the source does not print are labelled 'derived' in the check name.

Usage: python3 broadword.py [--quick]     (prints PASS/FAIL lines and a summary; exit 1 on failure)
"""
import importlib.util
import itertools
import os
import random
import sys

QUICK = "--quick" in sys.argv
RESULTS = []
RNG = random.Random(20261206)
W = 64
M64 = (1 << W) - 1


def check(name, at, ok, detail=""):
    RESULTS.append((name, at, bool(ok)))
    print(("PASS" if ok else "FAIL"), "|", name, "|", at, "|", detail)


# ---------------------------------------------------------------- reference functions (definitions)
def rho_ref(x):            # p.8: number of trailing zeros, x != 0
    return (x & -x).bit_length() - 1


def lam_ref(x):            # p.10, (54): floor(lg x), x > 0
    return x.bit_length() - 1


def nu_ref(x):             # p.11, (59)
    return bin(x).count("1")


def mu(d, k):              # p.9, (48): mu_{d,k} = (2^(2^d) - 1)/(2^(2^k) + 1), 0 <= k < d
    return ((1 << (1 << d)) - 1) // ((1 << (1 << k)) + 1)


def words(n_random, width=W):
    """Edge cases plus seeded random words of the given width (various densities)."""
    m = (1 << width) - 1
    out = [1, 2, 3, m, m >> 1, 1 << (width - 1), (1 << (width - 1)) + 1]
    out += [1 << k for k in range(width)] + [(1 << k) - 1 for k in range(1, width + 1)]
    for _ in range(n_random):
        r = RNG.getrandbits(width)
        s = RNG.randrange(4)
        if s == 1:
            r &= RNG.getrandbits(width) & RNG.getrandbits(width)     # sparse
        elif s == 2:
            r |= RNG.getrandbits(width) | RNG.getrandbits(width)     # dense
        elif s == 3:
            r >>= RNG.randrange(width)                               # short
        out.append(r & m)
    return [x for x in out if x]


NR = 2000 if QUICK else 20000

# ---------------------------------------------------------------- rho: (49)/(50), (51), answer 30
def rho_masks(x, d=6):     # p.9 after (49): y = x & -x; rho += 2^k if y & mu_{d,k} = 0
    y = x & -x & ((1 << (1 << d)) - 1)
    r = 0
    for k in range(d):
        if y & mu(d, k) == 0:
            r += 1 << k
    return r


def rho_mmix50(x, fix=None):
    """(50) as straight-line code on 64-bit registers; fix='csz' or 'nibble' applies answer 30."""
    m = [0x5555555555555555, 0x3333333333333333, 0x0F0F0F0F0F0F0F0F,
         0x00FF00FF00FF00FF, 0x0000FFFF0000FFFF, 0x00000000FFFFFFFF]
    y = (-x) & M64
    y &= x
    q = y & m[5]
    rho = 32 if q == 0 else 0            # ZSZ rho,q,32
    # answer 30 replaces only the LAST TWO lines of (50) (the mu_1 and mu_0 steps)
    steps = [(4, 16), (3, 8), (2, 4)] + ([] if fix == "nibble" else [(1, 2), (0, 1)])
    for k, inc in steps:
        q = y & m[k]
        t = rho + inc
        if q == 0:                       # CSZ rho,q,t
            rho = t
    if fix == "nibble":                  # answer 30: SRU t,y,rho; SLU t,t,2; SRU t,#300020104,t; AND t,t,#f
        t = (y >> rho) & M64
        t = (t << 2) & M64
        t = (0x300020104 >> t) if t < 64 else 0
        t &= 0xF
        rho += t
    if fix == "csz" and x == 0:          # answer 30: append CSZ rho,x,64
        rho = 64
    return rho


def rho_mmix51(x, rhotab):
    """(50) with its last three lines replaced by (51): SRU y,y,rho; LDB t,rhotab,y; ADD rho,rho,t."""
    m = [0x5555555555555555, 0x3333333333333333, 0x0F0F0F0F0F0F0F0F,
         0x00FF00FF00FF00FF, 0x0000FFFF0000FFFF, 0x00000000FFFFFFFF]
    y = x & ((-x) & M64)
    rho = 32 if (y & m[5]) == 0 else 0
    for k, inc in [(4, 16), (3, 8)]:
        if (y & m[k]) == 0:
            rho += inc
    y >>= rho
    return rho + rhotab[y]


MARTIN = 0x03F79D71B4CA8B09               # p.10
DECODE53 = [0, 1, 56, 2, 57, 49, 28, 3, 61, 58, 42, 50, 38, 29, 17, 4,
            62, 47, 59, 36, 45, 43, 51, 22, 53, 39, 33, 30, 24, 18, 12, 5,
            63, 55, 48, 27, 60, 41, 37, 16, 46, 35, 44, 21, 52, 32, 23, 11,
            54, 26, 40, 15, 34, 20, 31, 10, 25, 14, 19, 9, 13, 8, 7, 6]   # p.10, (53), read off the page


def debruijn_windows(a, d):
    """The 2^d windows of (52) for a 2^d-bit multiplier: ((a * 2^k) mod 2^(2^d)) >> (2^d - d)."""
    w = 1 << d
    return [((a << k) & ((1 << w) - 1)) >> (w - d) for k in range(w)]


def decode_table(a, d):
    tab = [None] * (1 << d)
    for k, v in enumerate(debruijn_windows(a, d)):
        tab[v] = k
    return tab


def rho_debruijn(x, a=MARTIN, tab=DECODE53):     # (52)
    y = x & -x
    return tab[((a * y) & M64) >> 58]


# ---------------------------------------------------------------- lambda: (56), answer 107, (57), (58)
def lam_mmix56(x, memless=False):
    """(56) on 64 bits; memless=True replaces its last line by answer 107's table-in-a-register line."""
    y = x >> 32
    lam = 32 if y != 0 else 0                       # SRU y,x,32; ZSNZ lam,y,32
    for inc in (16, 8):
        t = lam + inc
        y = x >> t
        if y != 0:                                  # CSNZ lam,y,t
            lam = t
    if not memless:
        y = x >> lam
        return lam + lam_ref(y)                     # LDB t,lamtab,y with lamtab[y] = lambda y
    t = lam + 4                                     # answer 107: ADD t,lam,4; SRU y,x,t; CSNZ lam,y,t
    y = x >> t
    if y != 0:
        lam = t
    y = x >> lam                                    # SRU y,x,lam  (now 1 <= y < 16)
    t = (y << 1) & M64                              # SLU t,y,1
    t = 0xFFFFAA50 >> t                             # SRU t,[#ffffaa50],t
    t &= 3
    return lam + t


def smear_leftmost(x, d=6):                        # (57)
    y = x
    for k in range(d):
        y |= y >> (1 << k)
    return y ^ (y >> 1)


def lynch(x, y):                                   # (58): lambda x = lambda y iff x ^ y <= x & y
    return (x ^ y) <= (x & y)


# ---------------------------------------------------------------- nu: (61), (62), (63)
def nu_gillies_miller(x):                          # (62)
    m0, m1, m2 = mu(6, 0), mu(6, 1), mu(6, 2)
    y = x - ((x >> 1) & m0)
    y = (y & m1) + ((y >> 2) & m1)
    y = (y + (y >> 4)) & m2
    a = 0x0101010101010101
    return ((a * y) & M64) >> 56


def nu_wegner(x):                                  # (63)
    n, y = 0, x
    while y:
        n += 1
        y &= y - 1
    return n


def zeros_dense(x, width=W):                       # p.12: y <- y | (y+1) counts zeros
    m = (1 << width) - 1
    n, y = 0, x
    while y != m:
        n += 1
        y = (y | (y + 1)) & m
    return n


# ---------------------------------------------------------------- bytes: (90)-(94), answer 94
H8 = 0x8080808080808080
L8 = 0x0101010101010101


def byte(x, j):
    return (x >> (8 * j)) & 0xFF


def t90(x, l=L8):
    return H8 & ((x - l) & M64) & (~x & M64)


def t91(x, l=L8):
    return H8 & ~(x | (((x | H8) - l) & M64)) & M64


def t92(x, y, star=0x2A2A2A2A2A2A2A2A):
    u = x ^ y
    t = H8 & (u | (((u | H8) - L8) & M64))
    m = ((t << 1) - (t >> 7)) & M64
    return x ^ ((x ^ star) & m)


def median(a, b, c):
    return (a & b) | (a & c) | (b & c)


def t93(x, y):
    z = ((x | H8) - (y & ~H8)) & M64
    return H8 & ~median(x, ~y & M64, z) & M64


A94 = ((1 << 56) - 1) // ((1 << 7) - 1)


# ---------------------------------------------------------------- fragmented fields: (84)-(86), answer 79
def succ84(x, chi):
    return (x - chi) & chi


def pred79(x, chi):
    return (x - 1) & chi


def succ85(x, a, b, width):
    return (((x - (a + b)) & a) + b) & ((1 << width) - 1)


def pred79b(x, a, b, width):
    return (((x - b - 1) & a) + b) & ((1 << width) - 1)


def scatter(y, chi):          # place the low bits of y at the 1-positions of chi
    out, i = 0, 0
    for p in range(chi.bit_length()):
        if chi >> p & 1:
            out |= ((y >> i) & 1) << p
            i += 1
    return out


def sum86(z, z2, chi, width):
    m = (1 << width) - 1
    return ((z & chi) + (z2 | (~chi & m))) & chi


# ---------------------------------------------------------------- Fredman-Willard (95), answer 106
def fredman_willard(x, g, pow2=False):
    n = g * g
    N = (1 << n) - 1
    l = N // ((1 << g) - 1)
    h = l << (g - 1)
    a = ((1 << (n - g)) - 1) // ((1 << (g - 1)) - 1)
    b = ((1 << (n + g)) - 1) // ((1 << (g + 1)) - 1)
    t1 = h & (x | (((x | h) - l) & N))
    y = (((a * t1) & N) >> (n - g)) * l & N
    t2 = h & (y | (((y | h) - b) & N))
    m = (((t2 + t2) if pow2 else (t2 << 1)) - (t2 >> (g - 1))) & N
    m ^= m >> g
    z = (((l * (x & m)) & N) >> (n - g)) * l & N
    t3 = h & (z | (((z | h) - b) & N))
    if pow2:   # answer 106: w <- (((a*(t3 ^ (t3 >> g))) mod 2^n) >> (n-g)) * l; then w & m = 2^lambda
        w = (((a * (t3 ^ (t3 >> g))) & N) >> (n - g)) * l & N
        return w & m
    lg_g = g.bit_length() - 1
    return ((l * ((t2 >> (2 * g - lg_g - 1)) + (t3 >> (2 * g - 1)))) & N) >> (n - g)


# ---------------------------------------------------------------- Brodal's Algorithm B (p.22)
def alg_B(x, d):
    n = d << d
    N = (1 << n) - 1
    f = 1 << d                                   # field width 2^d
    lam = 0
    lgn = (n - 1).bit_length()                   # ceil(lg n)
    for k in range(lgn - 1, d - 1, -1):          # B1
        if x >= (1 << (1 << k)):
            lam += 1 << k
            x >>= 1 << k
    lgd = (d - 1).bit_length()                   # ceil(lg d)
    for k in range(lgd):                         # B2
        x = (x | (x << (1 << (d + k)))) & N
    M = 0
    for j in range(d):                           # (mu_{d,d-1} ... mu_{d,0}) in 2^d-bit fields
        M |= mu(d, j) << (j * f)
    y = x & ~M & N                               # B3
    h = 0
    for j in range(d):
        h |= 1 << (j * f + f - 1)
    t = h & (y | (((y | h) - (x ^ y)) & N))      # B4
    for k in range(lgd):                         # B5
        t = (t + (t << ((1 << (d + k)) - (1 << k)))) & N
    return lam + (t >> (n - d))                  # B6


# ---------------------------------------------------------------- Algorithm K (answer 110)
def alg_K(x, e):
    n = 1 << (1 << e)
    N = (1 << n) - 1
    d = (1 << e) - e
    s = 1 << d

    def mu_inf(j):                               # mu_j truncated to n bits
        return N // ((1 << (1 << j)) + 1)
    y = x & (s - 1)                              # K1
    for j in range(e - 1, -1, -1):
        t = y & ~mu_inf(j) & N
        y = y ^ t ^ ((t << ((1 << j) * (s - 1))) & N)
    y = ((y << s) - y) & N
    A = 0                                        # K2
    for j in range(1 << e):
        aj = mu(d, j) if j < d else (1 << s) - 1
        A |= aj << (j * s)
    y ^= A
    for j in range(e - 1, -1, -1):               # K3
        y &= y >> ((1 << j) * s)
    for j in range(e):                           # K4
        y = (y | (y << ((1 << j) * s))) & N
    for j in range(d, 1 << e):
        y &= (mu_inf(j) ^ (-((x >> j) & 1))) & N
    return y


# ---------------------------------------------------------------- de Bruijn multipliers (derived)
def count_multipliers_bruteforce(d):
    w = 1 << d
    return sum(1 for a in range(1 << w) if len(set(debruijn_windows(a, d))) == w)


def count_multipliers_dfs(d):
    """Count 2^d-bit a whose (52)-windows are distinct: a followed by d-1 zeros is a linear
    de Bruijn string of order d.  DFS over the string from its leading bits."""
    w = 1 << d
    total = w + d - 1
    mask = (1 << d) - 1
    count = 0
    sys.setrecursionlimit(10000)

    def rec(pos, cur, used):
        nonlocal count
        if pos == total:
            count += 1
            return
        forced = pos >= w                       # the trailing d-1 positions are the shifted-in zeros
        for bit in ((0,) if forced else (0, 1)):
            c = ((cur << 1) | bit)
            if pos >= d - 1:
                win = c & mask
                if used >> win & 1:
                    continue
                rec(pos + 1, c & mask, used | (1 << win))
            else:
                rec(pos + 1, c, used)
    rec(0, 0, 0)
    return count


def load_fkm():
    here = os.path.dirname(os.path.abspath(__file__))
    p = os.path.join(here, "..", "..", "debruijn-operative-readback", "tools", "readback.py")
    spec = importlib.util.spec_from_file_location("dbr", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.fkm_cycle


def prefer_one(d):
    """Martin's (1934) greedy rule: start with d zeros, append 1 when the new window is unused."""
    seq = [0] * d
    seen = {tuple(seq)}
    while True:
        for bit in (1, 0):
            win = tuple(seq[-(d - 1):] + [bit]) if d > 1 else (bit,)
            if win not in seen:
                seen.add(win)
                seq.append(bit)
                break
        else:
            return seq


def bits_to_int(bs):
    v = 0
    for b in bs:
        v = (v << 1) | b
    return v


def main():
    # ---- definitions and identities (44), (45), (54), (60), (61)
    xs = words(NR)
    check("rho(x - y) = rho(x ^ y) (45)", "p.8 (45)",
          all(rho_ref((x - y) & M64) == rho_ref(x ^ y) for x, y in zip(xs, xs[1:]) if x != y))
    check("rho x = 1 + nu(x-1) - nu x (61)", "p.11 (61)", all(rho_ref(x) == 1 + nu_ref(x - 1) - nu_ref(x) for x in xs))
    check("sum_{k<=n} rho k = n - nu n (61), n <= 5000", "p.11 (61)",
          all(sum(rho_ref(k) for k in range(1, n + 1)) == n - nu_ref(n) for n in range(1, 5001)))
    # ---- rho by masks (49)/(50) and answer 30
    check("rho by magic masks (49) = rho", "p.9 (49)", all(rho_masks(x) == rho_ref(x) for x in xs))
    check("(49) gives 2^d - 1 = 63 at x = 0 (anomaly stated)", "p.9", rho_masks(0) == 63)
    check("MMIX (50) = rho on nonzero words", "p.9 (50)", all(rho_mmix50(x) == rho_ref(x) for x in xs))
    check("MMIX (50) gives 63 at x = 0", "p.9 (50)", rho_mmix50(0) == 63)
    check("answer 30 fix 1: CSZ rho,x,64 makes rho 0 = 64", "p.77 ans 30", rho_mmix50(0, "csz") == 64 and all(rho_mmix50(x, "csz") == rho_ref(x) for x in xs[:500]))
    nib = [rho_mmix50(x, "nibble") for x in [0] + xs]
    check("answer 30 fix 2: nibble table #300020104 = rho, and rho 0 = 64", "p.77 ans 30",
          nib[0] == 64 and all(v == rho_ref(x) for v, x in zip(nib[1:], xs)), "x=0 -> %d" % nib[0])
    rt = [0] * 129
    for k in range(8):
        rt[1 << k] = k
    check("(51) with a 129-byte rhotab, 8 entries used, = rho", "p.9 (51)", all(rho_mmix51(x, rt) == rho_ref(x) for x in xs))
    rt0 = list(rt)
    rt0[0] = 8
    check("answer 30: rhotab[0] = 8 makes (51) give 64 at x = 0", "p.77 ans 30", rho_mmix51(0, rt0) == 64)
    # ---- de Bruijn multiplication (52)/(53)
    wins = debruijn_windows(MARTIN, 6)
    check("Martin's #03f79d71b4ca8b09 has 64 distinct windows (52)", "p.10", len(set(wins)) == 64)
    check("decode table derived from Martin's constant equals printed (53)", "p.10 (53)", decode_table(MARTIN, 6) == DECODE53)
    check("(52)+(53) = rho on all 64 powers of 2 and random words", "p.10 (52)",
          all(rho_debruijn(x) == rho_ref(x) for x in xs + [1 << k for k in range(64)]))
    check("(52) at x = 0 gives decode[0] = 0 (anomaly; derived)", "p.10", rho_debruijn(0) == 0)
    pone = prefer_one(6)
    tb = [int(c) for c in format(MARTIN, "064b")]
    first_diff = next(i for i in range(64) if pone[i] != tb[i])
    check("prefer-one (Martin 1934 greedy) order-6 sequence is itself a valid (52) multiplier (derived)", "derived",
          len(set(debruijn_windows(bits_to_int(pone[:64]), 6))) == 64 and pone[64:] == [0] * 5,
          "#%016x" % bits_to_int(pone[:64]))
    check("FINDING (derived): the printed 'Martin's constant' is NOT the prefer-one sequence; they agree on the "
          "leading 47 bits only", "p.10", first_diff == 47, "first difference at bit index %d from the left" % first_diff)
    fkm = load_fkm()(2, 6)
    cyc = {"FKM (Alg. F)": fkm, "complement": [1 - b for b in fkm], "reversal": fkm[::-1],
           "complemented reversal": [1 - b for b in fkm[::-1]], "prefer-one": pone[:64]}
    hits = [k for k, c in cyc.items() if any(c[i:] + c[:i] == tb for i in range(64))]
    check("derived: Martin's cycle is no rotation of the FKM cycle (7.2.1.1 Alg. F), its complement, reversal "
          "or complemented reversal, nor of the prefer-one cycle", "7.2.1.1 Alg. F via debruijn-operative-readback",
          hits == [], "matches: %s" % hits)
    # count of valid multipliers
    for d in (2, 3, 4):
        bf = count_multipliers_bruteforce(d)
        df = count_multipliers_dfs(d)
        check("derived: #multipliers for 2^%d-bit (52) = 2^(2^(d-1)-d+1) = %d" % (d, 1 << ((1 << (d - 1)) - d + 1)),
              "derived", bf == df == 1 << ((1 << (d - 1)) - d + 1), "bruteforce %d, dfs %d" % (bf, df))
    if not QUICK:
        d = 5
        df = count_multipliers_dfs(d)
        check("derived: #multipliers for 32-bit (52) = 2^12", "derived", df == 1 << 12, "dfs %d" % df)
    # half of the multipliers have top d bits 0 (a starts with 0^d) and half start with 0^(d-1)1 (derived)
    for d in (3, 4):
        w = 1 << d
        good = [a for a in range(1 << w) if len(set(debruijn_windows(a, d))) == w]
        top0 = sum(1 for a in good if a >> (w - d) == 0)
        top1 = sum(1 for a in good if a >> (w - d) == 1)
        check("derived: d=%d multipliers split evenly: leading window 0 vs 1" % d, "derived",
              top0 == top1 == len(good) // 2, "%d/%d of %d" % (top0, top1, len(good)))
    # ---- lambda
    check("(56) binary reduction + 256-entry table = lambda", "p.10 (56)", all(lam_mmix56(x) == lam_ref(x) for x in xs))
    check("answer 107 mem-less last line (#ffffaa50) = lambda", "p.88 ans 107", all(lam_mmix56(x, True) == lam_ref(x) for x in xs))
    check("(57) smearing isolates the leftmost 1", "p.11 (57)", all(smear_leftmost(x) == 1 << lam_ref(x) for x in xs))
    ok = all(lynch(x, y) == (lam_ref(x) == lam_ref(y)) for x in range(1, 1 << 10) for y in range(1, 1 << 10))
    check("Lynch (58) exhaustive on 10-bit pairs", "p.11 (58)", ok)
    check("Lynch (58) on random 64-bit pairs incl. equal-lambda pairs", "p.11 (58)",
          all(lynch(x, y) == (lam_ref(x) == lam_ref(y)) for x, y in zip(xs, xs[1:])) and
          all(lynch(x, x ^ (RNG.getrandbits(64) & ((1 << lam_ref(x)) - 1))) for x in xs))
    check("Lynch (58) at x = y = 0 holds (0 <= 0) though lambda 0 undefined (derived)", "derived", lynch(0, 0))
    # ---- nu
    check("Gillies-Miller (62) = nu", "p.11 (62)", all(nu_gillies_miller(x) == nu_ref(x) for x in xs + [0, M64]))
    check("Wegner (63) = nu", "p.12 (63)", all(nu_wegner(x) == nu_ref(x) for x in xs))
    check("dense loop y|(y+1) counts zeros", "p.12", all(zeros_dense(x) == 64 - nu_ref(x) for x in xs[:3000]))
    # ---- bytes
    bx = []
    for _ in range(NR):
        v = 0
        for j in range(8):
            v |= (RNG.choice([0, 0, 1, 0x7F, 0x80, 0x81, 0xFF, RNG.randrange(256)])) << (8 * j)
        bx.append(v)
    check("(90) zero iff no zero byte", "p.20 (90)", all((t90(x) == 0) == all(byte(x, j) for j in range(8)) for x in bx))
    ok = True
    for x in bx:
        t = t90(x)
        if t:
            j0 = min(j for j in range(8) if byte(x, j) == 0)
            ok &= rho_ref(t) == 8 * j0 + 7
    check("(90) rho t = 8j+7 at the rightmost zero byte", "p.20", ok)
    check("(91) t_j = 128[x_j = 0] exactly", "p.20 (91)",
          all(all(byte(t91(x), j) == 128 * (byte(x, j) == 0) for j in range(8)) for x in bx))
    # answer 94, first paragraph (l = #0101...01): t_j != 0 iff (x_j..x_0) < (1..1)_256
    ok = all(all((byte(t90(x), j) != 0) == ((x & ((1 << (8 * j + 8)) - 1)) < (L8 & ((1 << (8 * j + 8)) - 1)))
                 for j in range(8)) for x in bx)
    ok &= all(all((byte(t90(x, 0x0101), j) != 0) == ((x & ((1 << (8 * j + 8)) - 1)) < (0x0101 & ((1 << (8 * j + 8)) - 1)))
                  for j in range(2)) for x in range(1 << 16))
    check("answer 94 para 1: t_j != 0 iff (x_j..x_0)_256 < (1..1)_256 (2-byte exhaustive + 8-byte random)", "p.86 ans 94", ok)
    # answer 94, second paragraph ('l allowed to have any value'): per byte, t_j depends only on (x_j, l_j, b_j)
    # with b_j = [(x_{j-1}..x_0) < (l_{j-1}..l_0)]; enumerate all 256*256*2 cases
    printed_bad, corrected_bad, bad_by_l = 0, 0, {}
    for xj in range(256):
        for lj in range(256):
            for bj in (0, 1):
                v = (xj - lj - bj) % 256
                tj = 0x80 & v & (~xj & 0xFF)
                printed = (xj < lj + bj) and xj < 128          # (x_j..x_0) < (l_j..l_0)  <=>  x_j < l_j + b_j
                corrected = xj < 128 and xj < lj + bj <= xj + 128
                if (tj != 0) != printed:
                    printed_bad += 1
                    bad_by_l[lj] = bad_by_l.get(lj, 0) + 1
                corrected_bad += (tj != 0) != corrected
    check("FINDING (derived): answer 94's general-l statement fails; all failures have l_j >= 128", "p.86 ans 94",
          printed_bad > 0 and min(bad_by_l) == 128 and bad_by_l[128] == 1,
          "%d of 131072 (x_j,l_j,b_j) cases disagree; l_j=128 only at x_j=0,b_j=1" % printed_bad)
    check("derived: corrected per-byte rule t_j != 0 iff x_j < 128 and x_j < l_j + b_j <= x_j + 128 (exhaustive)",
          "derived", corrected_bad == 0)
    ex_x, ex_l = 0x0000000000000000, 0x000000000000C80A   # l_1 = 200 > 128, no borrow needed
    check("counterexample: x = 0, l = #c80a: byte 1 has x_1 = 0 < 128 and (x_1 x_0) < (l_1 l_0) but t_1 = 0", "derived",
          byte(t90(ex_x, ex_l), 1) == 0)
    ok = True
    for _ in range(3000 if QUICK else 20000):
        x = RNG.choice(bx)
        l = RNG.getrandbits(64)
        t = t90(x, l)
        for j in range(8):
            bj = int((x & ((1 << (8 * j)) - 1)) < (l & ((1 << (8 * j)) - 1)))
            xj, lj = byte(x, j), byte(l, j)
            ok &= (byte(t, j) != 0) == (xj < 128 and xj < lj + bj <= xj + 128)
    check("derived corrected rule holds on random 64-bit x and arbitrary l (borrow chain included)", "derived", ok)
    ok = all((t90(x, c * 0x0101) != 0) == any(byte(x, j) < c for j in range(2)) for x in range(1 << 16) for c in range(1, 129, 9))
    check("p.21 existence use of (90) with c*l (c <= 128) is still exact: t != 0 iff some byte < c (2-byte exhaustive, 15 c)",
          "p.21", ok)
    ok = True
    for x in bx[:2000]:
        for c in (1, 2, 17, 64, 100, 128):
            t = t91(x, c * L8)
            ok &= all(byte(t, j) == 128 * (byte(x, j) < c) for j in range(8))
    check("p.21: (91) with c*l flags bytes < c, c <= 128", "p.21", ok)
    ok = True
    for x in bx[:4000]:
        y = RNG.choice(bx)
        t = t93(x, y)
        ok &= all(byte(t, j) == 128 * (byte(x, j) < byte(y, j)) for j in range(8))
    check("(93) t_j = 128[x_j < y_j] for all byte values", "p.21 (93)", ok)
    check("(93) reduces to (91) at y = l (median identity <x (-1) z> = x | z)", "p.21",
          all(t93(x, L8) == t91(x) for x in bx[:3000]))
    bea = int.from_bytes(b"beaching", "big")
    bel = int.from_bytes(b"belching", "big")
    check("(92) 'beaching','belching' -> 'be*ching'", "p.20 (92)", t92(bea, bel).to_bytes(8, "big") == b"be*ching")
    # (94): a = (2^56-1)/(2^7-1) packs the 8 flags; derived facts about the 256-byte table
    imgs = {}
    for f in range(256):
        t = sum(((f >> j) & 1) << (8 * j + 7) for j in range(8))
        imgs[f] = ((A94 * t) & M64) >> 56
    check("derived: (94) maps the 256 flag words t injectively; top byte = flag bits in order (table index = f)",
          "p.21 (94)", all(imgs[f] == f for f in range(256)))
    check("derived: a = (1+2^7)(1+2^14)(1+2^28), so the three shift-adds equal the multiplication exactly",
          "p.21 (94)", A94 == (1 + 2 ** 7) * (1 + 2 ** 14) * (1 + 2 ** 28))
    # ---- fragmented fields (84), (85), (86), answer 79
    ok = True
    for chi in [RNG.getrandbits(12) for _ in range(60)] + [0xFFF, 0x801, 0x5]:
        subs = sorted(x for x in range(1 << 12) if x & ~chi == 0)
        seq, x = [0], 0
        while True:
            x = succ84(x, chi)
            if x == 0:
                break
            seq.append(x)
        ok &= seq == subs
        ok &= all(pred79(succ84(x, chi), chi) == x for x in subs if x != chi)
    check("(84) visits all submasks in increasing order; x' = 0 iff x = chi; answer 79 inverts it", "p.18 (84); p.84 ans 79", ok)
    a, b = 0b10010100, 0b01001001
    cube = sorted(x for x in range(256) if (x & ~a) == b)
    seq, x = [b], b
    for _ in range(len(cube) - 1):
        x = succ85(x, a, b, 8)
        seq.append(x)
    pat = "".join("*" if a >> p & 1 else str(b >> p & 1) for p in range(7, -1, -1))
    check("(85) subcube a=(10010100), b=(01001001) is pattern %s and is enumerated in order" % pat, "p.18 (85)",
          seq == cube and pat == "*10*1*01" and succ85(cube[-1], a, b, 8) == b)
    check("answer 79 (85)-predecessor ((x-b-1)&a)+b inverts (85)", "p.84 ans 79",
          all(pred79b(succ85(x, a, b, 8), a, b, 8) == x for x in cube[:-1]))
    ok = True
    for _ in range(4000):
        width = 16
        chi = RNG.getrandbits(width)
        s = nu_ref(chi)
        y, y2 = RNG.getrandbits(max(s, 1)), RNG.getrandbits(max(s, 1))
        alien, alien2 = RNG.getrandbits(width) & ~chi, RNG.getrandbits(width) & ~chi
        z, z2 = scatter(y, chi) | alien, scatter(y2, chi) | alien2
        ok &= sum86(z, z2, chi, width) == scatter((y + y2) % (1 << s), chi)
    check("(86) scattered sum = scatter((y + y') mod 2^s)", "p.19 (86)", ok)
    # ---- Fredman-Willard (95) and answer 106
    ok = all(fredman_willard(x, 4) == lam_ref(x) for x in range(1, 1 << 16))
    check("(95) Fredman-Willard, g=4, n=16, exhaustive", "p.22 (95)", ok)
    ok = all(fredman_willard(x, 4, pow2=True) == 1 << lam_ref(x) for x in range(1, 1 << 16))
    check("answer 106: 2^lambda variant without left shifts, g=4 exhaustive", "p.88 ans 106", ok)
    for g in (8, 16):
        ws = words(NR // 4, g * g)
        check("(95) Fredman-Willard, g=%d, n=%d, edge + random" % (g, g * g), "p.22 (95)",
              all(fredman_willard(x, g) == lam_ref(x) for x in ws))
        check("answer 106 2^lambda variant, g=%d" % g, "p.88 ans 106",
              all(fredman_willard(x, g, True) == 1 << lam_ref(x) for x in ws))
    # ---- Brodal's Algorithm B
    check("Algorithm B, d=2 (n=8), exhaustive", "p.22 Alg. B", all(alg_B(x, 2) == lam_ref(x) for x in range(1, 256)))
    rng3 = range(1, 1 << 24) if not QUICK else range(1, 1 << 24, 997)
    check("Algorithm B, d=3 (n=24), %s" % ("exhaustive" if not QUICK else "sampled"), "p.22 Alg. B",
          all(alg_B(x, 3) == lam_ref(x) for x in rng3) if not QUICK else all(alg_B(x, 3) == lam_ref(x) for x in rng3))
    check("Algorithm B, d=4 (n=64), edge + random", "p.22 Alg. B", all(alg_B(x, 4) == lam_ref(x) for x in xs))
    ws = words(NR // 4, 5 << 5)
    check("Algorithm B, d=5 (n=160), edge + random", "p.22 Alg. B", all(alg_B(x, 5) == lam_ref(x) for x in ws))
    check("answer 109: rho via Algorithm B on x & -x, d=4", "p.88 ans 109", all(alg_B(x & -x, 4) == rho_ref(x) for x in xs))
    # ---- Algorithm K (answer 110)
    check("Algorithm K, e=2 (n=16): 1 << x for all 0 <= x < 16", "p.88-89 ans 110", all(alg_K(x, 2) == 1 << x for x in range(16)))
    check("Algorithm K, e=3 (n=256): 1 << x for all 0 <= x < 256", "p.88-89 ans 110", all(alg_K(x, 3) == 1 << x for x in range(256)))
    xs4 = list(range(0, 65536, 1 if not QUICK else 257))
    if not QUICK:
        xs4 = list(range(0, 4096)) + RNG.sample(range(4096, 65536), 600)
    check("Algorithm K, e=4 (n=65536): 1 << x on %d values" % len(xs4), "p.88-89 ans 110", all(alg_K(x, 4) == 1 << x for x in xs4))

    nf = sum(1 for r in RESULTS if not r[2])
    print("\n%d checks, %d failed" % (len(RESULTS), nf))
    return 1 if nf else 0


if __name__ == "__main__":
    sys.exit(main())
