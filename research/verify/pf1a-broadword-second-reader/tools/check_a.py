#!/usr/bin/env python3
"""Second reading of pf1a broadword items: independent code written from the printed text of
fasc1a.ps.gz (pp.10-22, answers pp.72-73, 86) and the items' own wording. Shares no code with
research/inventory/{broadword-operative-readback,swar-byte-comparison,nim-field-operative,
benes-operative-readback}/tools. Deterministic (seeded). Prints one line per check."""
import random, sys, itertools
R = random.Random(20261208)
M64 = (1 << 64) - 1
OK = []

def report(name, cond, detail=""):
    OK.append(bool(cond))
    print(f"{'PASS' if cond else 'FAIL'}  {name}  {detail}")

def lam(x): return x.bit_length() - 1          # floor lg x, x > 0
def rho(x): return (x & -x).bit_length() - 1   # ruler function, x > 0
def nu(x): return bin(x).count("1")

# ---------------------------------------------------------------- ruler function (52), (53)
def windows(a, d):
    n = 1 << d
    s = format(a, f"0{n}b") + "0" * (d - 1)
    return [s[i:i + d] for i in range(n)]

def valid_mult(a, d):
    w = windows(a, d); return len(set(w)) == len(w)

MARTIN = 0x03f79d71b4ca8b09
report("(52) Martin's constant has 64 distinct 6-bit windows", valid_mult(MARTIN, 6))
dec = [0] * 64
for k in range(64):
    dec[((MARTIN << k) & M64) >> 58] = k
PRINTED_53 = [0,1,56,2,57,49,28,3,61,58,42,50,38,29,17,4,62,47,59,36,45,43,51,22,53,39,33,30,24,18,12,5,
              63,55,48,27,60,41,37,16,46,35,44,21,52,32,23,11,54,26,40,15,34,20,31,10,25,14,19,9,13,8,7,6]
report("(53) decode table derived from the constant equals the printed table", dec == PRINTED_53)
ok = all(dec[(((MARTIN * (x & -x)) & M64) >> 58)] == rho(x) for x in [R.getrandbits(64) | 1 << R.randrange(64) for _ in range(20000)])
report("(52) decode[(a*(x&-x)) mod 2^64 >> 58] = rho x on 20000 random words", ok)

def count_valid(d):
    """DFS over the bits of a from the top: window i is bits a_{n-1-i}..; count strings s of
    length n followed by d-1 zeros with all n windows distinct (independent of brute force)."""
    n = 1 << d
    cnt = 0; tops = {}
    seen = set()
    def dfs(s):
        nonlocal cnt
        if len(s) == n:
            t = s + "0" * (d - 1)
            ws = [t[i:i + d] for i in range(n - d + 1, n)]
            ok = True; extra = set()
            for w in ws:
                if w in seen or w in extra: ok = False; break
                extra.add(w)
            if ok:
                cnt += 1; tops[s[:d]] = tops.get(s[:d], 0) + 1
            return
        for b in "01":
            s2 = s + b
            if len(s2) >= d:
                w = s2[-d:]
                if w in seen: continue
                seen.add(w); dfs(s2); seen.discard(w)
            else:
                dfs(s2)
    dfs("")
    return cnt, tops

