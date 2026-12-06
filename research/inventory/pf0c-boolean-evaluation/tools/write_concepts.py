#!/usr/bin/env python3
"""Write the concept records condensed from pre-fascicle 0c (Section 7.1.2, Boolean evaluation).

Every content item is our own wording; formulas and numbers are facts. Items read in the source are
`observed` with their page; values we computed and that the source does not print are
`provisional` and say so, citing the check that produced them. Usage: write_concepts.py REPO_ROOT
"""
import sys, os

SRC = 'sources/registry.tsv:fasc0c.ps.gz'
INV = 'research/inventory/pf0c-boolean-evaluation'
MSC = "code and label '%s' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement"
WD = "Wikidata Query Service 2026-12-06: the English Wikipedia article '%s' is about %s ('%s') (" + INV + "/data/wikidata-enwiki-titles-2026-12-06.json); match strength is a judgement"
WP = "article title confirmed to exist by the same query (" + INV + "/data/wikidata-enwiki-titles-2026-12-06.json); match strength is a judgement"
MSCL = {'06E30': 'Boolean functions', '68Q06': 'Networks and circuits as models of computation; circuit complexity',
        '68Q17': 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)',
        '68Q25': 'Analysis of algorithms and problem complexity', '68R05': 'Combinatorics in computer science',
        '68W01': 'General topics in the theory of algorithms', '91A46': 'Combinatorial games', '94A60': 'Cryptography',
        '94C11': 'Switching theory, applications of Boolean algebras to circuits and networks'}


def obs(kind, text, page, extra=''):
    ev = '%s p.%s' % (SRC, page) + (('; ' + extra) if extra else '')
    return dict(kind=kind, text=text, at='pf0c:p%s' % str(page).split('-')[0].split(',')[0], standing='observed', evidence=ev)


def ours(kind, text, page, check):
    return dict(kind=kind, text=text, at='pf0c:p%s' % page, standing='provisional', evidence=check)


def msc(code, match):
    return dict(scheme='msc2020', code=code, match=match, standing='provisional', evidence=MSC % MSCL[code])


def wd(title, q, label, match):
    return [dict(scheme='wikidata', code=q, match=match, standing='provisional', evidence=WD % (title, q, label)),
            dict(scheme='wikipedia', code='en:' + title.replace(' ', '_'), match=match, standing='provisional', evidence=WP)]


def rel(r, to, page):
    return dict(rel=r, to=to, standing='observed', evidence='pf0c p.%s (%s)' % (page, SRC))


T = INV + '/tools/'
RUN_T1 = 'recomputed: ' + T + 'chains4.c (exhaustive canonical enumeration) + analyse_n4.py, output ' + INV + '/data/reproduction-run.txt'

