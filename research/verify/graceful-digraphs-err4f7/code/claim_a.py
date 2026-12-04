"""Claim A: size of the equivalence class of Fig. 109(b)'s graceful labeling (pf7a (44)).

A1: closure of the labeling under the generators.  A2: all graceful labelings, partitioned.
Input facts (pf7a p.26, display (44)): LO[1..12] and NAME[0..12], transcribed as numbers.
"""
import itertools, sys

Q = 13
LO = [None, 0, 1, 6, 4, 3, 0, 0, 1, 7, 7, 6, 9]
NAME = {0: "000", 1: "001", 3: "101", 4: "110", 6: "010", 7: "100", 8: "111", 9: "011"}

verts = sorted(NAME.values())                      # the 8 subsets of a 3-element universe
idx = {v: i for i, v in enumerate(verts)}
arcs = []
for l in range(1, Q):
    a, b = LO[l], (LO[l] + l) % Q
    arcs.append((idx[NAME[a]], idx[NAME[b]]))
assert len(set(arcs)) == 12
# sanity: it is the covering relation of set inclusion (one bit added)
for a, b in arcs:
    x, y = verts[a], verts[b]
    assert sum(c1 != c2 for c1, c2 in zip(x, y)) == 1 and x.count("1") + 1 == y.count("1"), (x, y)
arcset = set(arcs)
lab_b = tuple(next(k for k, n in NAME.items() if n == v) for v in verts)   # vertex -> label

def graceful(lab):
    return len(lab) == len(set(lab)) and sorted((lab[w] - lab[v]) % Q for v, w in arcs) == list(range(1, Q))
assert graceful(lab_b)

# automorphisms and antiautomorphisms by brute force over 8! permutations
auts, antis = [], []
for p in itertools.permutations(range(8)):
    img = {(p[a], p[b]) for a, b in arcs}
    if img == arcset: auts.append(p)
    if {(b, a) for a, b in img} == arcset: antis.append(p)
syms = auts + antis

def act_sym(lab, p):          # move the label of vertex v to vertex p[v]
    out = [None] * 8
    for v in range(8): out[p[v]] = lab[v]
    return tuple(out)

gens = [lambda L: tuple((x - 1) % Q for x in L)]
gens += [lambda L, a=a: tuple((a * x) % Q for x in L) for a in range(2, Q)]
gens += [lambda L, p=p: act_sym(L, p) for p in syms]

def closure(start):
    seen, stack = {start}, [start]
    while stack:
        L = stack.pop()
        for g in gens:
            M = g(L)
            if M not in seen: seen.add(M); stack.append(M)
    return seen

cls_b = closure(lab_b)
assert all(graceful(L) for L in cls_b)
print(f"A1: |Aut| = {len(auts)}, |Anti| = {len(antis)}, class of Fig.109(b) has {len(cls_b)} labelings")
# size under (i),(ii) only, for comparison with the uncorrected 156
gens_saved = gens; gens = gens_saved[:Q - 1]
print(f"A1: under (i),(ii) alone the class has {len(closure(lab_b))} labelings"); gens = gens_saved

# A2: every graceful labeling by backtracking, then partition
order = list(range(8))
alls = []
def bt(i, lab, used, arclabels):
    if i == 8:
        alls.append(tuple(lab)); return
    v = order[i]
    for x in range(Q):
        if x in used: continue
        new = []
        ok = True
        for a, b in arcs:
            if (a == v and b < 8 and lab[b] is not None) or (b == v and lab[a] is not None):
                la = x if a == v else lab[a]; lb = x if b == v else lab[b]
                d = (lb - la) % Q
                if d in arclabels or d in new: ok = False; break
                new.append(d)
        if not ok: continue
        lab[v] = x; used.add(x); arclabels.update(new)
        bt(i + 1, lab, used, arclabels)
        lab[v] = None; used.discard(x); arclabels.difference_update(new)
bt(0, [None] * 8, set(), set())
assert all(graceful(L) for L in alls) and len(set(alls)) == len(alls)
remaining = set(alls); sizes = []; size_b = None
while remaining:
    c = closure(next(iter(remaining)))
    assert c <= remaining
    remaining -= c; sizes.append(len(c))
    if lab_b in c: size_b = len(c)
print(f"A2: {len(alls)} graceful labelings in {len(sizes)} classes; class sizes {sorted(sizes)}; class of Fig.109(b): {size_b}")
