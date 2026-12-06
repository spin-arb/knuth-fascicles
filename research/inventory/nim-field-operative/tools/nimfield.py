#!/usr/bin/env python3
"""Operative readback of Conway's field (nim arithmetic) from pf1a exercises 8-13 and answers.

Every check names the pf1a locator it tests. Pages are pre-fascicle 1a's own (rev. 6, 22 Dec 2008;
sources/registry.tsv:fasc1a.ps.gz). Procedures marked DERIVED are our reconstructions, not printed.

Run:  python3 -I nimfield.py            (writes nothing; prints a report, exit 1 on any failure)
"""
import itertools
import random
import sys

FAILS = []
LOG = []


def check(name, ok, detail=""):
    LOG.append(("PASS" if ok else "FAIL") + "  " + name + (("  -- " + detail) if detail else ""))
    if not ok:
        FAILS.append(name)


# ---------------------------------------------------------------------------------------------
# 1. The definition (exercise 10, p.52): x (x) y = mex{(x(x)j) ^ (i(x)y) ^ (i(x)j) : i<x, j<y}.
#    Computed literally, as a table, for 0 <= x, y < N.
# ---------------------------------------------------------------------------------------------
def mex_table(N):
    T = [[0] * N for _ in range(N)]
    for x in range(N):
        for y in range(x, N):
            seen = set()
            for i in range(x):
                Tiy = T[i][y] if i <= y else T[y][i]
                for j in range(y):
                    seen.add(T[x][j] ^ Tiy ^ T[i][j])
            k = 0
            while k in seen:
                k += 1
            T[x][y] = k
            T[y][x] = k
    return T


# ---------------------------------------------------------------------------------------------
# 2. Efficient product, DERIVED from answer 10 (v) (p.72): within 0 <= x,y < 2^(2^(n+1)) write
#    x = a F ^ b, y = c F ^ d with F = 2^(2^n) and a,b,c,d < F.  F (x) z = F z (ordinary) for
#    z < F, and F (x) F = (3/2) F = F ^ (F/2).  With distributivity:
#      x (x) y = ((ac ^ ad ^ bc) F) ^ (bd ^ (ac (x) F/2))
#    where products of half-size operands are nim products.  (Karatsuba-free form.)
# ---------------------------------------------------------------------------------------------
def nim_mul(x, y, half=None):
    if x < 2 and y < 2:
        return x & y
    if half is None:
        half = 1
        while (1 << (2 * half)) <= max(x, y):
            half *= 2
    # now x, y < 2^(2*half); F = 2^half (half is a power of 2)
    if half == 0:
        return x & y
    F = 1 << half
    a, b = x >> half, x & (F - 1)
    c, d = y >> half, y & (F - 1)
    h2 = half // 2 if half > 1 else 0
    ac = nim_mul(a, c, h2) if half > 1 else a & c
    bd = nim_mul(b, d, h2) if half > 1 else b & d
    adbc = (nim_mul(a, d, h2) ^ nim_mul(b, c, h2)) if half > 1 else (a & d) ^ (b & c)
    hi = ac ^ adbc
    lo = bd ^ (nim_mul(ac, F >> 1, h2) if half > 1 else ac)
    return (hi << half) | lo


# ---------------------------------------------------------------------------------------------
# 3. Answer 10's matrices Q_n (p.72): n = 2^m + r, 0 <= r < 2^m; Q_0 = R_0 = (1);
#    Q_{2^m+r} = [[I, R_m],[I, 0]] . diag(Q_r, ..., Q_r);  R_{m+1} = [[R_m, R_m^2],[R_m, 0]] = Q_{2^(m+1)-1}.
#    Multiplication by 2^n acts on each block of 2^(m+1) bits by Q_n mod 2.
#    Convention DERIVED (the source does not state it, and its example Q_1 is symmetric): bits of a
#    block are listed HIGH-first and Q_n acts on ROW vectors, y = x Q_n, so row i of Q_n is the
#    image of the i-th (high-first) basis bit -- the same layout as an MXOR matrix operand.  The
#    column-vector reading y = Q_n x reproduces Q_1 but fails from Q_2 on (first attempt, LOG).
# ---------------------------------------------------------------------------------------------
def mat_mul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    return [[sum(A[i][t] & B[t][j] for t in range(k)) & 1 for j in range(m)] for i in range(n)]


def block(A, B, C, D):
    return [ra + rb for ra, rb in zip(A, B)] + [rc + rd for rc, rd in zip(C, D)]


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def zero(n):
    return [[0] * n for _ in range(n)]


