"""Second reader's execution of pf0b text claims, written from the pinned draft's statements
(fasc0b.ps.gz, read in the text layer and in renders), sharing no code with the first reading.
Formulas are encoded here from my own reading of the draft; the draft's wording is not copied.
Usage: python3 -I readback2.py
"""
import itertools
out = []
def maj(*a): return int(sum(a) * 2 > len(a))
B = (0, 1)

# (28)/(29) p.8: maximal subcubes of the eight points, position order wxyz
pts = {"0000", "0001", "0100", "0111", "1100", "1101", "1110", "1111"}
def cube_pts(c):
    return {"".join(t) for t in itertools.product(*[("0", "1") if ch == "*" else (ch,) for ch in c])}
cubes = ["".join(c) for c in itertools.product("01*", repeat=4) if cube_pts("".join(c)) <= pts]
maximal = sorted(c for c in cubes if not any(d != c and cube_pts(c) < cube_pts(d) for d in cubes))
out.append(f"(29) maximal subcubes: {maximal}")
covers = [k for k in range(1, 6) if any(set().union(*map(cube_pts, s)) == pts for s in itertools.combinations(maximal, k))]
out.append(f"     least number of maximal subcubes covering (28): {min(covers)}")

# (32) p.10: clauses as (var, positive?) read on a 300 dpi render of p.10
C32 = [((2,1),(3,1),(4,0)), ((1,1),(3,1),(4,1)), ((1,0),(2,1),(4,1)), ((1,0),(2,0),(3,1)),
       ((2,0),(3,0),(4,1)), ((1,0),(3,0),(4,0)), ((1,1),(2,0),(4,0)), ((1,1),(2,1),(3,0))]
def sat(cls, x): return all(any(x[v - 1] == s for v, s in c) for c in cls)
X4 = list(itertools.product(B, repeat=4))
out.append(f"(32) satisfying assignments of all eight: {sum(sat(C32, x) for x in X4)}")
for k in range(8):
    sols = [x for x in X4 if sat(C32[:k] + C32[k+1:], x)]
    forced = [i + 1 for i in range(4) if len({s[i] for s in sols}) == 1]
    out.append(f"     without clause {k+1}: {len(sols)} solutions, forced variables {forced}"
               + (f", x1x2x3 = {''.join(str(b) for b in sols[0][:3])}" if k == 7 else ""))

# (37) p.14: comedians; variable true = first hotel on first day, second hotel on second day
sched = {"t": ("A", "C", 1, 2), "u": ("B", "E", 1, 2), "v": ("D", "E", 2, 3), "w": ("A", "D", 1, 3),
         "x": ("C", "E", 1, 3), "y": ("B", "D", 2, 3), "z": ("B", "C", 1, 2)}
def gigs(c, val):
    h1, h2, d1, d2 = sched[c]
    return {(h1, d1), (h2, d2)} if val else {(h1, d2), (h2, d1)}
def clauses(names):
    cl = []
    for a, b in itertools.combinations(names, 2):
        for va in B:
            for vb in B:
                if gigs(a, va) & gigs(b, vb): cl.append(((a, 1 - va), (b, 1 - vb)))  # not(a=va and b=vb)
    return cl
def solutions(names, cl):
    res = []
    for v in itertools.product(B, repeat=len(names)):
        a = dict(zip(names, v))
        if all(any(a[n] == val for n, val in c) for c in cl): res.append(a)
    return res
names = list(sched)
cl = clauses(names)
out.append(f"(38)/(39) conflict clauses: {len(cl)}; satisfiable: {bool(solutions(names, cl))}")
nv = [n for n in names if n != "v"]; clv = clauses(nv)
# implication digraph and strong components
lits = [(n, s) for n in nv for s in B]
arcs = set()
for (a, va), (b, vb) in clv:
    arcs.add(((a, 1 - va), (b, vb))); arcs.add(((b, 1 - vb), (a, va)))
reach = {l: {l} for l in lits}
changed = True
while changed:
    changed = False
    for (p, q) in arcs:
        for l in lits:
            if p in reach[l] and q not in reach[l]: reach[l].add(q); changed = True
scc = {frozenset(m for m in lits if m in reach[l] and l in reach[m]) for l in lits}
sols = solutions(nv, clv)
a = dict(zip("tuwxyz", (1, 1, 0, 0, 0, 0)))
out.append(f"     without v: {len(clv)} clauses, {len(arcs)} implications, {len(scc)} strong components, "
           f"{len(sols)} solutions; tuwxyz=110000 satisfies: {all(any(a[n] == val for n, val in c) for c in clv)}")
for drop in names:
    rest = [n for n in names if n != drop]
    out.append(f"     dropping {drop}: satisfiable {bool(solutions(rest, clauses(rest)))}")