for d in (2, 3, 4, 5):
    c, tops = count_valid(d)
    exp = 2 ** (2 ** (d - 1) - d + 1)
    split = (tops.get("0" * d, 0), tops.get("0" * (d - 1) + "1", 0), sum(v for k, v in tops.items() if k not in ("0" * d, "0" * (d - 1) + "1")))
    report(f"ruler-function#5 count d={d}", c == exp and split[0] == split[1] == c // 2 and split[2] == 0, f"count={c} formula={exp} top-split={split}")
if True:
    # brute force cross-check for d = 2, 3, 4
    for d in (2, 3, 4):
        n = 1 << d
        bf = sum(valid_mult(a, d) for a in range(1 << n))
        report(f"ruler-function#5 brute force d={d}", bf == 2 ** (2 ** (d - 1) - d + 1), f"{bf}")
report("ruler-function#5 d=6 value", 2 ** (2 ** 5 - 6 + 1) == 134217728)

def prefer_one(d):
    s = "0" * d; seen = {s}
    while True:
        for b in "10":
            w = s[-(d - 1):] + b
            if w not in seen: seen.add(w); s += b; break
        else: break
    return s
po = prefer_one(6)   # length 2^6 + 5 linear; the cycle is its first 64 bits
po_int = int(po[:64], 2)
mb = format(MARTIN, "064b"); pb = format(po_int, "064b")
agree = next(i for i in range(64) if mb[i] != pb[i])
report("ruler-function#6 prefer-one constant", po_int == 0x03f79d71b4cb0a89 and agree == 47 and valid_mult(po_int, 6),
       f"prefer-one=#{po_int:016x}, first differing bit index from the top={agree}")
def fkm(n):
    out = []; a = [0] * (n + 1)
    def gen(t, p):
        if t > n:
            if n % p == 0: out.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]; gen(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j; gen(t + 1, t)
    gen(1, 1); return "".join(map(str, out))
f = fkm(6); comp = "".join("1" if c == "0" else "0" for c in f)
rots = lambda s: {s[i:] + s[:i] for i in range(len(s))}
cands = rots(f) | rots(comp) | rots(f[::-1]) | rots(comp[::-1])
report("ruler-function#6 printed cycle is no rotation of FKM/complement/reversal/compl.reversal", len(f) == 64 and mb not in cands)

# ---------------------------------------------------------------- Lynch's test (58)
lyn = lambda x, y: (x ^ y) <= (x & y)
ok = all(lyn(x, y) == (lam(x) == lam(y)) for x in range(1, 1024) for y in range(1, 1024))
report("binary-logarithm-function#6 (58) exhaustive on positive 10-bit pairs", ok)
ok = True
for _ in range(100000):
    x = R.getrandbits(64) or 1; y = R.getrandbits(64) or 1
    if R.random() < .5:
        k = lam(x); y = (1 << k) | (y & ((1 << k) - 1))
    ok &= lyn(x, y) == (lam(x) == lam(y))
report("binary-logarithm-function#6 (58) on 1e5 random 64-bit pairs (half forced to share lambda)", ok)
report("binary-logarithm-function#6 (58) returns true at x = y = 0", lyn(0, 0))

# ---------------------------------------------------------------- sideways addition (61)-(63)
def mu(d, k):  # magic mask mu_{d,k}
    n = 1 << d; m = 0
    for i in range(n):
        if not (i >> k) & 1: m |= 1 << i
    return m
m0, m1, m2 = mu(6, 0), mu(6, 1), mu(6, 2)
def gillies_miller(x):
    y = x - ((x >> 1) & m0)
    y = (y & m1) + ((y >> 2) & m1)
    y = (y + (y >> 4)) & m2
    return ((0x0101010101010101 * y) & M64) >> 56
def wegner(x):
    v = 0
    while x: v += 1; x &= x - 1
    return v
def dense(x):  # counts zeros of a 64-bit word: y <- y | (y+1) until all ones
    v = 0; y = x
    while y != M64: v += 1; y = y | (y + 1)
    return v
tw = [0, M64, 1, 1 << 63] + [R.getrandbits(64) for _ in range(20000)] + [R.getrandbits(64) | R.getrandbits(64) | R.getrandbits(64) for _ in range(2000)]
report("sideways-addition#4 (62) Gillies-Miller", all(gillies_miller(x) == nu(x) for x in tw))
report("sideways-addition#4 (63) Wegner loop", all(wegner(x) == nu(x) for x in tw))
report("sideways-addition#4 dense loop counts zeros", all(dense(x) == 64 - nu(x) for x in tw[:3000]))
report("sideways-addition#4 (61) rho x = 1 + nu(x-1) - nu x", all(rho(x) == 1 + nu(x - 1) - nu(x) for x in [t for t in tw if t] + list(range(1, 5001))))
s = 0; ok = True
for n in range(1, 5001):
    s += rho(n); ok &= s == n - nu(n)
report("sideways-addition#4 (61) sum_{k<=n} rho k = n - nu n for n <= 5000", ok)

# ---------------------------------------------------------------- Fredman-Willard (95), answer 106 variant
def fw(x, g, variant=False):
    n = g * g; Mn = (1 << n) - 1; lg = g.bit_length() - 1
    l = Mn // ((1 << g) - 1); h = (1 << (g - 1)) * l
    a = ((1 << (n - g)) - 1) // ((1 << (g - 1)) - 1)
    b = ((1 << (n + g)) - 1) // ((1 << (g + 1)) - 1)
    t1 = h & (x | (((x | h) - l) & Mn))
    y = (((a * t1) & Mn) >> (n - g)) * l & Mn
    t2 = h & (y | (((y | h) - b) & Mn))
    if variant:
        m = ((t2 + t2) - (t2 >> (g - 1))) & Mn
    else:
        m = ((t2 << 1) - (t2 >> (g - 1))) & Mn
    m = m ^ (m >> g)
    z = ((((l * (x & m)) & Mn) >> (n - g)) * l) & Mn
    t3 = h & (z | (((z | h) - b) & Mn))
    return (((l * ((t2 >> (2 * g - lg - 1)) + (t3 >> (2 * g - 1)))) & Mn) >> (n - g))
report("fredman-willard-msb#3 (95) g=4 all nonzero 16-bit x", all(fw(x, 4) == lam(x) for x in range(1, 1 << 16)))
for g in (8, 16):
    n = g * g
    xs = [1 << i for i in range(n)] + [(1 << i) - 1 for i in range(2, n + 1)] + [R.getrandbits(n) | 1 for _ in range(3000)] + [R.getrandbits(R.randrange(1, n + 1)) | 1 for _ in range(3000)]
    report(f"fredman-willard-msb#3 (95) g={g} edge + random", all(fw(x, g) == lam(x) for x in xs), f"{len(xs)} words")
# answer 106's variant only as far as the item states it: t2 + t2 in place of t2 << 1
report("fredman-willard-msb#3 t2+t2 for t2<<1 (g=4, all x)", all(fw(x, 4, True) == lam(x) for x in range(1, 1 << 16)))

def fw_pow(x, g):
    """Answer 106 (p.88): t2 + t2 for t2 << 1; final line w <- (((a*(t3 ^ (t3>>g))) mod 2^n)
    >> (n-g)) * l; then w & m is 2^(lambda x)."""
    n = g * g; Mn = (1 << n) - 1
    l = Mn // ((1 << g) - 1); h = (1 << (g - 1)) * l
    a = ((1 << (n - g)) - 1) // ((1 << (g - 1)) - 1)
    b = ((1 << (n + g)) - 1) // ((1 << (g + 1)) - 1)
    t1 = h & (x | (((x | h) - l) & Mn))
    y = (((a * t1) & Mn) >> (n - g)) * l & Mn
    t2 = h & (y | (((y | h) - b) & Mn))
    m = ((t2 + t2) - (t2 >> (g - 1))) & Mn
    m = m ^ (m >> g)
    z = ((((l * (x & m)) & Mn) >> (n - g)) * l) & Mn
    t3 = h & (z | (((z | h) - b) & Mn))
    w = ((((a * (t3 ^ (t3 >> g))) & Mn) >> (n - g)) * l) & Mn
    return w & m
report("fredman-willard-msb#3 answer 106 variant w & m = 2^(lambda x), g=4 all x", all(fw_pow(x, 4) == 1 << lam(x) for x in range(1, 1 << 16)))
for g in (8, 16):
    n = g * g
    xs = [1 << i for i in range(n)] + [(1 << i) - 1 for i in range(2, n + 1)] + [R.getrandbits(n) | 1 for _ in range(2000)]
    report(f"fredman-willard-msb#3 answer 106 variant g={g} edge + random", all(fw_pow(x, g) == 1 << lam(x) for x in xs))

# ---------------------------------------------------------------- scattered accumulator (86)
def scatter(v, chi):
    out = 0; i = 0
    for b in range(64):
        if chi >> b & 1:
            if v >> i & 1: out |= 1 << b
            i += 1
    return out
def gather(w, chi):
    out = 0; i = 0
    for b in range(64):
        if chi >> b & 1:
            if w >> b & 1: out |= 1 << i
            i += 1
    return out
ok = True; ok2 = True
for _ in range(4000):
    chi = R.getrandbits(16); s = nu(chi)
    y, y2 = R.getrandbits(16) & ((1 << s) - 1), R.getrandbits(16) & ((1 << s) - 1)
    z = scatter(y, chi) | (R.getrandbits(16) & ~chi & 0xffff)
    z2 = scatter(y2, chi) | (R.getrandbits(16) & ~chi & 0xffff)
    nch = ~chi & 0xffff
    want = scatter((y + y2) % (1 << s), chi)
    ok &= (((z & chi) + (z2 | nch)) & chi) & 0xffff == want
    t, t2 = z & chi, z2 & chi
    ok2 &= (((t | nch) + t2) & chi) & 0xffff == want
report("scattered-accumulator#2 (86) on 4000 random 16-bit masks with alien bits", ok)
report("scattered-accumulator#2 (t|~chi)+t' form gives the same sum", ok2)

# ---------------------------------------------------------------- permutation network / delta swaps
def dswap(x, delta, theta):
    y = (x ^ (x >> delta)) & theta
    return x ^ y ^ (y << delta)

def route(p, keep_largest=True):
    """p[j] = input line whose content must reach output line j. Returns list of 2d-1 masks in
    the execution order theta_0..theta_{d-1}, thetahat_{d-2}..thetahat_0 (bit j = lower line of
    an exchanging crossbar)."""
    N = len(p)
    if N == 2: return [1 if p[0] == 1 else 0]
    pos = {e: j for j, e in enumerate(p)}
    side = {}
    for start in sorted(range(N), reverse=keep_largest):
        if start in side: continue
        # largest unassigned element kept in place: side = its own parity
        side[start] = start & 1; x = start
        while True:
            y = x ^ 1                    # input partner
            if y not in side: side[y] = 1 - side[x]
            j = pos[y]; z = p[j ^ 1]     # output partner of y
            if z in side: break
            side[z] = 1 - side[y]; x = z
    first = sum(1 << (2 * i) for i in range(N // 2) if side[2 * i] == 1)
    last = sum(1 << (2 * i) for i in range(N // 2) if side[p[2 * i]] == 1)
    ev = [None] * (N // 2); od = [None] * (N // 2)
    for i in range(N // 2):
        a, b = p[2 * i], p[2 * i + 1]
        e, o = (a, b) if side[a] == 0 else (b, a)
        ev[i] = e >> 1; od[i] = o >> 1
    me, mo = route(ev, keep_largest), route(od, keep_largest)
    inner = []
    for u, v in zip(me, mo):
        m = 0
        for i in range(N // 2):
            if u >> i & 1: m |= 1 << (2 * i)
            if v >> i & 1: m |= 1 << (2 * i + 1)
        inner.append(m)
    return [first] + inner + [last]

def apply_route(x, masks, d):
    dist = [1 << k for k in range(d)] + [1 << k for k in range(d - 2, -1, -1)]
    for dl, th in zip(dist, masks): x = dswap(x, dl, th)
    return x

p = [3, 2, 4, 1, 6, 0, 5, 7]
ms = route(p)
report("permutation-network#7 masks for (72)/(73) example", ms == [0x11, 0x00, 0x02, 0x13, 0x05], " ".join(f"#{m:02x}" for m in ms))
# symbolic check: track where each input bit goes
x = sum(1 << i for i in range(8))
out = [None] * 8
for i in range(8):
    y = apply_route(1 << i, ms, 3); out[y.bit_length() - 1] = i
report("permutation-network#7 result is (x7 x5 x0 x6 x1 x4 x2 x3)", out[::-1] == [7, 5, 0, 6, 1, 4, 2, 3])
# (73): theta_0 #11 means a=1,b=0 and e=5,f=4 exchange; thetahat_0 #05: A=2 (d=3 completion), C=1
ok = True
for d in range(1, 7):
    N = 1 << d
    for _ in range(300 if d < 6 else 200):
        p = list(range(N)); R.shuffle(p)
        ms = route(p, keep_largest=R.random() < .5)
        assert len(ms) == 2 * d - 1
        ok &= all(m & ~mu(d, k if i < d else 2 * d - 2 - i) == 0 for i, (m, k) in enumerate(zip(ms, list(range(d)) + list(range(d - 2, -1, -1))))) if d < 7 else True
        x = R.getrandbits(N); y = apply_route(x, ms, d)
        ok &= all((y >> j & 1) == (x >> p[j] & 1) for j in range(N))
        # inverse: same stages in reverse order
        dist = [1 << k for k in range(d)] + [1 << k for k in range(d - 2, -1, -1)]
        z = y
        for dl, th in reversed(list(zip(dist, ms))): z = dswap(z, dl, th)
        ok &= z == x
report("permutation-network#4 / bit-permutation-by-delta-swaps#2 random permutations d=1..6 (masks submasks of mu_{d,k}; inverse by reversal)", ok)

print(f"\n{sum(OK)} of {len(OK)} checks pass")
sys.exit(0 if all(OK) else 1)
