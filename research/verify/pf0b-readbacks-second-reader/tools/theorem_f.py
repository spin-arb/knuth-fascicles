"""Second reading of pf0b Theorem F (pp.26-28): CI-net (69) and its table (70), relations (71)
from Table 2's labels, the topological sequence (72), the construction (73) and network (74).
Literals: +i is column i, -i its complement. Encodings of (69), (71), (72), (74) were read
from 300 dpi renders of pp.27-28 and are typed here as data.
"""
import itertools
# (69): stages left to right on lines 1..4 (top..bottom); ('I', i) inverter, ('C', i, j) comparator min->i, max->j
net69 = [('I',2),('C',3,4),('I',3),('C',1,2),('C',3,4),('I',1),('I',2),('I',3),('I',4),('C',1,3),('C',2,4),('I',1),('I',2),('C',1,4)]
def run(net, x):
    x = list(x)
    for g in net:
        if g[0] == 'I': x[g[1]-1] ^= 1
        else:
            i, j = g[1]-1, g[2]-1; x[i], x[j] = min(x[i], x[j]), max(x[i], x[j])
    return tuple(x)
t70 = {"0000":"0110","0001":"0111","0010":"0111","0011":"0110","0100":"0111","0101":"1111","0110":"1111","0111":"0111",
       "1000":"0111","1001":"0101","1010":"0101","1011":"0111","1100":"0110","1101":"0111","1110":"0111","1111":"0110"}
ok70 = all("".join(map(str, run(net69, tuple(map(int, k))))) == v for k, v in t70.items())
print("(69) reproduces all 16 entries of (70):", ok70)
hom = all(sum(a != b for a, b in zip(run(net69, x), run(net69, y))) == 1
          for x in itertools.product((0,1), repeat=4) for k in range(4) for y in [tuple(c ^ (i == k) for i, c in enumerate(x))])
print("(69) is a homomorphism of the 4-cube (one bit in, one bit out):", hom)

table2 = ["0000000","0000001","0010001","0010101","0010111","1010101","0010011","0110011","0000101","0000111","0001111","0000011"]
X = [tuple(map(int, s)) for s in table2]; t = 7
# relations: for columns i<j, a missing pattern gives a relation between literals (p.27)
# missing 00 -> -j -> i (i.e. jbar -> i), 01 -> j -> i, 10 -> i -> j, 11 -> i -> jbar
rel = set()   # (lit_a, lit_b) meaning lit_a -> lit_b; literals +k / -k
for i, j in itertools.combinations(range(1, t+1), 2):
    seen = {(x[i-1], x[j-1]) for x in X}
    assert len(seen) >= 3
    for pat, (a, b) in {(0,0): (-j, i), (0,1): (j, i), (1,0): (i, j), (1,1): (i, -j)}.items():
        if pat not in seen:
            rel.add((a, b)); rel.add((-b, -a))          # contrapositive form
# (71) as read: left block i -> ..., right block ... -> ibar
printed71_left = {1: [-2,3,-4,5,-6,7], 2: [3,-4,-5,6,7], 3: [-4,7], 4: [5,6,7], 5: [7], 6: [7]}
printed71_right = {1: [2,-3,4,-5,6,-7], 2: [-3,4,5,-6,-7], 3: [4,-7], 4: [-5,-6,-7], 5: [-7], 6: [-7]}
p71 = {(i, b) for i, bs in printed71_left.items() for b in bs} | {(a, -i) for i, as_ in printed71_right.items() for a in as_}
print("literal relations computed:", len(rel), "; printed (71) pairs:", len(p71), "; equal:", rel == p71)
print("no relation between 3 and 5:", not any({abs(a), abs(b)} == {3, 5} for a, b in rel), "; 3 -> 4bar:", (3, -4) in rel)
# (72): 1 7bar 4 2 3bar 5bar 6bar 6 5 3 2bar 4bar 7 1bar
u72 = [1,-7,4,2,-3,-5,-6,6,5,3,-2,-4,7,-1]
anti = all(u72[k] == -u72[2*t-1-k] for k in range(2*t))
pos = {l: k for k, l in enumerate(u72)}
topo = all(pos[a] < pos[b] for a, b in rel)
print("(72) antisymmetric:", anti, "; topological for (71):", topo)
# construction (73): for d = 2t-2 .. 1, k = 1 .. t - ceil(d/2): if u_k -> u_{k+d} is a relation between i<j
clusters = []
for d in range(2*t-2, 0, -1):
    for k in range(1, t - (d + 1)//2 + 1):
        a, b = u72[k-1], u72[k+d-1]
        if (a, b) in rel and abs(a) != abs(b):
            i, j = sorted((abs(a), abs(b)))
            # normalise to a relation between columns i<j: one of i->j, i->jbar, ibar->j, ibar->jbar
            if abs(a) == i: li, lj = a, b
            else: li, lj = -b, -a
            inv_i, inv_j = li < 0, lj < 0
            clusters.append((i, j, inv_i, inv_j))
def build(cl):
    net = []
    for i, j, ii, ij in cl:
        if ii: net.append(('I', i))
        if ij: net.append(('I', j))
        net.append(('C', i, j))
        if ii: net.append(('I', i))
        if ij: net.append(('I', j))
    return net
net = build(clusters)
fmt = lambda c: f"{'~' if c[2] else ''}{c[0]}->{'~' if c[3] else ''}{c[1]}"
print("clusters:", len(clusters), ":", " ".join(map(fmt, clusters)))
# (74) as read from the render: (upper line, lower line, inverted upper, inverted lower)
read74 = [(1,7,0,0),(1,4,0,1),(1,2,0,1),(4,7,0,0),(1,3,0,0),(2,7,0,0),(1,5,0,0),(2,4,0,1),(1,6,0,1),(4,5,0,0),
          (2,3,0,0),(6,7,0,0),(4,6,0,0),(5,7,0,0),(2,6,0,0),(3,7,0,0),(3,4,0,1),(2,5,0,1)]
print("first four as the text says (1->7, 1->4bar, 1->2bar, 7bar->4bar):", [fmt(c) for c in clusters[:4]])
print("clusters equal (74) as read, in order:", [tuple(map(int, c)) for c in clusters] == read74)
imgs = {run(net, x) for x in itertools.product((0,1), repeat=t)}
print("network images of all 128 inputs:", len(imgs), "; onto the 12 labels:", imgs == set(X),
      "; fixes each label:", all(run(net, x) == x for x in X))
hom = all(sum(a != b for a, b in zip(run(net, x), run(net, y))) <= 1
          for x in itertools.product((0,1), repeat=t) for k in range(t) for y in [tuple(c ^ (i == k) for i, c in enumerate(x))])
print("constructed network maps cube edges to edges or single vertices:", hom)
print("computed not printed:", sorted(rel - p71), "; printed not computed:", sorted(p71 - rel))
