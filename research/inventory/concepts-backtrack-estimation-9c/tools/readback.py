#!/usr/bin/env python3
"""Operative readback of Section 7.2.2.9 (pre-fascicle 9c, zeroth printing 31 Oct 2026).

Reconstructs the text's examples from its own definitions and recomputes the printed numbers:
the pi graph (pre-fascicle 8b, Section 7.2.2.5 definition), binary and multiway search trees for
independent sets, the Algorithm P variance formula (exercise 8), Chen subsets and the exact output
distribution of Algorithm C, Theorem V's hefts and variance (implemented as answer 37's steps
V1-V11), and the small tree of Fig. 403. Only numbers and our own code; no text is reproduced.
Prints one line per check: OK/FAIL, what, computed, printed.
"""
from fractions import Fraction as F
import itertools, sys

RESULTS = []


def check(name, got, want):
    ok = got == want
    RESULTS.append(ok)
    print(f"{'OK  ' if ok else 'FAIL'} {name}: computed {got}; printed {want}")


# --- pi graph -------------------------------------------------------------------------------
def pi_bits(nbits):
    """Binary digits pi_0 pi_1 ... of pi = 11.001001..., pi_0 being the 2's bit."""
    prec = nbits + 64
    one = 1 << prec

    def arctan_inv(x):  # arctan(1/x) * 2^prec
        total, term, k, x2 = 0, one // x, 1, x * x
        while term:
            total += term // k if (k // 2) % 2 == 0 else -(term // k)
            term //= x2
            k += 2
        return total
    pi = 4 * (4 * arctan_inv(5) - arctan_inv(239))  # Machin
    s = bin(pi >> (prec - (nbits - 2)))[2:]          # '11' then nbits-2 fraction bits
    return [int(c) for c in s[:nbits]]


