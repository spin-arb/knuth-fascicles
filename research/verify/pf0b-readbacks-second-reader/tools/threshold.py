"""Second reading of pf0b threshold material (pp.29-30): (81)-(82), the 20-bit lexicographic
example and (89), (88), (87) and the counts 20 and 150 of positive threshold functions.
Counts by enumeration of bounded integer weights (no LP)."""
import itertools, random
def med(multiset_counts):
    """median of a multiset of bits given as (count of 1s, total)"""
    ones, tot = multiset_counts
    assert tot % 2 == 1
    return int(2 * ones > tot)
rng = random.Random(81)
ok81 = True; cases = 0
for _ in range(2000):
    n = rng.randint(1, 6); w = [rng.randint(0, 9) for _ in range(n)]; W = sum(w)
    t = rng.randint(0, W + 2)
    a = max(0, 2*t - 1 - W); b = max(0, W + 1 - 2*t)
    if (a + b + W) % 2 == 0: ok81 = False; break
    for x in itertools.product((0,1), repeat=n):
        s = sum(wi*xi for wi, xi in zip(w, x))
        lhs = med((b + s, a + b + W)); rhs = int(b + s >= b + t)
        ok81 &= lhs == rhs
    ok81 &= (a == 0 or b == 0)
    cases += 1
print(f"(81)-(82): {cases} random positive (w, t), all inputs: median equals threshold: {ok81}; a or b zero and 2T-1 odd")
# lexicographic test (80) for t = (01100100100001111110)_2 with n = 20
n = 20; tval = int("01100100100001111110", 2)
w = [2**(n-1-k) for k in range(n)]; W = sum(w)
b = max(0, W + 1 - 2*tval); a = max(0, 2*tval - 1 - W)
print(f"t = {tval}; w1 = {w[0]}, w2 = {w[1]}; a = {a}, b = {b}; b = 2^20 - 2t: {b == 2**20 - 2*tval}; printed 225028, 524288, 262144: {(b, w[0], w[1]) == (225028, 524288, 262144)}")
e89 = [764,323,323,118,118,87,31,31,25,6,6,6,6,1,1,1,1,1,1,0]; c89 = 323
tot89 = c89 + sum(e89)
mism = 0
for x in range(1 << 20):
    bits = [(x >> (19 - k)) & 1 for k in range(20)]
    lhs = int(x >= tval)
    rhs = int(2 * (c89 + sum(e * bt for e, bt in zip(e89, bits))) > tot89)
    mism += lhs != rhs
print(f"(89): multiset size {tot89}; x20 weight 0; disagreements with the lexicographic test over all 2^20 inputs: {mism}")
# (88)
p = [2,3,5,7,11,13]; q = [1,2,2,3,4,5]
d88 = sum(int(2*sum(a*b for a, b in zip(p, x)) > sum(p)) != int(2*sum(a*b for a, b in zip(q, x)) > sum(q)) for x in itertools.product((0,1), repeat=6))
print(f"(88): sums {sum(p)}, {sum(q)} (odd); disagreements over 64 inputs: {d88}")
# positive threshold functions of n variables by weight enumeration 0..B
def count(n, B):
    fs = set(); pts = list(itertools.product((0,1), repeat=n))
    for w in itertools.product(range(B+1), repeat=n):
        for t in range(sum(w) + 2):
            fs.add(tuple(int(sum(a*b for a, b in zip(w, x)) >= t) for x in pts))
    return fs
for n, B in ((3, 3), (3, 6), (4, 4), (4, 7)):
    print(f"positive threshold functions, n = {n}, weights 0..{B}: {len(count(n, B))}")
# (87): set w = 0 or 1 in Table 2's 12 pure majority functions of w, x, y, z
pts3 = list(itertools.product((0,1), repeat=3))
mj = lambda *v: int(2*sum(v) > len(v))
tbl = {"w": lambda w,x,y,z: w, "wwxyz": lambda w,x,y,z: mj(w,w,x,y,z), "wyz": lambda w,x,y,z: mj(w,y,z),
       "wxyzz": lambda w,x,y,z: mj(w,x,y,z,z), "xyz": lambda w,x,y,z: mj(x,y,z), "z": lambda w,x,y,z: z,
       "wxyyz": lambda w,x,y,z: mj(w,x,y,y,z), "y": lambda w,x,y,z: y, "wxz": lambda w,x,y,z: mj(w,x,z),
       "wxxyz": lambda w,x,y,z: mj(w,x,x,y,z), "x": lambda w,x,y,z: x, "wxy": lambda w,x,y,z: mj(w,x,y)}
got = {tuple(f(c, *p) for p in pts3) for f in tbl.values() for c in (0, 1)}
print(f"(87): distinct functions from Table 2 with w = 0, 1: {len(got)}; equal to the weight-enumerated set: {got == count(3, 3)}")
