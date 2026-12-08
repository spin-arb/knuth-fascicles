"""Independent second reading of the optimum-BST concept records' computed content.

Written from the records' own wording and the pinned secondary sources (Erickson 3.9,
cp-algorithms "Knuth optimization"), sharing no code with research/inventory/v3-optimum-bst/.
Ground truth is brute-force enumeration of every ordered binary tree on an interval.
Exact arithmetic (ints and Fractions) throughout. Prints one line per check, then a summary.
"""
import itertools
import random
import sys
from fractions import Fraction
from functools import lru_cache

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


# ---------- brute force: all ordered binary trees on keys lo..hi ----------
@lru_cache(maxsize=None)
def trees(lo, hi):
    """All BSTs on keys lo..hi as nested tuples (root, left, right); None = empty."""
    if lo > hi:
        return (None,)
    out = []
    for r in range(lo, hi + 1):
        for L in trees(lo, r - 1):
            for R in trees(r + 1, hi):
                out.append((r, L, R))
    return tuple(out)


def depths(t, d=0, acc=None):
    if acc is None:
        acc = {}
    if t is None:
        return acc
    acc[t[0]] = d
    depths(t[1], d + 1, acc)
    depths(t[2], d + 1, acc)
    return acc


def cost(t, w):
    """Weighted successful-search comparisons: sum w_i (depth_i + 1), root depth 0. w is 1-indexed."""
    return sum(w[k] * (d + 1) for k, d in depths(t).items())


def is_chain(t):
    while t is not None:
        if t[1] is not None and t[2] is not None:
            return False
        t = t[1] if t[1] is not None else t[2]
    return True


def restrict(t, lo, hi):
    """Delete every key outside lo..hi from a BST, keeping the BST order (subtree splicing)."""
    if t is None:
        return None
    r, L, R = t
    if r < lo:
        return restrict(R, lo, hi)
    if r > hi:
        return restrict(L, lo, hi)
    return (r, restrict(L, lo, hi), restrict(R, lo, hi))


