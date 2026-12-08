"""Primitivity over GF(2) of Table 1's polynomials (pf2a p.23), by the multiplicative order of x.

Second, algebraic method for reproduce-and-verify--pf2a-debruijn-computed; independent of the
simulation in alg_a.c and of research/inventory/debruijn-operative-readback.

P of degree n is primitive iff x^(2^n-1) = 1 mod P and x^((2^n-1)/q) != 1 for every prime q
dividing 2^n-1 (an element of order 2^n-1 forces the quotient ring to be a field).
Polynomials are Python ints, bit i = coefficient of x^i.

usage: python3 -I prim.py  (prints TSV sections on stdout)
"""
import sys


def factor(N):
    ps, d = [], 2
    while d * d <= N:
        if N % d == 0:
            ps.append(d)
            while N % d == 0:
                N //= d
        d += 1 if d == 2 else 2
    if N > 1:
        ps.append(N)
    return ps


def mulmod(a, b, P, n):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> n & 1:
            a ^= P
    return r


def powx(e, P, n):
    r, base = 1, 2  # base = x
    if n == 1:
        base = 2 ^ P
    while e:
        if e & 1:
            r = mulmod(r, base, P, n)
        base = mulmod(base, base, P, n)
        e >>= 1
    return r


_fac = {}


def primitive(P, n):
    N = (1 << n) - 1
    if n not in _fac:
        _fac[n] = factor(N)
    if powx(N, P, n) != 1:
        return False
    return all(powx(N // q, P, n) != 1 for q in _fac[n])


def case1(n, s):
    return (1 << n) | (1 << s) | 1


def case2(n, s, t):
    # x^n + (x^s + 1)(x^t + 1) = x^n + x^(s+t) + x^s + x^t + 1
    return (1 << n) ^ (1 << (s + t)) ^ (1 << s) ^ (1 << t) ^ 1


def main():
    printed = {}
    for line in open(sys.argv[1]).read().splitlines()[1:]:
        f = line.split("\t")
        printed[int(f[0])] = (int(f[1]), int(f[2]) if f[2] else None)
    print("n\tprinted\tprinted_primitive\tcase1_all_s\tsmallest_case1\tsmallest_case2_lex\tagrees_smallest")
    for n in range(3, 33):
        s_p, t_p = printed[n]
        P = case1(n, s_p) if t_p is None else case2(n, s_p, t_p)
        ok = primitive(P, n)
        c1 = [s for s in range(1, n) if primitive(case1(n, s), n)]
        small1 = c1[0] if c1 else None
        small2 = None
        if not c1:
            for s in range(1, n):
                for t in range(s + 1, n - s):  # s < t, s + t < n
                    if primitive(case2(n, s, t), n):
                        small2 = (s, t)
                        break
                if small2:
                    break
        want = (s_p,) if t_p is None else (s_p, t_p)
        got = (small1,) if small1 is not None else small2
        print(f"{n}\t{':'.join(map(str, want))}\t{int(ok)}\t{','.join(map(str, c1)) or '-'}\t"
              f"{small1 if small1 is not None else '-'}\t{','.join(map(str, small2)) if small2 else '-'}\t"
              f"{int(tuple(got) == want)}")
    # n = 22 draft entry and erratum
    print()
    print("check\tvalue")
    print(f"n22_case2_1_7_primitive\t{int(primitive(case2(22, 1, 7), 22))}")
    print(f"n22_case1_1_primitive\t{int(primitive(case1(22, 1), 22))}")
    # n = 32: every case-2 pair, under two readings of the range
    pairs = [(s, t) for s in range(1, 32) for t in range(s + 1, 32 - s) if primitive(case2(32, s, t), 32)]
    print(f"n32_pairs_s<t_s+t<32\t{len(pairs)}\t{' '.join(f'{s},{t}' for s, t in pairs)}")
    pairs16 = [p for p in pairs if p[1] <= 16]
    print(f"n32_pairs_t<=16\t{len(pairs16)}")
    print(f"n32_case1_any\t{int(any(primitive(case1(32, s), 32) for s in range(1, 32)))}")


if __name__ == "__main__":
    main()
