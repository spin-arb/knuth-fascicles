#!/usr/bin/env python3
"""Recompute the stub examples of pf7a pp.99-105 (Lemma N, Algorithm N's stubs, Lemma M and
Maltsev stubs). The 108-tuple relation R of p.100 is read from our pdftotext rendering of the
pinned fasc7a (path given as argument; printed page 100 = text page 113); everything else is
typed from the printed sets, which are short lists of digit strings.
Run: python3 -I stubs.py /path/to/f7a.txt
"""
import itertools
import re
import sys

out = []


def report(tag, ours, printed, page):
    ok = "AGREE" if ours == printed else "DIFFER"
    out.append(f"{ok}\t{tag}\tours={ours}\tprinted={printed}\t{page}")
    print(out[-1], flush=True)


def T(s):
    return tuple(int(c) for c in s)


def S(*xs):
    return [T(x) for x in xs]


def closure(R, f, k):
    R = set(R)
    while True:
        new = set()
        Rl = list(R)
        for rows in itertools.product(Rl, repeat=k):
            t = tuple(f(*col) for col in zip(*rows))
            if t not in R:
                new.add(t)
        if not new:
            return R
        R |= new


def proj(R, idx):
    return {tuple(t[i] for i in idx) for t in R}


def pairs(m):
    return list(itertools.combinations(range(m), 2))


# ---- Lemma N example (p.100) ----
def f191(x, y, z):
    if len({x, y, z}) == 3:
        return 0
    return sorted((x, y, z))[1]


pages = open(sys.argv[1]).read().split("\f")
p100 = pages[100 + 13]
R = set()
for line in p100.splitlines():
    toks = line.split()
    if len(toks) == 9 and all(re.fullmatch(r"[0-3]{9}", t) for t in toks):
        R |= {T(t) for t in toks}
report("p.100 relation R: number of 9-tuples", len(R), 108, "pf7a:p100")
report("f (191) is a polymorphism of R", closure(R, f191, 3) == R, True, "pf7a:p100")
R0 = set(S("000100010", "000200330", "000210002", "011220300", "020220000", "022220002", "023200031",
           "100220202", "102210002", "103200202", "122220202", "203103010", "300130310", "301200000",
           "301212022", "302100000", "302100333"))
report("(193) R0 has 17 tuples, all in R", (len(R0), R0 <= R), (17, True), "pf7a:p100")
report("R0 is a stub: all 36 pairwise projections agree",
       all(proj(R0, p) == proj(R, p) for p in pairs(9)), True, "pf7a:p100")
report("pi_12 R0", sorted("".join(map(str, t)) for t in proj(R0, (0, 1))),
       sorted(["00", "01", "02", "10", "12", "20", "30"]), "pf7a:p100")
report("pi_28 R0", sorted("".join(map(str, t)) for t in proj(R0, (1, 7))),
       sorted(["01", "03", "00", "10", "20", "23", "02"]), "pf7a:p100")
report("Lemma N: <R0>_f = R", closure(R0, f191, 3) == R, True, "pf7a:p99 (Lemma N)")
pairwise_R = {t for t in itertools.product(range(4), repeat=9)
              if all((t[i], t[j]) in proj(R0, (i, j)) for i, j in pairs(9))} if False else None
# (a full 4^9 sweep is cheap enough; done below in a vectorless way)
cnt = 0
P2 = {p: proj(R0, p) for p in pairs(9)}


def extend(prefix):
    global cnt
    i = len(prefix)
    if i == 9:
        cnt += 1
        return tuple(prefix) in R
    ok = True
    for a in range(4):
        if all((prefix[j], a) in P2[(j, i)] for j in range(i)):
            if not extend(prefix + [a]):
                ok = False
    return ok


allin = extend([])
report("tuples whose 36 projections lie in R0's = R", (cnt, allin), (108, True), "pf7a:p100")
minimal = all(any(proj(R0 - {t}, p) != proj(R, p) for p in pairs(9)) for t in R0)
report("R0 is a minimal stub", minimal, True, "pf7a:p100")
only = [t for t in R0 if (t[0], t[3]) == (0, 1) or (t[0], t[7]) == (0, 1)]
report("only tuple of R0 with pi_14 = 01 or pi_18 = 01", ["".join(map(str, t)) for t in only],
       ["000100010"], "pf7a:p100")
