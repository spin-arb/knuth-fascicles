#!/usr/bin/env python3
"""Second reading of the pf1a nim items (exercises 8-13, answers 10-13, pp.52, 72-73).
Independent of research/inventory/nim-field-operative/tools. Ground truth: the mex definition
of exercise 10 for small arguments; for large arguments a multiplier built from the Fermat
2-power rules (distinct Fermat 2-powers multiply ordinarily; F (x) F = 3F/2), not from the
half-word recursion the item states."""
import random, sys, itertools
from functools import lru_cache
R = random.Random(8122026)
OK = []
def report(name, cond, detail=""):
    OK.append(bool(cond)); print(f"{'PASS' if cond else 'FAIL'}  {name}  {detail}")

# --- ground truth 1: mex definition, x, y < 64
S = 64
T = [[0] * S for _ in range(S)]
for x in range(S):
    for y in range(S):
        seen = {T[x][j] ^ T[i][y] ^ T[i][j] for i in range(x) for j in range(y)}
        m = 0
        while m in seen: m += 1
        T[x][y] = m

# --- ground truth 2: products of powers of two via Fermat 2-powers
@lru_cache(maxsize=None)
def pow2prod(i, j):
    """2^i (x) 2^j. Write 2^i as the ordinary product of distinct Fermat 2-powers 2^(2^k), k in
    bits of i. Shared Fermat powers F give F(x)F = F XOR F/2."""
    if i == 0 or j == 0: return 1 << (i + j)
    common = i & j
    if common == 0: return 1 << (i | j)
    k = common.bit_length() - 1          # largest shared Fermat power F = 2^(2^k)
    f = 1 << k
    # 2^i (x) 2^j = (F (x) F) (x) 2^(i-f) (x) 2^(j-f) ; F (x) F = F XOR F/2 = 2^f XOR 2^(f-1)
    rest = mul(1 << (i - f), 1 << (j - f))
    return mul(rest, (1 << f) ^ (1 << (f - 1)))
def mul(x, y):
    r = 0; i = 0
    while x:
        if x & 1:
            yy = y; j = 0
            while yy:
                if yy & 1: r ^= pow2prod(i, j)
                yy >>= 1; j += 1
        x >>= 1; i += 1
    return r

report("ground truths agree: Fermat-power multiplier == mex table for x, y < 64",
       all(mul(x, y) == T[x][y] for x in range(S) for y in range(S)))
report("printed p.72 values: 2(x)2=3, 2(x)4=8, 4(x)4=6, 2(x)8=12, 4(x)8=11, 8(x)8=13",
       (T[2][2], T[2][4], T[4][4], T[2][8], T[4][8], T[8][8]) == (3, 8, 6, 12, 11, 13))

# --- item nim-multiplication#3: half-word recursion
def rec(x, y, n=6):
    if n == 0: return x & y  # single bits
    h = 1 << (n - 1); F = 1 << h; Mh = F - 1
    a, b, c, d = x >> h, x & Mh, y >> h, y & Mh
    ac = rec(a, c, n - 1)
    hi = ac ^ rec(a, d, n - 1) ^ rec(b, c, n - 1)
    lo = rec(b, d, n - 1) ^ rec(ac, 1 << (h - 1), n - 1)
    return (hi << h) ^ lo
ok = all(rec(x, y) == T[x][y] for x in range(S) for y in range(S))
ok &= all(rec(x, y) == mul(x, y) for x, y in [(R.getrandbits(64), R.getrandbits(64)) for _ in range(300)])
report("nim-multiplication#3 half-word recursion (with 1-bit base F(x)F = 3) vs both ground truths", ok)
ok = True
for _ in range(300):
    x = R.getrandbits(64); c = R.getrandbits(8)
    bw = 0
    for k in range(8): bw |= mul((x >> (8 * k)) & 255, c) << (8 * k)
    ok &= bw == mul(x, c)
report("nim-multiplication#3 multiplication by a byte constant acts bytewise (300 random x, c)", ok)
# field laws (spot)
ok = True
for _ in range(300):
    x, y, z = (R.getrandbits(64) for _ in range(3))
    ok &= mul(mul(x, y), z) == mul(x, mul(y, z)) and mul(x, y ^ z) == mul(x, y) ^ mul(x, z) and mul(x, y) == mul(y, x)
report("field laws on 300 random 64-bit triples", ok)
report("exercise 10: 2^(2^n) (x) y = 2^(2^n) y for y < 2^(2^n), n <= 5 (random)",
       all(mul(1 << (1 << n), y) == (1 << (1 << n)) * y for n in range(6) for y in [R.getrandbits(1 << n) for _ in range(30)]))

