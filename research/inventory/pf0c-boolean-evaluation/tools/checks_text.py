#!/usr/bin/env python3
"""Execute the chains and formulas printed in pf0c Section 7.1.2 and recompute its small tables.

Every chain is our reading of a page render (operators from the image, since the text layer drops
them); executing it against the truth tables stated in the text is the check. Needs n4.json from
analyse_n4.py for cost lookups. Usage: checks_text.py WORKDIR
"""
import sys, json, math
from itertools import product

FULL = 0xFFFF
X4 = {1: 0x00FF, 2: 0x0F0F, 3: 0x3333, 4: 0x5555}
results = []


def check(label, got, printed):
    ok = got == printed
    results.append(ok)
    print(('ok  ' if ok else 'DIFF'), label, '| computed', got, '| printed', printed)


def tt(fun, n=4):
    """Truth table integer in the (11) convention from a Python predicate on bits x1..xn."""
    t = 0
    for i, xs in enumerate(product((0, 1), repeat=n)):
        if fun(*xs):
            t |= 1 << ((1 << n) - 1 - i)
    return t


def s16(t, n=4):
    return format(t, '0%db' % (1 << n))


def grouped(s):
    return ' '.join(s[i:i + 4] for i in range(0, len(s), 4))


def run(steps, x):
    """steps: list of (name, op, a, b) with op in &, &~ (a and not b), ~& (not a and b), |, ^."""
    v = dict(x)
    for name, op, a, b in steps:
        A, B = v[a], v[b]
        v[name] = {'&': A & B, '&~': A & ~B & FULL, '~&': ~A & B & FULL, '|': A | B, '^': A ^ B}[op]
    return v