def pi_graph(n):
    bits = pi_bits(n * (n - 1) // 2 + n + 8)
    adj = [set() for _ in range(n)]
    for k in range(n):
        for j in range(k):
            if bits[j + k * (k - 1) // 2]:
                adj[j].add(k); adj[k].add(j)
    return adj


# --- search trees ---------------------------------------------------------------------------
class Node:
    __slots__ = ("label", "kids", "parent", "cost", "sub", "h", "name")

    def __init__(self, label, parent=None):
        self.label, self.kids, self.parent, self.name = label, [], parent, None


def binary_tree(adj, n):
    root = Node(frozenset(range(n)))
    stack = [root]
    while stack:
        s = stack.pop()
        if s.label:
            v = max(s.label)
            rest = s.label - {v}
            s.kids = [Node(rest, s), Node(rest - adj[v], s)]
            stack.extend(s.kids)
    return root


def multiway_tree(adj, n):
    root = Node(frozenset(range(n)))
    stack = [root]
    while stack:
        s = stack.pop()
        for v in sorted(s.label):
            s.kids.append(Node(frozenset(u for u in s.label if u < v and u not in adj[v]), s))
        stack.extend(s.kids)
    return root


def nodes(root):
    out, stack = [], [root]
    while stack:
        s = stack.pop(); out.append(s); stack.extend(reversed(s.kids))
    return out  # preorder


def set_costs(root, leaf_only):
    order = nodes(root)
    for s in order:
        s.cost = (0 if s.kids else 1) if leaf_only else 1
    for s in reversed(order):
        s.sub = s.cost + sum(k.sub for k in s.kids)
    return order


def var_path(order, root):
    """Exercise 8's formula: sum over s of w(s) * sum_{j<k} (cost(s_j)-cost(s_k))^2."""
    w = {id(root): 1}; v = 0
    for s in order:
        ws = w[id(s)]
        for k in s.kids:
            w[id(k)] = ws * len(s.kids)
        for a, b in itertools.combinations(s.kids, 2):
            v += ws * (a.sub - b.sub) ** 2
    return v


def heft_variance(order, root):
    """Theorem V via answer 37 (steps V1-V11): hefts and var(X) for Algorithm C."""
    for s in order:
        for k in s.kids:
            k.parent = s
    heads = {}
    for s in reversed(order):  # V2 (any order within a stratum will do)
        heads.setdefault(s.h, []).append(s)
    heft = {id(root): 1}; V = 0
    for h in sorted(heads):
        if h == 0:
            continue
        layer = heads[h]
        for p in layer:  # V4
            heft[id(p)] = heft[id(p.parent)]
        for i, p in enumerate(layer):
            for q in layer[i + 1:]:
                pp, qq = p.parent, q.parent  # V7
                while pp.h != qq.h:
                    if pp.h > qq.h:
                        pp = pp.parent
                    else:
                        qq = qq.parent
                if pp is not qq:
                    continue
                V += heft[id(pp)] * (p.sub - q.sub) ** 2  # V8
                heft[id(p)] += heft[id(pp)]; heft[id(q)] += heft[id(pp)]
    return V, heft


def algorithm_c_distribution(root, cost):
    """Exact output distribution of Algorithm C (steps C1-C5 with merge), as {(X, S): prob}."""
    out = {}

    def run(h, hmax, S, W, X, chosen, prob):
        while W.get(h, 0) == 0:  # C2
            h += 1
        s, w = S[h], W[h]  # C3
        X += w * cost(s); chosen = chosen + (s,)
        if not s.kids and h == hmax:  # C4
            key = (X, frozenset(map(id, chosen)))
            out[key] = out.get(key, 0) + prob
            return
        # C5: merge every child in order; each merge may branch on U < W/W'
        states = [(dict(S), dict(W), hmax, prob)]
        for k in s.kids:
            nxt = []
            for S1, W1, hm, pr in states:
                h2 = k.h; w2 = W1.get(h2, 0); hm = max(hm, h2)
                if w2 == 0:
                    S2, W2 = dict(S1), dict(W1); S2[h2] = k; W2[h2] = w; nxt.append((S2, W2, hm, pr))
                else:
                    tot = w2 + w; f = F(w, tot)
                    S2, W2 = dict(S1), dict(W1); S2[h2] = k; W2[h2] = tot; nxt.append((S2, W2, hm, pr * f))
                    S3, W3 = dict(S1), dict(W1); W3[h2] = tot; nxt.append((S3, W3, hm, pr * (1 - f)))
            states = nxt
        for S1, W1, hm, pr in states:
            run(h + 1, hm, S1, W1, X, chosen, pr)

    run(0, 0, {0: root}, {0: 1}, 0, (), F(1))
    return out


def moments(dist):
    m1 = sum(p * x for (x, _), p in dist.items())
    m2 = sum(p * x * x for (x, _), p in dist.items())
    return sum(dist.values()), m1, m2 - m1 * m1


def chen_subsets(order, root):
    """Brute force: all subsets satisfying properties (i)-(iv)."""
    allnodes = order
    res = []
    others = [s for s in allnodes if s is not root]
    for r in range(len(others) + 1):
        for comb in itertools.combinations(others, r):
            S = set(map(id, comb)) | {id(root)}
            strata = [s.h for s in comb] + [root.h]
            if len(set(strata)) != len(strata):
                continue  # (iv)
            if any(id(s.parent) not in S for s in comb):
                continue  # (ii)
            hs = set(strata)
            if any(id(s.parent) in S and s.h not in hs for s in others):
                continue  # (iii)
            res.append(S)
    return res


# --- Fig. 403 -------------------------------------------------------------------------------
def fig403():
    spec = {"A": "BCF", "B": "E", "C": "DGI", "D": "M", "F": "HL", "G": "JK"}
    strat = dict(A=0, B=1, C=1, D=2, E=3, F=3, G=3, H=4, I=4, J=4, K=4, L=5, M=5)
    N = {x: Node(frozenset()) for x in strat}
    for x, n in N.items():
        n.name, n.h = x, strat[x]
    for p, ks in spec.items():
        N[p].kids = [N[k] for k in ks]
        for k in ks:
            N[k].parent = N[p]
    return N


def algorithm_c_fixed_u(root, u):
    """One run of Algorithm C (children merged left to right) with every uniform deviate equal to u."""
    S, W, h, hmax, chosen = {0: root}, {0: 1}, 0, 0, []
    while True:
        while W.get(h, 0) == 0:
            h += 1
        s, w = S[h], W[h]; chosen.append((s, w))
        if not s.kids and h == hmax:
            return chosen
        for k in s.kids:
            h2 = k.h; hmax = max(hmax, h2); w2 = W.get(h2, 0)
            if w2 == 0:
                S[h2], W[h2] = k, w
            else:
                W[h2] = w2 + w
                if u < F(w, w2 + w):
                    S[h2] = k
        h += 1


def main():
    # Fig. 403 small tree
    N = fig403(); root = N["A"]
    order = nodes(root)
    cs = chen_subsets(order, root)
    names = sorted("".join(sorted((s.name for s in order if id(s) in S), key=lambda x: (N[x].h, x))) for S in cs)
    check("Fig.403 number of Chen subsets", len(cs), 9)
    check("Fig.403 Chen subsets", names, sorted(["ABE", "ABFHL", "ACDFHL", "ACDFHM", "ACDFIL", "ACDFIM", "ACDGIM", "ACDGJM", "ACDGKM"]))
    # symbolic-free check with random integer costs: Algorithm C exact distribution vs Theorem V
    import random
    rnd = random.Random(9)
    for trial in range(5):
        for s in order:
            s.cost = rnd.randint(-5, 9)
        for s in reversed(order):
            s.sub = s.cost + sum(k.sub for k in s.kids)
        dist = algorithm_c_distribution(root, lambda s: s.cost)
        tot, mean, var = moments(dist)
        V, heft = heft_variance(order, root)
        check(f"Fig.403 trial {trial}: total probability, E X = cost(T), var = Theorem V",
              (tot, mean, var), (1, root.sub, V))
    hefts = tuple(heft[id(N[x])] for x in "ABCDEFGHIJKLM")
    check("Fig.403 hefts w(A..M)", hefts, (1, 2, 2, 2, 3, 3, 3, 4, 7, 8, 8, 4, 3))
    # probabilities of the nine Chen subsets (Fig. 406)
    for s in order:
        s.cost = 0
    dist = algorithm_c_distribution(root, lambda s: 0)
    byname = {}
    for (x, S), p in dist.items():
        nm = "".join(sorted((s.name for s in order if id(s) in S), key=lambda x: (N[x].h, x)))
        byname[nm] = byname.get(nm, 0) + p
    want = {"ABE": F(2, 6), "ABFHL": F(9, 54), "ACDFHL": F(18, 300), "ACDFHM": F(12, 300), "ACDFIL": F(12, 300),
            "ACDFIM": F(8, 300), "ACDGIM": F(16, 192), "ACDGJM": F(24, 192), "ACDGKM": F(24, 192)}
    check("Fig.406 probabilities of the nine imitation trees", byname, want)


    run = algorithm_c_fixed_u(root, F(2, 5))
    check("exercise 14: Algorithm C on Fig.403 with U = 2/5", ["%s%d" % (n.name, w) for n, w in run],
          ["A1", "C2", "D2", "G3", "J8", "M2"])
    counts = [1, 4096, 4190310, 1427544996, 182194979725, 9291979435922, 197255119600988, 1792775452108880,
              7121172972180096, 12558590689855334, 9956022747349148, 3583838539300134, 590649524479701,
              44880043687654, 1581582919448, 25981609725, 199845828, 722567, 1250, 0]
    check("answer 20 counts (k = 0..19) sum to the p.8 total for Pi4096", sum(counts), 35856268459815803)
    from math import comb
    ev = sum(F(comb(4096, k), 2 ** (k * (k - 1) // 2)) for k in range(80))  # later terms are below 1e-300
    check("answer 19: expected independent sets of G(4096, 1/2), 13 significant digits", "%.12e" % float(ev), "3.690196266499e+16")

    # Pi graph examples
    for n, want_sets in ((8, 26), (64, 33607)):
        adj = pi_graph(n)
        if n == 8:
            check("Pi8: vertex 7 adjacent to exactly 1,3,5", sorted(adj[7]), [1, 3, 5])
        bt = binary_tree(adj, n); ob = set_costs(bt, True)
        mt = multiway_tree(adj, n); om = set_costs(mt, False)
        check(f"Pi{n} independent sets (binary leaves)", bt.sub, want_sets)
        check(f"Pi{n} independent sets (multiway nodes)", mt.sub, want_sets)
        for s in ob:
            s.h = n - len(s.label)
        for s in om:
            s.h = n - len(s.label)
        vp_b, vp_m = var_path(ob, bt), var_path(om, mt)
        vc_b, vc_m = heft_variance(ob, bt)[0], heft_variance(om, mt)[0]
        if n == 8:
            check("Pi8 multiway leaves (paths of Algorithm P)", sum(1 for s in om if not s.kids), 17)
            leaves = [s for s in om if not s.kids]
            wts = {}
            def walk(s, w):
                if not s.kids:
                    wts.setdefault(w, 0); return
                for k in s.kids:
                    walk(k, w)
            ests = []
            def walk2(s, w, x):
                x += w * s.cost
                if not s.kids:
                    ests.append(x); return
                for k in s.kids:
                    walk2(k, w * len(s.kids), x)
            walk2(mt, 1, 0)
            check("Pi8 multiway Algorithm P smallest/largest estimate", (min(ests), max(ests)), (9, 105))
            check("Pi8 path variance binary/multiway", (vp_b, vp_m), (1440, 439))
            check("Pi8 stratified (Algorithm C) variance binary/multiway", (vc_b, vc_m), (2, 0))
            for o, t in ((ob, bt), (om, mt)):
                d = algorithm_c_distribution(t, lambda s: s.cost)
                tot, mean, var = moments(d)
                check("Pi8 exact Algorithm C distribution: total, mean, variance", (tot, mean, var),
                      (1, t.sub, heft_variance(o, t)[0]))
            check("Pi8 multiway: number of Chen subsets (exercise 15)", len(chen_subsets(om, mt)), 80)
        else:
            check("Pi64 path variance binary/multiway", (vp_b, vp_m), (262248355250929018767, 40836274204))
            check("Pi64 stratified variance binary/multiway", (vc_b, vc_m), (137328404, 24847958))

    # complete graph K_n, binary tree (text p.3)
    for n in (3, 5, 10):
        adj = [set(range(n)) - {v} for v in range(n)]
        bt = binary_tree(adj, n); ob = set_costs(bt, True)
        check(f"K_{n} binary: E X = n+1, var formula", (bt.sub, var_path(ob, bt)),
              (n + 1, 2 ** (n + 1) + 2 ** n - 2 - (n + 1) ** 2))
    print(f"{sum(RESULTS)} of {len(RESULTS)} checks agree")
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