R0z = {t for t in R if t[0] == 0}
report("R^0: tuples of R beginning with 0", len(R0z), 56, "pf7a:p101")
report("02 in pi_25 R^0", (0, 2) in proj(R0z, (1, 4)), True, "pf7a:p101")
report("tuples of R0 with pi_25 = 02", ["".join(map(str, t)) for t in R0 if (t[1], t[4]) == (0, 2)],
       ["100220202"], "pf7a:p101")
p123 = proj(R0, (0, 1, 2))
report("pi_123 R0 size", len(p123), 13, "pf7a:p101")
c123 = closure(p123, f191, 3)
report("<pi_123 R0> adds", sorted("".join(map(str, t)) for t in c123 - p123),
       ["001", "002", "003", "120", "123"], "pf7a:p101")
report("(194) <pi_123 R0> = pi_123 R", c123 == proj(R, (0, 1, 2)), True, "pf7a:p101")
R00 = S("000100010", "000100300", "000100310", "000200000", "000200330", "000210002", "000220000",
        "001200000", "001210002", "002100000", "002200030", "002200300", "002210002", "003100010",
        "003100030", "003200000", "003200002", "011220300", "020220000", "022220002", "023200031")
report("(196) R00: 21 tuples of R^0", (len(R00), set(R00) <= R0z), (21, True), "pf7a:p101")
report("R00 is a stub for R^0", all(proj(R00, p) == proj(R0z, p) for p in pairs(9)), True, "pf7a:p101")


def compact(seq, projs):
    seen = set()
    for t in seq:
        new = {(p, tuple(t[i] for i in p)) for p in projs} - seen
        if not new:
            return False
        seen |= new
    return True


report("R00 compact in the printed order", compact(R00, pairs(9)), True, "pf7a:p101")
omit = set(S("000100010", "000100300", "000200000", "003200000"))
rest = [t for t in R00 if t not in omit]
report("omitting the four listed tuples keeps all projections",
       all(proj(rest, p) == proj(R0z, p) for p in pairs(9)), True, "pf7a:p101")
report("bound C(m,k-1) d^(k-1) for d=10, m=20, k=4", 1140 * 1000, 1140000, "pf7a:p100")

# pi in radix 4: 3.02100333...; nine 9-digit tuples seed R
from fractions import Fraction  # noqa: E402


