#!/usr/bin/env python3
"""Recompute the checkable counts, orders and formulas of pre-fascicle 4b (Section 7.2.1.7).

Every input below is data printed in the draft (pages cited inline) or a hypothesis stated as such.
Output is plain text; run as `python3 -I recompute.py TEXT > ../data/recompute.txt`, where TEXT is the
local `pdftotext -layout` extraction of the pinned fasc4b.ps.gz (never committed): the printed lists
compared against (answer 16's compositions, exercise 28's factorizations) are read from it, not
carried here.
"""
import itertools
import re
import sys

TEXT = open(sys.argv[1], encoding="utf-8").read()
import math
from fractions import Fraction


def say(*a):
    print(*a)


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# ---------------------------------------------------------------- Morse code sequences (pp.2, 22; ex.3)
def morse_all(m):
    """All sequences of '.' (1 beat) and '-' (2 beats) with m beats."""
    if m == 0:
        return [""]
    out = [s + "." for s in morse_all(m - 1)]
    if m >= 2:
        out += [s + "-" for s in morse_all(m - 2)]
    return out


def zeck(d):
    """Greedy Fibonacci decomposition: indices j with F_j summing to d (largest first)."""
    js = []
    while d > 0:
        j = 2
        while fib(j + 1) <= d:
            j += 1
        js.append(j)
        d -= fib(j)
    return js


def pp_unrank(m, k):
    """Prakrta Paingala rule (p.2): start with m shorts; d = F_{m+1} - k as greedy Fibonacci sum;
    for each F_j in it, beats j-1 and j (1-based) change from two shorts to one long."""
    beats = ["."] * m
    for j in zeck(fib(m + 1) - k):
        beats[j - 2] = "-"
        beats[j - 1] = None
    return "".join(b for b in beats if b is not None)


def pp_rank(s):
    """Inverse: each long occupying beats j-1, j contributes F_j to d; rank = F_{m+1} - d."""
    m = sum(1 if c == "." else 2 for c in s)
    pos, d = 0, 0
    for c in s:
        if c == "-":
            d += fib(pos + 2)
            pos += 2
        else:
            pos += 1
    return fib(m + 1) - d


say("== Morse code sequences")
for m in range(1, 16):
    assert len(morse_all(m)) == fib(m + 1)
say("count of m-beat sequences equals F(m+1) for m = 1..15: ok")
order7 = [pp_unrank(7, k) for k in range(1, 22)]
assert sorted(order7) == sorted(morse_all(7)) and len(set(order7)) == 21
say("m = 7: Prakrta Paingala unranking k = 1..21 is a bijection onto the 21 sequences")
say("  k=1..21:", " ".join(order7))
# which order is it? colex: compare reversed strings lexicographically with '-' < '.'
colex = sorted(morse_all(7), key=lambda s: s[::-1].replace("-", "0").replace(".", "1"))
say("  equals colex order with long < short (compare from the right):", order7 == colex)
say("  5th element: d = 21 - 5 = 16 =", "+".join("F%d" % j for j in zeck(16)), "->", pp_unrank(7, 5))
for m in range(1, 13):
    for k in range(1, fib(m + 1) + 1):
        assert pp_rank(pp_unrank(m, k)) == k
say("rank(unrank(k)) = k for every m <= 12: ok")
d = fib(31) - 10**6
say("ex.3: F31 =", fib(31), "; F31 - 10^6 =", d, "=", "+".join("F%d" % j for j in zeck(d)),
    "(answer p.28 prints F28+F22+F20+F18+F16+F14+F9)")
mil = pp_unrank(30, 10**6)
say("  millionth 30-beat meter:", mil, "; rank back:", pp_rank(mil))
js = [5, 8, 10, 16, 18, 27, 30]
say("  F31 - (F5+F8+F10+F16+F18+F27+F30) =", fib(31) - sum(fib(j) for j in js), "(answer p.28: 314159)")
# continuants: number of terms of K(x1..xn) = F(n+1) (p.22, Hindenburg school)


