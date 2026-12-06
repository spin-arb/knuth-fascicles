#!/usr/bin/env python3
"""Operative readback of pf0b (Section 7.1.1): execute the constructions of the main text.

Each check implements a construction or claim as condensed in the concept records and compares
with what pf0b prints. Source values are quoted only as numbers, bit strings and formula shapes
(facts), with their page; nothing here transcribes prose. Lines: 'ok'/'DIFF', what, page.

  A  (32) p.10      Rivest's 8-clause 3CNF: any 7 clauses satisfiable in exactly 2 ways; all 8 not
  B  (34)-(36) pp.12-14  Algorithm C (core of definite Horn clauses) on the grammar's 640 clauses,
                    cross-checked against adjacent pairs in strings generated from the grammar
  C  (37)-(42) pp.14-16  the comedians' 2SAT instance via Theorem K (strong components)
  D  (47)-(49) p.18  Post's construction (Theorem P) for the median of five; size 2046
  E  (50)-(55), (64), (65), (67) pp.19-22  median laws by the zero-one principle
  F  Fig. 7 p.20    intervals in the 4x4x4 cube; median of x, y, z
  G  (63) pp.21-22  median labels of a free tree by projection; augmented graph
  H  Algorithm H pp.23-24  on the tree, the 4x4x4 cube, Table 2's graph and random median graphs
  I  Table 2 p.25   labels from truth tables; degree = number of prime implicants (ex. 70, 84)
  J  (69)-(70) p.27  the comparator-inverter network example
  K  Theorem F (71)-(74) pp.27-28  build the CI-net from Table 2's labels and test it
  L  (81)-(89) pp.29-30, Theorem T p.31  threshold/majority conversion, weights, Chow parameters
  M  (91)-(94) pp.31-32  two-level majority for S_{2,3,6,8,9}; Sasaki's parity formulas
"""
import collections
import itertools
import random
import sys

BAD = 0


def report(ok, what):
    global BAD
    BAD += not ok
    print(("ok   " if ok else "DIFF ") + what)