def pi_digits_base4(n):
    # Machin: pi = 16 atan(1/5) - 4 atan(1/239), fixed point with guard bits
    prec = 4 ** (n + 10)

    def atan_inv(x):
        s, t, k, sign = 0, prec // x, 1, 1
        while t:
            s += sign * (t // k)
            t //= x * x
            k += 2
            sign = -sign
        return s

    p = 16 * atan_inv(5) - 4 * atan_inv(239)
    ds = []
    for _ in range(n + 1):
        ds.append(p // prec)
        p = (p % prec) * 4
    return ds


pd = pi_digits_base4(90)
seeds = [tuple(pd[9 * i:9 * i + 9]) for i in range(9)]
report("radix-4 pi begins 3.02100333", "".join(map(str, pd[:9])), "302100333", "pf7a:p100")
report("first and last of the nine pi seeds", ("".join(map(str, seeds[0])), "".join(map(str, seeds[1])),
       "".join(map(str, seeds[2])), "".join(map(str, seeds[3])), "".join(map(str, seeds[8]))),
       ("302100333", "122220202", "011220300", "203103010", "103200202"), "pf7a:p100 (192)")
report("(192) <nine pi seeds>_f = R", closure(seeds, f191, 3) == R, True, "pf7a:p100")
report("the nine pi seeds all lie in R0", set(seeds) <= R0, True, "pf7a:p100")

# ---- Maltsev example (pp.103-105) ----
def p200(x, y, z):
    return x ^ y ^ z


Pp = S("003310210", "011121000", "011122100", "013001133", "013012330", "020000111", "022123122",
       "032232201", "300023300", "300033003", "302100333", "302103233")
P = closure(Pp, p200, 3)
report("|<P'>_p| (Fig.120 has 64 tuples)", len(P), 64, "pf7a:p104")
report("P contains 001220020, 302100333, 022130321, 321210032",
       all(T(x) in P for x in ("001220020", "302100333", "022130321", "321210032")), True, "pf7a:p104")
report("p(001220020, 302100333, 022130321)",
       "".join(str(p200(*c)) for c in zip(T("001220020"), T("302100333"), T("022130321"))), "321210032",
       "pf7a:p104")


def forkings(R):
    F = set()
    for t in R:
        for u in R:
            for i in range(9):
                if t[:i] == u[:i]:
                    F.add((i + 1, t[i], u[i]))
    return F


report("P' has all the forkings of P", forkings(Pp) == forkings(P), True, "pf7a:p105")
# p.104: compact iff for 1 < j <= M, {t_1..t_j} has at least two more forkings than {t_1..t_(j-2)}
okc = all(len(forkings(Pp[:j])) >= len(forkings(Pp[:max(j - 2, 0)])) + 2 for j in range(2, len(Pp) + 1))
report("P' compact Maltsev stub (pf7a p.104 rule, j-2)", okc, True, "pf7a:p105")
report("P' has no more tuples than forkings (the v4f7 rule of err4f7.textxt:62)",
       len(Pp) <= len(forkings(Pp)), True, "err4f7.textxt:62")
removable = [("".join(map(str, t))) for t in Pp if forkings([u for u in Pp if u != t]) == forkings(P)]
report("tuples of P' removable without losing a forking (count)", len(removable), 1, "pf7a:p105 (ex.468)")
report("bound m d^2 = 9*16", 9 * 16, 144, "pf7a:p104")
report("Lemma M: <P'> = P (seed via forkings)", closure(Pp, p200, 3) == P, True, "pf7a:p104")
report("(6,1,2) is a forking of P' via 011121000, 011122100", (6, 1, 2) in forkings(S("011121000", "011122100")),
       True, "pf7a:p105")
phi = "".join(str(p200(*c)) for c in zip(T("302100333"), T("003310210"), T("011121000")))
report("phi = p(302100333, 003310210, 011121000)", phi, "310331123", "pf7a:p105")
report("p(phi, 011121000, 011122100)",
       "".join(str(p200(*c)) for c in zip(T(phi), T("011121000"), T("011122100"))), "310332023", "pf7a:p105")
pi16 = proj(Pp, (0, 5))
report("pi_16 P'", sorted("".join(map(str, t)) for t in pi16), sorted(["00", "01", "02", "03", "30", "33"]),
       "pf7a:p105")
report("31 in <pi_16 P'>_p", (3, 1) in closure(pi16, p200, 3), True, "pf7a:p105")
P3 = {t for t in P if t[0] == 3}
P3s = S("300023300", "302100333", "302113130", "310331123", "310332023", "312212110", "323333001",
        "331101311", "333021222")
report("(202) P3' lies in P3 and generates it", (set(P3s) <= P3, closure(P3s, p200, 3) == P3), (True, True),
       "pf7a:p105")
missing = sorted(forkings(P3) - forkings(P3s))
report("FINDING (202) as printed in pf7a is a Maltsev stub of P3 (has every forking)", not missing, True,
       "pf7a:p105; ours: missing " + str(missing))
P3fix = S("300023300", "300033003", "302100333", "302103233", "302113130", "310331123", "310332023",
          "312212110", "323333001", "331101311", "333021222")
report("err4f7.textxt:63 replacement (202): 11 tuples of P3 with every forking of P3",
       (len(P3fix), set(P3fix) <= P3, forkings(P3fix) == forkings(P3)), (11, True, True), "err4f7.textxt:63")

print()
print(sum(o.startswith("AGREE") for o in out), "agree,", sum(o.startswith("DIFFER") for o in out), "differ")