def continuant_terms(n):
    # monomials as frozensets of kept indices; K_n = x_n K_{n-1} + K_{n-2}
    K = {0: {frozenset()}, 1: {frozenset([1])}}
    for i in range(2, n + 1):
        K[i] = {t | {i} for t in K[i - 1]} | set(K[i - 2])
    return len(K[n])


say("continuant K(x1..xn) has F(n+1) terms for n = 1..14:",
    all(continuant_terms(n) == fib(n + 1) for n in range(1, 15)))
say()

# ---------------------------------------------------------------- yamatarajabhanasalagam (pp.2-3)
say("== yamatarajabhanasalagam")
# code names of (3), p.2, with L = long, S = short
codes = {"m": "LLL", "t": "LLS", "y": "SLL", "j": "SLS", "r": "LSL", "bh": "LSS", "s": "SSL", "n": "SSS"}
syll = ["ya", "ma", "ta", "ra", "ja", "bha", "na", "sa", "la", "gam"]
# the mnemonic's syllable quantities: each code name is followed by its pattern, so the
# quantity string is forced by (3); derive it and check consistency.
q = [None] * 10
for i, s in enumerate(syll[:8]):
    pat = codes[{"ya": "y", "ma": "m", "ta": "t", "ra": "r", "ja": "j", "bha": "bh", "na": "n", "sa": "s"}[s]]
    for k in range(3):
        if q[i + k] is None:
            q[i + k] = pat[k]
        assert q[i + k] == pat[k], (s, i, k)
qs = "".join(q)
say("quantities forced by (3):", qs, "(la short, gam long)")
wins = [qs[i:i + 3] for i in range(8)]
say("eight windows distinct and exhaustive:", sorted(wins) == sorted("".join(p) for p in itertools.product("LS", repeat=3)))
say()

# ---------------------------------------------------------------- Algorithm N (answer 16, p.30)
say("== Algorithm 7.2.1.7N")


def alg_n(n, q, stats=None):
    a = [0] * (n + 2)
    r, t = n, 0
    out = []
    while True:
        while r >= q:  # N2
            t += 1
            a[t] = q
            r -= q
            if stats is not None:
                stats["Y"] += 1
        if r > 0:
            t += 1
            a[t] = r
        elif stats is not None:
            stats["r0"] += 1
        out.append(tuple(a[1:t + 1]))  # N3
        j = t  # N4
        while True:
            if stats is not None:  # a test of a_j, including the sentinel a_0 = 0 set in N1
                stats["X"] += 1
            if j == 0 or a[j] != 1:
                break
            j -= 1
        if j == 0:
            return out
        a[j] -= 1  # N5
        r = t - j + 1
        t = j


m = re.search(r"n = 7 and q = 3 are (.*?)\.\s", TEXT, re.S)
def compositions(n, q):
    if n == 0:
        yield ()
        return
    for k in range(1, min(n, q) + 1):
        for rest in compositions(n - k, q):
            yield (k,) + rest


printed = [x.strip() for x in m.group(1).split(",")]
got = ["".join(map(str, c)) for c in alg_n(7, 3)]
say("n=7, q=3: %d compositions; equal to the list printed in answer 16 (p.30): %s" % (len(got), got == printed))
for q in range(1, 6):
    for n in range(1, 16):
        comps = alg_n(n, q)
        brute = list(compositions(n, q))
        assert sorted(comps) == sorted(brute) and len(set(comps)) == len(comps)
        assert comps == sorted(comps, reverse=True)
say("for q <= 5, n <= 15: visits every composition with parts <= q exactly once, in decreasing lexicographic order")


def qfib(q, n):
    """q-th order Fibonacci (Eq. 5.4.2-(4) convention): F_0..F_{q-2} = 0, F_{q-1} = 1, F_n = sum of previous q."""
    f = [0] * (q - 1) + [1]
    while len(f) <= n:
        f.append(sum(f[-q:]))
    return f[n]


