#!/usr/bin/env python3
"""Reproduce pf0c Table 1 (p.5) and the n=4 claims around it from independent computations.

Reads the exact chain-cost file written by chains4.c; computes L(f) by Algorithm L (pf0c p.4),
D(f) by the depth variant (exercise 10), minimum-memory cost Cm(f) by the backward-computation
principle (pf0c p.6, (17)), and the 222 classes under permutation and complementation of
variables and complementation of the value (pf0c p.5, citing Table 7.1.1-5).
Usage: analyse_n4.py WORKDIR (holding c4.bin, c4canal.bin, U-full.txt, U-canal.txt from chains4.c and footprint.c)
"""
import sys, itertools, json
from collections import Counter

N, FULL = 4, 0xFFFF
X = [0x00FF, 0x0F0F, 0x3333, 0x5555]
OPS = [lambda a, b: a & b, lambda a, b: a & ~b & FULL, lambda a, b: ~a & b & FULL,
       lambda a, b: a | b, lambda a, b: a ^ b]


def bit(f, x):  # f(x) for x = (x1x2x3x4)_2, MSB-first convention of (11)
    return (f >> (15 - x)) & 1


def transform(f, p, c):
    """g(x) = f(y) where y_i = x_{p[i]} xor c_i."""
    g = 0
    for x in range(16):
        y = 0
        for i in range(4):
            if ((x >> (3 - p[i])) & 1) ^ ((c >> (3 - i)) & 1):
                y |= 1 << (3 - i)
        if bit(f, y):
            g |= 1 << (15 - x)
    return g


def classes():
    perms = list(itertools.permutations(range(4)))
    rep = [None] * 65536
    for f in range(65536):
        if rep[f] is not None:
            continue
        orbit = set()
        for p in perms:
            for c in range(16):
                g = transform(f, p, c)
                orbit.add(g); orbit.add(g ^ FULL)
        m = min(orbit)
        for g in orbit:
            rep[g] = m
    return rep


def algorithm_L():
    L = [None] * 65536
    L[0] = 0
    lists = [[x for x in X]]
    for x in X:
        L[x] = 0
    c = (1 << 15) - 1 - N
    r = 0
    while c > 0:
        r += 1
        new = []
        for j in range(0, r):
            k = r - 1 - j
            if j > k:
                break
            for gi, g in enumerate(lists[j]):
                hs = lists[k][gi + 1:] if j == k else lists[k]
                for h in hs:
                    for op in OPS:
                        f = op(g, h)
                        if L[f] is None:
                            L[f] = r; c -= 1; new.append(f)
        lists.append(new)
    for f in range(1 << 15, 65536):
        L[f] = L[f ^ FULL]
    return L


def depths():
    D = [None] * 65536
    D[0] = 0
    level = list(X)
    for x in X:
        D[x] = 0
    upto = list(X)
    d = 0
    while any(D[f] is None for f in range(1 << 15)):
        d += 1
        new = []
        for i, g in enumerate(upto):
            for h in upto[i + 1:]:
                for op in OPS:
                    f = op(g, h)
                    if D[f] is None:
                        D[f] = d; new.append(f)
        upto += new
    for f in range(1 << 15, 65536):
        D[f] = D[f ^ FULL]
    return D


def subst_tables(g):
    """All g(x1..x_{j-1}, xj op xk, x_{j+1}..xn) for j != k and the 5 normal ops (eq. (17))."""
    out = set()
    for j in range(4):
        for k in range(4):
            if j == k:
                continue
            for op in range(5):
                f = 0
                for x in range(16):
                    xj, xk = (x >> (3 - j)) & 1, (x >> (3 - k)) & 1
                    v = OPS[op](xj, xk) & 1
                    y = (x & ~(1 << (3 - j))) | (v << (3 - j))
                    if bit(g, y):
                        f |= 1 << (15 - x)
                out.add(f)
    return out


def min_memory():
    Cm = [None] * 65536
    frontier = [0] + list(X)
    for f in frontier:
        Cm[f] = 0
    r = 0
    while any(Cm[f] is None for f in range(1 << 15)):
        r += 1
        new = []
        for g in frontier:
            for f in subst_tables(g):
                if Cm[f] is None:
                    Cm[f] = r; new.append(f)
        frontier = new
    for f in range(1 << 15, 65536):
        Cm[f] = Cm[f ^ FULL]
    return Cm