CONCEPTS = [
 dict(id='boolean-chain', label='Boolean chain (straight-line Boolean computation)',
  aliases=['straight-line computation', 'Boolean circuit with fan-in 2', 'combinational complexity C(f)', 'cost of a Boolean function', 'formula length L(f)', 'depth D(f)'],
  type='mathematical-object',
  summary='A sequence of steps x_i = x_j(i) op_i x_k(i), each a binary Boolean operation on earlier steps; its length measures the cost C(f) of the last step, while shortest formulas (trees) give L(f) and least depth gives D(f). Section 7.1.2 computes all three exactly for every function of 4 and 5 variables.',
  content=[
   obs('definition', 'A Boolean chain for n variables is (x(n+1), ..., x(n+r)) with x_i = x_j(i) op_i x_k(i), 1 <= j(i), k(i) < i, op_i one of the 16 binary operators of Table 7.1.1-1 (eq. (1)). Gates have fan-in 2 and unlimited fan-out, all of equal cost; chains are drawn as binary trees with shared subtrees (eqs. (3)-(4)), any topological sort giving an equivalent chain.', '0-1'),
   obs('definition', 'C(f), the cost (combinational complexity), is the least r with x(n+r) = f; L(f), the length, is the least number of binary operators in a formula (a chain whose tree has no shared internal nodes); D(f), the depth, is the least possible longest downward path. L(f) >= C(f), with L = C whenever n <= 3; the mux (x1 ? x2 : x3) has cost 3.', '1-3'),
   obs('formula', 'Normalization: f is normal if f(0,...,0) = 0; f xor f(0,...,0) is its normalization (eq. (10)). Any chain normalizes stepwise, so only the 5 nontrivial normal operators AND, AND-NOT (both orders), OR and XOR are needed, with j(i) < k(i); complements have equal C, L and D.', 4),
   obs('example', 'The pi-function 1100 1001 0000 1111 needs a 10-step DNF (5) but equals (((x2 AND NOT x4) XOR NOT x3) AND NOT x1) XOR x2 (eq. (6)), so its cost is at most 4. S2(x1..x4) has C = 6 via chain (7) with a shared step and L = 7 (formula (8)); every other symmetric 4-variable function has an optimum chain that is a pure tree (Fig. 9).', 2, 'eq. (6), chain (7) and formula (8) executed and C = 4, C(S2) = 6, L(S2) = 7 recomputed by ' + T + 'checks_text.py'),
   obs('data', 'Table 1 (n = 4; classes under permutation and complementation of variables and complementation of the value, 222 in all; functions out of 65536): C = 0..7 in 2, 2, 5, 20, 34, 75, 72, 12 classes and 10, 60, 456, 2474, 10624, 24184, 25008, 2720 functions; L = 0..7 the same up to 5, then 68 and 16 classes, 24640 and 3088 functions; D = 0..4 in 2, 2, 17, 179, 22 classes and 10, 60, 1458, 56456, 7552 functions.', 5, RUN_T1 + ' (every entry equal)'),
   obs('data', 'Table 2 (n = 5, 616126 classes): C = 0..12 in 2, 2, 5, 20, 93, 389, 1988, 11382, 60713, 221541, 293455, 26535, 1 classes (12, 100, 1140, 11570, 109826, 995240, 8430800, 63401728, 383877392, 1519125536, 2123645248, 195366784, 1920 functions); L reaches 12 for 4423 classes; every 5-variable function has depth <= 4 (D = 3 for 1789 classes, D = 4 for 614316). The unique class of cost 12 has truth table 169ae443 (hex) and L = 12.', 9, 'function counts for C = 0..5 and D = 0..4 recomputed by ' + T + 'chains5.c (equal); higher costs, L and class counts not recomputed here'),
   obs('history', 'Liang (1977, unpublished) established the n = 4 values of Table 1 by studying chains irreducible by the bottom-up construction; the author computed Table 2 while writing the section. Earlier: Aiken staff, Annals Comp. Lab. Harvard 27 (1951), with a vacuum-tube cost V(f) (402 classes, V(f) < 20 except one class at 20); Hellerman, IEEE Trans. EC-12 (1963), fewest NOR gates for 3 variables with fan-in/fan-out <= 3.', '8-9'),
   obs('theorem', 'Depth and length (exercise 4, Spira 1971): lg L(f) < D(f) <= alpha lg L(f) + 1, alpha = 2/lg(3/2) ~ 3.419; formula length (exercise 3, Finikov 1957): a function true at k points has L(f) < 2n + (k-2) 2^(k-1).', 29, 'answers 3-4 p.38'),
   ours('data', 'Independent result (not in the source): for n = 4, 32 of the 222 classes (11456 of 65536 functions) have no minimum-cost chain of minimum depth; each pays exactly one level (least depth among cost-C(f) chains = D(f) + 1), and reaching depth D(f) costs C(f) + 1 for 30 of them and C(f) + 2 for two (representatives 06b9 and 07f1, C = 5, D = 3). By cost: 2 classes with C = 4, 14 with C = 5, 16 with C = 6; the 12 classes with C = 7 all reach D(f) at cost 7. Among symmetric functions only S23 and S12 are affected, as the text says of Fig. 9.', 3,
        'depths at every cost <= 6 from the exhaustive enumeration ' + T + 'chains4.c; cost-7 chains by SAT with every model decoded and executed (' + T + 'sat_depth.py, validated against the enumeration on four classes); table ' + INV + '/data/cost-depth-n4.tsv by ' + T + 'cost_depth.py; no step relies on an unsatisfiable answer'),
  ],
  relations=[rel('requires', 'bitwise-boolean-operations', 4)],
  facets=[msc('68Q06', 'closeMatch'), msc('06E30', 'relatedMatch'), msc('94C11', 'relatedMatch')] + wd('Boolean circuit', 'Q837479', 'Boolean circuit', 'closeMatch') + wd('Circuit complexity', 'Q1055112', 'circuit complexity', 'relatedMatch')),

 dict(id='algorithm-7-1-2l', label='Algorithm L (Find normal lengths)', aliases=['shortest formula lengths of all n-variable functions'], type='algorithm',
  summary='Computes the minimum formula length L(f) of every normal n-variable truth table by building, for r = 0, 1, 2, ..., the list of functions of length r from all pairs g, h with L(g) + L(h) = r - 1 and the five normal operators.',
  content=[
   obs('contract', 'Input: n. Output: L(f) for every normal truth table 0 <= f < 2^(2^n - 1), with lists of the nonzero normal functions of each length r.', 4),
   obs('formula', 'Truth table of x_k as an integer: x_k = (2^(2^n) - 1)/(2^(2^(n-k)) + 1) (eq. (11)); blocks of 2^(n-k) 0s and 1s alternate (exercise 8). For n = 4: x1..x4 = 00ff, 0f0f, 3333, 5555 (hex).', 4, 'answer 8 p.38; the four values used by ' + T + 'chains4.c'),
   obs('method', 'Start with L(x_k) = 0 and a counter of unknown entries; for r = 1, 2, ... pair every g in list j with every h in list k = r-1-j (j <= k, h after g when j = k) and set L(f) = r for each new f among g&h, g&~h, ~g&h, g|h, g^h; stop when the counter reaches 0 (steps L1-L6). Recording g and h for each new f yields minimum-length formulas (exercise 9); pairing list r-1 with all earlier lists gives the depths D(f) instead (exercise 10).', 4, 'answers 9-10 p.38'),
   ours('data', 'Our implementation reproduces Table 1\'s L and D columns exactly and, with XOR omitted, the Lc and Dc columns of answer 20 for canalizing formulas (lengths up to 15, two classes of depth 5).', 4, RUN_T1),
  ],
  relations=[rel('solves', 'boolean-chain', 4)], facets=[msc('68W01', 'broadMatch'), msc('06E30', 'relatedMatch')]),

 dict(id='footprint-heuristic', label='Footprint heuristic (upper bounds U(f) and footprints phi(f))',
  aliases=['footprint', 'greedy-footprint method', 'Algorithm U (answer 11)'], type='technique',
  summary='Extends Algorithm L to chains: each function carries an upper bound U(f) on its cost and a footprint, the bit vector of first steps that begin some chain of cost U(f); shared first steps let two subchains overlap, lowering the bound. For n = 4 it finds C(f) for every function; greedily fixing popular first steps synthesizes multi-output chains.',
  content=[
   obs('definition', 'phi(f) is a bit vector of length 5 C(n,2), one bit per possible first step x_j op x_k of a normal chain; each 1 bit marks a first step of some chain computing f in U(f) steps.', 5),
   obs('method', 'Combine g and h with U(g) + U(h) = r - 1 as in Algorithm L: if phi(g) & phi(h) != 0 the shared first step makes C(f) <= r - 1 with footprint phi(g) & phi(h); otherwise cost r with phi(g) | phi(h); equal costs OR their footprints (steps U1-U6 of answer 11, which loops j downward so that all cost r-1 cases come before list r-1 is read).', 5, 'answer 11 pp.38-39'),
   obs('theorem', 'For n = 4 the footprint heuristic attains U(f) = C(f) for every function (stated, p.5); for canalizing chains (no XOR) it does not: Uc reaches 14 while the true cost Cc never exceeds 10 (answer 20).', 5, 'answer 20 pp.40-41; ' + RUN_T1 + ': U = C for all 65536 functions, and the printed Uc column reproduced'),
   obs('example', 'Seven-segment hex display (42): separate costs a..g = 5, 6, 6, 6, 5, 5, 4 (total 37); greedy footprints give one 22-step chain (43). Function e has footprint {x1 xor x4, x2 and not x3, x2 or x3}; a has {x1 xor x3, x2 and x3}. With don\'t-cares for inputs above 9 (44) the costs drop to 3, 2, 2, 5, 2, 3, 4 and a 13-step chain results (45).', '16-18', 'all costs, both footprints and both chains executed by ' + T + 'checks_text.py (chain values match every specified output)'),
   obs('example', 'An S-box whose four coordinate functions (179a, 63e8, 5b26, 3e29) all have cost 7 gets a 17-step greedy chain (answer 59); C(f1f2f3f4) = 28 is not reached because the initial footprints are large. Knuth\'s later errata for Volume 4A (dated 25.03.24) replace this with a 15-step chain found by Runge\'s hungry search.', 33, 'answer 59 p.49; sources/knuth/errata/err4a.textxt (4a.572, answer 59); coordinate tables, costs and the 17-step chain executed by ' + T + 'checks_text.py'),
  ],
  relations=[rel('variant-of', 'algorithm-7-1-2l', 5), rel('applied-to', 'boolean-chain', 5)], facets=[msc('68W01', 'broadMatch'), msc('94C11', 'relatedMatch')]),

 dict(id='minimum-memory-computation', label='Minimum-memory evaluation Cm(f)', aliases=['evaluation in n registers', 'backward-computation principle'], type='technique',
  summary='Evaluating f by in-place register updates x_j <- x_j op x_k with no extra storage; the backward-computation principle builds all functions of minimum-memory cost r from those of cost r - 1 by substituting x_j op x_k for x_j in their truth tables.',
  content=[
   obs('definition', 'Operations x_j(i) <- x_j(i) op_i x_k(i), 1 <= j(i), k(i) <= n, with the result left in some register (eq. (12)); Cm(f) is the length of a shortest such computation. Example (13): four steps leave the median <x1x2x3> in x3.', 5, 'register contents of (13) executed by ' + T + 'checks_text.py'),
   obs('formula', 'Backward principle: if f_l is the function computed by steps l..r, then f_l(x) = f_(l+1)(x with x_j replaced by x_j op x_k) (eq. (14)); the substituted truth tables follow from t by shifts and masks (eqs. (15)-(16), exercise 14), so the 5n(n-1) tables g(..., x_j op x_k, ...) of a function g with Cm(g) = r - 1 give the candidates of cost r (eq. (17)).', 6),
   obs('data', 'n = 4: all but 13 of the 222 classes have Cm = C; five have C = 5, Cm = 6 and eight have C = 6, Cm = 7, e.g. (x1 or x2) xor (x3 or x4) xor (x1 x2 x3 x4), of cost 6 by formula (18) but with no minimum-memory chain shorter than 7. All symmetric functions of 4 and 5 variables have Cm = C; no simple proof is known.', '6-7,10', RUN_T1 + ' (13 classes, split 5 + 8; formula (18) executed by ' + T + 'checks_text.py)'),
   ours('data', 'Independent tally (not printed): n = 4 minimum-memory costs Cm = 0..7 occur in 2, 2, 5, 20, 34, 70, 69, 20 classes and 10, 60, 456, 2474, 10624, 22840, 24080, 4992 functions; every 4-variable function is computable in minimum memory.', 6, RUN_T1),
   obs('theorem', 'Not every function can be evaluated in n registers: fewer than 2^118 of the 2^128 functions of 7 variables can (exercise 16; a non-affine minimum-memory function satisfies f(x) = f(x xor w) on a quarter of the inputs). Paterson (1977): n + 1 registers always suffice (exercise 17).', 30, 'answers 16-17 pp.39-40'),
   obs('data', 'n = 5 with steps x_j <- x_k op x_l allowed (answer 18): Cm = 0..14 for 2, 2, 5, 20, 93, 389, 1960, 10459, 47604, 135990, 198092, 123590, 21540, 472, 0 classes; 75908 classes (575963136 functions) cannot be evaluated in minimum memory at all, e.g. the 5-cycle function (x1x2) or (x2x3) or ... or (x5x1), which has C = 7.', 40, 'answer 18 p.40; not recomputed here'),
   obs('limitation', 'Open (exercise 24, [47]): does every symmetric function have Cm(f) = C(f)? Known only for n <= 5 (answer 24).', 30, 'answer 24 p.41'),
  ],
  relations=[rel('applied-to', 'boolean-chain', 6)], facets=[msc('68Q06', 'relatedMatch'), msc('06E30', 'relatedMatch')]),

 dict(id='top-down-bottom-up-chain-search', label='Exact minimum cost via top-down, bottom-up and special chains', aliases=['special chains', 'top-down construction', 'bottom-up construction'], type='technique',
  summary='Every optimum chain is top-down (last step joins two disjoint subchains), bottom-up (first step used only once, so f is g with x_j op x_k substituted) or special; enumerating the few special chains with all operator assignments settles C(f) exactly.',
  content=[
   obs('theorem', 'Every optimum chain satisfies (i) x(n+r) = x_j op x_k with no shared intermediate results (top-down: f = g op h, C(g) + C(h) = r - 1), or (ii) its first step is used only once later (bottom-up: f = g(x1, ..., x_j op x_k, ..., xn), C(g) = r - 1), or (iii) neither, even after renumbering ("special"). Pure top-down recursion gives L(f), pure bottom-up gives Cm(f). No special chains exist when r < n + 2 (exercise 19).', 7, 'answer 19 p.40'),
   obs('data', 'n = 4, r = 6: 25 essentially different special chains that cannot obviously be shortened; trying all 5^6 operator assignments on each (25 x 5^6 = 390625 trials) finds only one class not reachable in 6 steps by top-down-plus-bottom-up chains, typified by (<x1x2x3> or x4) xor (x1 x2 x3), computed in 6 steps by chain (19). Since every other class has L <= 7, this settles C for n = 4.', '7-8', 'recomputed by ' + T + 'mixed_n4.py: the mixed recursion exceeds the exact C for exactly one class (representative 01e9, C = 6 versus 7), the class of (19); chain (19) executed by ' + T + 'checks_text.py'),
   obs('data', 'Canalizing chains (no XOR, exercise 20): 5 further special chains at r = 6 and 653, 12387, 225660 potential chains at r = 7, 8, 9; the resulting costs Cc = 0..10 hold for 2, 1, 2, 7, 9, 24, 30, 61, 45, 37, 4 classes. Depth-5 classes: S24 and x1 xor S2(x2,x3,x4); cost-10 classes include S14 and S24.', '40-41', 'answer 20; ' + RUN_T1 + ': Cc counts for 0..6 equal (exact by enumeration without XOR) and the 44866 functions with Cc > 6 agree in total; Cc = 7..10 not recomputed separately'),
   obs('method', 'n = 5 (p.9): work with class representatives (generating each class by the method of exercise 7.2.1.2-20, a thousandfold speedup) and an enhanced bottom-up rule (f(x1 and x2, x1 or x2, x3, x4, x5) has cost <= r if C(f) = r - 2); after cost 10 only seven classes lacked chains of length <= 11; some 53 million special chains with r = 11, each tried with 5^11 = 48828125 operator settings, reached six of them, leaving 169ae443 as the unique class of cost 12.', 9),
  ],
  relations=[rel('applied-to', 'boolean-chain', 7), rel('requires', 'algorithm-7-1-2l', 7), rel('requires', 'minimum-memory-computation', 7)], facets=[msc('68Q06', 'relatedMatch'), msc('68R05', 'broadMatch')]),

 dict(id='theorem-7-1-2s', label='Theorem S (almost every Boolean function costs more than 2^n/n)', aliases=['Shannon counting bound', 'Riordan-Shannon bound'], type='theorem',
  summary='Counting permuted chains shows that the number c(n, r) of functions of cost <= r satisfies (r-1)! c(n, r) <= 2^(2r+1) (n+r-1)^(2r); with r = floor(2^n/n) almost all functions need more.',
  content=[
   obs('theorem', 'If c(n, r) functions of n variables have complexity <= r, then (r - 1)! c(n, r) <= 2^(2r+1) (n + r - 1)^(2r) (eq. (32)); hence the cost of almost every f exceeds 2^n/n.', 13),
   obs('proof', 'Pad to exactly r steps; for a chain whose intermediate steps are all used, the (r-1)! permutations fixing the inputs and the output relabel it into distinct permuted chains computing the same function (eqs. (33)-(34)), whose operands may now come in either order and from later steps; counting four operator choices and n+r-1 choices for each operand bounds the number of such normal chains by 4^r (n+r-1)^(2r) (p.14). The permutation technique is J. E. Savage\'s (The Complexity of Computing, 1976, Theorem 3.4.1; answer 45).', '13-14', 'answer 45 pp.46-47'),
   obs('data', 'Exercise 48: the least r with (r-1)! 2^(2^n) <= 2^(2r+1) (n+r-1)^(2r) is r(n) = 1, 1, 2, 3, 5, 9, 16, 29, 54, 99, 184, 343, 639, 1196, 2246, 4229 for n = 1..16, a crude lower bound on C(n) for small n; by bootstrapping, r(n) = (2^n/n)(1 + (lg n - 2 - 1/ln 2)/n + O(log n/n^2)).', 47, 'answer 48 p.47 (read on a page render); r(1..16) recomputed by ' + T + 'checks_text.py'),
   obs('data', 'Answer 46: the fraction alpha(n) of functions with C(f) <= 2^n/n is at most (n/(4e))^(-2^n/n + O(n/log n)); from (32), alpha(11) < 7.6 x 10^7, alpha(12) < 4.2 x 10^-6, alpha(13) < 1.2 x 10^-38. The n = 11 value exceeds 1, so (32) first says something at n = 12.', 47, 'answer 46 p.47 (page render); the three bounds recomputed from (32) with r = floor(2^n/n) by ' + T + 'checks_text.py (7.57e7, 4.16e-6, 1.19e-38)'),
   obs('theorem', 'Formulas (exercise 49): almost all f have L(f) > 2^n/lg n - 2^(n+2)/(lg n)^2 (Riordan and Shannon 1942 for series-parallel networks; Krichevsky; Lupanov gave the matching upper bound).', 33, 'answer 49 p.47'),
  ],
  relations=[rel('analyses', 'boolean-chain', 13)], facets=[msc('68Q17', 'broadMatch'), msc('68Q06', 'relatedMatch')]),

 dict(id='theorem-7-1-2l', label='Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)', aliases=['Lupanov representation', 'Shannon-Lupanov method'], type='theorem',
  summary='The most expensive n-variable functions cost (2^n/n)(1 + Theta(lg n/n)): Theorem S gives the lower bound, and Lupanov\'s split of the truth table into a 2^k x 2^(n-k) array with l groups of rows gives the upper bound.',
  content=[
   obs('theorem', 'With C(n) the cost of the hardest n-variable functions: C(n) >= (2^n/n)(1 + lg n/n + O(1/n)) (eq. (39)) and C(n) <= (2^n/n)(1 + 3 lg n/n + O(1/n)) (eq. (40)).', 15, 'proof p.16: (39) from Theorem S (exercise 48); (40) with k = floor(2 lg n), l = ceil(2^k/(n - 3 lg n)) (exercise 53)'),
   obs('construction', 'Lupanov: view the truth table as a 2^k x 2^(n-k) array; split the rows into l groups of m_i rows; for group i and each nonzero column type t let g_it be the OR of the minterms of x1..xk for rows where t has a 1 and h_it the OR of the minterms of x(k+1)..xn for columns of type t; then f is the OR of all g_it AND h_it (eq. (37) for the 6-bit prime detector (35)-(36)). Cost at most t(k) + t(n-k) + (l-1) + sum_i ((2^m_i - m_i - 1) + 2^(n-k) + (2^m_i - 2)) (eq. (38)).', '14-15', '4 x 16 prime array (36) recomputed by ' + T + 'checks_text.py'),
   obs('data', 'Best (k, l) for the bound (38) when n = 5..16: (2,2) 39, (2,2) 67, (2,1) 109, (3,2) 175, (3,2) 279, (4,4) 471, (4,4) 803, (4,3) 1329, (5,6) 2355, (5,5) 4045, (5,5) 7141, (5,4) 12431 (answer 52; the Volume 4 Fascicle 0 errata amend the last line of answer 52).', 46, 'answer 52 p.46; sources/knuth/errata/err4f0.textxt line 821 (4f0.190, dated 10.07.05) amends it in the printed fascicle; not recomputed'),
   obs('example', 'Six-bit prime detector (35): DNF and CNF of minimum length cost 53 and 43, (37) optimized costs 30, the row split on x5x6 (exercise 51) costs 17, and the 5-variable catalogue suggests a 14-step chain (answer 55). A later Volume 4A erratum (4a.571, dated 25.03.22) changes a cost in line 2 of answer 55 from 29 to 28; how that maps onto this draft\'s figures is not established.', 47, 'answers 50-55 pp.46-48; sources/knuth/errata/err4a.textxt (4a.571, answer 55)'),
  ],
  relations=[rel('analyses', 'boolean-chain', 15), rel('requires', 'theorem-7-1-2s', 16), rel('requires', 'binary-decoder', 15)], facets=[msc('68Q06', 'broadMatch'), msc('68Q17', 'relatedMatch')]),

 dict(id='full-adder', label='Full adder, half adder and sideways addition chains', aliases=['binary addition circuit', 'sideways adder', 'carry bits'], type='mathematical-object',
  summary='The two-bit sum of three bits costs 5 jointly (versus 4 + 2 separately); chained full adders add n-bit numbers in 5n - 3 steps, which Red\'kin proved optimal, and a tree of full adders computes the sideways sum of n bits in s(n) < 5n steps.',
  content=[
   obs('definition', 'Multiple outputs: C(f1...fm) is the least length of one chain containing every nontrivial f_j or its complement; C(f1...fm) <= C(f1) + ... + C(fm) (p.11).', 11),
   obs('example', 'Full adder (z1 z0)_2 = x1 + x2 + x3: z1 = <x1x2x3>, z0 = x1 xor x2 xor x3, individual costs 4 and 2, joint cost 5 by chain (23) (exhaustive search shows > 4). Half adder (x3 = 0): z1 = x1 and x2, z0 = x1 xor x2, cost 2; a full adder costs more than two half adders. A full adder fits in three registers with five minimum-memory steps (exercise 27).', 11, 'chain (23) executed by ' + T + 'checks_text.py; answer 27 p.41'),
   obs('theorem', 'Adding two n-bit numbers with carries c(j+1) = <x_j y_j c_j>, z_j = x_j xor y_j xor c_j (eq. (26)) costs 5n - 3 (a half adder then n - 1 full adders), and Red\'kin [Problemy Kibernetiki 38 (1981)] proved 5n - 3 necessary; the depth 2n - 1 is too large for parallel use, hence O(log n)-depth adders (exercises 41-44: conditional-sum, Ladner-Fischer prefix and finite-state transduction).', '11-12'),
   obs('formula', 'Sideways addition of n bits by full adders, recursively on the bits of weight 2: s(n) = 5 floor(n/2) - 3[n even] + s(floor(n/2)), s(0) = 0 (eq. (28)); s(1..20) = 0, 2, 5, 9, 12, 17, 20, 26, 29, 34, 37, 44, 47, 52, 55, 63, 66, 71, 74, 81 and s(n) < 5n. For n = 5 it computes S45, S23 and S135 together in 12 steps (29). Any symmetric function of 15 variables costs <= s(15) + 7 = 62; every symmetric f has C(f) <= 5n + O(n/log n) (exercise 31).', 12, 'recurrence and table recomputed by ' + T + 'checks_text.py'),
  ],
  relations=[rel('applied-to', 'sideways-addition', 12), rel('exemplifies', 'boolean-chain', 11)],
  facets=[msc('94C11', 'relatedMatch'), msc('68Q06', 'relatedMatch')] + wd('Adder (electronics)', 'Q376953', 'binary adder', 'closeMatch')),

 dict(id='binary-decoder', label='n-to-2^n binary decoder (all minterms)', aliases=['minterm generator', 'decoder'], type='mathematical-object',
  summary='Computes all 2^n minterms of n variables by divide and conquer, t(n) = 2^n + t(ceil(n/2)) + t(floor(n/2)) = 2^n + O(2^(n/2)) gates, about one per minterm; it yields the multiplexer in 3n + O(sqrt n) steps.',
  content=[
   obs('formula', 't(0) = t(1) = 0, t(n) = 2^n + t(ceil(n/2)) + t(floor(n/2)) for n >= 2 (eq. (30)); t(n) = 2^n + O(2^(n/2)) (exercise 32). All n + 1 symmetric functions S_k follow as the first n + 1 minterms of the sideways-sum bits (p.13).', 13, '(t(n) - 2^n)/2^(n/2) tabulated for n = 10..40 by ' + T + 'checks_text.py (3.0, 2.19, 2.03, 2.00)'),
   obs('construction', 'Multiplexer M_m = OR over k of (d_k AND y_k) with d_k the decoder outputs (eq. (31)), costing 2^m + (2^m - 1) + t(m) = 3n + O(sqrt n); Paterson and Klein (exercise 39) reach C(M_m) <= 2n + O(sqrt n) with depth m + O(log m).', 13),
  ],
  relations=[rel('applied-to', 'multiplexer-function', 13)],
  facets=[msc('94C11', 'relatedMatch')] + wd('Binary decoder', 'Q745243', 'decoder', 'closeMatch')),

 dict(id='partial-boolean-function', label="Partial Boolean function (don't-cares)", aliases=["don't-care", 'incompletely specified function'], type='mathematical-object',
  summary="A truth table with asterisks where the output does not matter; its cost is the least cost over all completions. For n = 4 the full table of costs by number of don't-cares (Table 3) shows large but bounded savings.",
  content=[
   obs('data', "Table 3: numbers of 4-variable truth tables with d don't-cares and cost c, d = 0..16, c = 0..7; e.g. d = 3 has C(16,3) 2^13 = 4587520 tables, 69% of cost <= 4 against 21% without don't-cares; every table with >= 14 don't-cares costs 0 (a constant or a variable or its complement, exercise 56).", '18-19', 'all 17 rows recomputed by ' + INV + "/tools/table3.c from the exact costs (equal entry for entry)"),
   obs('theorem', "Sholomov (1969): a random partial function with 2^n c cares has cost about 2^n c/n: almost all exceed it (exercise 62) and all are at most (2^n c/n)(1 + O(n^-1 log n)) (exercise 63, using Nechiporuk's covering lemma, with Stein's random bound). So 30% don't-cares save only about 30%.", 33, "answers 62-63 p.49"),
   obs('example', "Seven-segment display restricted to decimal inputs (44): separate costs fall from 37 to 21 and one 13-step chain (45) computes all seven (the digits shown for inputs 10-15 are those of answer 57, whose last line the Fascicle 0 errata replace).", 18, 'answer 57 p.48 truth tables of x5..x17 recomputed by ' + T + 'checks_text.py; sources/knuth/errata/err4f0.textxt line 828 (4f0.191, 09.08.17)'),
  ],
  relations=[rel('generalises', 'boolean-chain', 17)],
  facets=[msc('06E30', 'relatedMatch'), msc('94C11', 'relatedMatch')] + wd("Don't-care term", 'Q849185', "don't-care term", 'closeMatch')),

 dict(id='functional-decomposition', label='Functional (Ashenhurst-Curtis) decomposition', aliases=['disjoint decomposition', 'Shen-McKellar-Weiner test'], type='technique',
  summary='Writing f(x) = g(y, h(z)) for a partition (Y, Z) of the variables; it exists iff the 2^|Y| x 2^|Z| truth-table array has at most two distinct columns, and random probes yielding Horn-clause implications find candidate partitions in about O(n^2) steps.',
  content=[
   obs('theorem', 'Ashenhurst (1952; Annals Comp. Lab. Harvard 29 (1957)): f = g(x1..xk, h(x(k+1)..xn)) iff the columns of the 2^k x 2^(n-k) array have at most two distinct values; once a nontrivial decomposition is found f may be reduced at once. Curtis (JACM 1961): f = g(y, h1(z), ..., hr(z)) iff at most 2^r distinct columns.', '21,24'),
   obs('method', 'Shen, McKellar and Weiner (IEEE Trans. C-20, 1971): for x_i, x_j in Z and x_m in Y, evaluate f at x xor delta_l for the 8 settings of (i, j, m) (eq. (58)); bad pairs (three or more distinct column values) prove the implication x_i, x_j in Z => x_m in Z (eq. (59)). Only 88 of 256 patterns are good, so a random f shows bad pairs after about 1.5 probes; the implications are Horn clauses (exercise 74).', 22),
   obs('example', 'The 9-variable pi function is indecomposable (170 of 252 cases decided at once); (det X) mod 2 for a 3 x 3 Boolean matrix gives 198 implications (60), with 8 distinct columns when Z = {x4..x9}, i.e. cofactor expansion; [per X > 0] gives 180; the comparison (x1x2x3x4)_2 >= (x5x6x7x8)_2 + x9 has three decompositions.', '22-24'),
   obs('construction', "Partial functions: a decomposition exists iff the incompatibility graph of the columns is bipartite (Hight 1973; Boros, Gurvich, Hammer, Ibaraki, Kogan 1995), or (2^r-)colorable for Curtis's form; Ashenhurst's theorem no longer applies, so all decompositions must be explored.", 24),
  ],
  relations=[rel('applied-to', 'boolean-chain', 21)],
  facets=[msc('94C11', 'relatedMatch'), msc('06E30', 'relatedMatch')] + wd('Functional decomposition', 'Q5215396', 'functional decomposition', 'relatedMatch')),

 dict(id='boolean-complexity-lower-bounds', label='Lower bounds on combinational complexity', aliases=['circuit lower bounds', 'Stockmeyer-Meyer bound', 'gate elimination'], type='theorem',
  summary='No explicit single-output family is known to need more than 3n + O(1) gates (Blum 1984), although almost all functions need 2^n/n; Red\'kin\'s restriction method gives linear bounds, Stockmeyer and Meyer an astronomically large bound for a non-explicit logic function, and Razborov superpolynomial bounds for monotone chains.',
  content=[
   obs('limitation', 'No explicit family (truth table computable in 2^(cn) time) is known with combinational complexity above 3n + O(1) [N. Blum, Theor. Comp. Sci. 28 (1984)]; no bound as strong as n log log log n is proved.', 26),
   obs('method', "Red'kin (1970): fix x_n to 0 or 1 in an optimum chain; the reduced chains for the two subfunctions lose every gate fed by x_n, and a canalizing gate (operator other than XOR and its complement) becomes constant for one setting, so lower bounds on subfunctions lift (exercises 77-81).", '26-27'),
   obs('theorem', 'Stockmeyer and Meyer (JACM 49 (2002)): a function deciding the true sentences of weak monadic second-order logic with one successor (WS1S), encoded in 6n bits with a 63-character alphabet, has C(f) > 2^(r-5) whenever n >= 460 + 0.302r + 5.08 ln r and r > 36 (eq. (71)); for n = 621, C(f) > 2^426 > 10^128.', 28),
   obs('theorem', 'Razborov (1985): AND-OR chains deciding whether a 0-1 permanent is nonzero (bipartite matching) need n^Omega(log n) steps, although matching is solvable in O(n^2.5) with negation allowed.', 29),
  ],
  relations=[rel('analyses', 'boolean-chain', 26)], facets=[msc('68Q17', 'closeMatch'), msc('68Q06', 'relatedMatch')]),

 dict(id='tic-tac-toe-boolean-player', label='Tic-tac-toe as a Boolean chain', aliases=['noughts and crosses automaton'], type='puzzle',
  summary='A chain of 18 inputs (X and O lamps for 9 cells) and 9 outputs choosing a move, built from win/block/fork/defend/legal-move predicates with a priority order; the naive rule set costs 396 gates but blunders, a corrected player needs 445.',
  content=[
   obs('construction', 'm_j = not x_j and not o_j; w_j, b_j: m_j and some line through j holds two Xs (resp. Os); f_j, d_j: m_j and S2 of the lines through j holding one X (O) and a blank (eqs. (47)-(52)); moves ranked w > b > f > d > m with cell order 5, 1, 3, 9, 7, 2, 6, 8, 4 (eqs. (53)-(55)); with (56) the design costs 396 gates. Only 4520 legal inputs exist, so the 2^18-entry truth tables are 98.3% don\'t-cares.', '19-21'),
   obs('limitation', 'This strategy loses in game (57) and misses a win after another opening; exercise 65 gives a fully correct player with 445 gates; exercise 67 asks for all good moves, the author\'s best effort using 1734 gates.', '21,34', 'answer 67 p.51'),
   obs('history', 'Based on a Bell Labs machine by W. Keister (c. 1940) exhibited in Chicago in the early 1950s, which, allowed two winning moves, took both; Babbage had met the same difficulty (epigraph, p.20).', 19),
  ],
  relations=[rel('exemplifies', 'partial-boolean-function', 19), rel('exemplifies', 'boolean-chain', 19)],
  facets=[msc('91A46', 'relatedMatch'), msc('94C11', 'relatedMatch')] + wd('Tic-tac-toe', 'Q210339', 'tic-tac-toe', 'relatedMatch')),

 dict(id='cost-seven-s-box', label='4 x 4-bit S-boxes whose coordinates all have cost 7', aliases=['maximally difficult S-box'], type='mathematical-object',
  summary='Permutations of {0,1}^4 whose four coordinate functions each have the maximum 4-variable cost 7 (exercise 58); every balanced cost-7 function lies in one of three classes. Our exact count of such S-boxes up to equivalence does not reproduce the printed 9656.',
  content=[
   obs('data', 'The balanced cost-7 functions (eight 1s) are equivalent to 0779, 169b or 179a; combining them yields 9656 solutions distinct under permutation and/or complementation of {x1, x2, x3, x4} and of {f1, f2, f3, f4} (answer 58).', 48, 'answer 58 p.48; the three classes recomputed by ' + T + 'sbox58.c (480 normalized functions, 960 in all, in exactly those three classes)'),
   ours('data', 'Not reproduced: an exact enumeration finds 890880 sets of four normalized balanced cost-7 coordinates forming a bijection (342097920 ordered S-boxes, about 1.6% of 16!), which fall into 2338 classes under permutation and complementation of inputs and of outputs (confirmed by Burnside\'s lemma). Restricting the input group gives 37130 (permutations only) or 55680 (complementations only); none equals 9656. The cause is unknown: the intended equivalence or counting may differ from our reading.', 48, T + 'sbox58.c run in ' + INV + '/data/reproduction-run.txt; no errata entry for answer 58 found in err4f0.textxt or err4a.textxt'),
   obs('example', 'S-box (0,6,5,b,3,9,f,e,c,4,7,8,d,2,a,1) has coordinates 179a, 63e8, 5b26, 3e29, all of cost 7 (exercise 59).', 33, 'recomputed by ' + T + 'checks_text.py'),
  ],
  relations=[rel('exemplifies', 'boolean-chain', 33), rel('exemplifies', 'footprint-heuristic', 49)],
  facets=[msc('94A60', 'relatedMatch'), msc('06E30', 'relatedMatch')] + wd('S-box', 'Q748364', 'substitution box', 'narrowMatch')),
]


