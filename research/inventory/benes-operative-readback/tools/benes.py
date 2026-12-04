#!/usr/bin/env python3
"""Readback check for the Benes/delta-swap records (pf1a 7.1.3, eq. (69), (71), Fig. 12, (72)-(75)).

Our own implementation of the routing the records describe; not Knuth's code (none is printed).
Conventions (recovered from the source, see ../LOG.md):
  * line j = bit x_j of the register; a permutation p is given as the list of OUTPUT contents,
    x'_j = x_{p[j]} (pf1a p.13 "x^pi = (x_{63 pi} ... x_{0 pi})"; p.14 example (72): output
    line 0 must hold 3 when routing (0..7) to (3,2,4,1,6,0,5,7)).
  * a delta-swap mask has a 1 in the lower position of each exchanged pair (p.13, after (69)).
  * masks returned in execution order theta_0..theta_{d-1}, hat_{d-2}..hat_0; stage k of the
    first half and hat_k use distance 2^k (eq. (71)); theta_k, hat_k are submasks of mu_{d,k}
    (ex. 51 statement).
  * recursion: odd lines feed one inner network, even lines the other; masks compose by the
    zipper, theta_k = theta'_{k-1} zip theta''_{k-1} (answer 51(b)), x zip y putting x's bits in
    the odd positions (eq. (76)), so theta' belongs to the odd-line network.
Usage: benes.py  (runs all checks, prints a report; exit status 1 on any failure)
"""
import itertools, math, random, sys
from fractions import Fraction


def zip_bits(x, y, n):
    """x zip y for n-bit halves: (... x1 y1 x0 y0)_2 (eq. (76))."""
    z = 0
    for i in range(n):
        z |= ((x >> i) & 1) << (2 * i + 1) | ((y >> i) & 1) << (2 * i)
    return z


def colour_cycles(p, prefer="stay", rng=None):
    """Two-colour the elements 0..N-1: side[x] = 0 (even inner network) or 1 (odd one).

    Constraints: x and x^1 (same input pair) differ; p[2i] and p[2i+1] (same output pair)
    differ. Each element has exactly one partner of each kind, so the constraint graph is a
    union of even alternating cycles, a double bond being a 2-cycle (p.14-15, (75)).
    One free choice per cycle; the rest is forced ((73), (74)).
    prefer='stay': start each cycle at its largest unassigned element and keep it on its own
    parity (Knuth's choice h = 7 in the example). prefer='random': random choice per cycle.
    Returns side and the list of cycles (as element lists).
    """
    N = len(p)
    pos = [0] * N
    for j, x in enumerate(p):
        pos[x] = j
    outmate = [p[pos[x] ^ 1] for x in range(N)]
    side = [None] * N
    cycles = []
    for start in sorted(range(N), reverse=True):
        if side[start] is not None:
            continue
        s = start & 1 if prefer == "stay" else rng.randrange(2)
        cyc, x = [], start
        while side[x] is None:
            side[x] = s; cyc.append(x)
            y = x ^ 1                      # input mate: other side
            side[y] = 1 - s; cyc.append(y)
            x = outmate[y]                 # output mate of y: same side as x
            if side[x] is not None:
                assert side[x] == s, "colouring conflict"
                break
        cycles.append(cyc)
    return side, cycles