def diag_rep(Q, size):
    q = len(Q)
    M = zero(size)
    for s in range(0, size, q):
        for i in range(q):
            for j in range(q):
                M[s + i][s + j] = Q[i][j]
    return M


_R = {0: [[1]]}
_Q = {0: [[1]]}


def R(m):
    if m not in _R:
        Rm = R(m - 1)
        _R[m] = block(Rm, mat_mul(Rm, Rm), Rm, zero(len(Rm)))
    return _R[m]


def Q(n):
    if n not in _Q:
        m = n.bit_length() - 1
        r = n - (1 << m)
        Rm = R(m)
        s = len(Rm)
        left = block(ident(s), Rm, ident(s), zero(s))
        _Q[n] = mat_mul(left, diag_rep(Q(r), 2 * s))
    return _Q[n]


def apply_Q(n, x, width):
    """x (x) 2^n as the row vector x Q_n on each block; bits listed high-first within a block."""
    M = Q(n)
    s = len(M)
    out = 0
    for base in range(0, width, s):
        bits = [(x >> (base + s - 1 - i)) & 1 for i in range(s)]
        ybits = [sum(bits[i] & M[i][j] for i in range(s)) & 1 for j in range(s)]
        for i in range(s):
            out |= ybits[i] << (base + s - 1 - i)
    return out


# ---------------------------------------------------------------------------------------------
# 4. MMIX MXOR (pf1a p.50): MXOR t,x,a for a byte a gives the XOR of bytes x_k with a_k = 1;
#    for an octabyte y, byte t_j is that result for y_j.  Answer 10 (p.73): MXOR y,q_j,x gives
#    x (x) 2^j for 1 <= j <= 7 with the printed constants q_1..q_7.
# ---------------------------------------------------------------------------------------------
def mxor(x, y):
    t = 0
    for j in range(8):
        yj = (y >> (8 * j)) & 255
        r = 0
        for k in range(8):
            if (yj >> k) & 1:
                r ^= (x >> (8 * k)) & 255
        t |= r << (8 * j)
    return t


QHEX = {1: 0xc08030200c080302, 2: 0xb06080400b060804, 3: 0xd0b0c0800d0b0c08,
        4: 0x8d4b2c1880402010, 5: 0xc68d342cc0803020, 6: 0xb9678d4bb0608040,
        7: 0xdeb9c68dd0b0c080}


# ---------------------------------------------------------------------------------------------
# 5. Lenstra's division (answer 12, p.73): x = F a ^ b with F = 2^(2^n), a, b < F;
#    x' = x (x) (x ^ a) = (2^(2^n - 1) (x) a (x) a) ^ (b (x) (a ^ b)) < F;
#    1/x = (1/x') (x) (x ^ a), recursively.
# ---------------------------------------------------------------------------------------------
def field_half(x):
    """Smallest h (power of 2, or 0) with x < 2^(2h); returns h (F = 2^h)."""
    h = 1
    while (1 << (2 * h)) <= x:
        h *= 2
    return h


def nim_inv(x):
    if x == 0:
        raise ZeroDivisionError
    if x == 1:
        return 1
    h = field_half(x)
    if x < (1 << h):  # already in the smaller field
        return nim_inv_in(x, h)
    return nim_inv_in(x, 2 * h)


def nim_inv_in(x, width):
    # x < 2^width, width a power of 2 (>= 2 here)
    if x < 2:
        return x
    if width == 1:
        return 1
    half = width // 2
    a, b = x >> half, x & ((1 << half) - 1)
    if a == 0:
        return nim_inv_in(b, half)
    conj = x ^ a
    xp = nim_mul(x, conj)
    assert xp < (1 << half), (x, xp)
    return nim_mul(nim_inv_in(xp, half), conj)


def nim_pow(x, e):
    r = 1
    while e:
        if e & 1:
            r = nim_mul(r, x)
        x = nim_mul(x, x)
        e >>= 1
    return r


# ---------------------------------------------------------------------------------------------
# 6. Second-order nim (exercise 13, p.52; answer p.73).  Piles a_1..a_k.  Moves: reduce some a_j;
#    or reduce a_j and replace a_i (i < j) by any nonnegative integer.  Claimed: player to move
#    wins iff a_2^...^a_k != 0 or a_1 != a_3 ^ (2(x)a_4) ^ ... ^ ((k-2)(x)a_k).
# ---------------------------------------------------------------------------------------------
def p_position(a):
    k = len(a)
    s1 = 0
    for j in range(1, k):
        s1 ^= a[j]
    s2 = 0
    for j in range(2, k):
        s2 ^= nim_mul(j - 1, a[j])  # a[j] is a_{j+1}; coefficient (j+1)-2 = j-1
    return s1 == 0 and a[0] == s2


