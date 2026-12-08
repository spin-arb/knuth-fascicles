"""Second-reader checks beside tables.c (independent of research/inventory/pf0b-boolean-basics/tools).

Usage: python3 -I extras.py BOTH6_FILE THR6_OUT
 1. threshold test of the 2646 monotone self-dual 6-variable functions by LP (scipy, HiGHS):
    the threshold ones are written out (their classes are counted by orb6.c);
 2. n = 5: positive threshold functions = monotone functions passing the LP; the example
    [5x1+3x2+2x3+2x4+x5 >= 9] is not reachable with |w| <= 4 (reach counts are in orb6.c);
 3. (95): NPN class sizes at n = 3;
 4. Theorem T at n = 3, 4 (Chow parameters of threshold functions unique among all functions);
 5. Theorems H and S at n <= 3: AND-closed = Horn-CNF-definable, median-closed = 2CNF-definable;
 6. Horn(n) = 2 * #(AND-closed families containing the all-ones point), n <= 4 from scratch.
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog

def points(n): return list(range(1 << n))
def bit(x, i): return (x >> i) & 1

def is_threshold(t, n):
    """t: truth table int. LP: find w, c with w.x >= c + 1 on true points, w.x <= c on false points."""
    if n == 0: return True
    A, b = [], []
    for x in points(n):
        v = [bit(x, i) for i in range(n)]
        if (t >> x) & 1: A.append([-a for a in v] + [1]); b.append(-1)   # -(w.x) + c <= -1
        else: A.append(v + [-1]); b.append(0)                           # w.x - c <= 0
    r = linprog(np.zeros(n + 1), A_ub=np.array(A, float), b_ub=np.array(b, float),
                bounds=[(None, None)] * (n + 1), method="highs")
    return r.status == 0

def act(t, n, p, m, s):
    N = 1 << n; r = 0
    for x in range(N):
        z = x ^ m; y = 0
        for j in range(n):
            if (z >> p[j]) & 1: y |= 1 << j
        r |= ((t >> y) & 1) << x
    return r ^ (((1 << N) - 1) if s else 0)

def group(n, npn):
    out = []
    for p in itertools.permutations(range(n)):
        for m in (range(1 << n) if npn else [0]):
            for s in ((0, 1) if npn else (0,)):
                out.append((p, m, s))
    return out

def pointmaps(n, G):
    maps = []
    for p, m, s in G:
        P = []
        for x in range(1 << n):
            z = x ^ m; y = 0
            for j in range(n):
                if (z >> p[j]) & 1: y |= 1 << j
            P.append(y)
        maps.append((np.array(P), s))
    return maps

def _unused_canon_np(ts, n, maps):
    """canonical minimum of each truth table (as bit arrays) under the group given by point maps"""
    N = 1 << n
    bits = np.array([[(t >> x) & 1 for x in range(N)] for t in ts], dtype=np.uint8)
    weights = np.array([1 << x for x in range(N)], dtype=object)
    best = [None] * len(ts)
    for P, s in maps:
        B = bits[:, P] ^ s
        # value as Python int via packing: use bytes of reversed order for comparison
        keys = [int("".join(map(str, row[::-1])), 2) for row in B]
        for i, k in enumerate(keys):
            if best[i] is None or k < best[i]: best[i] = k
    return best

def main():
    out = []
    both6 = [int(l, 16) for l in open(sys.argv[1]) if l.strip()]
    thr6 = [t for t in both6 if is_threshold(t, 6)]
    out.append(f"1. monotone self-dual n=6: {len(both6)}; threshold among them: {len(thr6)}")
    with open(sys.argv[2], "w") as fh:
        fh.write("".join(f"{t:016x}\n" for t in thr6))
    out.append(f"   threshold ones written to {sys.argv[2]} for classes in orb6.c")
    # 2.
    import subprocess
    mono = {0: [0, 1]}
    for k in range(1, 6):
        h = 1 << (k - 1)
        mono[k] = [f0 | (f1 << h) for f0 in mono[k - 1] for f1 in mono[k - 1] if f0 & ~f1 == 0]
    pos5 = [t for t in mono[5] if is_threshold(t, 5)]
    out.append(f"2. n=5 monotone {len(mono[5])}, LP-threshold (positive threshold) {len(pos5)}")
    # 3. (95)
    G3 = group(3, True); seen = set(); sizes = []
    for t in range(256):
        if t in seen: continue
        orb = {act(t, 3, *g) for g in G3}; seen |= orb; sizes.append(len(orb))
    out.append(f"3. n=3 NPN classes {len(sizes)}, sizes sorted {sorted(sizes)}")
    x, y, z = (lambda v: v & 1), (lambda v: (v >> 1) & 1), (lambda v: (v >> 2) & 1)
    reps = {"0": lambda v: 0, "x": x, "x&y": lambda v: x(v) & y(v), "x^y": lambda v: x(v) ^ y(v),
            "x&y&z": lambda v: x(v) & y(v) & z(v), "x^y^z": lambda v: x(v) ^ y(v) ^ z(v),
            "x&(y|z)": lambda v: x(v) & (y(v) | z(v)), "x&(y^z)": lambda v: x(v) & (y(v) ^ z(v)),
            "x^(y&z)": lambda v: x(v) ^ (y(v) & z(v)), "(x&y)|(~x&z)": lambda v: (x(v) & y(v)) | ((1 - x(v)) & z(v)),
            "(x|y)&(x^z)": lambda v: (x(v) | y(v)) & (x(v) ^ z(v)), "(x^y)|(x^z)": lambda v: (x(v) ^ y(v)) | (x(v) ^ z(v)),
            "<xyz>": lambda v: int(x(v) + y(v) + z(v) >= 2), "S1(x,y,z)": lambda v: int(x(v) + y(v) + z(v) == 1)}
    out.append("   representative class sizes: " + ", ".join(
        f"{k} {len({act(sum(f(v) << v for v in range(8)), 3, *g) for g in G3})}" for k, f in reps.items()))
    # 4. Theorem T
    for n in (3, 4):
        N = 1 << n; chow = {}
        for t in range(1 << N):
            key = (bin(t).count("1"),) + tuple(sum(bit(x, i) for x in range(N) if (t >> x) & 1) for i in range(n))
            chow.setdefault(key, []).append(t)
        thr = [t for t in range(1 << N) if is_threshold(t, n)]
        uniq = all(len(chow[(bin(t).count("1"),) + tuple(sum(bit(x, i) for x in range(N) if (t >> x) & 1) for i in range(n))]) == 1 for t in thr)
        out.append(f"4. n={n}: {len(thr)} threshold functions, Chow parameters unique among all {1<<N}: {uniq}")
    # 5. Theorems H, S at n <= 3
    for n in (1, 2, 3):
        N = 1 << n; FULL = (1 << N) - 1
        lits = [(i, s) for i in range(n) for s in (0, 1)]
        def clause_set(c):  # true points of a clause (set of literals)
            return sum(1 << x for x in range(N) if any(bit(x, i) == s for i, s in c))
        horn_cl, krom_cl = [], []
        for k in range(0, n + 1):
            for vars_ in itertools.combinations(range(n), k):
                for signs in itertools.product((0, 1), repeat=k):
                    c = list(zip(vars_, signs))
                    if sum(signs) <= 1: horn_cl.append(clause_set(c))
                    if k <= 2: krom_cl.append(clause_set(c))
        def closure(cls):
            S = {FULL}; frontier = [FULL]
            while frontier:
                nxt = []
                for f in frontier:
                    for c in cls:
                        g = f & c
                        if g not in S: S.add(g); nxt.append(g)
                frontier = nxt
            return S
        def and_closed(t): return all(((t >> (a & b)) & 1) for a in range(N) for b in range(N) if (t >> a) & 1 and (t >> b) & 1)
        def med_closed(t):
            T = [a for a in range(N) if (t >> a) & 1]
            return all((t >> ((a & b) | (a & c) | (b & c))) & 1 for a in T for b in T for c in T)
        H = closure(horn_cl); K = closure(krom_cl)
        out.append(f"5. n={n}: Horn-CNF-definable == AND-closed: {H == {t for t in range(1<<N) if and_closed(t)}} ({len(H)}); "
                   f"2CNF-definable == median-closed: {K == {t for t in range(1<<N) if med_closed(t)}} ({len(K)})")
    # 6. Horn = 2 * Moore
    for n in range(0, 5):
        N = 1 << n
        def and_closed(t): return all(((t >> (a & b)) & 1) for a in range(N) for b in range(N) if (t >> a) & 1 and (t >> b) & 1)
        ac = [t for t in range(1 << N) if and_closed(t)]
        moore = [t for t in ac if (t >> (N - 1)) & 1]
        out.append(f"6. n={n}: AND-closed {len(ac)}, containing 1..1: {len(moore)}, ratio {len(ac)/len(moore)}")
    print("\n".join(l for l in out if l))


def example_needs_5():
    """[5x1+3x2+2x3+2x4+x5 >= 9] is reachable with |w| <= 5 but not with |w| <= 4."""
    bit = lambda x, i: (x >> i) & 1
    ex = sum(1 << x for x in range(32) if 5*bit(x,0)+3*bit(x,1)+2*bit(x,2)+2*bit(x,3)+bit(x,4) >= 9)
    for w in itertools.product(range(-4, 5), repeat=5):
        sums = [sum(w[i] for i in range(5) if (x >> i) & 1) for x in range(32)]
        lo = max([sums[x] for x in range(32) if not (ex >> x) & 1], default=-99)
        hi = min([sums[x] for x in range(32) if (ex >> x) & 1], default=99)
        if lo < hi: return f"reachable with |w|<=4 by {w}"
    return "not reachable with |w| <= 4"

main()
print("2b. example", example_needs_5())