# --- answer 10 matrices Q_n (p.72) and the row-vector convention (nim-multiplication#6)
def mm(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[sum(A[i][t] & B[t][j] for t in range(k)) & 1 for j in range(m)] for i in range(n)]
def block(A, Bm, C, D):
    return [ra + rb for ra, rb in zip(A, Bm)] + [rc + rd for rc, rd in zip(C, D)]
def I(n): return [[int(i == j) for j in range(n)] for i in range(n)]
def Z(n): return [[0] * n for _ in range(n)]
@lru_cache(maxsize=None)
def Rm(m):
    if m == 0: return ((1,),)
    A = [list(r) for r in Rm(m - 1)]
    return tuple(map(tuple, block(A, mm(A, A), A, Z(len(A)))))
@lru_cache(maxsize=None)
def Q(n):
    if n == 0: return ((1,),)
    m = n.bit_length() - 1; r = n - (1 << m)
    size = 1 << (m + 1)
    left = block(I(size // 2), [list(x) for x in Rm(m)], I(size // 2), Z(size // 2))
    q = [list(x) for x in Q(r)]; s = len(q)
    D = [[0] * size for _ in range(size)]
    for b0 in range(0, size, s):
        for i in range(s):
            for j in range(s): D[b0 + i][b0 + j] = q[i][j]
    return tuple(map(tuple, mm(left, D)))
Q2p = ((1,0,1,1),(0,1,1,0),(1,0,0,0),(0,1,0,0)); Q3p = ((1,1,0,1),(1,0,1,1),(1,1,0,0),(1,0,0,0))
report("answer 10 printed Q_1, Q_2, Q_3 = R_2 reproduced by the printed recursion",
       Q(1) == ((1,1),(1,0)) and Q(2) == Q2p and Q(3) == Q3p and Rm(2) == Q3p)
def apply_Q(x, n, row=True):
    q = Q(n); s = len(q); out = 0
    for b0 in range(0, 64, s):
        bits = [(x >> (b0 + s - 1 - i)) & 1 for i in range(s)]     # most significant first
        if row: ys = [sum(bits[i] & q[i][j] for i in range(s)) & 1 for j in range(s)]
        else:   ys = [sum(q[j][i] & bits[i] for i in range(s)) & 1 for j in range(s)]
        for i in range(s): out |= ys[i] << (b0 + s - 1 - i)
    return out
xs = [R.getrandbits(64) for _ in range(40)]
row_ok = all(apply_Q(x, n) == mul(x, 1 << n) for n in range(32) for x in xs)
col = [all(apply_Q(x, n, False) == mul(x, 1 << n) for x in xs) for n in range(1, 6)]
report("nim-multiplication#6 row-vector reading reproduces x(x)2^n for all n < 32; column reading holds at n=1 and fails from n=2",
       row_ok and col[0] and not any(col[1:]), f"column reading per n=1..5: {col}")

# --- printed MXOR constants q_1..q_7 (p.73) and item nim-multiplication#8
qp = {1: 0xc08030200c080302, 2: 0xb06080400b060804, 3: 0xd0b0c0800d0b0c08, 4: 0x8d4b2c1880402010,
      5: 0xc68d342cc0803020, 6: 0xb9678d4bb0608040, 7: 0xdeb9c68dd0b0c080}
report("nim-multiplication#8 byte i of printed q_j equals 2^i (x) 2^j (all j = 1..7, i = 0..7)",
       all(((qp[j] >> (8 * i)) & 255) == mul(1 << i, 1 << j) for j in qp for i in range(8)))
def bytelin(x, c):
    rows = [mul(1 << i, c) for i in range(8)]; out = 0
    for k in range(8):
        b = (x >> (8 * k)) & 255; v = 0
        for i in range(8):
            if b >> i & 1: v ^= rows[i]
        out |= v << (8 * k)
    return out
report("nim-multiplication#8 recipe 'byte i = 2^i (x) c' gives x (x) c for all 256 c (20 random x each)",
       all(bytelin(x, c) == mul(x, c) for c in range(256) for x in [R.getrandbits(64) for _ in range(20)]))

# --- answer 12 division, item nim-multiplication#11
def inv(x, n=6):
    if n == 0: return 1           # x = 1
    h = 1 << (n - 1); F = 1 << h
    if x < F: return inv(x, n - 1)
    a, b = x >> h, x & (F - 1)
    xp = mul(x, x ^ a)
    return mul(x ^ a, inv(xp, n - 1))
ok = True
for x in range(1, 1 << 16):
    a, b = x >> 8, x & 255
    xp = mul(x, x ^ a); xp2 = mul(mul(1 << 7, a), a) ^ mul(b, a ^ b)
    ok &= xp < 256 and xp == xp2
report("nim-multiplication#11 answer 12: x' < F and the two expressions agree for every 0 < x < 2^16 (F = 2^8)", ok)
report("nim-multiplication#11 x (x) (1/x) = 1 for all 0 < x < 2^16", all(mul(x, inv(x)) == 1 for x in range(1, 1 << 16)))
rx = [R.getrandbits(64) | 1 for _ in range(500)]
report("nim-multiplication#11 x (x) (1/x) = 1 on 500 random 64-bit x", all(mul(x, inv(x)) == 1 for x in rx))
def npow(x, e):
    r = 1
    while e:
        if e & 1: r = mul(r, x)
        x = mul(x, x); e >>= 1
    return r
report("nim-multiplication#11 1/x = x^(2^64-2) for 60 random x", all(inv(x) == npow(x, (1 << 64) - 2) for x in rx[:60]))

# --- exercise 13 second-order nim, items nim#5 and nim#6
def losing(a):
    k = len(a); s = 0
    for v in a[1:]: s ^= v      # a2 XOR a3 XOR ... XOR ak
    if s: return False
    t = 0
    for j in range(3, k + 1): t ^= T[j - 2][a[j - 1]] if a[j - 1] < S else mul(j - 2, a[j - 1])
    return a[0] == t
def moves(a, cap):
    k = len(a)
    for j in range(k):
        for v in range(a[j]):
            b = list(a); b[j] = v; yield tuple(b)
            for i in range(j):
                for w in range(cap):
                    if w != a[i]:
                        c = list(b); c[i] = w; yield tuple(c)
# Replacement values are capped at 16: every other term of both conditions lies in the subfield
# {0..15} and the replaced pile enters one condition with coefficient 1, so a value >= 16 can
# never produce a losing position (stated here, and the k=4 cap-32 spot check below confirms).
for k, top, cap in ((4, 16, 16), (5, 8, 16)):
    P = 0; bad = 0
    Lset = {a for a in itertools.product(range(cap), repeat=k) if losing(a)}
    for a in itertools.product(range(top), repeat=k):
        L = a in Lset; P += L
        hit = any(b in Lset for b in moves(a, cap))
        if L == hit: bad += 1
    report(f"nim#5 exercise 13 characterisation inductively consistent, k={k}, piles < {top} (replacement values < {cap})",
           bad == 0 and (k != 4 or P == 256), f"losing={P}, inconsistent={bad}")
capbad = 0
for a in [tuple(R.randrange(16) for _ in range(4)) for _ in range(3000)]:
    for j in range(4):
        for v in range(a[j]):
            for i in range(j):
                for w in range(16, 64):
                    b = list(a); b[j] = v; b[i] = w
                    capbad += losing(tuple(b))
report("cap check: from 3000 random k=4 positions with piles < 16, no move that sets a pile to 16..63 reaches a losing position", capbad == 0, f"{capbad}")
report("nim#5 printed example: from (7,5,0,5) the only winning move is to (7,5,6,3)",
       [b for b in moves((7, 5, 0, 5), 64) if losing(b)] == [(7, 5, 6, 3)])
for k, F in ((4, 16), (5, 16), (5, 4)):
    Pset = [a for a in itertools.product(range(F), repeat=k) if losing(a)]
    Ps = set(Pset)
    closed = all(tuple(x ^ y for x, y in zip(u, v)) in Ps for u, v in [(R.choice(Pset), R.choice(Pset)) for _ in range(500)])
    closed &= all(tuple(mul(c, x) for x in u) in Ps for u in R.sample(Pset, min(200, len(Pset))) for c in range(F))
    dmin = min(sum(x != y for x, y in zip(u, v)) for u in R.sample(Pset, min(150, len(Pset))) for v in Pset if u != v)
    report(f"nim#6 (k,F)=({k},{F}): |P| = F^(k-2), closed under nim sum and scaling, min distance 3",
           len(Pset) == F ** (k - 2) and closed and dmin == 3, f"|P|={len(Pset)} dmin(sampled)={dmin}")
P6 = [a for a in itertools.product(range(4), repeat=6) if losing(a)]
report("nim#6 k=6, F=4: every losing position with piles < 4 has a_6 = 0", all(a[5] == 0 for a in P6), f"|P|={len(P6)}")

print(f"\n{sum(OK)} of {len(OK)} checks pass")
sys.exit(0 if all(OK) else 1)
