"""Second reading of pf0b median-graph material (pp.20-25): (63) and its labels, the g-h
augmentation (p.22), Corollary C's example (p.23), Fig. 7 / Theorem G on the 4x4x4 cube
(p.20), and Algorithm H with Subroutine I (pp.23-24) implemented literally, checked against
projection labels computed from distances, and against Table 2 (p.25).
"""
import itertools, random, sys
from collections import deque

def bfs(adj, a):
    d = {a: 0}; Q = deque([a])
    while Q:
        x = Q.popleft()
        for y in adj[x]:
            if y not in d: d[y] = d[x] + 1; Q.append(y)
    return d

def all_dist(adj):
    return {x: bfs(adj, x) for x in adj}

def projection_labels(adj, a, D):
    """One column per edge u-v (bit = x closer to the far-from-a endpoint), duplicates merged."""
    cols = {}
    for u in adj:
        for v in adj[u]:
            if D[a][u] < D[a][v]:
                col = tuple(int(D[x][v] < D[x][u]) for x in sorted(adj))
                cols.setdefault(col, (u, v))
    return sorted(cols)

def algorithm_h(adj0, a):
    """Algorithm H (p.23) with Subroutine I (p.24), step by step."""
    V = list(adj0)
    dist = bfs(adj0, a)
    # H1: rearrange adjacency lists so that early neighbours come first (stable otherwise).
    adj = {v: [u for u in adj0[v] if dist[u] < dist[v]] + [u for u in adj0[v] if dist[u] > dist[v]] for v in V}
    early = lambda v: [u for u in adj[v] if dist[u] < dist[v]]
    late = lambda v: [u for u in adj[v] if dist[u] > dist[v]]
    parent = {}
    def key(u, v): return (u, v) if (repr(u) < repr(v)) else (v, u)
    def find(e):
        parent.setdefault(e, e)
        while parent[e] != e:
            parent[e] = parent[parent[e]]; e = parent[e]
        return e
    def union(e, f):
        e, f = find(e), find(f)
        if e != f: parent[e] = f
    for v in V:
        for u in adj0[v]: find(key(u, v))
    LINK = {v: None for v in V}; MARK = {v: None for v in V}
    RANK = {v: None for v in V}; MATE = {v: None for v in V}
    master = []
    def sub_i(r):
        while True:
            if not adj[r]: return                                      # I1
            s = adj[r][0]
            master.append((r, s))                                      # I2
            MARK[s] = s; RANK[s] = 1; LINK[s] = None; v = q = s        # I3
            while True:
                cand = [u for u in early(v) if MARK[u] != s]           # I4
                assert len(cand) == 1, ("I4 expects exactly one", v, cand)
                u = cand[0]; MATE[v] = u
                union(key(u, v), key(r, s))                            # I5
                adj[u].remove(v); adj[v].remove(u)
                for u in list(early(v)):                               # I6 / I7
                    if MARK[u] == s and RANK[u] == 1:
                        union(key(u, v), key(MATE[u], MATE[v]))
                for u in list(late(v)):                                # I6 / I8
                    if MARK[u] == s and RANK[u] == 1: continue
                    MARK[u] = s; RANK[u] = 2
                    eu = early(u)
                    w = adj[u][0]
                    assert dist[w] < dist[u]
                    if w == v:
                        if len(eu) < 2: continue
                        w = eu[1]
                    if MARK[w] != s or RANK[w] != 2:
                        RANK[u] = 1; LINK[u] = None; LINK[q] = u; q = u
                v = LINK[v]                                            # I9
                if v is None: break
            sub_i(s)                                                   # I10
    sys.setrecursionlimit(100000)
    sub_i(a)                                                           # H2
    classes = sorted({find(key(r, s)) for r, s in master}, key=repr)   # H3
    idx = {c: k for k, c in enumerate(classes)}
    t = len(classes)
    lab = {a: [0] * t}
    for r, s in master:
        l = list(lab[r]); k = idx[find(key(r, s))]
        assert l[k] == 0
        l[k] = 1; lab[s] = l
    assert len(master) == len(V) - 1 and len(lab) == len(V)
    return lab, master