PRINTED_T1 = {  # pf0c p.5 Table 1: value -> (classes, functions)
    'C': {0: (2, 10), 1: (2, 60), 2: (5, 456), 3: (20, 2474), 4: (34, 10624), 5: (75, 24184), 6: (72, 25008), 7: (12, 2720)},
    'L': {0: (2, 10), 1: (2, 60), 2: (5, 456), 3: (20, 2474), 4: (34, 10624), 5: (75, 24184), 6: (68, 24640), 7: (16, 3088)},
    'D': {0: (2, 10), 1: (2, 60), 2: (17, 1458), 3: (179, 56456), 4: (22, 7552)},
}
PRINTED_A20 = {  # pf0c p.40-41 answer 20 table: value -> (classes, functions), canalizing chains
    'Cc': {0: (2, 10), 1: (1, 48), 2: (2, 256), 3: (7, 940), 4: (9, 2336), 5: (24, 6464), 6: (30, 10616), 7: (61, 18984), 8: (45, 17680), 9: (37, 7882), 10: (4, 320)},
    'Uc': {0: (2, 10), 1: (1, 48), 2: (2, 256), 3: (7, 940), 4: (9, 2336), 5: (21, 6112), 6: (28, 9664), 7: (45, 15128), 8: (40, 14296), 9: (23, 8568), 10: (28, 5920), 11: (6, 1504), 12: (5, 576), 13: (3, 144), 14: (2, 34)},
    'Lc': {0: (2, 10), 1: (1, 48), 2: (2, 256), 3: (7, 940), 4: (7, 2048), 5: (20, 5248), 6: (23, 8672), 7: (37, 11768), 8: (27, 10592), 9: (33, 11536), 10: (16, 5472), 11: (30, 6304), 12: (3, 960), 13: (8, 1472), 14: (2, 96), 15: (4, 114)},
    'Dc': {0: (2, 10), 1: (1, 48), 2: (7, 684), 3: (59, 17064), 4: (151, 47634), 5: (2, 96)},
}


def lengths(ops, depth=False):
    """Algorithm L (pf0c p.4) with the given normal operators; depth=True is exercise 10's variant."""
    M = [None] * 65536
    M[0] = 0
    lists = [list(X)]
    for x in X:
        M[x] = 0
    r = 0
    while any(M[f] is None for f in range(1 << 15)):
        r += 1
        new = []
        pairs = [(r - 1, r - 1 - j) for j in range(r)] if depth else [(j, r - 1 - j) for j in range(r) if j <= r - 1 - j]
        for j, k in pairs:
            if depth and k > j:
                continue
            for gi, g in enumerate(lists[j]):
                hs = lists[k][gi + 1:] if j == k else lists[k]
                for h in hs:
                    for op in ops:
                        f = op(g, h)
                        if M[f] is None:
                            M[f] = r; new.append(f)
        lists.append(new)
    for f in range(1 << 15, 65536):
        M[f] = M[f ^ FULL]
    return M


def tally(M, reps):
    fc = Counter(M); cc = Counter(M[r] for r in reps)
    return {v: (cc[v], fc[v]) for v in sorted(fc)}


def read_cost(path):
    raw = open(path, 'rb').read()
    return [raw[8 * f] for f in range(65536)], [[raw[8 * f + 1 + c] for c in range(7)] for f in range(65536)]


def read_U(path):
    U, phi = [None] * 65536, [None] * 65536
    for line in open(path):
        f, u, p = line.split()
        f = int(f, 16); U[f] = int(u); phi[f] = int(p, 16)
        U[f ^ FULL] = int(u); phi[f ^ FULL] = int(p, 16)
    return U, phi


def report(name, got, printed):
    ok = got == printed
    print(('ok  ' if ok else 'DIFF'), name, got if not ok else '')
    if not ok:
        print('     printed', printed)
    return ok


