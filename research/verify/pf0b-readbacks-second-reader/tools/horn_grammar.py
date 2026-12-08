"""Second reading of pf0b (34)-(35), Algorithm C and answer 46 (p.12-14, p.59).

Own encoding of the schematic clauses (35), Algorithm C implemented from steps C1-C6
(p.13-14), and an independent check by exhaustive enumeration of all expressions of (34)
up to a length bound (adjacent pairs, first and last symbols of each nonterminal).
"""
import itertools, sys
T = list("+-*/()abc01")
NT = list("ETFVLCD")
def P(a, b): return a + b  # proposition names: 'xE' (E starts with x), 'Ex' (E ends with x), 'xy'
# (35): one-variable schemata as (hyps, concl) with x substituted; two-variable; facts.
one = [
 ("xT","xE"),("Tx","Ex"),("Ex","x+"),("xT","+x"),("Ex","x-"),("xT","-x"),("xF","xT"),("Fx","Tx"),
 ("xF","-x"),("Tx","x*"),("xF","*x"),("Tx","x/"),("xF","/x"),("xV","xF"),("Vx","Fx"),
 ("xC","xF"),("Cx","Fx"),("xE","(x"),("Ex","x)"),("xL","xV"),("Lx","Vx"),
 ("Dx","Vx"),("xD","xC"),("Dx","Cx")]
two = [(("Vx","yL"),"xy"),(("Vx","yD"),"xy"),(("Cx","yD"),"xy")]
facts = ["-T","(F","F)","aL","La","bL","Lb","cL","Lc","0D","D0","1D","D1"]
def sub(s, x, y=None):
    return "".join(x if ch == "x" else (y if ch == "y" else ch) for ch in s)
clauses = []
for h, c in one:
    for x in T: clauses.append(([sub(h, x)], sub(c, x)))
for hs, c in two:
    for x in T:
        for y in T: clauses.append(([sub(h, x, y) for h in hs], sub(c, x, y)))
for f in facts: clauses.append(([], f))
props = sorted({X+x for X in NT for x in T} | {x+X for X in NT for x in T} | {x+y for x in T for y in T})
assert len(one) == 24 and len(two) == 3 and len(facts) == 13
assert all(p in props for hs, c in clauses for p in hs + [c]), "proposition outside the 275"

def algorithm_c(props, clauses):
    LAST = {p: None for p in props}; TRUTH = {p: 0 for p in props}
    CONCL, COUNT, CLAUSE, PREV = [], [], [], []
    S = []
    for ci, (hs, v) in enumerate(clauses):                     # C1
        CONCL.append(v); COUNT.append(len(hs))
        if len(hs) == 0:
            if TRUTH[v] == 0: TRUTH[v] = 1; S.append(v)
        else:
            for u in hs:
                h = len(CLAUSE); CLAUSE.append(ci); PREV.append(LAST[u]); LAST[u] = h
    order = []
    while S:                                                   # C2
        p = S.pop(); order.append(p); h = LAST[p]
        while h is not None:                                   # C3
            c = CLAUSE[h]; COUNT[c] -= 1                       # C4
            if COUNT[c] == 0:                                  # C5
                q = CONCL[c]
                if TRUTH[q] == 0: TRUTH[q] = 1; S.append(q)
            h = PREV[h]                                        # C6
    return {p for p in props if TRUTH[p]}, order

core, order = algorithm_c(props, clauses)
pairs = {p for p in core if p[0] in T and p[1] in T}
print("clauses", len(clauses), "hypotheses", sum(len(h) for h, _ in clauses), "propositions", len(props))
print("core size", len(core), "adjacency pairs", len(pairs))
print("-E", "-E" in core, "++", "++" in core, "*-", "*-" in core, "(-", "(-" in core)
# Answer 46 (p.59) as read: x in abc01 -> any y but '('; x in (*/+- -> y in (abc01, plus '-' when x in (+-; ')' -> )+ )- )* )/ ))
a46 = set()
for x in "abc01": a46 |= {x+y for y in T if y != "("}
for x in "(*/+-": a46 |= {x+y for y in "(abc01"}
for x in "(+-": a46.add(x+"-")
a46 |= {")+", ")-", ")*", ")/", "))"}
print("answer 46 set size", len(a46), "equal to core pairs", a46 == pairs)

# Independent check: enumerate every string derivable from each nonterminal of (34) up to length N
# by a CYK-free bottom-up closure over (nonterminal, string) with length bound.
N = int(sys.argv[1]) if len(sys.argv) > 1 else 7
G = {"E": [["T"], ["E","+","T"], ["E","-","T"]],
     "T": [["F"], ["-","F"], ["T","*","F"], ["T","/","F"]],
     "F": [["V"], ["C"], ["(","E",")"]],
     "V": [["L"], ["V","L"], ["V","D"]],
     "L": [["a"], ["b"], ["c"]],
     "C": [["D"], ["C","D"]],
     "D": [["0"], ["1"]]}
# lang[X][L]: strings of exactly length L derivable from X, built by increasing L
# (every rule either has a terminal or a unit nonterminal, so unit rules are closed per L).
lang = {X: [set() for _ in range(N + 1)] for X in G}
def cat(r, L):
    if not r:
        if L == 0: yield ""
        return
    s, rest = r[0], r[1:]
    if s not in G:
        if L >= 1:
            for w in cat(rest, L - 1): yield s + w
        return
    for k in range(1, L + 1 - len(rest)):
        if not lang[s][k]: continue
        tails = list(cat(rest, L - k))
        for u in lang[s][k]:
            for w in tails: yield u + w
for L in range(1, N + 1):
    changed = True
    while changed:
        changed = False
        for X, rules in G.items():
            for r in rules:
                for w in cat(r, L):
                    if w not in lang[X][L]:
                        lang[X][L].add(w); changed = True
lang = {X: set().union(*lang[X]) for X in G}
enum = set()
for X in G:
    for w in lang[X]:
        enum.add(w[0] + X); enum.add(X + w[-1])
        if X == "E":
            enum |= {w[i] + w[i+1] for i in range(len(w) - 1)}
print("enumeration bound", N, "expressions", len(lang["E"]))
print("enumerated propositions", len(enum), "equal to core", enum == core)
print("symmetric difference", sorted(enum ^ core))
# parse checks
for s in ["a++b", "a*-b", "a/(-b0-10)+cc*cc", "-a", "(-a)"]:
    print("parses", s, s in lang["E"] if len(s) <= N else "beyond bound")
print("core order head", order[:13])