def compare(adj, a, name, out):
    D = all_dist(adj)
    lab, master = algorithm_h(adj, a)
    Vs = sorted(adj)
    hcols = sorted({tuple(lab[x][k] for x in Vs) for k in range(len(lab[a]))})
    pcols = projection_labels(adj, a, D)
    same = hcols == pcols and len(hcols) == len(lab[a])
    weight = all(sum(lab[x]) == D[a][x] for x in Vs)
    hamming = all(sum(p != q for p, q in zip(lab[x], lab[y])) == D[x][y] for x in Vs for y in Vs)
    out.append(f"{name}: n={len(Vs)} edges={sum(len(adj[x]) for x in Vs)//2} t={len(lab[a])} "
               f"H-labels=projection-labels(up to column order) {same}; weight=distance {weight}; hamming=distance {hamming}")
    return same and weight and hamming, lab

def is_median_graph(adj):
    D = all_dist(adj); Vs = sorted(adj)
    def interval(x, y): return {z for z in Vs if D[x][z] + D[z][y] == D[x][y]}
    I = {(x, y): interval(x, y) for x in Vs for y in Vs}
    return all(len(I[x, y] & I[x, z] & I[y, z]) == 1 for x, y, z in itertools.combinations(Vs, 3))

def graph(edges):
    adj = {}
    for u, v in edges:
        adj.setdefault(u, []).append(v); adj.setdefault(v, []).append(u)
    return adj

out = []
ok = True
# (63): the free tree as read on p.21, edges ac bc cd de ef eg dh, columns in that order.
tree = [("a","c"),("b","c"),("c","d"),("d","e"),("e","f"),("e","g"),("d","h")]
T = graph(tree); DT = all_dist(T)
# bit = 1 when x projects onto the other endpoint than a does ("arbitrarily deciding that a -> 0000000")
near = lambda x, u, v: u if DT[x][u] < DT[x][v] else v
lab63 = {x: "".join(str(int(near(x, u, v) != near("a", u, v))) for u, v in tree) for x in sorted(T)}
printed63 = {"a":"0000000","b":"1100000","c":"1000000","d":"1010000","e":"1011000","f":"1011100","g":"1011010","h":"1010001"}
# projection images of (63) (the letter table): x |-> the endpoint of u-v nearer to x
proj = {x: "".join(u if DT[x][u] < DT[x][v] else v for u, v in tree) for x in sorted(T)}
printed_proj = {"a":"acccdeed"[0:0]+"accdeed","b":"cbcdeed","c":"cccdeed","d":"ccddeed","e":"ccdeeed","f":"ccdefed","g":"ccdeegd","h":"ccddeeh"}
out.append(f"(63) labels as printed: {lab63 == printed63}; projection letters as printed: {proj == printed_proj}")
ok &= lab63 == printed63 and proj == printed_proj
maj = lambda *xs: "".join("1" if sum(c == "1" for c in col) * 2 > len(col) else "0" for col in zip(*xs))
out.append(f"<bgh> = bitwise median {maj(printed63['b'], printed63['g'], printed63['h'])} = l(d) {maj(printed63['b'], printed63['g'], printed63['h']) == printed63['d']}")
# Corollary C (p.23): hull of {c,g,h}: label pattern and shortest-path closure
S = ["c","g","h"]
pat = "".join(lab63[S[0]][k] if all(lab63[x][k] == lab63[S[0]][k] for x in S) else "*" for k in range(7))
bypat = sorted(x for x in T if all(p == "*" or p == lab63[x][k] for k, p in enumerate(pat)))
H = set(S)
while True:
    new = {z for x in H for y in H for z in T if DT[x][z] + DT[z][y] == DT[x][y]} | H
    if new == H: break
    H = new