def main():
    d = json.load(open(sys.argv[1] + '/n4.json'))
    C, L, D, phi = d['C'], d['L'], d['D'], d['phi']
    x = {k: v for k, v in X4.items()}
    # (2): both chains compute the mux x1 ? x2 : x3 (n = 3 truth tables, 8 bits)
    X3 = {1: 0x0F, 2: 0x33, 3: 0x55}
    mux = tt(lambda a, b, c: b if a else c, 3)
    v = X3.copy(); v[4] = v[1] & v[2]; v[5] = ~v[1] & v[3] & 0xFF; v[6] = v[4] | v[5]
    w = X3.copy(); w[4] = w[2] ^ w[3]; w[5] = w[1] & w[4]; w[6] = w[3] ^ w[5]
    check('p.0 (2): both chains give the mux', (v[6] == mux, w[6] == mux), (True, True))
    # (5), (6): the 'random' function 1100 1001 0000 1111 (first 16 bits of pi)
    f5 = int('1100100100001111', 2)
    g6 = tt(lambda a, b, c, e: ((((b & (1 - e)) ^ (1 - c)) & (1 - a)) ^ b))
    check('p.2 (6) evaluates the function of (5)', s16(g6), '1100100100001111')
    check('p.2: C of that function at most 4 (exact C)', C[f5], 4)
    # (7): S2 chain with its printed truth tables
    v = run([(5, '^', 1, 3), (6, '^', 1, 2), (7, '^', 3, 4), (8, '|', 5, 6), (9, '^', 6, 7), (10, '&~', 8, 9)], x)
    printed7 = {5: '0011 0011 1100 1100', 6: '0000 1111 1111 0000', 7: '0110 0110 0110 0110',
                8: '0011 1111 1111 1100', 9: '0110 1001 1001 0110', 10: '0001 0110 0110 1000'}
    check('p.2 (7) step truth tables', {k: grouped(s16(v[k])) for k in printed7}, printed7)
    S = lambda ks: tt(lambda *b: sum(b) in ks)
    check('p.2 (7) result is S2', v[10], S({2}))
    # (8) formula has cost 7 as a formula; L(S2) = 7, C(S2) = 6
    f8 = tt(lambda a, b, c, e: ((a & b) | (c & e)) ^ ((a | b) & (c | e)))
    check('p.2 (8) equals S2', f8, S({2}))
    check('p.3: C(S2), L(S2)', (C[S({2})], L[S({2})]), (6, 7))
    # Fig. 9 claims: all symmetric functions optimal with min depth, except S23 and S12 (cost 6 cannot pair with depth 3)
    dac = d['depth_at_cost']
    bad = []
    for ks in range(1, 16):  # normal symmetric functions: 0 not in the set; sets over {1..4}
        K = {k for k in range(1, 5) if (ks >> (k - 1)) & 1}
        f = S(K)
        if C[f] <= 6 and dac[f][C[f]] > D[f]:
            bad.append(''.join(map(str, sorted(K))))
    check('p.3: symmetric S_K (0 not in K) whose cost-C chains all exceed depth D', sorted(bad), ['12', '23'])
    check('p.3 (9): D(S23) = 3', D[S({2, 3})], 3)
    # (13) minimum-memory median and exercise 13's truth tables (n = 3, 8 bits)
    a1, a2, a3 = 0x0F, 0x33, 0x55
    a1 = a1 ^ a2; a3 = a3 & a1; a2 = a2 & ~a1 & 0xFF; a3 = a3 | a2
    check('p.5 (13): registers after the four steps', (format(a1, '08b'), format(a2, '08b'), format(a3, '08b')),
          ('00111100', '00000011', '00010111'))
    # (18): C = 6 (and minimum memory needs 7: in analyse_n4.py)
    f18 = tt(lambda a, b, c, e: (a | b) ^ (c | e) ^ (a & b & c & e))
    g18 = tt(lambda a, b, c, e: a ^ (c | e) ^ (b & ((1 - a) | (c & e))))
    check('p.7 (18) formula equals the function', g18, f18)
    # (19): six steps for (<x1x2x3> or x4) xor (x1 x2 x3)
    v = run([(5, '&', 1, 2), (6, '|', 1, 2), (7, '^', 3, 5), (8, '&~', 4, 5), (9, '&', 6, 7), (10, '|', 8, 9)], x)
    f19 = tt(lambda a, b, c, e: (int(a + b + c >= 2) | e) ^ (a & b & c))
    check('p.8 (19) computes the function and it has cost 6', (v[10] == f19, C[f19]), (True, 6))
    # (23): full adder in five steps
    X3 = {1: 0x0F, 2: 0x33, 3: 0x55}
    v = X3.copy(); v[4] = v[1] ^ v[2]; v[5] = v[3] ^ v[4]; v[6] = v[3] & v[4]; v[7] = v[1] & v[2]; v[8] = v[6] | v[7]
    z1 = tt(lambda a, b, c: a + b + c >= 2, 3); z0 = tt(lambda a, b, c: (a + b + c) & 1, 3)
    check('p.11 (23): full adder', (v[8] == z1, v[5] == z0), (True, True))
    # (28): s(n); (30): t(n)
    s = [0]
    for n in range(1, 21):
        s.append(5 * (n // 2) - 3 * (n % 2 == 0) + s[n // 2])
    check('p.12 (28): s(1..20)', s[1:], [0, 2, 5, 9, 12, 17, 20, 26, 29, 34, 37, 44, 47, 52, 55, 63, 66, 71, 74, 81])
    check('p.12: s(n) < 5n for n <= 20', all(s[n] < 5 * n for n in range(1, 21)), True)
    check('p.12: s(15) + 7 = 62', s[15] + 7, 62)
    t = {0: 0, 1: 0}
    for n in range(2, 41):
        t[n] = 2 ** n + t[(n + 1) // 2] + t[n // 2]
    ratio = [round((t[n] - 2 ** n) / 2 ** (n / 2), 3) for n in (10, 20, 30, 40)]
    print('info p.13 (30): (t(n) - 2^n) / 2^(n/2) at n = 10, 20, 30, 40:', ratio, '(bounded, consistent with O(2^(n/2)))')
    # (36): 6-bit primes in the 4 x 16 array (rows x1x2, columns x3x4x5x6)
    isprime = lambda m: m > 1 and all(m % p for p in range(2, int(m ** .5) + 1))
    rows = [''.join(str(int(isprime(16 * r + c))) for c in range(16)) for r in range(4)]
    check('p.14 (36): prime array rows', rows, ['0011010100010100', '0101000100000101', '0000010001010001', '0000010000010100'])
    # (42) seven-segment truth tables and costs; (44) with don't-cares
    seg = {'a': '1011011111100011', 'b': '1111100111100100', 'c': '1101111111110100', 'd': '1011011011011110',
           'e': '1010001010111111', 'f': '1000111111110011', 'g': '0011111011111111'}
    check('p.17: C(a..g)', {k: C[int(v, 2)] for k, v in seg.items()},
          {'a': 5, 'b': 6, 'c': 6, 'd': 6, 'e': 5, 'f': 5, 'g': 4})
    part = {'a': '1011011111**', 'b': '1111100111**', 'c': '1101111111**', 'd': '1011011011**',
            'e': '1010001010**', 'f': '1000111*11**', 'g': '0011111011**'}

    def pcost(pat):
        pat = pat + '*' * (16 - len(pat))
        stars = [i for i, ch in enumerate(pat) if ch == '*']
        best = 99
        for bits in product('01', repeat=len(stars)):
            q = list(pat)
            for i, b in zip(stars, bits):
                q[i] = b
            best = min(best, C[int(''.join(q), 2)])
        return best
    check('p.18: costs with don\'t-cares', {k: pcost(v) for k, v in part.items()},
          {'a': 3, 'b': 2, 'c': 2, 'd': 5, 'e': 2, 'f': 3, 'g': 4})
    # (43): 22-step chain; outputs are normalizations (complements of a..f, g itself)
    st = [(5, '^', 2, 3), (6, '~&', 1, 4), (7, '&~', 3, 6), (8, '^', 1, 2), (9, '^', 4, 5), (10, '~&', 7, 8),
          (11, '^', 9, 10), (12, '&', 5, 11), (13, '^', 1, 7), (14, '^', 5, 6), (15, '|', 7, 12), (16, '|', 1, 5),
          (17, '|', 5, 6), (18, '&', 9, 10), (19, '&', 3, 9), (20, '&~', 14, 19), (21, '^', 7, 12), (22, '~&', 8, 15),
          (23, '&~', 9, 13), (24, '|', 6, 18), (25, '~&', 8, 17), (26, '|', 7, 16)]
    v = run(st, x)
    outs = {'a': 20, 'b': 21, 'c': 22, 'd': 23, 'e': 24, 'f': 25, 'g': 26}
    got = {k: s16(v[i] ^ (0 if k == 'g' else FULL)) for k, i in outs.items()}
    check('p.17 (43): 22 steps give a..g (a..f complemented)', got, seg)
    # (45): 13-step chain for the don't-care version
    st = [(5, '^', 1, 2), (6, '&~', 3, 4), (7, '^', 1, 3), (8, '&~', 2, 6), (9, '|', 3, 4), (10, '|', 4, 8),
          (11, '^', 7, 8), (12, '^', 4, 11), (13, '&', 10, 12), (14, '~&', 3, 13), (15, '&~', 2, 13), (16, '~&', 2, 6),
          (17, '~&', 5, 9)]
    v = run(st, x)
    outs = {'a': 14, 'b': 15, 'c': 16, 'd': 13, 'e': 10, 'f': 17, 'g': 11}
    agree = {}
    for k, i in outs.items():
        val = s16(v[i] ^ (0 if k == 'g' else FULL))
        pat = part[k] + '*' * 4
        agree[k] = all(p == '*' or p == q for p, q in zip(pat, val))
    check('p.18 (45): 13 steps match every specified value of (44)', agree, {k: True for k in outs})
    hexes = [format(v[i], '04x') for i in range(5, 18)]
    check('answer 57 (p.48): truth tables of x5..x17 in hex', hexes,
          ['0ff0', '2222', '33cc', '0d0d', '7777', '5d5d', '3ec1', '6b94', '4914', '4804', '060b', '2020', '7007'])
    # footprint of function e (normalized), p.17: first steps x1^x4, x2&~x3, x2|x3
    names = []
    i = 0
    for j in range(1, 5):
        for k in range(j + 1, 5):
            for op in ('&', '&~', '~&', '|', '^'):
                names.append('x%d%sx%d' % (j, op, k)); i += 1
    e_norm = int(seg['e'], 2) ^ FULL
    fp = [names[b] for b in range(30) if (phi[e_norm] >> b) & 1]
    check('p.17: footprint of e', sorted(fp), sorted(['x1^x4', 'x2&~x3', 'x2|x3']))
    a_norm = int(seg['a'], 2) ^ FULL
    fp = [names[b] for b in range(30) if (phi[a_norm] >> b) & 1]
    check('p.17: footprint of a', sorted(fp), sorted(['x1^x3', 'x2&x3']))
    # answer 59: S-box (0,6,5,b,3,9,f,e,c,4,7,8,d,2,a,1), coordinate truth tables, costs, 17-step chain
    perm = [0x0, 0x6, 0x5, 0xb, 0x3, 0x9, 0xf, 0xe, 0xc, 0x4, 0x7, 0x8, 0xd, 0x2, 0xa, 0x1]
    coords = [sum(((perm[i] >> (3 - j)) & 1) << (15 - i) for i in range(16)) for j in range(4)]
    check('ex.59 (p.33): coordinate truth tables', [format(c, '04x') for c in coords], ['179a', '63e8', '5b26', '3e29'])
    check('ex.59: each coordinate has cost 7', [C[c] for c in coords], [7, 7, 7, 7])
    st = [(5, '|', 1, 4), (6, '^', 1, 3), (7, '^', 2, 4), (8, '~&', 4, 6), (9, '^', 3, 7), (10, '|', 2, 3),
          (11, '|', 8, 9), (12, '^', 1, 11), (13, '&~', 5, 9), (14, '&', 5, 12), (15, '&', 2, 6), (16, '&~', 2, 6),
          (17, '~&', 2, 3), (18, '^', 13, 15), (19, '&~', 11, 16), (20, '^', 12, 17), (21, '&~', 10, 14)]
    v = run(st, x)
    got = [v[i] in (c, c ^ FULL) for i, c in zip((18, 19, 20, 21), coords)]
    check('answer 59 (p.49): 17-step chain gives f1..f4 up to complement', got, [True] * 4)
    # Theorem S (32) arithmetic, exercise 48(a): least r with (r-1)! 2^(2^n) <= 2^(2r+1) (n+r-1)^(2r)
    rn = []
    for n in range(1, 17):
        r = 1
        while math.lgamma(r) / math.log(2) + 2 ** n > 2 * r + 1 + 2 * r * math.log2(n + r - 1):
            r += 1
        rn.append(r)
    check('answer 48(a) (p.47): r(n), n = 1..16', rn, [1, 1, 2, 3, 5, 9, 16, 29, 54, 99, 184, 343, 639, 1196, 2246, 4229])
    al = []
    for n in (11, 12, 13):
        r = 2 ** n // n
        l = (2 * r + 1) * math.log10(2) + 2 * r * math.log10(n + r - 1) - math.lgamma(r) / math.log(10) - 2 ** n * math.log10(2)
        al.append('%.1fe%d' % (10 ** (l - math.floor(l)), math.floor(l)))
    check('answer 46 (p.47): bounds on alpha(11), alpha(12), alpha(13) from (32)', al, ['7.6e7', '4.2e-6', '1.2e-38'])
    print('%d checks, %d disagreements' % (len(results), results.count(False)))


if __name__ == '__main__':
    main()