def main():
    d = sys.argv[1]
    rep = classes()
    reps = sorted(set(rep))
    print('classes under permutation/complementation of variables and complementation:', len(reps))
    C, depc = read_cost(d + '/c4.bin')
    Cc, depcc = read_cost(d + '/c4canal.bin')
    L = lengths(OPS)
    D = lengths(OPS, depth=True)
    for f in range(65536):  # cost <= L; functions not reached by 6-step chains have L = 7, so C = 7
        if C[f] > 6:
            assert L[f] == 7
            C[f] = 7
        assert C[f] <= L[f]
    U, phi = read_U(d + '/U-full.txt')
    Uc, phic = read_U(d + '/U-canal.txt')
    Lc = lengths(OPS[:4]); Dc = lengths(OPS[:4], depth=True)
    Cm = min_memory()
    allok = True
    for name, M in (('C', C), ('L', L), ('D', D), ('U', U), ('Cm', Cm), ('Lc', Lc), ('Dc', Dc), ('Uc', Uc)):
        for f in range(65536):
            assert M[f] == M[rep[f]], (name, f)
    allok &= report('Table 1 C', tally(C, reps), PRINTED_T1['C'])
    allok &= report('Table 1 L', tally(L, reps), PRINTED_T1['L'])
    allok &= report('Table 1 D', tally(D, reps), PRINTED_T1['D'])
    print('footprint bound U equals exact C for every function:', U == C)
    allok &= U == C
    exc = Counter((C[r], Cm[r]) for r in reps if Cm[r] != C[r])
    print('classes with Cm != C (C, Cm): count', dict(exc), 'total', sum(exc.values()))
    allok &= dict(exc) == {(5, 6): 5, (6, 7): 8}
    print('Cm distribution (classes, functions) [not printed in pf0c]:', tally(Cm, reps))
    f18 = sum(1 << (15 - x) for x in range(16) if (lambda a, b, c, e: (a | b) ^ (c | e) ^ (a & b & c & e))(*[(x >> (3 - i)) & 1 for i in range(4)]))
    print('function (18): C, Cm, L =', C[f18], Cm[f18], L[f18])
    allok &= (C[f18], Cm[f18]) == (6, 7)
    # canalizing (exercise 20)
    allok &= report('ans.20 Uc', tally(Uc, reps), PRINTED_A20['Uc'])
    allok &= report('ans.20 Lc', tally(Lc, reps), PRINTED_A20['Lc'])
    allok &= report('ans.20 Dc', tally(Dc, reps), PRINTED_A20['Dc'])
    small = {v: x for v, x in tally(Cc, reps).items() if v <= 6}
    allok &= report('ans.20 Cc for Cc <= 6 (exact by enumeration)', small, {v: PRINTED_A20['Cc'][v] for v in range(7)})
    rest = sum(1 for f in range(65536) if Cc[f] > 6)
    print('functions with Cc > 6: computed', rest, 'printed', sum(PRINTED_A20['Cc'][v][1] for v in range(7, 11)))
    # cost-depth: least depth among chains of minimum cost, for C <= 6
    tradeoff = []
    for r in reps:
        if C[r] <= 6:
            dmin = depc[r][C[r]]
            if dmin > D[r]:
                tradeoff.append((r, C[r], D[r], dmin))
    print('classes (C <= 6) whose minimum-cost chains all exceed minimum depth:', len(tradeoff))
    for t in tradeoff:
        print('   rep %04x C=%d D=%d least depth at cost C=%d' % t)
    unresolved = [r for r in reps if C[r] == 7]
    print('classes with C = 7 (depth at cost 7 not resolved by the 6-step enumeration):', ['%04x' % r for r in unresolved],
          [D[r] for r in unresolved])
    open(d + '/c4exact.bin', 'wb').write(bytes(C))
    json.dump({'C': C, 'L': L, 'D': D, 'Cm': Cm, 'U': U, 'phi': phi, 'rep': rep, 'Cc': Cc, 'Lc': Lc, 'Dc': Dc, 'Uc': Uc,
               'depth_at_cost': depc}, open(d + '/n4.json', 'w'))
    print('ALL PRINTED VALUES REPRODUCED' if allok else 'SOME DISAGREEMENT')


if __name__ == '__main__':
    main()