out.append(f"Corollary C: pattern {pat} (printed 10**0**: {pat == '10**0**'}); by pattern {bypat}; geodesic closure {sorted(H)}; both {{c,d,e,g,h}}: {bypat == sorted(H) == ['c','d','e','g','h']}")
ok &= pat == "10**0**" and bypat == sorted(H) == list("cdegh")
# tree plus g-h (p.22): six-bit labels with l(g) = 101101, l(h) = 101001 up to column order
TG = graph(tree + [("g","h")])
okg, labg = compare(TG, "a", "(63)+g-h", out)
gh = ("".join(map(str, labg["g"])), "".join(map(str, labg["h"])))
# find a column permutation mapping (l(g), l(h)) to the printed pair, given all labels consistent
perm_ok = any("".join(gh[0][p] for p in P) == "101101" and "".join(gh[1][p] for p in P) == "101001"
              for P in itertools.permutations(range(len(gh[0]))))
out.append(f"(63)+g-h: t = {len(labg['a'])} (printed six-bit); l(g), l(h) = {gh} match 101101, 101001 up to column order: {perm_ok}; median graph {is_median_graph(TG)}")
ok &= okg and perm_ok and len(labg["a"]) == 6
ok &= compare(T, "a", "(63) tree", out)[0]
# Fig. 7 / Theorem G on the 4x4x4 cube
cube = graph([(p, tuple(p[i] + (i == k) for i in range(3))) for p in itertools.product(range(4), repeat=3) for k in range(3) if p[k] < 3])
x, y, z = (0,2,1), (3,3,3), (2,0,0)
med = tuple(sorted(c)[1] for c in zip(x, y, z))
DC = all_dist(cube)
def mint(u, v): return {w for w in cube if tuple(sorted(c)[1] for c in zip(w, u, v)) == w}  # [u..v] = {w : <wuv> = w}
def gint(u, v): return {w for w in cube if DC[u][w] + DC[w][v] == DC[u][v]}
thG = all(mint(u, v) == gint(u, v) for u in cube for v in cube)
common = mint(x, y) & mint(x, z) & mint(y, z)
# (61) edges: u-v iff [u..v] = {u, v}
e61 = all(((mint(u, v) == {u, v}) == (v in cube[u])) for u in cube for v in cube if u != v)
out.append(f"Fig. 7: <xyz> = {med} (printed (2,2,1)); common point of the three intervals {sorted(common)}; |[x..y]|,|[x..z]|,|[y..z]| = {len(mint(x,y))},{len(mint(x,z))},{len(mint(y,z))}; (61) edges = unit steps {e61}; Theorem G intervals = geodesic intervals for all 4096 pairs {thG}")
ok &= med == (2,2,1) and common == {(2,2,1)} and thG and e61
ok &= compare(cube, (0,0,0), "4x4x4 cube", out)[0]
grid = graph([((i, j), (i + di, j + dj)) for i in range(3) for j in range(5) for di, dj in ((1,0),(0,1)) if i + di < 3 and j + dj < 5])
ok &= compare(grid, (0,0), "3x5 grid", out)[0]
# Table 2 (p.25): the 12 monotone self-dual functions of w,x,y,z as truth tables (16 bits, wxyz order)
pts = list(itertools.product((0,1), repeat=4))
funcs = []
for tt in range(1 << 16):
    f = [(tt >> (15 - i)) & 1 for i in range(16)]
    F = dict(zip(pts, f))
    if all(F[p] <= F[q] for p in pts for q in pts if all(a <= b for a, b in zip(p, q))) and \
       all(F[p] != F[tuple(1 - c for c in p)] for p in pts):
        funcs.append("".join(map(str, f)))