def route(p, prefer="stay", rng=None, trace=None):
    """Masks (theta_0..theta_{d-1}, hat_{d-2}..hat_0) realising x'_j = x_{p[j]} via (71)."""
    N = len(p); d = N.bit_length() - 1
    assert 1 << d == N and sorted(p) == list(range(N))
    if N == 2:
        return [1 if p[0] == 1 else 0]     # Theta(1,c) = {c}: one crossbar, the middle column
    side, cycles = colour_cycles(p, prefer, rng)
    first = last = 0
    sub = {0: [None] * (N // 2), 1: [None] * (N // 2)}
    for i in range(N // 2):
        if side[2 * i] == 1:               # element 2i must leave on the odd line: exchange
            first |= 1 << (2 * i)
        if side[p[2 * i]] == 1:            # output 2i's element arrives on the odd line: exchange
            last |= 1 << (2 * i)
        for x in (p[2 * i], p[2 * i + 1]):
            sub[side[x]][i] = x >> 1       # inner input index of x is its input-pair number
    if trace is not None:
        trace.append(dict(N=N, cycles=cycles, side=side, first=first, last=last,
                          sub_even=sub[0], sub_odd=sub[1]))
    odd = route(sub[1], prefer, rng, trace)    # theta'
    even = route(sub[0], prefer, rng, trace)   # theta''
    h = N // 2
    inner = [zip_bits(a, b, h) for a, b in zip(odd, even)]
    m = d - 1                                   # inner sequence: theta'_0..theta'_{m-1}, hat'_{m-2}..hat'_0
    return [first] + inner[:m] + inner[m:] + [last]


def distances(d):
    return [1 << k for k in range(d)] + [1 << k for k in range(d - 2, -1, -1)]


def delta_swap(x, delta, theta):
    """eq. (69)"""
    y = (x ^ (x >> delta)) & theta
    return x ^ y ^ (y << delta)


def apply71(x, masks, d):
    for delta, theta in zip(distances(d), masks):
        x = delta_swap(x, delta, theta)
    return x


def apply_lines(masks, d, rev=False):
    a = list(range(1 << d))
    stages = list(zip(distances(d), masks))
    for delta, theta in (reversed(stages) if rev else stages):
        for j in range(1 << d):
            if theta >> j & 1:
                a[j], a[j + delta] = a[j + delta], a[j]
    return a


def mu(d, k):
    """magic mask mu_{d,k}: 1 at positions j whose bit k is 0 (eq. (47))."""
    return sum(1 << j for j in range(1 << d) if not (j >> k) & 1)


def check_masks(p, masks, d, rng, trials=20):
    ok = apply_lines(masks, d) == p
    for _ in range(trials):
        x = rng.getrandbits(1 << d)
        y = apply71(x, masks, d)
        ok &= all((y >> j & 1) == (x >> p[j] & 1) for j in range(1 << d))
    ok &= all(masks[k] & ~mu(d, k) == 0 for k in range(d))
    ok &= all(masks[2 * d - 2 - k] & ~mu(d, k) == 0 for k in range(d - 1))
    return ok


def main():
    rng = random.Random(20261204)
    fails = []
    out = []
    def rep(name, ok, info=""):
        out.append(f"{'PASS' if ok else 'FAIL'}  {name}  {info}")
        if not ok: fails.append(name)

    # 1. worked example (72)-(75)
    p = [3, 2, 4, 1, 6, 0, 5, 7]
    tr = []
    m = route(p, trace=tr)
    top = tr[0]
    names = "abcdefgh"
    after_first = [None] * 8
    before_last = [None] * 8
    for i in range(4):
        e = [x for x in (2 * i, 2 * i + 1) if top["side"][x] == 0][0]
        after_first[2 * i], after_first[2 * i + 1] = e, e ^ 1
        o = [x for x in (p[2 * i], p[2 * i + 1]) if top["side"][x] == 0][0]
        before_last[2 * i] = o; before_last[2 * i + 1] = p[2 * i] ^ p[2 * i + 1] ^ o
    f73 = dict(H=7, G=5, e=5, f=4, D=4, C=1, a=1, b=0, F=0, E=6, g=6)
    got = {names[j]: after_first[j] for j in range(8)}
    got.update({names[j].upper(): before_last[j] for j in range(8)})
    rep("example (73) forced values with h=7", all(got[k] == v for k, v in f73.items()),
        "a..h=" + ",".join(map(str, after_first)) + " A..H=" + ",".join(map(str, before_last)))
    rep("example completes with d=3 (B=3, A=2, c=2)", got["d"] == 3 and got["B"] == 3 and got["A"] == 2 and got["c"] == 2)
    sizes = sorted(len(c) for c in top["cycles"])
    rep("example graph (75): one 6-vertex cycle and one double bond", sizes == [2, 6],
        f"elements per cycle {sizes} (a pair-graph cycle of length L covers L elements)")
    rep("example masks realise the permutation", check_masks(p, m, 3, rng),
        "masks (theta0,theta1,theta2,hat1,hat0) = " + ", ".join(f"{v:#04x}" for v in m))
    out.append("      trace: " + "; ".join(f"N={t['N']} first={t['first']:#x} last={t['last']:#x} sub_even={t['sub_even']} sub_odd={t['sub_odd']}" for t in tr))
    # (74): the other choice for the long cycle
    side74 = [None] * 8
    alt = [3, 2, 4, 1, 6, 0, 5, 7]
    s, cyc = colour_cycles(alt)
    long = max(cyc, key=len)
    for x in long: s[x] = 1 - s[x]
    af = [None] * 8; bl = [None] * 8
    for i in range(4):
        e = [x for x in (2 * i, 2 * i + 1) if s[x] == 0][0]; af[2 * i], af[2 * i + 1] = e, e ^ 1
        o = [x for x in (alt[2 * i], alt[2 * i + 1]) if s[x] == 0][0]; bl[2 * i] = o; bl[2 * i + 1] = alt[2 * i] ^ alt[2 * i + 1] ^ o
    g = {names[j]: af[j] for j in range(8)}; g.update({names[j].upper(): bl[j] for j in range(8)})
    f74 = dict(F=6, E=0, a=0, b=1, D=1, C=4, e=4, f=5, H=5, G=7, g=7)
    rep("example (74) is the complementary colouring of the long cycle", all(g[k] == v for k, v in f74.items()))

    # 2. random permutations, all d up to 6, both choice rules
    for d in range(1, 7):
        for t in range(200 if d < 6 else 300):
            q = list(range(1 << d)); rng.shuffle(q)
            ok = check_masks(q, route(q), d, rng, 3) and check_masks(q, route(q, "random", rng), d, rng, 3)
            if not ok:
                rep(f"random d={d}", False, str(q)); break
        else:
            rep(f"random permutations d={d}", True, "both choice rules, bitwise (69)/(71) and line simulation")
    # exhaustive d=3
    allok = all(check_masks(list(q), route(list(q)), 3, rng, 1) for q in itertools.permutations(range(8)))
    rep("all 8! permutations, d=3", allok)

    # 3. stays on fixed bottom lines (p.15): if p fixes lines j >= N-r with no crossbar touching them
    d = 6; N = 64
    for r in (4,):
        good = True
        for _ in range(200):
            q = list(range(N - r)); rng.shuffle(q); q += list(range(N - r, N))
            ms = route(q)
            # no active crossbar touches lines N-r..N-1
            for delta, th in zip(distances(d), ms):
                for j in range(N):
                    if th >> j & 1 and (j >= N - r or j + delta >= N - r):
                        good = False
        rep("60-bit use of the 64-bit network (p.15): top 4 bit positions never touched",
            good, "with the 'stay' rule (largest element of each cycle keeps its parity)")

    # 4. inverse by running the stages right to left (answer 62)
    q = list(range(64)); rng.shuffle(q); ms = route(q)
    inv = [0] * 64
    for j, x in enumerate(q): inv[x] = j
    rep("inverse = same masks in reverse order (answer 62)", apply_lines(ms, 6, rev=True) == inv)

    # 5. exercise 57: at most d 2^{d-1} active crossbars of (2d-1) 2^{d-1}, by taking per cycle the cheaper of the two complementary settings
    def route_min(p):
        N = len(p); d = N.bit_length() - 1
        if N == 2:
            return [1 if p[0] == 1 else 0]
        side, cycles = colour_cycles(p)
        pos = {x: j for j, x in enumerate(p)}
        for c in cycles:
            cost = sum(side[x] == 1 for x in c if x % 2 == 0) + sum(side[x] == 1 for x in c if pos[x] % 2 == 0)
            pairs = len(c)  # each cycle touches len(c)/2 first-column and len(c)/2 last-column crossbars
            if cost > pairs // 2:
                for x in c: side[x] = 1 - side[x]
        first = last = 0
        sub = {0: [None] * (N // 2), 1: [None] * (N // 2)}
        for i in range(N // 2):
            if side[2 * i] == 1: first |= 1 << (2 * i)
            if side[p[2 * i]] == 1: last |= 1 << (2 * i)
            for x in (p[2 * i], p[2 * i + 1]): sub[side[x]][i] = x >> 1
        odd = route_min(sub[1]); even = route_min(sub[0])
        inner = [zip_bits(a, b, N // 2) for a, b in zip(odd, even)]
        return [first] + inner + [last]
    worst = 0
    for d in range(2, 7):
        for _ in range(100):
            q = list(range(1 << d)); rng.shuffle(q); ms = route_min(q)
            assert check_masks(q, ms, d, rng, 1)
            worst = max(worst, max(sum(bin(t).count("1") for t in ms) - d * (1 << (d - 1)), -99))
    rep("ex. 57 bound: active crossbars <= d 2^{d-1} with per-cycle complement choice", worst <= 0,
        f"max(active - d 2^(d-1)) over 500 random cases = {worst}")
    rep("ex. 57 count of crossbars (2d-1)2^{d-1}", all(len(distances(d)) * (1 << (d - 1)) == (2 * d - 1) * (1 << (d - 1)) for d in range(1, 7)))

    # 6. answer 51(a): x^pi with j pi = j xor c, theta_k = c_k mu_{d,k}, hats 0
    d = 6; ok = True
    for c in [0, 1, 37, 63]:
        ms = [((c >> k) & 1) * mu(d, k) for k in range(d)] + [0] * (d - 1)
        ok &= check_masks([j ^ c for j in range(64)], ms, d, rng, 3)
    rep("answer 51(a) masks (hat = 0) give j pi = j xor c, incl. reversal c = 63", ok)

    # 7. answer 52: masks in mu form
    M = lambda k: mu(6, k)
    full = (1 << 64) - 1
    def digits(f):
        return [sum(((j >> f[5 - t]) & 1) << (5 - t) for t in range(6)) for j in range(64)]
    # j pi = (j0 j5 j4 j3 j2 j1)_2 : new digit 5 is old digit 0, new digit t (t<5) is old t+1
    shuffle = [((j & 1) << 5) | (j >> 1) for j in range(64)]
    mm1 = 0  # mu_{-1} = 0
    th = [M(k) & M(5) for k in range(5)]
    hat = [M(k) & ((M(k + 1) if k + 1 < 6 else 0) ^ (M(k - 1) if k >= 1 else mm1)) for k in range(5)]
    # the glyph read as theta_5 = theta_4 (theta_5 = hat_4 is impossible: hat_4 has bits >= 32, outside mu_{6,5})
    ma = th + [th[4]] + [hat[k] for k in range(4, -1, -1)]
    r1 = apply_lines(ma, 6) == shuffle
    r2 = apply_lines(ma, 6) == [shuffle.index(j) for j in range(64)]
    rep("answer 52(a) masks realise the perfect shuffle j pi = (j0 j5 j4 j3 j2 j1)_2", r1,
        f"(realises its inverse instead: {r2})")
    # the 'other' shuffle (x31 x63 ... x1 x33 x0 x32): hat_0 = mu_{6,0} & ~mu_1
    other = [((j & 1) ^ 1) << 5 | (j >> 1) for j in range(64)]
    mo = list(ma); mo[-1] = M(0) & ~M(1) & full
    rep("answer 52(a) 'other' perfect shuffle with hat_0 = mu_{6,0} & ~mu_1", apply_lines(mo, 6) == other)
    # answer 52(c) 4x16 transpose and (d) digit reversal, as read from p.80 (glyphs checked in a 220 dpi render)
    tc = [sum(((j >> s) & 1) << t for t, s in enumerate([2, 3, 4, 5, 0, 1])) for j in range(64)]
    t0 = M(0) & M(4); t1 = M(1) & M(5); t2 = M(2) & M(4); t3 = M(3) & M(5)
    h0 = M(0) & M(2); h1 = M(1) & M(3); h2 = h0 ^ t2; h3 = h1 ^ t3
    mc = [t0, t1, t2, t3, t2, t3, 0, h3, h2, h1, h0]  # theta_2 = theta_4, theta_3 = theta_5, hat_4 = 0
    rep("answer 52(c) masks transpose a 4x16 matrix: j pi = (j1 j0 j5 j4 j3 j2)_2", apply_lines(mc, 6) == tc)
    td = [int(format(j, "06b")[::-1], 2) for j in range(64)]
    md = [M(k) & M(5 - k) for k in range(6)] + [0, 0, M(2) & M(3), M(1) & M(4), M(0) & M(5)]
    rep("answer 52(d) masks reverse the index digits: j pi = (j0 j1 j2 j3 j4 j5)_2", apply_lines(md, 6) == td)
    # 52(b): transpose 8x8: j pi = (j2 j1 j0 j5 j4 j3)
    tp = [((j & 7) << 3) | (j >> 3) for j in range(64)]
    mb = [M(0) & M(3), M(1) & M(4), M(2) & M(5), M(0) & M(3), M(1) & M(4), M(2) & M(5), 0, 0, M(2) & M(5), M(1) & M(4), M(0) & M(3)]
    rep("answer 52(b) masks transpose the 8x8 bit matrix", apply_lines(mb, 6) == tp)

    # 8. exercise 60: E(number of cycles) = H_{2n} - H_n / 2  (answer 60), exhaustive for n = 2, 4
    def H(n): return sum(Fraction(1, k) for k in range(1, n + 1))
    for n in (2, 4):
        tot = 0; cnt = 0
        for q in itertools.permutations(range(2 * n)):
            tot += len(colour_cycles(list(q))[1]); cnt += 1
        rep(f"answer 60 mean cycle count, 2n={2*n} (exhaustive)", Fraction(tot, cnt) == H(2 * n) - H(n) / 2,
            f"{Fraction(tot, cnt)} vs H_2n - H_n/2 = {H(2*n) - H(n)/2}")

    # answer 60: full distribution of k equals the coefficients of G(z) = prod_{j=1..n} (2n-2j+z)/(2n-2j+1)
    for n in (2, 4):
        poly = [Fraction(1)]
        for j in range(1, n + 1):
            a, b = 2 * n - 2 * j, 2 * n - 2 * j + 1      # (a + z)/b
            new = [Fraction(0)] * (len(poly) + 1)
            for i, cf in enumerate(poly):
                new[i] += cf * a / b; new[i + 1] += cf / b
            poly = new
        dist = [0] * (n + 1)
        perms = list(itertools.permutations(range(2 * n)))
        for q in perms:
            dist[len(colour_cycles(list(q))[1])] += 1
        emp = [Fraction(c, len(perms)) for c in dist]
        g2 = sum(cf * 2 ** i for i, cf in enumerate(poly))
        rep(f"answer 60 G(z) gives the exact distribution of k, 2n={2*n} (exhaustive)", emp == poly[:n + 1],
            f"p_nk = {[str(v) for v in emp]}; mean 2^k = G(2) = {g2} = (2^n n!)^2/(2n)! = {Fraction((2**n*math.factorial(n))**2, math.factorial(2*n))}")

    # answer 53: an index-digit transposition (u v), u < v, is one (2^v - 2^u)-swap with mask mu_{d,v} & ~mu_{d,u};
    # 52(b) as (0,3), (1,4), (2,5) gives the 7-, 14-, 28-swaps of p.15
    d = 6; full = (1 << 64) - 1
    def gswap(a, delta, theta):
        a = list(a)
        for j in range(64):
            if theta >> j & 1: a[j], a[j + delta] = a[j + delta], a[j]
        return a
    a = list(range(64))
    for u, v in ((0, 3), (1, 4), (2, 5)):
        a = gswap(a, (1 << v) - (1 << u), mu(d, v) & ~mu(d, u) & full)
    rep("answer 53: digit transpositions (0,3),(1,4),(2,5) as 7-,14-,28-swaps transpose 8x8", a == tp)
    # answer 53, Steele: 2^k-swaps with masks mu_{d,k+1} & ~mu_{d,k} for k = d-2, ..., 0 perfectly shuffle 2^d bits
    ok = True
    for d in range(2, 7):
        N = 1 << d; fl = (1 << N) - 1; a = list(range(N))
        for k in range(d - 2, -1, -1):
            th = mu(d, k + 1) & ~mu(d, k) & fl
            for j in range(N):
                if th >> j & 1: a[j], a[j + (1 << k)] = a[j + (1 << k)], a[j]
        ok &= a == [((j & 1) << (d - 1)) | (j >> 1) for j in range(N)]
    rep("answer 53: Steele's d-1 swaps (k = d-2 down to 0) give the perfect shuffle, d = 2..6", ok)
    # exercise 58(a): the first d columns (Omega router) realise exactly 2^(N d/2) distinct permutations; 58(c,d) criterion
    d = 3; N = 8
    seen = set()
    cross = [(k, j) for k in range(d) for j in range(N) if not (j >> k) & 1]
    for bits in range(1 << len(cross)):
        a = list(range(N))
        for t, (k, j) in enumerate(cross):    # columns in order k = 0, 1, 2
            if bits >> t & 1: a[j], a[j + (1 << k)] = a[j + (1 << k)], a[j]
        seen.add(tuple(a))
    lam = lambda x: x.bit_length() - 1
    rho = lambda x: (x & -x).bit_length() - 1
    crit = set()
    for q in itertools.permutations(range(N)):
        # exercise 58's phi: output line j shows j phi, i.e. phi is the outputs list q itself
        if all(lam(q[i] ^ q[j]) >= rho(i ^ j) for i in range(N) for j in range(N) if i != j):
            crit.add(q)
    rep("exercise 58(a),(d): Omega router N=8 gives 2^12 permutations, exactly those meeting the lambda/rho criterion",
        len(seen) == 1 << (N * d // 2) and seen == crit,
        f"{len(seen)} realised, {len(crit)} meet the criterion")

    print("\n".join(out))
    print(f"\n{len(fails)} failure(s)" + (": " + ", ".join(fails) if fails else ""))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
