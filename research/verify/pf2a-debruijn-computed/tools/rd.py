"""Algorithms 7.2.1.1R and D (pf2a pp.24-25) as Python generator coroutines, with the base
case (54) and the family construction of exercise 96 as amended by err4f2.textxt:42
(S for n = 2, D when n > 2 is even, R when n is odd).

Checks, for reproduce-and-verify--pf2a-debruijn-computed (no code shared with
research/inventory/debruijn-operative-readback):
  rd_family    every family output is an m-ary de Bruijn cycle of order n, starting with n zeros,
               periodic with period m^n; counts of R, D, S coroutines against answer 96(a)
               closed forms; maximum activations per top-level digit against err4f2.textxt:105's
               2 floor(lg n) + 2 nu(n) - 3 (an activation = one resumption of any coroutine,
               the top-level one included)
  r_n1         Algorithm R on the order-1 cycle 0 1 ... m-1: de Bruijn of order 2 iff m mod 4 != 2
  counts       answer 96(a) closed forms against the construction for n = 2..4096
usage: python3 -I rd.py
"""
from math import gcd

ACT = [0]


def base54(m):
    seq = [0]
    for k in range(1, m):
        for j in range(k):
            seq += [j, k]
        seq.append(k)
    return seq[: m * m]


def gen_cycle(cyc):
    while True:
        for d in cyc:
            ACT[0] += 1
            yield d


def alg_R(f, m, n):
    # R1-R5; x = 0 initially, t = 0
    x, y, t = 0, 0, 0
    step = 1
    while True:
        if step == 1:
            ACT[0] += 1
            yield x  # R1 output
            if x != 0 and t >= n:
                step = 3
            else:
                step = 2
        if step == 2:
            y = next(f)
            step = 3
        if step == 3:
            t = t + 1 if y == 1 else 0
            # R4
            if t == n and x != 0:
                step = 2
                continue
            # R5
            x = (x + y) % m
            step = 1


def alg_D(f, f2, m, n, r):
    x, y, t = m, 0, 0
    x2, y2, t2 = m, 0, 0
    step = 1
    while True:
        if step == 1:
            if t != n or x >= r:
                y = next(f)
            # D2
            if x != y:
                x, t = y, 1
            else:
                t += 1
            step = 3
        if step == 3:
            ACT[0] += 1
            yield x  # D3
            step = 4
        if step == 4:
            y2 = next(f2)
            # D5
            if x2 != y2:
                x2, t2 = y2, 1
            else:
                t2 += 1
            # D6
            if t2 == n and x2 < r and (t < n or x2 < x):
                step = 4
                continue
            if t2 == n and x2 < r and x2 == x:
                step = 3
                continue
            # D7
            ACT[0] += 1
            yield x2
            step = 3 if (t2 == n and x2 < r) else 1


def choose_r(m, n):
    for r in range(0, m + 1):
        if gcd(m ** n - r, m ** n + r) == 2:
            return r
    raise ValueError


def family(m, n, tally):
    if n == 2:
        tally["S"] += 1
        return gen_cycle(base54(m))
    if n % 2 == 1:
        tally["R"] += 1
        return alg_R(family(m, n - 1, tally), m, n - 1)
    tally["D"] += 1
    h = n // 2
    return alg_D(family(m, h, tally), family(m, h, tally), m, h, choose_r(m, h))


def is_debruijn(seq, m, n):
    L = len(seq)
    if L != m ** n:
        return False
    ext = seq + seq[: n - 1]
    return len({tuple(ext[i:i + n]) for i in range(L)}) == L


def lg(n):
    return n.bit_length() - 1


def nu(n):
    return bin(n).count("1")


def closed(n):
    S = 2 ** (lg(n) - 1)
    return n - 2 * S, S - 1, S


def main():
    print("section\tm\tn\tdebruijn\tstarts_zeros\tperiodic\tR\tD\tS\tcounts_match\tmax_act\tbound\tmax_eq_bound\tmax_le_bound")
    for m, nmax in [(2, 14), (3, 9), (4, 7), (5, 6), (6, 5), (7, 5)]:
        for n in range(2, nmax + 1):
            tally = {"R": 0, "D": 0, "S": 0}
            g = family(m, n, tally)
            L = m ** n
            out, acts = [], []
            for _ in range(2 * L):
                a0 = ACT[0]
                out.append(next(g))
                acts.append(ACT[0] - a0)
            db = is_debruijn(out[:L], m, n)
            z = out[:n] == [0] * n
            per = out[:L] == out[L:]
            R, D, S = closed(n)
            cm = (tally["R"], tally["D"], tally["S"]) == (R, D, S)
            mx = max(acts)
            b = 2 * lg(n) + 2 * nu(n) - 3
            print(f"rd_family\t{m}\t{n}\t{int(db)}\t{int(z)}\t{int(per)}\t{tally['R']}\t{tally['D']}\t{tally['S']}\t{int(cm)}\t{mx}\t{b}\t{int(mx == b)}\t{int(mx <= b)}")
    print()
    print("section\tm\tR_on_order1_debruijn\tm_mod_4_ne_2")
    for m in range(2, 19):
        g = alg_R(gen_cycle(list(range(m))), m, 1)
        out = [next(g) for _ in range(m * m)]
        print(f"r_n1\t{m}\t{int(is_debruijn(out, m, 2))}\t{int(m % 4 != 2)}")
    print()
    # construction rule of err4f2.textxt:42 counted directly, then compared with the closed forms
    memo = {2: (0, 0, 1)}
    for n in range(3, 4097):
        if n % 2:
            R, D, S = memo[n - 1]
            memo[n] = (R + 1, D, S)
        else:
            R, D, S = memo[n // 2]
            memo[n] = (2 * R, 2 * D + 1, 2 * S)
    bad = [n for n in memo if memo[n] != closed(n) or sum(memo[n]) != n - 1]
    print(f"counts\tn=2..4096\tmismatches\t{len(bad)}")


if __name__ == "__main__":
    main()