okV = all(len(alg_n(n, q)) == qfib(q, n + q - 1) for q in range(2, 6) for n in range(1, 16))
say("V_n = F^(q)_(n+q-1) for q = 2..5, n = 1..15:", okV)
# answer 17's remaining relations, as hypotheses read from a damaged text layer
hyp = {"X_n = V_0+...+V_n": True, "X_n = X_(n-1)+...+X_(n-q)+1": True, "Y_n = X_(n-q)": True, "#(r=0 at N2) = V_(n-q)": True}
for q in range(2, 6):
    X, Y, R, V = {}, {}, {}, {0: 1}
    for n in range(1, 18):
        st = {"X": 0, "Y": 0, "r0": 0}
        V[n] = len(alg_n(n, q, st))
        X[n], Y[n], R[n] = st["X"], st["Y"], st["r0"]
    X[0] = 1  # the empty composition: one visit, one (sentinel) test
    for n in range(q + 1, 18):
        hyp["X_n = V_0+...+V_n"] &= X[n] == sum(V[k] for k in range(0, n + 1))
        hyp["X_n = X_(n-1)+...+X_(n-q)+1"] &= X[n] == sum(X[n - k] for k in range(1, q + 1)) + 1
        hyp["Y_n = X_(n-q)"] &= Y[n] == X[n - q]
        hyp["#(r=0 at N2) = V_(n-q)"] &= R[n] == V[n - q]
for k, v in hyp.items():
    say("  answer 17 relation", k, ":", v)
say()

# ---------------------------------------------------------------- Seki's rule (pp.6, answers 7-8)
say("== Seki's permutation rule")


def parity(p):
    p = list(p)
    s = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            s ^= p[i] > p[j]
    return s  # 0 even


def seki(n, patched=False, memo={}):
    """Return (alive, dead) lists of permutations of 1..n by Seki's rules (8), (9)."""
    key = (n, patched)
    if key in memo:
        return memo[key]
    if n == 2:
        res = ([(1, 2)], [(2, 1)])
    else:
        alive_prev, _ = seki(n - 1, patched)
        basics = [(1,) + tuple(x + 1 for x in p) for p in alive_prev]
        alive, dead = [], []
        for b in basics:
            row8 = [b[i:] + b[:i] for i in range(n)]
            if patched:
                # answer 8: exchange the two ends of each (8) entry and rotate its middle left by one
                row9 = [(r[-1],) + r[2:-1] + (r[1],) + (r[0],) for r in row8]
            else:
                rb = b[::-1]
                row9 = [rb[i:] + rb[:i] for i in range(n)]
                # (9): a_n...a_1; a_1 a_n ... a_2; ...; a_{n-1}...a_1 a_n  (right rotations of the reversal)
                row9 = [rb[-i:] + rb[:-i] if i else rb for i in range(n)]
            if n % 2 == 1:
                alive += row8
                dead += row9
            else:
                alive += row8[0::2] + row9[0::2]
                dead += row8[1::2] + row9[1::2]
        res = (alive, dead)
    memo[key] = res
    return res


for n in range(3, 7):
    al, de = seki(n)
    good = all(parity(p) == 0 for p in al) and all(parity(p) == 1 for p in de) and len(set(al) | set(de)) == math.factorial(n)
    say("n=%d original rule: alive all even, dead all odd, all n! covered: %s; alive∩dead = %d" % (n, good, len(set(al) & set(de))))
b5 = [(1,) + tuple(x + 1 for x in p) for p in seki(4)[0]]
say("n=5 basic permutations:", " ".join("".join(map(str, p)) for p in b5))
ans7 = "12345 13254 14523 15432 12453 14235 15324 13542 12534 15243 13425 14352".split()
say("  same set as the twelve basic permutations of answer 7:", sorted("".join(map(str, p)) for p in b5) == sorted(ans7))
for n in range(3, 9):
    al, de = seki(n, patched=True)
    good = all(parity(p) == 0 for p in al) and all(parity(p) == 1 for p in de) and len(set(al)) + len(set(de)) == math.factorial(n) and not set(al) & set(de)
    say("n=%d patched rule (answer 8: ends exchanged, middle rotated): exact even/odd split of all n!: %s" % (n, good))
say()