def q(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def inline(d):
    return '{ ' + ', '.join('%s = %s' % (k, q(v)) for k, v in d.items()) + ' }'


def main():
    root = sys.argv[1]
    for c in CONCEPTS:
        out = ['id = %s' % q(c['id']), 'label = %s' % q(c['label']),
               'aliases = [%s]' % ', '.join(q(a) for a in c['aliases']), 'type = %s' % q(c['type']),
               'summary = """%s"""' % c['summary'], 'defined_in = ["pf0c:7.1.2"]', 'occurs_in = []', 'content = [']
        out.append(',\n'.join('  ' + inline(x) for x in c['content']))
        out.append(']')
        out.append('relations = [')
        out.append(',\n'.join('  ' + inline(x) for x in c['relations']))
        out.append(']')
        out.append('facets = [')
        out.append(',\n'.join('  ' + inline(x) for x in c['facets']))
        out.append(']')
        out.append('merged_into = ""')
        path = os.path.join(root, 'inventory/concepts/%s.toml' % c['id'])
        assert not os.path.exists(path) or open(path).read().find('pf0c:7.1.2') >= 0, path
        open(path, 'w').write('\n'.join(out) + '\n')
    print(len(CONCEPTS), 'concepts written')


if __name__ == '__main__':
    main()