# median laws (50)-(55), (64), (65) for s <= 6, (47) for s <= 6, (49), (67) for m = 2, 3
ok = all(maj(x, x, y) == x for x, y in itertools.product(B, B))
ok &= all(len({maj(*p) for p in itertools.permutations(t)}) == 1 for t in itertools.product(B, repeat=3))
ok &= all(maj(x, w, maj(y, w, z)) == maj(maj(x, w, y), w, z) for x, w, y, z in itertools.product(B, repeat=4))
out.append(f"(50)-(52) on bits: {ok}")
ok = all(maj(maj(x, y, z), u, v) == maj(x, maj(y, u, v), maj(z, u, v)) == maj(maj(x, u, v), maj(y, u, v), maj(z, u, v))
         for x, y, z, u, v in itertools.product(B, repeat=5))
ok &= all(maj(maj(x, y, z), y, z) == maj(x, y, z) for x, y, z in itertools.product(B, repeat=3))
out.append(f"(53)-(55) on bits: {ok}")
out.append("(64) on bits: " + str(all(maj(x, w, maj(y, w, z)) == maj(maj(x, w, y), w, z) == maj(x, w, y, w, z)
                                      for x, w, y, z in itertools.product(B, repeat=4))))
def post_h(xs, y):  # <x1 y <x2 y ... <x_{s-1} y x_s>...>>
    r = xs[-1]
    for xi in reversed(xs[:-1]): r = maj(xi, y, r)
    return r
r47 = r65 = True
for s in range(2, 7):
    for v in itertools.product(B, repeat=s + 1):
        xs, y = v[:s], v[s]
        h = post_h(xs, y)
        r47 &= h == ((max(xs) & y) | min(xs))
        r65 &= h == maj(*[e for xi in xs for e in (xi, y)][:-1])
out.append(f"(47) for s=2..6: {r47}; (65) for s=2..6: {r65}")
out.append("(49) on all 32 inputs: " + str(all(maj(v, w, x, y, z) == maj(v, maj(x, y, z), maj(w, x, maj(w, y, z)))
                                             for v, w, x, y, z in itertools.product(B, repeat=5))))
def chain(vs, y):  # <v1 y v2 y ... y vm>
    return maj(*[e for vi in vs for e in (vi, y)][:-1])
r67 = all(maj(x, chain(vs, y), chain(vs, z)) == chain(vs, maj(x, y, z))
          for m in (2, 3, 4) for vs in itertools.product(B, repeat=m) for x, y, z in itertools.product(B, repeat=3))
out.append(f"(67) for m=2,3,4: {r67}")

# Theorem P construction on <vwxyz>: prime implicants = the 10 triples; g_j = h(t_j's variables, g_{j-1})
triples = list(itertools.combinations(range(5), 3))
def g(x, j):
    if j == 0: return x[0]
    return post_h([x[i] for i in triples[j - 1]], g(x, j - 1))
size = 0
for j in range(1, 11): size = 2 + 2 * size   # h with 3 variables: 2 medians, each holding one copy of g_{j-1}
out.append(f"Theorem P: g10 == <vwxyz> on all 32 inputs: {all(g(x, 10) == maj(*x) for x in itertools.product(B, repeat=5))}; "
           f"median nodes in g10 as a formula: {size}")

# (91) p.31 and (92) p.31-32, read on 300 dpi renders
res91, counts = True, []
for x in itertools.product(B, repeat=12):
    nu = sum(x); nb = [1 - b for b in x]
    inner = [maj(*([0] * 5 + nb)), maj(*([1] + nb)), maj(*([1] * 7 + nb))]
    args = [0, 0] + list(x) + [inner[0]] * 4 + [inner[1]] * 2 + [inner[2]] * 5
    assert len(args) == 25
    res91 &= maj(*args) == int(nu in (2, 3, 6, 8, 9))
    if x == tuple([1] * nu + [0] * (12 - nu)): counts.append(sum(args))
out.append(f"(91) on all 4096 inputs: {res91}; ones in the majority-of-25 for weight 0..12: {counts}")
res92 = True
for m in range(1, 5):
    n = 2 * m
    for x in itertools.product(B, repeat=n + 1):
        def X(k):  # x_{2m+k} = x_k for k >= 1
            while k > n: k -= n
            return x[k]
        s = [maj(x[0], *[X(j + i) for i in range(m)], *[1 - X(j + m + i) for i in range(m)]) for j in range(1, n + 1)]
        res92 &= maj(1 - x[0], *s) == (sum(x) & 1)
out.append(f"(92) for m=1..4 on all inputs: {res92}")
print("\n".join(out))