# ---------------------------------------------------------------- Ludus Clericalis (p.7, answer 10)
say("== Ludus Clericalis")
rolls = list(itertools.combinations_with_replacement(range(1, 7), 3))
cls = {}
for r in rolls:
    w = math.factorial(3) // math.prod(math.factorial(r.count(v)) for v in set(r))
    cls[w] = cls.get(w, 0) + 1
say("56 rolls:", len(rolls), "; multiplicity classes (ways out of 216 -> number of rolls):", dict(sorted(cls.items())))
H = lambda n: sum(Fraction(1, k) for k in range(1, n + 1))
say("56 H_56 = %.2f ; 216 H_216 = %.2f" % (56 * float(H(56)), 216 * float(H(216))))


def integrand(t):
    return 1 - (1 - math.exp(-t / 216)) ** 6 * (1 - math.exp(-t / 72)) ** 30 * (1 - math.exp(-t / 36)) ** 20


N, T = 400000, 8000.0
h = T / N
s = integrand(0) + integrand(T) + sum((4 if i % 2 else 2) * integrand(i * h) for i in range(1, N))
E = s * h / 3
say("expected rolls (Poissonised integral, Simpson to t=8000): %.2f ; ratio to 216 H_216 = %.3f" % (E, E / (216 * float(H(216)))))
say("love + humility, chastity + intelligence: pairs whose six dice total 21 are complementary triples (7-x)")
say()

# ---------------------------------------------------------------- tot tibi (pp.14-17, answers 19-22)
say("== tot-tibi (Proteus verse)")
L, S = "L", "S"
words = {"tot": ["L"], "tibi": ["SS", "SL"], "sunt": ["L"], "dotes": ["LL"], "Virgo": ["LL", "LS"],
         "quot": ["L"], "sidera": ["LSS"], "caelo": ["LL"]}
HEX = re.compile(r"^(?:LSS|LL){4}LSS(?:LL|LS)$")
FEET = re.compile(r"(LSS|LL)(LSS|LL)(LSS|LL)(LSS|LL)(LSS)(LL|LS)$")


def scansions(order, w=words):
    for choice in itertools.product(*[w[x] for x in order]):
        s = "".join(choice)
        if HEX.match(s):
            yield choice, s


def fifth_mid_word(order, choice):
    s = "".join(choice)
    m = FEET.match(s)
    start5 = m.start(5)
    pos = 0
    for c in choice:
        if pos < start5 < pos + len(c):
            return True
        pos += len(c)
    return False


tot = 0
by_kind = {}
for order in itertools.permutations(words):
    sc = list(scansions(order))
    if sc:
        tot += 1
        kinds = set()
        for choice, s in sc:
            tb = choice[order.index("tibi")]
            vg = choice[order.index("Virgo")]
            kinds.add((tb, vg, fifth_mid_word(order, choice)))
        k = tuple(sorted(kinds))
        by_kind[k] = by_kind.get(k, 0) + 1
say("permutations of the eight words admitting a hexameter scansion:", tot, "(Bernoulli 3312; answer 21 total 3312)")
for k, v in sorted(by_kind.items(), key=lambda kv: -kv[1]):
    say("  scansion kinds (tibi, Virgo, 5th foot starts mid-word):", k, "->", v)
verses = {107: "tot dotes tibi quot caelo sunt sidera Virgo", 270: "dotes tot caelo sunt sidera quot tibi Virgo",
          329: "dotes caelo sunt quot sidera Virgo tibi tot", 384: "sidera quot caelo tot sunt Virgo tibi dotes",
          725: "quot caelo sunt sidera tot Virgo tibi dotes", 949: "sunt dotes Virgo quot sidera tot tibi caelo",
          1022: "sunt caelo tot Virgo tibi quot sidera dotes", 19: "tot tibi sunt dotes Virgo quot sidera caelo"}
cap = {w.lower(): w for w in words}
for num, v in verses.items():
    order = tuple(cap[x.lower()] for x in v.split())
    sc = list(scansions(order))
    tibis = sorted({c[order.index("tibi")] for c, s in sc})
    say("  verse %4d scans: %s; tibi as %s" % (num, bool(sc), tibis))