def moves(a, bound):
    """All moves with any replaced pile value < bound (see LOG for why bounding is complete)."""
    k = len(a)
    for j in range(k):
        for v in range(a[j]):
            b = list(a)
            b[j] = v
            yield tuple(b)
            for i in range(j):
                for w in range(bound):
                    if w != a[i]:
                        c = list(b)
                        c[i] = w
                        yield tuple(c)


def main():
    random.seed(20261206)

    # (1) definition table and printed small products
    N = 64
    T = mex_table(N)
    check("ex10 p.52 definition: mex table == efficient product for all x,y < %d" % N,
          all(T[x][y] == nim_mul(x, y) for x in range(N) for y in range(N)))
    printed = {(2, 2): 3, (2, 4): 8, (4, 4): 6, (2, 8): 12, (4, 8): 11, (8, 8): 13}
    check("ans10 p.72 printed products 2(x)2=3, 2(x)4=8, 4(x)4=6, 2(x)8=12, 4(x)8=11, 8(x)8=13",
          all(T[x][y] == v for (x, y), v in printed.items()))
    check("ans10 p.72 8 = 2 (x) 4", nim_mul(2, 4) == 8)

    # OEIS A051775 leading terms as read 2026-12-06 (nim-product table by antidiagonals)
    a051775 = [0, 0, 0, 0, 1, 0, 0, 2, 2, 0, 0, 3, 3, 3, 0, 0, 4, 1, 1, 4, 0, 0, 5, 8, 2, 8, 5, 0, 0, 6, 10,
               12, 12, 10, 6, 0, 0, 7, 11, 15, 6, 15, 11, 7, 0, 0, 8, 9, 13, 2, 2, 13, 9, 8, 0]
    ours = []
    d = 0
    while len(ours) < len(a051775):
        for n in range(d + 1):
            ours.append(T[n][d - n])
        d += 1
    check("OEIS A051775 first %d terms (antidiagonals) == mex table" % len(a051775),
          ours[:len(a051775)] == a051775)

    # (2) field laws exhaustively on 0..255 (efficient product), associativity sampled
    M = [[nim_mul(x, y) for y in range(256)] for x in range(256)]
    check("ans10(i) commutativity, 0y=0, 1y=y on 0..255",
          all(M[x][y] == M[y][x] for x in range(256) for y in range(256))
          and all(M[0][y] == 0 and M[1][y] == y for y in range(256)))
    check("ans10(iii) distributivity x(y^z)=xy^xz on 0..255 (all triples with x<64)",
          all(M[x][y ^ z] == M[x][y] ^ M[x][z] for x in range(64) for y in range(256) for z in range(256)))
    check("ans10(iv) associativity on 0..63 exhaustively",
          all(M[M[x][y]][z] == M[x][M[y][z]] for x in range(64) for y in range(64) for z in range(64)))
    check("ans10(ii) no zero divisors and every nonzero x<256 has an inverse in 0..255",
          all(any(M[x][y] == 1 for y in range(256)) for x in range(1, 256)))
    for n in range(4):
        F = 1 << (1 << n)
        check("ans10(v) subfield: x,y < 2^(2^%d) implies x(x)y < 2^(2^%d)" % (n, n),
              all(M[x][y] < F for x in range(F) for y in range(F)))
        if F < 256:
            check("ans10(v) 2^(2^%d) (x) y = 2^(2^%d) y for y < 2^(2^%d)" % (n, n, n),
                  all(M[F][y] == F * y for y in range(F)))
            check("ans10(v) 2^(2^%d) (x) 2^(2^%d) = (3/2) 2^(2^%d)" % (n, n, n),
                  M[F][F] == 3 * F // 2)
    # large Fermat 2-powers with the efficient product, 64- and 128-bit
    for n in range(4, 7):
        F = 1 << (1 << n)
        ok = nim_mul(F, F) == 3 * F // 2 and all(
            nim_mul(F, y) == F * y for y in [random.randrange(F) for _ in range(200)])
        check("ans10(v) F=2^(2^%d): F(x)F=3F/2 and F(x)y=Fy (200 random y<F)" % n, ok)
    check("ans10 answer note: msb(x(x)x) == msb(x) for 1 <= x < 2^16",
          all(nim_mul(x, x).bit_length() == x.bit_length() for x in range(1, 1 << 16)))
    # associativity and distributivity on random 64-bit words
    ok = True
    for _ in range(300):
        x, y, z = (random.getrandbits(64) for _ in range(3))
        ok &= nim_mul(nim_mul(x, y), z) == nim_mul(x, nim_mul(y, z))
        ok &= nim_mul(x, y ^ z) == nim_mul(x, y) ^ nim_mul(x, z)
    check("field laws on 300 random 64-bit triples (assoc, distrib)", ok)

    # (3) Q_n matrices
    Q2 = [[1, 0, 1, 1], [0, 1, 1, 0], [1, 0, 0, 0], [0, 1, 0, 0]]
    Q3 = [[1, 1, 0, 1], [1, 0, 1, 1], [1, 1, 0, 0], [1, 0, 0, 0]]
    check("ans10 p.72 printed Q_1 = ((1,1),(1,0))", Q(1) == [[1, 1], [1, 0]])
    check("ans10 p.72 printed Q_2 reproduced by the recursion", Q(2) == Q2)
    check("ans10 p.72 printed Q_3 = Q_2 diag(Q_1,Q_1) = R_2 reproduced", Q(3) == Q3 and R(2) == Q3)
    ok = True
    for n in range(0, 32):
        for _ in range(40):
            x = random.getrandbits(64)
            ok &= apply_Q(n, x, 64) == nim_mul(x, 1 << n)
    check("ans10 Q_n on blocks (row-vector convention) == x (x) 2^n for n < 32, 40 random 64-bit x each", ok)
    QT = [list(r) for r in zip(*Q(2))]
    check("convention: column-vector reading y = Q_2 x does NOT give x (x) 4 (Q_2 is not symmetric)",
          any(sum(((x >> (3 - j)) & 1) & QT[j][i] for j in range(4)) % 2 != (nim_mul(x, 4) >> (3 - i)) & 1
              for x in range(16) for i in range(4)))
    check("ans10 R_{m+1} = Q_{2^(m+1)-1} for m < 4", all(R(m + 1) == Q((1 << (m + 1)) - 1) for m in range(4)))

    # (4) MXOR constants
    for j, q in QHEX.items():
        ok = all(mxor(q, x) == nim_mul(x, 1 << j) for x in range(256))
        ok &= all(mxor(q, x) == nim_mul(x, 1 << j) for x in (random.getrandbits(64) for _ in range(500)))
        check("ans10 p.73 MXOR y,q_%d,x == x (x) 2^%d (all bytes, 500 random octabytes)" % (j, j), ok)
    # DERIVED: q_j is the octabyte whose byte i is 2^i (x) 2^j; the scheme extends to any byte c
    ok = all(QHEX[j] == sum(nim_mul(1 << i, 1 << j) << (8 * i) for i in range(8)) for j in QHEX)
    check("DERIVED q_j byte i == 2^i (x) 2^j (explains the printed constants)", ok)
    ok = True
    for c in range(256):
        qc = sum(nim_mul(1 << i, c) << (8 * i) for i in range(8))
        for _ in range(8):
            x = random.getrandbits(64)
            ok &= mxor(qc, x) == nim_mul(x, c)
    check("DERIVED one MXOR multiplies an octabyte by any byte constant c (256 c x 8 random)", ok)

    # (5) Lenstra's criterion (exercise 11, answer 11)
    def lenstra(m, n):
        A = 0
        for e in range(m.bit_length()):
            if (m >> e) & 1:
                A |= e
        B = 0
        for e in range(n.bit_length()):
            if (n >> e) & 1:
                B |= e
        return (A & B) == 0
    ok = all((M[m][n] == m * n) == lenstra(m, n) for m in range(1, 256) for n in range(1, 256))
    ok &= all((nim_mul(m, n) == m * n) == lenstra(m, n)
              for m, n in ((random.getrandbits(20) | 1, random.getrandbits(20) | 1) for _ in range(3000)))
    check("ans11 p.73 m(x)n == mn iff (a_s|...|a_1)&(b_t|...|b_1) == 0 (all m,n<256; 3000 random 20-bit)", ok)

    # (6) Lenstra's division (exercise 12, answer 12)
    ok = True
    for x in range(1, 1 << 16):
        h = field_half(x)
        if x >= (1 << h):
            F = 1 << h
            a, b = x >> h, x & (F - 1)
            xp = nim_mul(x, x ^ a)
            alt = nim_mul(nim_mul(1 << (h - 1), a), a) ^ nim_mul(b, a ^ b)
            ok &= xp < F and xp == alt
    check("ans12 p.73 x' = x(x)(x^a) = (2^(2^n-1)(x)a(x)a) ^ (b(x)(a^b)) < 2^(2^n), all x < 2^16", ok)
    check("ex12 hint: x < 2^(2^(n+1)) => x (x) (x ^ (x >> 2^n)) < 2^(2^n), all x < 2^16",
          all(nim_mul(x, x ^ (x >> field_half(x))) < (1 << field_half(x)) for x in range(4, 1 << 16)))
    ok = all(nim_mul(x, nim_inv(x)) == 1 for x in range(1, 1 << 16))
    ok &= all(nim_mul(x, nim_inv(x)) == 1 for x in (random.getrandbits(64) | 1 for _ in range(500)))
    check("ans12 Lenstra division: x (x) inv(x) == 1 for all 0 < x < 2^16 and 500 random 64-bit", ok)
    ok = all(nim_inv(x) == nim_pow(x, (1 << 64) - 2) for x in (random.getrandbits(64) | 2 for _ in range(60)))
    check("cross-check: Lenstra inverse == x^(2^64-2) (Fermat in GF(2^64)), 60 random", ok)

    # (7) Second-order nim (exercise 13)
    ex = (7, 5, 0, 5)
    bound = 16
    win_moves = [b for b in set(moves(ex, bound)) if p_position(b)]
    check("ex13 p.52 example (7,5,0,5) is a win and the only winning move is to (7,5,6,3)",
          (not p_position(ex)) and win_moves == [(7, 5, 6, 3)], "winning moves found: %s" % win_moves)
    # Inductive consistency on all states with k=4 piles < 16; replacement values < 16 suffice
    # (DERIVED: a replaced pile w >= 16 with all other piles < 16 makes a_2^...^a_k >= 16, or, for
    # i = 1, a_1 >= 16 > the RHS; so such successors are never P-positions).
    k, B = 4, 16
    okP = okN = True
    nP = 0
    for a in itertools.product(range(B), repeat=k):
        P = p_position(a)
        if P:
            nP += 1
            okP &= not any(p_position(b) for b in moves(a, B))
        else:
            okN &= any(p_position(b) for b in moves(a, B))
    check("ex13 characterisation consistent on all 4-pile states < 16: P -> only N; N -> some P (%d P-positions)" % nP,
          okP and okN)
    # k = 5, piles < 8 (field {0..15} closed; coefficient 3 (x) a_5)
    okP = okN = True
    for a in itertools.product(range(8), repeat=5):
        P = p_position(a)
        succ = moves(a, 16)
        if P:
            okP &= not any(p_position(b) for b in succ)
        else:
            okN &= any(p_position(b) for b in succ)
    check("ex13 characterisation consistent on all 5-pile states < 8 (replacements < 16)", okP and okN)

    # (8) DERIVED / interpretation (ours, not in pf1a): the P-positions of second-order nim are
    # the kernel of the 2 x k matrix with columns (0,1) for a_1 and (1, j-2) for a_j (j >= 2),
    # a linear map over the subfield GF(F) of Conway's field.  Any two columns are independent
    # (they are distinct points (0:1), (1:c) of the projective line), so the P-positions form a
    # [k, k-2, 3] MDS code over GF(F) when k - 1 <= F.  Minimum distance 3 is exactly "no move
    # (which changes at most two piles) joins two P-positions".
    for k, F in ((4, 16), (5, 16), (5, 4)):
        P = [a for a in itertools.product(range(F), repeat=k) if p_position(a)]
        lin = all(p_position(tuple(x ^ y for x, y in zip(a, b))) for a in P[:64] for b in P[:64])
        lin &= all(p_position(tuple(nim_mul(c, x) for x in a)) for a in P[:200] for c in range(F))
        dmin = min(sum(x != y for x, y in zip(a, b)) for i, a in enumerate(P[:600]) for b in P[i + 1:])
        check("ex13 consequence (ours): k=%d piles < %d: |P| = %d = F^(k-2), closed under nim sum and "
              "nim scaling, min Hamming distance %d" % (k, F, len(P), dmin),
              len(P) == F ** (k - 2) and lin and dmin == 3)

    # Length limit: coefficients j-2 must lie in GF(F), i.e. k - 2 < F.  For k = 6 with piles < 4
    # the coefficient 4 is outside GF(4); every P-position then has a_6 = 0 (a shortened code).
    P = [a for a in itertools.product(range(4), repeat=6) if p_position(a)]
    check("ex13 consequence (ours): k=6 piles < 4 (coefficient 4 outside GF(4)): |P| = 4^3 and a_6 = 0 throughout",
          len(P) == 64 and all(a[5] == 0 for a in P))

    print("\n".join(LOG))
    print("\n%d checks, %d failures" % (len(LOG), len(FAILS)))
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