def med(*xs):
    """Median (majority) of an odd multiset of bits."""
    assert len(xs) % 2 == 1
    return int(sum(xs) > len(xs) // 2)


# ---------------------------------------------------------------- A: Rivest's clauses (32)
def check_A():
    # literal (v, positive?) ; read on the page image of p.10
    C = [((2, 1), (3, 1), (4, 0)), ((1, 1), (3, 1), (4, 1)), ((1, 0), (2, 1), (4, 1)), ((1, 0), (2, 0), (3, 1)),
         ((2, 0), (3, 0), (4, 1)), ((1, 0), (3, 0), (4, 0)), ((1, 1), (2, 0), (4, 0)), ((1, 1), (2, 1), (3, 0))]
    pts = list(itertools.product((0, 1), repeat=4))
    sat = lambda cl, x: any(x[v - 1] == s for v, s in cl)
    report(not any(all(sat(c, x) for c in C) for x in pts), "A (32) p.10: all eight clauses unsatisfiable")
    counts = [sum(all(sat(c, x) for k, c in enumerate(C) if k != d) for x in pts) for d in range(8)]
    report(counts == [2] * 8, f"A (32) p.10: each 7-subset satisfiable in exactly two ways: {counts}")
    sol = [x for x in pts if all(sat(c, x) for c in C[:7])]
    report({x[:3] for x in sol} == {(0, 0, 1)}, f"A (32) p.10: first seven clauses force x1x2x3 = 001 (solutions {sol})")


# ---------------------------------------------------------------- B: Algorithm C and grammar (34)-(35)
TERM = list("+-*/()abc01")


def grammar_clauses():
    """(35) p.12, read on the page image: (hypotheses, conclusion) with x, y over the 11 terminals."""
    one = [("xT", "xE"), ("Tx", "Ex"), ("Ex", "x+"), ("xT", "+x"), ("Ex", "x-"), ("xT", "-x"), ("xF", "xT"),
           ("Fx", "Tx"), ("xF", "-x"), ("Tx", "x*"), ("xF", "*x"), ("Tx", "x/"), ("xF", "/x"), ("xV", "xF"),
           ("Vx", "Fx"), ("xC", "xF"), ("Cx", "Fx"), ("xE", "(x"), ("Ex", "x)"), ("xL", "xV"), ("Lx", "Vx"),
           ("Dx", "Vx"), ("xD", "xC"), ("Dx", "Cx")]
    two = [(("Vx", "yL"), "xy"), (("Vx", "yD"), "xy"), (("Cx", "yD"), "xy")]
    facts = ["-T", "(F", "F)", "aL", "La", "bL", "Lb", "cL", "Lc", "0D", "D0", "1D", "D1"]
    out = []
    for h, c in one:
        for x in TERM:
            out.append(([h.replace("x", x, 1) if h[0] == "x" else h[0] + x], c.replace("x", x)))
    for (h1, h2), c in two:
        for x in TERM:
            for y in TERM:
                out.append(([h1[0] + x, y + h2[1]], x + y))
    out += [([], f) for f in facts]
    return one, two, facts, out


def algorithm_C(props, clauses):
    """Steps C1-C6 of pf0b p.13-14 with the six fields and the stack."""
    CONCL, COUNT = {}, {}
    TRUTH = {p: 0 for p in props}
    LAST = {p: None for p in props}
    CLAUSE, PREV = [], []
    S = []
    for c, (hyps, v) in enumerate(clauses):                          # C1
        CONCL[c], COUNT[c] = v, len(hyps)
        if not hyps:
            if TRUTH[v] == 0:
                TRUTH[v] = 1; S.append(v)
        else:
            for u in hyps:
                h = len(CLAUSE); CLAUSE.append(c); PREV.append(LAST[u]); LAST[u] = h
    while S:                                                          # C2
        p = S.pop(); h = LAST[p]
        while h is not None:                                          # C3
            c = CLAUSE[h]; COUNT[c] -= 1                              # C4
            if COUNT[c] == 0:
                q = CONCL[c]                                          # C5
                if TRUTH[q] == 0:
                    TRUTH[q] = 1; S.append(q)
            h = PREV[h]                                               # C6
    return {p for p in props if TRUTH[p]}


GRAMMAR = {"E": [["T"], ["E", "+", "T"], ["E", "-", "T"]], "T": [["F"], ["-", "F"], ["T", "*", "F"], ["T", "/", "F"]],
           "F": [["V"], ["C"], ["(", "E", ")"]], "V": [["L"], ["V", "L"], ["V", "D"]], "L": [["a"], ["b"], ["c"]],
           "C": [["D"], ["C", "D"]], "D": [["0"], ["1"]]}  # (34) p.12


def random_string(X, rng, depth=0):
    """A random derivation from nonterminal X of grammar (34); deep calls take the first rule."""
    rules = GRAMMAR[X]
    rhs = rules[0] if depth > 12 else rng.choice(rules)
    return "".join(random_string(s, rng, depth + 1) if s in GRAMMAR else s for s in rhs)


def derives(X, s, memo={}):
    """Membership by splitting (every symbol yields a nonempty string)."""
    key = (X, s)
    if key not in memo:
        memo[key] = False
        res = False
        for rhs in GRAMMAR[X]:
            def fit(i, k):
                if k == len(rhs):
                    return i == len(s)
                sym = rhs[k]
                for j in range(i + 1, len(s) - (len(rhs) - k - 1) + 1):
                    part = s[i:j]
                    if (part == sym if sym not in GRAMMAR else derives(sym, part)) and fit(j, k + 1):
                        return True
                return False
            if fit(0, 0):
                res = True; break
        memo[key] = res
    return memo[key]


def check_B():
    one, two, facts, clauses = grammar_clauses()
    report(len(one) == 24 and len(two) == 3 and len(facts) == 13 and len(clauses) == 640,
           f"B (35) p.12: 24*11 + 3*11*11 + 13 = {len(clauses)} definite Horn clauses (printed 640)")
    NT = list("ETFVLCD")
    props = {X + x for X in NT for x in TERM} | {x + X for X in NT for x in TERM} | {x + y for x in TERM for y in TERM}
    report(len(props) == 275, f"B p.12: propositions 7*11 + 11*7 + 11*11 = {len(props)} (printed 275)")
    core = algorithm_C(props, clauses)
    report("-E" in core and "(-" in core, "B p.13: -E is in the core, hence '(-' can occur")
    report("++" not in core and "*-" not in core, "B p.13: '++' and '*-' are not in the core")
    rng = random.Random(1)
    samples = {X: [random_string(X, rng) for _ in range(20000)] for X in NT}
    pairs = {s[i:i + 2] for s in samples["E"] for i in range(len(s) - 1)}
    starts = {s[0] + X for X in NT for s in samples[X]}
    ends = {X + s[-1] for X in NT for s in samples[X]}
    cp = {p for p in core if p[0] in TERM and p[1] in TERM}
    report(cp == pairs, f"B: core adjacency pairs ({len(cp)}) = pairs seen in 20000 random derivations ({len(pairs)})")
    report({p for p in core if p[1] in NT} == starts and {p for p in core if p[0] in NT} == ends,
           "B: core 'X can start/end with x' propositions = those seen in random derivations")
    report(derives("E", "a/(-b0-10)+cc*cc"), "B p.12: a/(-b0-10)+cc*cc is an expression")
    report(not derives("E", "a++b") and not derives("E", "a*-b"), "B: a++b and a*-b are not expressions (parser)")
    print(f"     core size {len(core)} of 275 propositions; adjacency pairs {len(cp)} of 121")


# ---------------------------------------------------------------- C: comedians (37)-(42)
COMEDIANS = {  # (37) p.14: hotels and days; variable true = first hotel on first day
    "t": ("A", "C", 1, 2), "u": ("B", "E", 1, 2), "v": ("D", "E", 2, 3), "w": ("A", "D", 1, 3),
    "x": ("C", "E", 1, 3), "y": ("B", "D", 2, 3), "z": ("B", "C", 1, 2)}


def comedian_clauses(names):
    def slots(c, val):
        h1, h2, d1, d2 = COMEDIANS[c]
        return {(h1, d1), (h2, d2)} if val else {(h1, d2), (h2, d1)}
    cl = []
    for a, b in itertools.combinations(sorted(names), 2):
        for va in (0, 1):
            for vb in (0, 1):
                if slots(a, va) & slots(b, vb):
                    cl.append(((a, 1 - va), (b, 1 - vb)))  # forbid a=va & b=vb
    return cl


def two_sat(vars_, clauses):
    """Theorem K: satisfiable iff no strong component holds x and its complement; also returns
    the assignment 'value 1 for each literal in a component found before its complement'
    (Tarjan's algorithm reports sinks first, pf0b p.16)."""
    lits = [(v, s) for v in vars_ for s in (0, 1)]
    adj = {l: [] for l in lits}
    for (a, sa), (b, sb) in clauses:
        adj[(a, 1 - sa)].append((b, sb)); adj[(b, 1 - sb)].append((a, sa))
    index, low, on, st, comp, order = {}, {}, set(), [], {}, []
    def strong(v):
        index[v] = low[v] = len(index); st.append(v); on.add(v)
        for w in adj[v]:
            if w not in index:
                strong(w); low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            k = len(order); order.append([])
            while True:
                w = st.pop(); on.discard(w); comp[w] = k; order[k].append(w)
                if w == v:
                    break
    for l in lits:
        if l not in index:
            strong(l)
    if any(comp[(v, 0)] == comp[(v, 1)] for v in vars_):
        return None, order, adj
    return {v: int(comp[(v, 1)] < comp[(v, 0)]) for v in vars_}, order, adj


def check_C():
    names = set(COMEDIANS)
    cl = comedian_clauses(names)
    report(len(cl) == 16, f"C (38) p.15: {len(cl)} Krom clauses from (37) (printed sixteen)")
    sol, _, _ = two_sat(sorted(names), cl)
    brute = [x for x in itertools.product((0, 1), repeat=7)
             if all(dict(zip(sorted(names), x))[a] == sa or dict(zip(sorted(names), x))[b] == sb for (a, sa), (b, sb) in cl)]
    report(sol is None and not brute, "C (42) p.15: the full instance is unsatisfiable (SCC test and brute force)")
    rest = names - {"v"}
    clv = comedian_clauses(rest)
    report(len(cl) - len(clv) == 5 and 2 * len(clv) == 22, f"C p.15: without v, {len(cl) - len(clv)} constraints go away and {2 * len(clv)} implications remain (printed 5, 22)")
    sol, order, adj = two_sat(sorted(rest), clv)
    t = dict(zip("tuwxyz", (1, 1, 0, 0, 0, 0)))
    ok = all(t[a] == sa or t[b] == sb for (a, sa), (b, sb) in clv)
    report(ok, "C p.16: tuwxyz = 110000 satisfies every clause without v")
    report(len(order) == 6, f"C Fig. 6 p.15: the digraph without v has {len(order)} strong components (printed six)")
    report(sol is not None and all(sol[a] == sa or sol[b] == sb for (a, sa), (b, sb) in clv),
           f"C p.16: Tarjan-order assignment satisfies the clauses without v: {''.join(str(sol[c]) for c in 'tuwxyz')}")
    who = {c: two_sat(sorted(names - {c}), comedian_clauses(names - {c}))[0] is not None for c in sorted(names)}
    report({c for c in who if who[c]} == set("tuvxyz"),
           f"C p.15: dropping one comedian restores satisfiability exactly for {{t,u,v,x,y,z}}: {who}")


# ---------------------------------------------------------------- D: Theorem P (47)-(49)
class Med:
    """Formula tree of median-of-3 nodes; leaves are variable names."""
    def __init__(self, a, b, c):
        self.k = (a, b, c)


def ev(f, env):
    if isinstance(f, str):
        return env[f]
    return med(*(ev(g, env) for g in f.k))


def size(f):
    return 0 if isinstance(f, str) else 1 + sum(size(g) for g in f.k)


def post_h(xs, y):
    """Top line of (47): <x1 y <x2 y ... y <x_{s-1} y x_s> ...>>."""
    f = xs[-1]
    for x in reversed(xs[:-1]):
        f = Med(x, y, f)
    return f


def check_D():
    for s in range(1, 7):
        xs = [f"x{i}" for i in range(s)]
        f = post_h(xs, "y") if s > 1 else xs[0]
        ok = all(ev(f, dict(zip(xs + ["y"], bits))) == int(((any(bits[:s])) and bits[s]) or all(bits[:s]))
                 for bits in itertools.product((0, 1), repeat=s + 1)) if s > 1 else True
        if s > 1:
            report(ok, f"D (47) p.18: repeated medianing identity, s = {s}")
    V = list("vwxyz")
    imps = [c for c in itertools.combinations(V, 3)]  # disjunctive prime form of <vwxyz>, as listed p.18
    g = imps[0][0]  # g0 = first variable (x1 of the proof); here the order of variables v,w,x,y,z
    g = "v"
    for t in imps:
        g = post_h(list(t), g)
    ok = all(ev(g, dict(zip(V, b))) == med(*b) for b in itertools.product((0, 1), repeat=5))
    report(ok, "D p.18: Post's g10 equals the median of five")
    report(size(g) == 2046, f"D p.18: g10 has {size(g)} median-of-3 operations as a formula (printed 2,046; recurrence 2 + 2*size)")
    f49 = Med("v", Med("x", "y", "z"), Med("w", "x", Med("w", "y", "z")))
    report(all(ev(f49, dict(zip(V, b))) == med(*b) for b in itertools.product((0, 1), repeat=5)),
           "D (49) p.18: <vwxyz> = <v<xyz><wx<wyz>>> (4 medians)")


# ---------------------------------------------------------------- E: median laws, zero-one principle
def check_E():
    B = (0, 1)
    allok = True
    for x, y, z, u, v, w in itertools.product(B, repeat=6):
        allok &= med(x, x, y) == x
        allok &= len({med(*p) for p in itertools.permutations((x, y, z))}) == 1
        allok &= med(x, w, med(y, w, z)) == med(med(x, w, y), w, z) == med(x, w, y, w, z)      # (52), (64)
        allok &= med(med(x, y, z), u, v) == med(x, med(y, u, v), med(z, u, v))                # (53)
        allok &= med(med(x, y, z), u, v) == med(med(x, u, v), med(y, u, v), med(z, u, v))     # (54)
        allok &= med(med(x, y, z), y, z) == med(x, y, z)                                       # (55)
    report(allok, "E (50)-(55), (64) pp.19-22: median axioms and both distributive laws hold on bits")
    ok65 = all(ev(post_h([f"x{i}" for i in range(s)], "y"), dict(zip([f"x{i}" for i in range(s)] + ["y"], b)))
               == med(*([b[i] for i in range(s)] + [b[s]] * (s - 1)))
               for s in range(2, 7) for b in itertools.product(B, repeat=s + 1))
    report(ok65, "E (65) p.22: Post's nested form equals a median of 2s-1 values, s-1 of them y (s <= 6)")
    ok67 = True
    for m in (2, 3):
        for b in itertools.product(B, repeat=m + 3):
            vs, x, y, z = b[:m], b[m], b[m + 1], b[m + 2]
            hull = lambda q: med(*([vv for v_ in vs for vv in (v_, q)][:-1]))
            lhs = med(x, hull(y), hull(z))
            rhs = med(*([vv for v_ in vs for vv in (v_, med(x, y, z))][:-1]))
            ok67 &= lhs == rhs
    report(ok67, "E (67) p.22: x <v1 y ... y vm><v1 z ... z vm> = <v1 <xyz> ... <xyz> vm> (m = 2, 3)")


# ---------------------------------------------------------------- F: Fig. 7 intervals
def check_F():
    P = list(itertools.product(range(4), repeat=3))
    m3 = lambda a, b, c: tuple(sorted(t)[1] for t in zip(a, b, c))
    interval = lambda u, v: {m3(x, u, v) for x in P}
    x, y, z = (0, 2, 1), (3, 3, 3), (2, 0, 0)
    I = interval(x, y) & interval(x, z) & interval(y, z)
    report(I == {(2, 2, 1)} and m3(x, y, z) == (2, 2, 1), f"F Fig. 7 p.20: [x..y] & [x..z] & [y..z] = {I} = <xyz>")
    dist = lambda a, b: sum(abs(i - j) for i, j in zip(a, b))
    ok = all((dist(u, w) + dist(w, v) == dist(u, v)) == (w in interval(u, v)) for u in P[::7] for v in P[::5] for w in P)
    report(ok, "F Theorem G p.20: x in [u..v] iff x lies on a shortest path (sampled pairs, 4x4x4 cube)")


# ---------------------------------------------------------------- G, H: labels and Algorithm H
def bfs_dist(adj, a):
    d = {a: 0}; q = collections.deque([a])
    while q:
        v = q.popleft()
        for u in adj[v]:
            if u not in d:
                d[u] = d[v] + 1; q.append(u)
    return d


def graph_median(adj):
    D = {v: bfs_dist(adj, v) for v in adj}
    def m(x, y, z):
        c = [w for w in adj if D[x][w] + D[w][y] == D[x][y] and D[x][w] + D[w][z] == D[x][z] and D[y][w] + D[w][z] == D[y][z]]
        assert len(c) == 1, "not a median graph"
        return c[0]
    return m, D


def projection_labels(adj, a):
    """Label coordinates: one per edge u-v, x -> [<x u v> = v]; duplicate columns merged."""
    m, D = graph_median(adj)
    V = sorted(adj)
    edges = sorted({tuple(sorted((u, v))) for u in adj for v in adj[u]})
    cols = []
    for u, v in edges:
        col = tuple(int(m(x, u, v) == v) for x in V)
        if col[V.index(a)]:
            col = tuple(1 - c for c in col)
        cols.append(col)
    distinct = sorted(set(cols))
    return {x: tuple(c[i] for c in distinct) for i, x in enumerate(V)}, distinct


def algorithm_H(adj, a):
    """Steps H1-H3 with Subroutine I (pf0b pp.23-24), read literally."""
    dist = bfs_dist(adj, a)
    cur = {v: sorted(adj[v], key=lambda u: (dist[u] > dist[v], u)) for v in adj}   # H1: early first
    early = lambda v: [u for u in cur[v] if dist[u] < dist[v]]
    late = lambda v: [u for u in cur[v] if dist[u] > dist[v]]
    parent = {}
    def cls(e):
        e = tuple(sorted(e)); parent.setdefault(e, e)
        while parent[e] != e:
            parent[e] = parent[parent[e]]; e = parent[e]
        return e
    def merge(e1, e2):
        parent[cls(e1)] = cls(e2)
    MARK, RANK, LINK, MATE = {}, {}, {}, {}
    master = []
    sys.setrecursionlimit(10000)
    def sub_I(r):
        while True:
            if not cur[r]:                                                 # I1
                return
            s = cur[r][0]
            master.append((r, s))                                          # I2
            MARK[s], RANK[s], LINK[s] = s, 1, None                         # I3
            v = q = s
            while v is not None:
                us = [u for u in early(v) if MARK.get(u) != s]             # I4
                assert len(us) == 1, ("I4 expects exactly one", v, us)
                u = us[0]; MATE[v] = u
                merge((u, v), (r, s)); cur[u].remove(v); cur[v].remove(u)  # I5
                for u in early(v):                                         # I6, I7
                    if MARK.get(u) == s and RANK.get(u) == 1:
                        merge((u, v), (MATE[u], MATE[v]))
                for u in late(v):                                          # I6, I8
                    if MARK.get(u) == s and RANK.get(u) == 1:
                        continue
                    MARK[u], RANK[u] = s, 2
                    eu = early(u)
                    w = eu[0]
                    if w == v:
                        if len(eu) < 2:
                            continue
                        w = eu[1]
                    if MARK.get(w) != s or RANK.get(w) != 2:
                        RANK[u], LINK[u] = 1, None; LINK[q] = u; q = u
                v = LINK[v]                                                # I9
            sub_I(s)                                                       # I10
    sub_I(a)                                                               # H2
    classes = sorted({cls(e) for e in [tuple(sorted(rs)) for rs in master]})  # H3
    k = {c: i for i, c in enumerate(classes)}
    lab = {a: [0] * len(classes)}
    for r, s in master:
        l = list(lab[r]); l[k[cls((r, s))]] = 1; lab[s] = l
    return {v: tuple(l) for v, l in lab.items()}, master


def same_up_to_columns(L1, L2):
    V = sorted(L1)
    c1 = sorted(tuple(L1[v][i] for v in V) for i in range(len(L1[V[0]])))
    c2 = sorted(tuple(L2[v][i] for v in V) for i in range(len(L2[V[0]])))
    return c1 == c2


def tree63():
    E = ["ac", "bc", "cd", "de", "ef", "eg", "dh"]
    adj = collections.defaultdict(list)
    for u, v in E:
        adj[u].append(v); adj[v].append(u)
    return dict(adj), E


def check_G():
    adj, E = tree63()
    printed = {"a": "0000000", "b": "1100000", "c": "1000000", "d": "1010000", "e": "1011000",
               "f": "1011100", "g": "1011010", "h": "1010001"}  # (63) p.21
    m, D = graph_median(adj)
    proj = {x: "".join(str(int(m(x, u, v) == v)) for u, v in E) for x in adj}
    # (63) projects onto [u..v] with the 0/1 choice fixed by a -> 0000000
    proj = {x: "".join(str(int(p[i]) ^ int(proj["a"][i])) for i in range(7)) for x, p in proj.items()}
    report(proj == printed, "G (63) p.21: tree labels by projection onto edges ac,bc,cd,de,ef,eg,dh")
    lb = lambda x: tuple(map(int, printed[x]))
    mb = tuple(med(*t) for t in zip(lb("b"), lb("g"), lb("h")))
    report(mb == lb("d") and m("b", "g", "h") == "d", "G p.21: bitwise median of l(b), l(g), l(h) = l(d)")
    adj2 = {k: list(v) for k, v in adj.items()}
    adj2["g"].append("h"); adj2["h"].append("g")
    L, cols = projection_labels(adj2, "a")
    report(len(cols) == 6, f"G p.22: adding g-h leaves a median graph with {len(cols)}-bit labels (printed six)")
    report({"".join(map(str, L["g"])), "".join(map(str, L["h"]))} <= {"".join(map(str, L[x])) for x in L},
           "G p.22: labels computed (column order is a convention)")
    return adj, adj2


def cube_graph(sizes):
    P = list(itertools.product(*[range(s) for s in sizes]))
    adj = {p: [] for p in P}
    for p in P:
        for i in range(len(sizes)):
            for d in (-1, 1):
                q = list(p); q[i] += d
                if 0 <= q[i] < sizes[i]:
                    adj[p].append(tuple(q))
    return adj


def random_median_graph(rng, nvars, nclauses):
    """Reduced median set from a random 2CNF (Theorem S), as a graph by Hamming distance 1."""
    for _ in range(200):
        cl = [tuple((rng.randrange(nvars), rng.randrange(2)) for _ in range(2)) for _ in range(nclauses)]
        X = [x for x in itertools.product((0, 1), repeat=nvars) if all(x[a] == sa or x[b] == sb for (a, sa), (b, sb) in cl)]
        if len(X) < 3:
            continue
        cols = {}
        for i in range(nvars):
            c = tuple(x[i] for x in X)
            if len(set(c)) == 1:
                continue
            key = c if c[0] == 0 else tuple(1 - t for t in c)
            cols.setdefault(key, i)
        keep = sorted(cols.values())
        Y = sorted({tuple(x[i] for i in keep) for x in X})
        Ys = set(Y)
        reduced = all(any(tuple(y[:k]) + (1 - y[k],) + tuple(y[k + 1:]) in Ys for y in Y) for k in range(len(keep)))
        if not reduced:
            continue
        adj = {y: [z for z in Y if sum(a != b for a, b in zip(y, z)) == 1] for y in Y}
        if len(bfs_dist(adj, Y[0])) == len(Y):
            return adj
    return None


def check_H(tree, tree2):
    tests = [("tree (63)", tree, "a"), ("tree (63) + g-h", tree2, "a"), ("4x4x4 cube", cube_graph((4, 4, 4)), (0, 0, 0)),
             ("3x5 grid", cube_graph((3, 5)), (1, 2))]
    rng = random.Random(20261206)
    for i in range(60):
        g = random_median_graph(rng, rng.randrange(4, 9), rng.randrange(2, 9))
        if g:
            tests.append((f"random median graph {i}", g, sorted(g)[rng.randrange(len(g))]))
    good = 0
    for name, adj, a in tests:
        H, master = algorithm_H(adj, a)
        P, _ = projection_labels(adj, a)
        ok = same_up_to_columns(H, P) and len(master) == len(adj) - 1
        D = bfs_dist(adj, a)
        ok &= all(sum(H[v]) == D[v] for v in adj)
        good += ok
        if not ok or not name.startswith("random"):
            report(ok, f"H Algorithm H pp.23-24 on {name} ({len(adj)} vertices): labels = projection labels, weight = distance")
    report(good == len(tests), f"H Algorithm H on all {len(tests)} test graphs ({len(tests) - 4} random reduced median sets)")


# ---------------------------------------------------------------- I: Table 2
def table2():
    """The 12 monotone self-dual functions of w,x,y,z as 16-bit truth tables, point (wxyz)_2."""
    pts = list(itertools.product((0, 1), repeat=4))
    fs = []
    for bits in itertools.product((0, 1), repeat=16):
        f = dict(zip(pts, bits))
        if all(f[p] != f[tuple(1 - t for t in p)] for p in pts) and \
           all(f[p] <= f[q] for p in pts for q in pts if all(a <= b for a, b in zip(p, q))):
            fs.append("".join(map(str, bits)))
    return fs


def check_I():
    fs = table2()
    report(len(fs) == 12, f"I Table 2 p.25: {len(fs)} monotone self-dual functions of four variables")
    printed = {  # Table 2 p.25: s_j -> l(s_j), as medians with multiplicities (w,x,y,z)
        (1, 0, 0, 0): "0000000", (2, 1, 1, 1): "0000001", (1, 0, 1, 1): "0010001", (1, 1, 1, 2): "0010101",
        (0, 1, 1, 1): "0010111", (0, 0, 0, 1): "1010101", (1, 1, 2, 1): "0010011", (0, 0, 1, 0): "0110011",
        (1, 1, 0, 1): "0000101", (1, 2, 1, 1): "0000111", (0, 1, 0, 0): "0001111", (1, 1, 1, 0): "0000011"}
    pts = list(itertools.product((0, 1), repeat=4))
    ok = True
    labs = {}
    for mult, lab in printed.items():
        tt = "".join(str(med(*sum(([p[i]] * mult[i] for i in range(4)), []))) for p in pts)
        labs[tt] = lab
        ok &= tt[1:8] == lab and tt in fs
    report(ok, "I Table 2 p.25: each printed label is truth-table bits 2-8 of its median (zero-one reading of p.25)")
    adj = {f: [g for g in fs if sum(a != b for a, b in zip(f, g)) == 2] for f in fs}
    H, _ = algorithm_H(adj, "0000000011111111")
    report(same_up_to_columns(H, {f: tuple(map(int, labs[f])) for f in fs}), "I Table 2: Algorithm H from w reproduces the printed labels up to column order")
    def nprime(tt):
        on = [p for p, b in zip(pts, tt) if b == "1"]
        mins = [p for p in on if not any(q != p and all(a <= b for a, b in zip(q, p)) for q in on)]
        return len(mins)
    report(all(len(adj[f]) == nprime(f) for f in fs), "I p.25 (ex. 70, 84): degree of each vertex = number of prime implicants")
    return fs, labs


# ---------------------------------------------------------------- J: CI-net (69)-(70)
def run_net(net, x):
    x = list(x)
    for op in net:
        if op[0] == "inv":
            for i in op[1]:
                x[i] ^= 1
        else:
            i, j = op[1], op[2]
            x[i], x[j] = min(x[i], x[j]), max(x[i], x[j])
    return tuple(x)


def check_J():
    # (69) p.27 read on the page image: lines 1..4 top to bottom = indices 0..3
    net = [("inv", [1]), ("cmp", 2, 3), ("inv", [2]), ("cmp", 0, 1), ("cmp", 2, 3), ("inv", [0, 1, 2, 3]),
           ("cmp", 0, 2), ("cmp", 1, 3), ("inv", [0, 1]), ("cmp", 0, 3)]
    printed = {"0000": "0110", "0001": "0111", "0010": "0111", "0011": "0110", "0100": "0111", "0101": "1111",
               "0110": "1111", "0111": "0111", "1000": "0111", "1001": "0101", "1010": "0101", "1011": "0111",
               "1100": "0110", "1101": "0111", "1110": "0111", "1111": "0110"}
    got = {k: "".join(map(str, run_net(net, map(int, k)))) for k in printed}
    report(got == printed, "J (69)-(70) p.27: the network maps all 16 inputs as printed")
    hom = all(sum(a != b for a, b in zip(got[k], got[k2])) == 1 for k in got for k2 in got
              if sum(a != b for a, b in zip(k, k2)) == 1)
    report(hom, "J p.27: the map is a homomorphism of the 4-cube (one bit in -> one bit out)")


# ---------------------------------------------------------------- K: Theorem F construction
def check_K(labs):
    X = sorted(tuple(map(int, l)) for l in labs.values())
    t = len(X[0])
    rel = set()  # literals: +i means column i, -i its complement (1-based); (a, b) means a <= b
    for i in range(1, t + 1):
        for j in range(i + 1, t + 1):
            seen = {(x[i - 1], x[j - 1]) for x in X}
            if (0, 0) not in seen: rel |= {(-i, j), (-j, i)}
            if (0, 1) not in seen: rel |= {(j, i), (-i, -j)}
            if (1, 0) not in seen: rel |= {(i, j), (-j, -i)}
            if (1, 1) not in seen: rel |= {(i, -j), (j, -i)}
    expected71 = {(1, k) for k in range(2, 8)} | {(-k, -1) for k in range(2, 8)} | {(2, k) for k in range(3, 8)} | \
        {(-k, -2) for k in range(3, 8)} | {(3, 4), (3, 7), (-4, -3), (-7, -3)} | {(4, k) for k in (5, 6, 7)} | \
        {(-k, -4) for k in (5, 6, 7)} | {(5, 7), (-7, -5), (6, 7), (-7, -6)}
    # (71) prints the arrows with bars that the text layer loses; compare the bar-free shape:
    report({(abs(a), abs(b)) for a, b in rel} == {(abs(a), abs(b)) for a, b in expected71} and len(rel) == len(expected71),
           f"K (71) p.27: {len(rel)} relations among Table 2's columns, pairs as printed (bars read on the page image)")
    seq = [1, -7, 4, 2, -3, -5, -6, 6, 5, 3, -2, -4, 7, -1]  # (72) p.28
    pos = {u: k for k, u in enumerate(seq)}
    report(all(pos[a] < pos[b] for a, b in rel) and all(seq[k] == -seq[2 * t - 1 - k] for k in range(2 * t)),
           "K (72) p.28: the printed sequence is an antisymmetric topological sort of the relations")
    net, clusters = [], []
    for d in range(2 * t - 2, 0, -1):
        for k in range(1, t - (d + 1) // 2 + 1):
            a, b = seq[k - 1], seq[k - 1 + d]
            if (a, b) not in rel or abs(a) == abs(b):
                continue
            i, j = sorted((abs(a), abs(b)))
            # normalise to a relation between lines i < j: a <= b, written for (i, j)
            la, lb = (a, b) if abs(a) == i else (-b, -a)
            inv = ([i - 1] if la < 0 else []) + ([j - 1] if lb < 0 else [])
            clusters.append((la, lb))
            if inv: net.append(("inv", inv))
            net.append(("cmp", i - 1, j - 1))
            if inv: net.append(("inv", inv))
    report(clusters[:4] == [(1, 7), (1, -4), (1, -2), (4, 7)],
           f"K p.28: the first clusters enforce 1->7, 1->~4, 1->~2, 4->7 as printed ({len(clusters)} clusters in all)")
    Xs = set(X)
    outs = {run_net(net, x) for x in itertools.product((0, 1), repeat=t)}
    report(outs <= Xs and all(run_net(net, x) == x for x in X),
           f"K Theorem F p.27: the constructed CI-net maps all 128 inputs into the 12 labels and fixes each label")
    report(outs == Xs, "K Theorem F: the retraction is onto the label set")


# ---------------------------------------------------------------- L: threshold functions
def check_L():
    rng = random.Random(7)
    ok = True
    for _ in range(300):
        n = rng.randrange(1, 6)
        w = [rng.randrange(0, 7) for _ in range(n)]
        W = sum(w)
        th = rng.randrange(0, W + 2)
        a, b = max(0, 2 * th - 1 - W), max(0, W + 1 - 2 * th)                  # (82)
        if a + b + W == 0:
            continue
        for x in itertools.product((0, 1), repeat=n):
            lhs = med(*([0] * a + [1] * b + sum(([x[i]] * w[i] for i in range(n)), [])))
            ok &= lhs == int(sum(wi * xi for wi, xi in zip(w, x)) >= th)
            ok &= (a == 0 or b == 0)
    report(ok, "L (81)-(82) p.29: <0^a 1^b x1^w1 ... xn^wn> = [w.x >= t] (300 random positive cases); a or b is 0")
    lex = lambda x, tbits: int(x >= tbits)
    tb = "01100100100001111110"
    tv = int(tb, 2)
    report(2 ** 20 - 2 * tv == 225028, f"L p.30: (82) gives b = 2^20 - 2t = {2 ** 20 - 2 * tv} for t = (01100100100001111110)_2 (printed 225028)")
    w89 = [764, 323, 323, 118, 118, 87, 31, 31, 25, 6, 6, 6, 6, 1, 1, 1, 1, 1, 1, 0]
    ones = 323
    ok89 = True
    W = sum(w89)
    for v in range(1 << 20):
        bits = [(v >> (19 - i)) & 1 for i in range(20)]
        s = ones + sum(wi * bi for wi, bi in zip(w89, bits))
        ok89 &= int(2 * s > ones + W) == int(v >= tv)
    report(ok89, f"L (89) p.30: the printed small-weight majority equals the lexicographic test on all 2^20 inputs (median of {ones + W})")
    w88a, w88b = [2, 3, 5, 7, 11, 13], [1, 2, 2, 3, 4, 5]
    report(all(int(2 * sum(a * b for a, b in zip(w88a, x)) > sum(w88a)) == int(2 * sum(a * b for a, b in zip(w88b, x)) > sum(w88b))
               for x in itertools.product((0, 1), repeat=6)), "L (88) p.30: prime weights 2,3,5,7,11,13 = weights 1,2,2,3,4,5")
    # (87) and the 150: positive threshold functions of 3 and 4 variables
    from tables_small import threshold_lp, monotone as is_mono
    for n, pr in ((3, 20), (4, 150)):
        cnt = sum(1 for t in range(1 << (1 << n)) if is_mono(t, n) and threshold_lp(t, n))
        report(cnt == pr, f"L (87) p.30: {cnt} positive threshold functions of {n} variables (printed {pr})")
    # Theorem T: Chow parameters (N, Sigma) of a threshold function are shared by no other function
    for n in (3, 4):
        N = 1 << n
        chow = collections.defaultdict(list)
        for t in range(1 << N):
            pts = [i for i in range(N) if (t >> i) & 1]
            chow[(len(pts), tuple(sum((p >> j) & 1 for p in pts) for j in range(n)))].append(t)
        thr = [t for t in range(1 << N) if threshold_lp(t, n)]
        report(all(len(chow[(bin(t).count("1"), tuple(sum((p >> j) & 1 for p in range(N) if (t >> p) & 1) for j in range(n)))]) == 1 for t in thr),
               f"L Theorem T p.31: every threshold function of {n} variables has unique Chow parameters")


# ---------------------------------------------------------------- M: symmetric functions (91)-(94)
def check_M():
    counts = []
    ok = True
    for k in range(13):
        x = [1] * k + [0] * (12 - k)
        nx = [1 - b for b in x]
        inner = [med(*([0] * 5 + nx))] * 4 + [med(*([1] + nx))] * 2 + [med(*([1] * 7 + nx))] * 5
        allv = [0, 0] + x + inner
        counts.append(sum(allv))
        ok &= med(*allv) == int(k in (2, 3, 6, 8, 9))
    report(ok, "M (91) p.31: the 25-input two-level majority equals S_{2,3,6,8,9}(x1..x12)")
    report(counts == [11, 12, 13, 14, 11, 12, 13, 12, 13, 14, 10, 11, 12], f"M p.31: number of 1s in the outer majority per weight 0..12: {counts}")
    for m in range(1, 5):
        n = 2 * m + 1
        okm = True
        for x in itertools.product((0, 1), repeat=n):
            X = lambda k: x[k] if k <= 2 * m else x[k - 2 * m]  # x_{2m+k} = x_k for k >= 1
            s = [med(*([x[0]] + [X(i) for i in range(j, j + m)] + [1 - X(i) for i in range(j + m, j + 2 * m)]))
                 for j in range(1, 2 * m + 1)]
            okm &= med(*([1 - x[0]] + s)) == sum(x) % 2
        report(okm, f"M (92) p.31: Sasaki's formula gives x0 xor ... xor x{2 * m} (m = {m}; m = 1, 2 are (93), (94))")


# ---------------------------------------------------------------- N: subcubes (28)-(30), Corollary C
def check_N():
    pts = {"0000", "0001", "0100", "0111", "1100", "1101", "1110", "1111"}  # (28) p.8
    tt = "1100100100001111"  # (22) p.6, points wxyz in lexicographic order
    report({format(i, "04b") for i in range(16) if tt[i] == "1"} == pts, "N (22)/(28) pp.6-8: the truth table's true points are the eight strings of (28)")
    cubes = ["".join(c) for c in itertools.product("01*", repeat=4)]
    inside = lambda c: all(("".join(b) in pts) for b in itertools.product(*[("0", "1") if ch == "*" else (ch,) for ch in c]))
    sub = lambda c, d: all(a == b or b == "*" for a, b in zip(c, d))
    imp = [c for c in cubes if inside(c)]
    maximal = sorted(c for c in imp if not any(d != c and sub(c, d) for d in imp))
    report(len(maximal) == 5, f"N (29) p.8: maximal subcubes {maximal} (printed five; asterisks lost in the text layer)")
    cover = lambda S: set().union(*[{"".join(b) for b in itertools.product(*[("0", "1") if ch == "*" else (ch,) for ch in c])} for c in S]) == pts
    best = min(k for k in range(1, 6) if any(cover(S) for S in itertools.combinations(maximal, k)))
    report(best == 4, f"N p.9: a shortest DNF needs {best} of the 5 prime implicants")
    lab = {"a": "0000000", "b": "1100000", "c": "1000000", "d": "1010000", "e": "1011000", "f": "1011100", "g": "1011010", "h": "1010001"}
    S = ["c", "g", "h"]
    fixed = {k: lab[S[0]][k] for k in range(7) if len({lab[v][k] for v in S}) == 1}
    hull = sorted(v for v in lab if all(lab[v][k] == c for k, c in fixed.items()))
    adj, _ = tree63()
    m, D = graph_median(adj)
    conv = set(S)
    while True:
        new = {w for u in conv for v in conv for w in adj if D[u][w] + D[w][v] == D[u][v]} | conv
        if new == conv: break
        conv = new
    report(hull == ["c", "d", "e", "g", "h"] == sorted(conv), f"N Corollary C p.23: hull of {{c,g,h}} by label pattern = by shortest paths = {hull}")


def main():
    sys.path.insert(0, __import__("os").path.dirname(__file__))
    check_A(); check_B(); check_C(); check_D(); check_E(); check_F()
    tree, tree2 = check_G()
    check_H(tree, tree2)
    fs, labs = check_I()
    check_J(); check_K(labs); check_L(); check_M(); check_N()
    print(f"{BAD} disagreement(s)")


if __name__ == "__main__":
    main()
