#!/usr/bin/env python3
"""Executed checks: pf1a (90), (91), (93) and the (62) byte-sum step, composed into an
in-word byte rank and byte select; plus a pointer-jumping (Wyllie list-ranking) inverse BWT
that uses only that rank. Written from the printed formulas (pf1a pp.11-12, 20-21), not from
any earlier investigation's code.

Notation (ours, restating pf1a): words are 64-bit, bytes x_7..x_0 little-endian,
h = #8080808080808080, l = #0101010101010101 (pf1a (87)-(88)), L = l.
  (90)  t = h & (x - l) & ~x                      Mycroft's test (flags the rightmost zero byte)
  (91)  t = h & ~(x | ((x | h) - l))              exact: t_j = 128 [x_j = 0]
  (93)  t = h & ~<x ~y z>, z = (x | h) - (y & ~h) exact: t_j = 128 [x_j < y_j]
  (62)  last step: (L * w) mod 2^64 >> 56 sums the eight bytes of w when the sum fits in a byte.
Composition (ours; the draft does not state it):
  eq(x, c)        = (91)(x xor c*L)                  flags bytes equal to c
  rank(x, c, i)   = ((eq(x, c) & below(i)) >> 7) * L >> 56   count of c among x_0..x_{i-1}
  select(x, c, k) = number of bytes j with prefix(j) < k, where prefix = ((eq >> 7) * L) mod 2^64
                    holds in byte j the count of c among x_0..x_j, and the comparison is (93)
                    with y = k*L; returns the byte index of the k-th c (1 <= k <= count).
Usage: rank_select.py [SEED]   prints a check log; exit status 1 on any failure.
"""
import random
import sys

M = (1 << 64) - 1
H = 0x8080808080808080
L = 0x0101010101010101


def t90(x):
    return H & ((x - L) & M) & (~x & M)


def t91(x):
    return H & (~(x | (((x | H) - L) & M)) & M)


def median(a, b, c):
    return (a & b) | (b & c) | (a & c)


def t93(x, y):
    z = ((x | H) - (y & ~H & M)) & M
    return H & (~median(x, ~y & M, z) & M)


def bytesum(w):  # (62)'s final step
    return ((w * L) & M) >> 56


def below(i):  # bytes 0..i-1
    return (1 << (8 * i)) - 1 if i < 8 else M


def eq(x, c):
    return t91(x ^ (c * L))


def rank(x, c, i):
    return bytesum((eq(x, c) & below(i)) >> 7)


def select(x, c, k):
    prefix = ((eq(x, c) >> 7) * L) & M
    return bytesum(t93(prefix, k * L) >> 7)


def lanes(x):
    return [(x >> (8 * j)) & 255 for j in range(8)]


def put(x, j, v):
    return (x & ~(255 << (8 * j)) & M) | (v << (8 * j))


def naive_flags(x, pred):
    return sum(128 << (8 * j) for j, b in enumerate(lanes(x)) if pred(b, j))