# Dresden verse (ex. 20): syllable quantities are OUR assumption, not printed in the draft
dres = {"Dant": ["L"], "tria": ["SS"], "jam": ["L"], "Dresdae": ["LL"], "ceu": ["L"], "sol": ["L"], "dat": ["L"],
        "lumina": ["LSS"], "lucem": ["LL"]}
cnt = sum(1 for o in itertools.permutations(dres) if any(True for _ in scansions(o, dres)))
say("Dresden verse, with assumed quantities Dant/jam/ceu/sol/dat long, tria SS, Dresdae LL, lumina LSS, lucem LL:", cnt, "(answer 20: 24480)")
say()

# ---------------------------------------------------------------- set partitions (pp.17-19, answers 25-27)
say("== set partitions, genji-ko, indecomposable")


def set_partitions(n):
    def rec(i, blocks):
        if i > n:
            yield [tuple(b) for b in blocks]
            return
        for b in blocks:
            b.append(i)
            yield from rec(i + 1, blocks)
            b.pop()
        blocks.append([i])
        yield from rec(i + 1, blocks)
        blocks.pop()
    yield from rec(1, [])


def decomposable(P, n):
    return any(all(max(b) <= k or min(b) > k for b in P) for k in range(1, n))


def crossings(P):
    c = 0
    for A, B in itertools.combinations(P, 2):
        for a1, a2 in itertools.combinations(A, 2):
            for b1, b2 in itertools.combinations(B, 2):
                if a1 < b1 < a2 < b2 or b1 < a1 < b2 < a2:
                    c += 1
    return c


bell, ind, indc, nc = [], [], [], []
for n in range(1, 10):
    Ps = list(set_partitions(n))
    bell.append(len(Ps))
    ind.append(sum(1 for P in Ps if not decomposable(P, n)))
    indc.append(sum(1 for P in Ps if not decomposable(P, n) and all(len(b) > 1 for b in P)))
    nc.append(sum(1 for P in Ps if crossings(P) == 0) if n <= 8 else None)
say("Bell numbers n=1..9:", bell, "(Bell 5 = 52; Bell 11 =", sum(1 for _ in set_partitions(11)) if False else "see below", ")")
say("indecomposable a_n, n=1..9:", ind, "(answer 26: 1,1,2,6,22,92,426)")
say("indecomposable and complete a'_n:", indc, "(answer 26: 0,1,1,3,9,33,135)")
say("noncrossing partitions n=1..8:", nc[:8], "(5 -> 42 = C_5)")
# Bell(11) via Bell triangle
row = [1]
bells = [1]
for _ in range(12):
    nr = [row[-1]]
    for x in row:
        nr.append(nr[-1] + x)
    row = nr
    bells.append(row[0])
say("Bell(11) =", bells[11], "(Arima's problem 56: answer n = 11 for 678570)")
# generating-function identities of answer 26 (ordinary g.f.s, B(z) = sum Bell_n z^n with Bell_0 = 1)
M = 9
B = [1] + bell[:M - 1]


def mul(x, y):
    return [sum(x[i] * y[k - i] for i in range(k + 1)) for k in range(M)]


def inv(x):
    r = [Fraction(1, x[0])] + [0] * (M - 1)
    for k in range(1, M):
        r[k] = -sum(x[i] * r[k - i] for i in range(1, k + 1)) / x[0]
    return r


A = [0] + ind[:M - 1]
lhs = mul(A, B)
say("A(z) B(z) = B(z) - 1:", lhs == [B[0] - 1] + B[1:])
Bz = [0] + B[:M - 1]  # z B(z)
cand = mul([0] + [B[k] - (1 if k == 0 else 0) for k in range(M - 1)], inv([1 + Bz[0]] + Bz[1:]))
say("z (B(z) - 1) / (1 + z B(z)) coefficients:", [int(c) for c in cand], "vs a'_n", [0] + indc[:M - 1])
# exercise 25: 5-line rhyme schemes complete, indecomposable, not one block
five = [P for P in set_partitions(5) if not decomposable(P, 5) and all(len(b) > 1 for b in P) and len(P) > 1]
say("5-line schemes complete+indecomposable+not single block:", len(five), ["|".join("".join(map(str, b)) for b in P) for P in five])
say("  contains 14|235:", any(sorted(P) == [(1, 4), (2, 3, 5)] for P in five))
say()