# ---------- dynamic programs, written from the records' wording ----------
def tables(w, n):
    """Cubic DP over all intervals. Returns E, set of minimizing roots, W. 1-indexed, E[i][i-1]=0."""
    W = [[0] * (n + 2) for _ in range(n + 2)]
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            W[i][j] = W[i][j - 1] + w[j]
    E = [[0] * (n + 2) for _ in range(n + 2)]
    roots = {}
    for l in range(1, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            vals = {r: E[i][r - 1] + E[r + 1][j] for r in range(i, j + 1)}
            m = min(vals.values())
            E[i][j] = W[i][j] + m
            roots[(i, j)] = {r for r, v in vals.items() if v == m}
    return E, roots, W


def restricted(w, n):
    """Root-restricted DP: scan r = R(i,j-1)..R(i+1,j) upward, replace on ties (largest minimizer)."""
    W = [[0] * (n + 2) for _ in range(n + 2)]
    for i in range(1, n + 1):
        for j in range(i, n + 1):
            W[i][j] = W[i][j - 1] + w[j]
    E = [[0] * (n + 2) for _ in range(n + 2)]
    R = {}
    cand = 0
    per_len = {}
    for i in range(1, n + 1):
        E[i][i] = w[i]
        R[(i, i)] = i
    for l in range(2, n + 1):
        c_l = 0
        for i in range(1, n - l + 2):
            j = i + l - 1
            best, br = None, None
            for r in range(R[(i, j - 1)], R[(i + 1, j)] + 1):
                v = E[i][r - 1] + E[r + 1][j]
                c_l += 1
                if best is None or v <= best:
                    best, br = v, r
            E[i][j] = W[i][j] + best
            R[(i, j)] = br
        per_len[l] = c_l
        cand += c_l
    return E, R, cand, per_len


def maxcost_chain_rec(w, n):
    M = [[0] * (n + 2) for _ in range(n + 2)]
    for l in range(1, n + 1):
        for i in range(1, n - l + 2):
            j = i + l - 1
            Wij = sum(w[i:j + 1])
            M[i][j] = Wij + max(M[i + 1][j], M[i][j - 1])
    return M


def weight_vectors(n, vals):
    for t in itertools.product(vals, repeat=n):
        yield [0] + list(t)


def main():
    # ---- A: brute force vs cubic DP, every interval; roots; monotonicity; restricted DP ----
    nvec = nscores = nroots = 0
    ok_dp = ok_mono = ok_restr = ok_tele = ok_max = ok_chain = ok_prune = True
    for n in range(0, 7):
        for w in weight_vectors(n, (0, 1, 2)):
            nvec += 1
            E, roots, W = tables(w, n)
            for i in range(1, n + 1):
                for j in range(i, n + 1):
                    ts = trees(i, j)
                    cs = [cost(t, w) for t in ts]
                    nscores += len(cs)
                    m = min(cs)
                    bf_roots = {t[0] for t, c in zip(ts, cs) if c == m}
                    nroots += 1
                    if m != E[i][j] or bf_roots != roots[(i, j)]:
                        ok_dp = False
                    # max cost: brute force vs chain recurrence, and attained by a chain
                    M = max(cs)
                    if i == 1 and j == n:
                        if M != maxcost_chain_rec(w, n)[1][n]:
                            ok_max = False
                        if not any(is_chain(t) and c == M for t, c in zip(ts, cs)):
                            ok_chain = False
            if n >= 1:
                Rl = {k: max(v) for k, v in roots.items()}
                for i in range(1, n + 1):
                    for j in range(i + 1, n + 1):
                        if not (Rl[(i, j - 1)] <= Rl[(i, j)] <= Rl[(i + 1, j)]):
                            ok_mono = False
                E2, R2, cand, per_len = restricted(w, n)
                if any(E2[i][j] != E[i][j] or R2[(i, j)] != Rl[(i, j)]
                       for i in range(1, n + 1) for j in range(i, n + 1)):
                    ok_restr = False
                for l, c in per_len.items():
                    m_ = n - l + 1
                    if c != R2[(m_ + 1, n)] - R2[(1, l - 1)] + m_:
                        ok_tele = False
            # pruning: restricting an optimum tree on 1..n to a subinterval never raises any depth
            if n >= 1 and all(x == 0 for x in w[1:]):  # trees are weight-independent: once per n
                for t in trees(1, n):
                    dfull = depths(t)
                    for a in range(1, n + 1):
                        for b in range(a, n + 1):
                            dr = depths(restrict(t, a, b))
                            if set(dr) != set(range(a, b + 1)) or any(dr[k] > dfull[k] for k in dr):
                                ok_prune = False
    check("A1 brute force = cubic DP: cost and full minimizing-root set, every interval, n=0..6, w in {0,1,2}",
          ok_dp, f"vectors={nvec} tree-scores={nscores} interval-roots={nroots}")
    check("A2 largest minimizing roots satisfy R(i,j-1)<=R(i,j)<=R(i+1,j)", ok_mono)
    check("A3 restricted DP (upward scan, replace on tie) = cubic DP cost and largest root", ok_restr)
    check("A4 per-length candidate count = R(m+1,n)-R(1,l-1)+m, m=n-l+1", ok_tele)
    check("A5 brute-force maximum cost = chain recurrence M(i,j)=W(i,j)+max(M(i+1,j),M(i,j-1))", ok_max)
    check("A6 maximum cost attained by a degenerate (chain) tree", ok_chain)
    check("A7 restriction of any BST to a key interval keeps exactly those keys and never increases a depth", ok_prune)

    # ---- B: wider domain, DP only: QI for E, B_p-B_q monotonicity, roots, restricted DP ----
    def qi_and_b(w, n):
        E, roots, W = tables(w, n)
        Ex = lambda a, b: E[a][b] if a <= b else 0
        qi = True
        for a in range(1, n + 2):
            for b in range(a, n + 2):
                for c in range(b - 1, n + 1):
                    for d in range(c, n + 1):
                        # a<=b<=c+1<=d+1
                        if Ex(a, c) + Ex(b, d) > Ex(a, d) + Ex(b, c):
                            qi = False
        Bm = True
        B = lambda r, i, j: Ex(i, r - 1) + Ex(r + 1, j)
        for i in range(1, n + 1):
            for j in range(i, n):
                for p in range(i, j + 1):
                    for q in range(p + 1, j + 1):
                        # right extension: B_p - B_q nondecreasing
                        if B(p, i, j) - B(q, i, j) > B(p, i, j + 1) - B(q, i, j + 1):
                            Bm = False
        for i in range(2, n + 1):
            for j in range(i, n + 1):
                for p in range(i, j + 1):
                    for q in range(p + 1, j + 1):
                        # left extension: B_p - B_q nonincreasing
                        if B(p, i - 1, j) - B(q, i - 1, j) > B(p, i, j) - B(q, i, j):
                            Bm = False
        Rl = {k: max(v) for k, v in roots.items()}
        mono = all(Rl[(i, j - 1)] <= Rl[(i, j)] <= Rl[(i + 1, j)]
                   for i in range(1, n + 1) for j in range(i + 1, n + 1))
        E2, R2, cand, _ = restricted(w, n)
        restr = all(E2[i][j] == E[i][j] and R2[(i, j)] == Rl[(i, j)]
                    for i in range(1, n + 1) for j in range(i, n + 1))
        return qi, Bm, mono, restr

    nB = 0
    okq = okb = okm = okr = True
    for n in range(1, 9):
        for w in weight_vectors(n, (0, 1, 2, 3)):
            if n >= 8 and random.Random(sum(w) * 7919 + n).random() > 0.15:
                continue  # n=8: a deterministic 15% sample of 4^8 vectors
            nB += 1
            q, b, m, r = qi_and_b(w, n)
            okq &= q; okb &= b; okm &= m; okr &= r
    rng = random.Random(20261208)
    for _ in range(300):
        n = rng.randint(9, 14)
        w = [0] + [Fraction(rng.randint(0, 50), rng.randint(1, 7)) if rng.random() > 0.2 else Fraction(0) for _ in range(n)]
        nB += 1
        q, b, m, r = qi_and_b(w, n)
        okq &= q; okb &= b; okm &= m; okr &= r
    check("B1 E satisfies E(a,c)+E(b,d)<=E(a,d)+E(b,c) for all a<=b<=c+1<=d+1 (empty intervals included)",
          okq, f"weight vectors={nB} (n=1..7 all of {{0..3}}^n, n=8 sampled, 300 random rational n=9..14)")
    check("B2 for p<q, B_p-B_q nondecreasing under right extension and nonincreasing under left extension", okb)
    check("B3 largest-root monotonicity on the wider domain", okm)
    check("B4 restricted DP = cubic DP on the wider domain", okr)

    # ---- B5: Hamilton's chain theorem on random rational weights, n=7..8, brute force ----
    rng = random.Random(1111)
    ok5 = ok6 = True
    for _ in range(200):
        n = rng.randint(7, 8)
        w = [0] + [Fraction(rng.randint(0, 30), rng.randint(1, 5)) for _ in range(n)]
        cs = [(t, cost(t, w)) for t in trees(1, n)]
        M = max(c for _, c in cs)
        ok5 &= (M == maxcost_chain_rec(w, n)[1][n])
        ok6 &= any(is_chain(t) and c == M for t, c in cs)
    check("B5 maximum cost = chain recurrence and attained by a chain, 200 random rational vectors n=7..8 (brute force)", ok5 and ok6)

    # ---- C: counted examples ----
    w = [0, 4, 3, 4]
    E, roots, W = tables(w, 3)
    ts = trees(1, 3)
    cs = {t: cost(t, w) for t in ts}
    endpoint_best = min(c for t, c in cs.items() if t[0] in (1, 3))
    check("C1 weights (4,3,4): optimum 19, unique root 2; best endpoint-rooted tree 21; 5 trees",
          E[1][3] == 19 and roots[(1, 3)] == {2} and endpoint_best == 21 and len(ts) == 5 and 3 + 2 * 4 + 2 * 4 == 19)
    w0 = [0, 0, 0, 0]
    E, roots, W = tables(w0, 3)
    arb = {(1, 2): 2, (1, 3): 1}
    check("C2 all-zero weights: every root minimizes; R(1,2)=2,R(1,3)=1 breaks R(1,2)<=R(1,3); largest rule gives R(i,j)=j",
          all(roots[(i, j)] == set(range(i, j + 1)) for i in range(1, 4) for j in range(i, 4))
          and not (arb[(1, 2)] <= arb[(1, 3)])
          and all(max(roots[(i, j)]) == j for i in range(1, 4) for j in range(i, 4)))
    ok = all(sum(l * (n - l + 1) for l in range(1, n + 1)) == n * (n + 1) * (n + 2) // 6 for n in range(0, 200))
    check("C3 sum_{l=1}^n l(n-l+1) = n(n+1)(n+2)/6 (n=0..199)", ok)
    # reconstruction creates exactly n nodes and attains E
    ok = True
    rng = random.Random(7)
    for _ in range(500):
        n = rng.randint(0, 12)
        w = [0] + [rng.randint(0, 9) for _ in range(n)]
        E2, R2, _, _ = restricted(w, n) if n else ([[0, 0], [0, 0]], {}, 0, {})

        def build(i, j):
            if i > j:
                return None
            r = R2[(i, j)]
            return (r, build(i, r - 1), build(r + 1, j))
        t = build(1, n)
        d = depths(t)
        if sorted(d) != list(range(1, n + 1)) or (n and cost(t, w) != E2[1][n]):
            ok = False
    check("C4 reconstruction from the root table yields exactly n nodes and attains E(1,n) (500 random)", ok)
    # zero total weight: every tree costs 0
    check("C5 W=0: every tree on 1..5 costs 0", all(cost(t, [0] * 6) == 0 for t in trees(1, 5)))
    # count trees in A for comparison with the first reading's stated totals
    tot_scores = sum(len(trees(i, j)) for n in range(0, 7) for _ in range(3 ** n)
                     for i in range(1, n + 1) for j in range(i, n + 1))
    tot_vec = sum(3 ** n for n in range(0, 7))
    tot_int = sum(3 ** n * n * (n + 1) // 2 for n in range(0, 7))
    tot_complete = sum(3 ** n * len(trees(1, n)) for n in range(0, 7))
    print(f"INFO  complete-tree scores (interval 1..n only): {tot_complete}")
    print(f"INFO  domain n=0..6, w in {{0,1,2}}: {tot_vec} weight vectors, {tot_scores} interval-tree scores, {tot_int} interval roots")
    n_pass = sum(ok for _, ok in RESULTS)
    print(f"SUMMARY {n_pass} of {len(RESULTS)} checks pass")
    return 0 if n_pass == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