def main():
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261208
    rng = random.Random(seed)
    fails = 0
    log = []

    def report(name, n, bad):
        nonlocal fails
        fails += bad
        log.append(f"{name}\tchecks={n}\tfailures={bad}")

    # (91): every byte pair in adjacent lanes (0,1), (3,4), (6,7), four backgrounds each.
    n = bad = 0
    backs = [0, M, rng.getrandbits(64), rng.getrandbits(64) & 0x00FF00FF00FF00FF]
    for (j0, j1) in ((0, 1), (3, 4), (6, 7)):
        for bg in backs:
            for a in range(256):
                for b in range(256):
                    x = put(put(bg, j0, a), j1, b)
                    n += 1
                    bad += t91(x) != naive_flags(x, lambda v, j: v == 0)
    report("(91) exact zero-byte flags, all byte pairs in 3 lane pairs x 4 backgrounds", n, bad)

    # (91) and (90) on random words with planted zero bytes; (90) is only required to flag
    # the rightmost zero byte, so we count how often its full flag set is wrong.
    n = bad = wrong90 = right_rho90 = 0
    for _ in range(200000):
        x = rng.getrandbits(64)
        for j in range(8):
            if rng.random() < 0.25:
                x = put(x, j, 0)
        exact = naive_flags(x, lambda v, j: v == 0)
        n += 1
        bad += t91(x) != exact
        f90 = t90(x)
        wrong90 += f90 != exact
        if exact:
            right_rho90 += (f90 & -f90) == (exact & -exact)
        else:
            right_rho90 += f90 == 0
    report("(91) exact zero-byte flags, 200000 random words with planted zeros", n, bad)
    report("(90) rightmost zero byte (or none) agrees, same words", n, n - right_rho90)
    log.append(f"(90) full flag set differs from exact (expected; why rank needs (91))\twords={n}\tdiffering={wrong90}")

    # (93): every (x_j, y_j) pair in lanes 0, 3, 7 against four random backgrounds.
    n = bad = 0
    for j in (0, 3, 7):
        for _ in range(4):
            bx, by = rng.getrandbits(64), rng.getrandbits(64)
            for a in range(256):
                for b in range(256):
                    x, y = put(bx, j, a), put(by, j, b)
                    n += 1
                    want = naive_flags(x, lambda v, i: v < lanes(y)[i])
                    bad += t93(x, y) != want
    report("(93) exact bytewise x_j < y_j, all byte pairs in lanes 0,3,7 x 4 backgrounds", n, bad)

    # rank and select: every c, words drawn so c is frequent, every i and k.
    n = bad = 0
    for c in range(256):
        for _ in range(64):
            x = 0
            for j in range(8):
                x = put(x, j, c if rng.random() < 0.5 else rng.randrange(256))
            ls = lanes(x)
            for i in range(9):
                n += 1
                bad += rank(x, c, i) != ls[:i].count(c)
            pos = [j for j, v in enumerate(ls) if v == c]
            for k in range(1, len(pos) + 1):
                n += 1
                bad += select(x, c, k) != pos[k - 1]
    report("byte rank (91)+(62) and select (91)+(62)+(93), all 256 c, 64 words each, all i and k", n, bad)

    # Bridge (ours, not Knuth): inverse BWT by pointer jumping over LF, using only rank().
    n = bad = rounds_max = 0
    for trial in range(300):
        size = rng.randrange(1, 400)
        alpha = rng.choice([2, 4, 26, 255])
        s = bytes(rng.randrange(1, alpha + 1) for _ in range(size)) + b"\x00"  # sentinel
        rots = sorted(range(len(s)), key=lambda r: s[r:] + s[:r])
        bwt = bytes(s[(r - 1) % len(s)] for r in rots)
        out, rounds = ibwt_pointer_jumping(bwt)
        rounds_max = max(rounds_max, rounds)
        n += 1
        bad += out != s
    report("bridge (ours): inverse BWT by Wyllie list ranking over LF with word rank, 300 random texts", n, bad)
    log.append(f"bridge pointer-jumping rounds, max over texts of length <= 400\t{rounds_max}")

    print("\n".join(log))
    print(f"TOTAL failures={fails}")
    sys.exit(1 if fails else 0)


def ibwt_pointer_jumping(bwt):
    """LF(i) = C[c] + rank_c(bwt, i) with rank assembled from 8-byte words by rank() above;
    then Wyllie list ranking on the successor LF (distance to the sentinel row) gives each row's
    text position in ceil(lg n) rounds of independent updates."""
    n = len(bwt)
    words = [int.from_bytes(bwt[w:w + 8].ljust(8, b"\x00"), "little") for w in range(0, n, 8)]
    blk = {}  # per-word cumulative counts, built from rank() over whole words
    counts = [0] * 256
    for w, x in enumerate(words):
        blk[w] = counts[:]
        valid = min(8, n - 8 * w)
        for c in set(bwt[8 * w:8 * w + valid]):
            counts[c] += rank(x, c, valid)
    C, acc = [0] * 256, 0
    for c in range(256):
        C[c], acc = acc, acc + counts[c]

    def occ(c, i):  # occurrences of c in bwt[0:i]
        w, r = divmod(i, 8)
        return (blk[w][c] if w < len(words) else counts[c]) + (rank(words[w], c, r) if r else 0)

    lf = [C[bwt[i]] + occ(bwt[i], i) for i in range(n)]
    # Row 0 is the rotation starting with the sentinel; LF steps one position left in the text.
    # Wyllie: dist[i] = steps from row i to row 0 along LF; independent updates per round.
    nxt = [None if i == 0 else lf[i] for i in range(n)]
    dist = [0 if i == 0 else 1 for i in range(n)]
    rounds = 0
    while any(p is not None for p in nxt):
        rounds += 1
        nd, nn = dist[:], nxt[:]
        for i in range(n):
            p = nxt[i]
            if p is not None:
                nd[i] = dist[i] + dist[p]
                nn[i] = nxt[p]
        dist, nxt = nd, nn
    # Row i is the rotation starting at text position p with p - dist[i] = n - 1 (mod n), the
    # sentinel's position; so its first symbol F[i] = s[p] with p = dist[i] - 1 (mod n).
    F = sorted(bwt)
    out = bytearray(n)
    for i in range(n):
        out[(dist[i] - 1) % n] = F[i]
    return bytes(out), rounds


if __name__ == "__main__":
    main()