tw = "".join(str(p[0]) for p in pts); tx = "".join(str(p[1]) for p in pts)
ty = "".join(str(p[2]) for p in pts); tz = "".join(str(p[3]) for p in pts)
printed_t = {"w":"0000000011111111","x":"0000111100001111","y":"0011001100110011","z":"0101010101010101"}
out.append(f"monotone self-dual functions of 4 variables: {len(funcs)}; t(w..z) as printed p.25: {(tw,tx,ty,tz) == tuple(printed_t[c] for c in 'wxyz')}; t(<wwxyz>) = {maj(tw,tw,tx,ty,tz)} (printed 0000000101111111: {maj(tw,tw,tx,ty,tz) == '0000000101111111'})")
names = {"w": "w", "wwxyz": maj(tw,tw,tx,ty,tz), "wyz": maj(tw,ty,tz), "wxyzz": maj(tw,tx,ty,tz,tz), "xyz": maj(tx,ty,tz),
         "z": tz, "wxyyz": maj(tw,tx,ty,ty,tz), "y": ty, "wxz": maj(tw,tx,tz), "wxxyz": maj(tw,tx,tx,ty,tz), "x": tx, "wxy": maj(tw,tx,ty)}
names["w"] = tw
table2 = {"w":"0000000","wwxyz":"0000001","wyz":"0010001","wxyzz":"0010101","xyz":"0010111","z":"1010101",
          "wxyyz":"0010011","y":"0110011","wxz":"0000101","wxxyz":"0000111","x":"0001111","wxy":"0000011"}
tt_ok = sorted(names.values()) == sorted(funcs) and all(names[k][1:8] == table2[k] for k in names)
out.append(f"Table 2 labels = truth-table bits 2-8 of the named medians, and the 12 names are exactly the 12 functions: {tt_ok}")
ok &= tt_ok and len(funcs) == 12
inv = {v: k for k, v in names.items()}
def med3(a, b, c): return maj(a, b, c)
M = sorted(funcs)
A2 = {inv[u]: [inv[v] for v in M if v != u and {x for x in M if med3(x, u, v) == x} == {u, v}] for u in M}
okt, lab2 = compare(A2, "w", "Table 2 graph (61)", out)
c2 = sorted(tuple(lab2[k][c] for k in sorted(A2)) for c in range(7))
p2 = sorted(tuple(int(table2[k][c]) for k in sorted(A2)) for c in range(7))
out.append(f"Table 2: Algorithm H from a = w gives the printed labels up to column order: {c2 == p2}; degrees {sorted((k, len(v)) for k, v in A2.items())}")
ok &= okt and c2 == p2
# random reduced median sets from random 2CNFs (p.26): graph by all-but-one equality
rng = random.Random(20261208)
ntests = 0; okr = True; sizes = []
while ntests < 200:
    n = rng.randint(4, 9); m = rng.randint(1, 2 * n)
    cls = [((rng.randrange(n), rng.randrange(2)), (rng.randrange(n), rng.randrange(2))) for _ in range(m)]
    S = [p for p in itertools.product((0,1), repeat=n) if all(p[i] == si or p[j] == sj for (i, si), (j, sj) in cls)]
    if len(S) < 2: continue
    cols = []
    for k in range(n):
        col = tuple(p[k] for p in S)
        if len(set(col)) == 1: continue
        if col in cols or tuple(1 - c for c in col) in cols: continue
        cols.append(col)
    X = sorted(set(zip(*cols)))
    assert len(X) == len(S)
    adj = {p: [q for q in X if sum(a != b for a, b in zip(p, q)) == 1] for p in X}
    if any(not adj[p] for p in X) and len(X) > 1:
        out.append("disconnected reduced set encountered"); okr = False; break
    a = X[0]
    res, lab = compare(adj, a, f"2CNF n={n} m={m} |X|={len(X)}", [])
    # labels must be the vectors themselves relative to a (p.26), up to column order
    hc = sorted(tuple(lab[p][c] for p in X) for c in range(len(lab[a])))
    vc = sorted(tuple(p[c] ^ a[c] for p in X) for c in range(len(a)))
    okr &= res and hc == vc
    if len(X) <= 40: okr &= is_median_graph(adj)
    ntests += 1; sizes.append(len(X))
out.append(f"random reduced 2CNF median sets: {ntests} tested (|X| from {min(sizes)} to {max(sizes)}), Algorithm H labels = projection labels = the vectors (relative to the source) up to column order, and median-graph check where |X| <= 40: {okr}")
ok &= okr
out.append(f"ALL OK: {ok}")
print("\n".join(out))