# ---------------------------------------------------------------- Wallis factorizations (ex./answer 28)
say("== Wallis factorizations of a^3 b^2 c")
m = re.search(r"as follows: (.*?)\. What algorithm", TEXT, re.S)
wallis = [re.sub(r"[\s\x01]+", ".", w.strip(" \n\x01")) for w in m.group(1).split(",")]
norm = lambda f: "".join(sorted(f, key="cba".index))
wl = [tuple(norm(f) for f in w.split(".")) for w in wallis]
say("Wallis's list: %d factorizations, %d distinct" % (len(wl), len(set(tuple(sorted(x)) for x in wl))))
divs = ["a", "b", "c", "aa", "ba", "ca", "bb", "cb", "aaa", "baa", "caa", "bba", "cba", "cbb", "baaa", "caaa",
        "bbaa", "cbaa", "cbba", "bbaaa", "cbaaa", "cbbaa", "cbbaaa"]  # answer 28 order (after 1)
rank = {d: i for i, d in enumerate(divs)}


def sub(n, d):
    n = list(n)
    for ch in d:
        n.remove(ch)
    return norm("".join(n))


def divides(d, n):
    n = list(n)
    try:
        for ch in d:
            n.remove(ch)
        return True
    except ValueError:
        return False


def facts(n, maxd):
    if n == "":
        yield ()
        return
    for d in reversed(divs):
        if rank[d] <= rank[maxd] and divides(d, n):
            for rest in facts(sub(n, d), d):
                yield (d,) + rest


kn = list(facts("cbbaaa", "cbbaaa"))
say("answer 28's rule (divisors by number of prime factors then colex; first factor in decreasing order; rest with first factor <= it): %d factorizations" % len(kn))
say("  same sequence as Wallis's list:", kn == wl)
if kn != wl:
    for i, (x, y) in enumerate(zip(kn, wl)):
        if x != y:
            say("  first difference at item", i + 1, x, y)
            break
num = {"a": 7, "b": 11, "c": 13}
vals = [math.prod(num[ch] for ch in d) for d in divs]
say("  divisor order numerical when (a,b,c) = (7,11,13):", vals == sorted(vals))
say()

# ---------------------------------------------------------------- Boscovich, de Moivre, de Montmort (pp.20-21, answers 31-32)
say("== partition orders and Boscovich")


def parts_desc(n, mx=None):
    mx = n if mx is None else mx
    if n == 0:
        yield ()
        return
    for k in range(min(n, mx), 0, -1):
        for rest in parts_desc(n - k, k):
            yield (k,) + rest


algP = ["".join(map(str, p)) for p in parts_desc(6)]  # decreasing lexicographic, as Algorithm 7.2.1.4P visits
p30 = "111111 11112 1113 1122 114 123 15 222 24 33 6".split()
p31 = "111111 21111 2211 222 3111 321 33 411 42 51 6".split()
p32 = "111111 11112 1122 222 1113 123 33 114 24 15 6".split()
asc = lambda s: "".join(sorted(s))
desc = lambda s: "".join(sorted(s, reverse=True))
say("(31) de Montmort is the reverse of Algorithm P's order:", [desc(x) for x in p31] == algP[::-1])
say("(32) Boscovich is the reverse of Algorithm P's order:", [desc(x) for x in p32] == algP[::-1])
colex_inc = sorted(p30, key=lambda s: tuple(int(c) for c in desc(s)[::-1]))
say("(30) de Moivre is increasing colex (parts nonincreasing, compared from the right): ",
    [asc(x) for x in colex_inc] == p30)


def boscovich(n):
    a, b, c = 0, 0, n
    out = [(a, b, c)]
    while True:
        if c >= 7:
            a, b, c = a, b + 1, c - 7
        elif c + 7 * b >= 10:
            a, b, c = a + 1, 0, c + 7 * b - 10
        else:
            return out
        out.append((a, b, c))


say("partitions of 20 into parts 1, 7, 10 by the successor rule:", boscovich(20))
ok = True
for n in range(1, 300):
    got = boscovich(n)
    want = {(a, b, n - 10 * a - 7 * b) for a in range(n // 10 + 1) for b in range((n - 10 * a) // 7 + 1)}
    ok &= len(got) == len(set(got)) == len(want) and set(got) == want
say("answer 32's successor rule visits every partition of n into {1,7,10} exactly once, n = 1..299:", ok)
say()

# ---------------------------------------------------------------- Llull, Schillinger (pp.8-12, answer 11)
say("== Llull and Schillinger")
say("C(16,2), C(14,2), C(8,2), C(15,2), C(4,2), C(56,2), C(9,2), C(6,3):",
    [math.comb(16, 2), math.comb(14, 2), math.comb(8, 2), math.comb(15, 2), math.comb(4, 2), math.comb(56, 2), math.comb(9, 2), math.comb(6, 3)])
sch = [2, 0, 3, 4, 2, 5, 6, 4, 0, 1, 6, 2, 3, 1, 4, 5, 3, 6, 0, 5, 1]
pairs = [frozenset((sch[i], sch[(i + 1) % 21])) for i in range(21)]
say("Schillinger's cycle (13): 21 cyclic adjacent pairs all distinct and = all 2-subsets of 7:",
    len(set(pairs)) == 21 and all(len(p) == 2 for p in pairs))
say()

# ---------------------------------------------------------------- odds and ends
say("== odds and ends")
say("14! =", math.factorial(14), "; Mersenne's m14 = 8778291200 (answer 6)")
say("64! = %.3e" % math.factorial(64))
say("al-Samaw'al: C(10,6) =", math.comb(10, 6))
x = [1, 4, 9, 16, 25, 10, 15, 20, 25, 5]
say("  his solution gives the printed right-hand sides 65, 70, 75, 91, 100:",
    [sum(x[i - 1] for i in c) for c in [(1, 2, 3, 4, 5, 6), (1, 2, 3, 4, 5, 7), (1, 2, 3, 4, 5, 8), (4, 6, 7, 8, 9, 10), (5, 6, 7, 8, 9, 10)]])
say("Yang Hsiung: 3^4 tetragrams =", 3**4, "; 3*3*3*3*9 appraisals =", 3 * 3 * 3 * 3 * 9)
say()

# ---------------------------------------------------------------- King Wen order (p.0), data from OEIS A102241
say("== King Wen order (hexagram values from the saved OEIS A102241 answer; top line = 2^5)")
import json
import os
here = os.path.dirname(os.path.abspath(__file__))
kw = [x for x in json.load(open(os.path.join(here, "..", "data", "oeis-20261208.json")))["entries"] if x["number"] == 102241][0]
kw = [int(v) for v in kw["data"].split(",")]
say("64 distinct values covering 0..63:", sorted(kw) == list(range(64)))
rev6 = lambda x: int(format(x, "06b")[::-1], 2)
sym = [i + 1 for i, h in enumerate(kw) if rev6(h) == h]
say("reflection-symmetric hexagrams (by King Wen number):", sym)
ok_pairs, kinds = True, {"reflection": 0, "complement": 0}
for i in range(0, 64, 2):
    h, g = kw[i], kw[i + 1]
    if rev6(h) != h:
        ok_pairs &= g == rev6(h)
        kinds["reflection"] += 1
    else:
        ok_pairs &= g == 63 - h
        kinds["complement"] += 1
say("each odd-numbered hexagram is followed by its top-bottom reflection, or (if symmetric) its complement:", ok_pairs, kinds)
say("hexagram 1 pure yang, 2 pure yin, 64 has yang on top:", kw[0] == 63, kw[1] == 0, kw[63] >> 5 == 1)
