"""Concept records condensed from Section 7.1.3 as printed in pre-fascicle 1a (2008, rev. 6).

Every summary is our own condensation: definition, contract or statement, mechanism, invariant,
cost and assumptions as the draft gives them, with page and equation locators of the draft
(pf1a p.N, eq. (k), exercise/answer n). Formulas are restated as mathematical facts in our
notation: & | ^(xor) ~(complement) << >> ; rho = ruler function, lambda = binary logarithm,
nu = sideways sum; mu_k = magic masks. Relations: rel, target, standing, evidence.
Facets: scheme, code, match (SKOS), label as read in the pinned authority file.
"""

SRC = "sources/registry.tsv:fasc1a.ps.gz"


def E(where):
    return f"pf1a {where} ({SRC})"


def R(rel, to, where, standing="observed"):
    return (rel, to, standing, E(where) if not where.startswith("judgement") else where)


def M(code, match):
    return ("msc2020", code, match)


def A(code, match):
    return ("acm-ccs-2012", code, match)


def O(code, match):
    return ("oeis", code, match)


U = "pf1a:7.1.3"
CONCEPTS = []


def C(id, label, type, summary, rels=(), facets=(), aliases=(), occurs=()):
    CONCEPTS.append(dict(id=id, label=label, type=type, summary=summary.strip(), relations=list(rels),
                         facets=list(facets), aliases=list(aliases), defined_in=[U], occurs_in=list(occurs)))


# ---------------------------------------------------------------- foundations (pp.1-5)

C("bitwise-boolean-operations", "Bitwise Boolean operations on integers", "mathematical-object", """
AND, OR and XOR of integers defined position by position: z = x & y iff z_k = x_k AND y_k for every k >= 0, likewise | and ^ (pf1a p.2, eqs. (1)-(3)); x AND/OR as min/max are kept for later. Negative integers are infinite-precision two's complement (-5 = (...1111011)_2), so the operators are total on all 2-adic integers.
Algebra (p.3, eqs. (4)-(14)): every identity of Boolean values from Section 7.1.1 holds bit by bit: commutative, associative, & and | distribute over each other and & over ^, absorption, (x & y) ^ (x | y) = x ^ y, identities with 0 and with -1 = (...111)_2 (which replaces the 1 of 7.1.1), complement ~x with x & ~x = 0, x | ~x = -1, De Morgan.
Containment (eq. (15)): x is contained in y iff x & y = x iff x | y = y iff x & ~y = 0 (subset order on bit sets).
Bridges to arithmetic (eqs. (16)-(18)): -x = ~x + 1; -x = ~(x - 1); ~(x - y) = ~x + y, so subtraction reduces to complement and addition. Shifts (eqs. (19)-(21)): x << k = floor(2^k x), x >> k = floor(2^-k x) for any integer k, and a negative shift reverses direction; shifts distribute over &, |, ^.
Every relation among Boolean values transfers to whole words because it holds in every bit position (p.3), so one instruction performs a Boolean operation on all bit positions at once.""",
  [R("requires", "two-adic-integers", "p.2 (operators defined on 2-adic numbers)")],
  [M("06E30", "relatedMatch"), M("68W01", "broadMatch"),
   A("10010147.10010148.10010149.10010160", "relatedMatch")],
  aliases=["bitwise and/or/xor", "bitwise operations"])

C("two-adic-integers", "2-adic integers (as the domain of bitwise arithmetic)", "mathematical-object", """
Infinite binary strings (...x2 x1 x0)_2 with carries propagating leftward forever; Section 7.1.3 treats every integer, and every bitwise operation, in this setting (pf1a p.2; Section 4.1 exercise 31 for the theory). Negative means infinitely many leading 1s; fractions with odd denominators exist, e.g. the magic masks mu_k = -1/(2^(2^k)+1) (p.9, eq. (47)).
A method is called 2-adic when it is correct for every precision, including infinite (x & -x extracts 2^(rho x) for any nonzero 2-adic x), in contrast with broadword methods whose cost or correctness depends on a word width n (p.21).
Exercise 4 (p.52) studies complement, negation, successor and predecessor as maps of infinite-precision integers.""",
  [],
  [M("11E95", "relatedMatch"), M("11D88", "relatedMatch")],
  aliases=["infinite-precision two's complement", "2-adic method"])

C("nim-sum", "Nim sum (bitwise exclusive or)", "mathematical-object", """
x ^ y, the bitwise XOR of nonnegative integers, called the nim sum because of its role in the game of Nim (pf1a p.2). A Nim position with piles a1..ak is lost for the player to move iff a1 ^ ... ^ ak = 0 (exercise 9, answer citing Bouton 1901-02). Grundy-value rule (exercise 8, Sprague 1936 / Grundy 1939): if x = mex S and y = mex T then x ^ y = mex((S ^ y) U (x ^ T)), so two piles of sizes x and y play like one pile of size x ^ y.
Algebra: associative, commutative, x ^ x = 0, x ^ 0 = x; the additive group of Conway's field (exercise 10).""",
  [R("specialises", "bitwise-boolean-operations", "p.2 (x ^ y is called the nim sum)"),
   R("applied-to", "nim", "exercise 9 p.52; answer 9 p.71"),
   R("requires", "minimal-excludant", "exercise 8 p.52")],
  [O("A003987", "exactMatch"), M("91A46", "relatedMatch")],
  aliases=["xor", "exclusive or", "x ^ y"])

C("packing-and-unpacking", "Packing and unpacking of fields ('fractional precision')", "technique", """
Store several small integers in one word (Lehmer's 'fractional precision'): a date (y, m, d) as x = ((y << 4) + m) << 5) + d, so packed dates compare in chronological order as plain integers, and unpack with d = x mod 32, m = (x >> 5) mod 16, y = x >> 9 (pf1a p.4, eqs. (22)-(23)).
Key law (eq. (24)): x mod 2^n = x & (2^n - 1) for n >= 0, so the 'mod' needs no division.
Ultimate density: 1-bit items. Odd primes < 1024 fit in eight 64-bit words P0..P7 (big-endian) or Q0..Q7 (little-endian, Qj = Pj reversed); 2k+1 is prime iff the leading bit of P_floor(k/64) << (k & 63) is 1 (eq. (25), 5 MMIX instructions (26)), or the trailing bit of Q_floor(k/64) >> (k & 63) (eq. (27)) (p.5).
Payoff: less memory, faster moves and copies, better cache behaviour.""",
  [R("requires", "bitwise-boolean-operations", "p.4 eq. (24)"),
   R("requires", "endianness", "p.5-6 (P versus Q tables)")],
  [M("68P05", "relatedMatch"), M("68P20", "relatedMatch")],
  aliases=["fractional precision", "bit packing", "bit fields"])

C("endianness", "Big-endian and little-endian conventions", "notation", """
Packing order: big-endian puts the first item in the most significant position, little-endian in the least (pf1a p.6). Tables 1 and 2 (pp.6-7) lay out a 32-byte memory as octabytes, tetrabytes, wydes and bytes under each view (top-down from bit 0 at top left versus bottom-up from bit 0 at bottom right).
Mathematical consequence: the little-endian prime table (Q7...Q0)_(2^64) equals sum_{k<512} 2^k [2k+1 is prime] = sum_{k>=0} 2^k [2k+1 prime] mod 2^512 (eqs. (29)-(31)); the big-endian one, and the mixed reading (Q0...Q7), have no comparably nice formula (exercise 25).
MMIX is big-endian: storing #0123456789abcdef and loading byte 1 gives #23, where a little-endian machine gives #cd (p.7). Little-endian is preferable for locating the rightmost zero byte (p.20). Arithmetic carries flow leftward, which is why rightmost-bit tricks have no leftmost duals (p.8).""",
  [R("applied-to", "packing-and-unpacking", "pp.5-7 eqs. (25)-(31)")],
  [M("68M07", "relatedMatch")],
  aliases=["byte order", "big-endian", "little-endian"])

# ---------------------------------------------------------------- rightmost / leftmost / counting (pp.8-12)

C("rightmost-bit-operations", "Rightmost-bit operations (x & (x-1), x & -x and relatives)", "technique", """
Write a nonzero 2-adic x as (alpha 0 1^a 1 0^b)_2: arbitrary alpha, then 0, then a+1 ones, then b zeros (exception: x = 2^b, a = -1) (pf1a p.8, eq. (32)). Then ~x = (~alpha 1 0^a 0 1^b), x-1 = (alpha 0 1^a 0 1^b), -x = (~alpha 1 0^a 1 0^b) (eqs. (33)-(35)). Two operations give (eqs. (36)-(42)):
x & (x-1) removes the rightmost 1 (Wegner 1960); x & -x extracts it (= 2^(rho x)); x | -x smears it left; x ^ -x removes it and smears left; x | (x-1) smears it right; x ^ (x-1) extracts and smears right; ~x & (x-1) extracts, removes and smears right (= 2^(rho x) - 1).
Four operations: ((x | (x-1)) + 1) & x removes the rightmost run of 1s (eq. (43), Gladwin 1971).
At x = 0 five of the two-operation formulas give 0 and three give -1. All are 2-adic: valid at any width. They underlie the ruler function, Gosper's hack, sideways-heap navigation, sparse popcount and submask enumeration.""",
  [R("requires", "bitwise-boolean-operations", "p.8 eqs. (33)-(35)"),
   R("applied-to", "ruler-function", "p.8-9 (x & -x then identify the bit)")],
  [O("A006519", "relatedMatch"), M("68W01", "broadMatch")],
  aliases=["lowest set bit", "x & -x"])

C("ruler-function", "Ruler function rho x", "mathematical-object", """
rho x = number of trailing zeros = largest k with 2^k dividing x (x != 0); rho 0 = infinity (pf1a p.8). Recurrence rho(2x+1) = 0, rho(2x) = rho(x) + 1 (eq. (44)); rho(x - y) = rho(x ^ y) (eq. (45)); with sideways addition rho x = 1 + nu(x-1) - nu x, hence sum_{1<=k<=n} rho k = n - nu n (p.11, eq. (61)). Dual of lambda (leftmost 1). For a bit set X, rho gives min X.
Computation (p.9-10): (a) MMIX two instructions SUBU t,x,1; SADD rho,t,x (Dallos; popcount of ~x & (x-1)) (eq. (46)); (b) with y = x & -x, binary search with magic masks: rho x = [y & mu0 = 0] + 2[y & mu1 = 0] + 4[y & mu2 = 0] + ... (eq. (49)), 2^d-bit version in d conditional sets, MMIX (50) or a short table finish (51); (c) de Bruijn multiplication: decode[((a*y) mod 2^64) >> 58] with a 64-bit de Bruijn-cycle constant a (e.g. Martin's #03f79d71b4ca8b09) and a 64-byte decode table (eqs. (52)-(53); Lauter 1997, Leiserson-Prokop-Randall, Seal 1994). Anomaly at x = 0 needs correction (exercise 30). Also via Lynch's lambda test and broadword methods.
Lower bounds: more than lg d nonshift steps in an n-bit broadword chain when n = d 2^d (Theorem R); at least lg lg n - e steps on a basic RAM with memory n^(1-2^-e) (Theorem R').""",
  [R("requires", "magic-masks", "p.9 eq. (49)"),
   R("requires", "de-bruijn-cycle", "p.10 eq. (52) (exercise 2.3.4.2-23)"),
   R("requires", "rightmost-bit-operations", "p.9 eq. (37)")],
  [O("A007814", "exactMatch"), O("A001511", "closeMatch"), M("11A63", "relatedMatch")],
  aliases=["rho", "trailing zero count", "2-adic valuation", "binary valuation", "ctz"])

C("magic-masks", "Magic masks mu_k", "mathematical-object", """
The 2-adic constants mu_k = -1/(2^(2^k) + 1): mu0 = (...010101)_2 = -1/3, mu1 = (...00110011)_2 = -1/5, mu2 = (...0000111100001111)_2 = -1/17, i.e. alternating blocks of 2^k zeros and 2^k ones starting with ones at the right (pf1a p.9, eq. (47)); (2^(2^k)+1) mu_k = -1 explains the period. On a 2^d-bit machine use mu_{d,k} = (2^(2^d) - 1)/(2^(2^k) + 1) for 0 <= k < d (eq. (48)); for 64 bits #5555..., #3333..., #0f0f..., #00ff..., #0000ffff..., #00000000ffffffff.
They are the truth tables of the projection functions x_{d-k} (7.1.2-(7)); for x = 2^j, [x & mu_k = 0] equals bit k of j (eq. (49)); mu_k zip mu_k = mu_{k+1} (p.16, eq. (77)).
Operative role: the shared constants of every divide-and-conquer bit method in the section: rho (49)-(50), sideways addition (62), bit reversal (65), unshuffling (p.16), Brodal's lambda (Algorithm B), negaFibonacci successor (149).""",
  [R("requires", "two-adic-integers", "p.9 eq. (47)"),
   R("applied-to", "ruler-function", "p.9 eq. (49)"),
   R("applied-to", "sideways-addition", "p.11 eq. (62)"),
   R("applied-to", "bit-reversal", "p.12 eq. (65)")],
  [M("06E30", "relatedMatch")],
  aliases=["mu_k", "mu_{d,k}"])

C("binary-logarithm-function", "Binary logarithm lambda x = floor(lg x)", "mathematical-object", """
lambda x = floor(lg x), the position of the leftmost 1, defined for positive integers (pf1a p.10; 4.6.3-(6)). Recurrence lambda 1 = 0, lambda(2x) = lambda(2x+1) = lambda(x) + 1 (eq. (54)). For a bit set X it gives max X.
Computation: float and extract the exponent (MMIX FLOTU, SUB, SR; 6 cycles; eq. (55)); binary reduction on a 2^d-bit word: lambda += 2^k and x >>= 2^k whenever x >> 2^k != 0, k = d-1 down to 0, finishing with a 256-entry table (eq. (56)); isolate the leftmost 1 by smearing right y |= y >> 2^k (0 <= k < d) then y ^ (y >> 1) (eq. (57), Warren). Lynch's test (2006): for unsigned x, y, lambda x = lambda y iff x ^ y <= x & y (eq. (58)). Broadword: Fredman-Willard O(1) with multiplications (eq. (95)); Brodal's multiplication-free O(log log n) Algorithm B, based on lambda x = [lambda x = lambda(x & ~mu0)] + 2[lambda x = lambda(x & ~mu1)] + ... (eq. (96)); Algorithm K (answer 110) computes 1 << lambda x in O(log log n) constant-shift steps.
Lower bound: more than lg d nonshift steps when n = d 2^d > 2 (Corollary L). No two-operation analogue of x & -x exists for the leftmost 1 (p.11).""",
  [R("requires", "magic-masks", "p.22 eq. (96)"),
   R("variant-of", "ruler-function", "judgement: dual function (leftmost versus rightmost 1), p.10", "provisional")],
  [O("A000523", "exactMatch"), O("A053644", "relatedMatch"), M("11A63", "relatedMatch")],
  aliases=["lambda", "floor lg", "most significant bit position", "clz complement"])

C("sideways-addition", "Sideways addition nu x (population count)", "mathematical-object", """
nu x = x_{n-1} + ... + x_1 + x_0, the number of 1 bits; for a bit set X it is |X| (pf1a p.11, eq. (59); 4.6.3-(7)). Recurrence nu 0 = 0, nu(2x) = nu x, nu(2x+1) = nu x + 1 (eq. (60)); rho x = 1 + nu(x-1) - nu x (eq. (61)).
Gillies-Miller method (Wilkes, Wheeler and Gill 1957, for EDSAC; Muller on ILLIAC I 1954), 64-bit form (eq. (62)): y = x - ((x >> 1) & mu0) (2-bit counts); y = (y & mu1) + ((y >> 2) & mu1) (4-bit counts); y = (y + (y >> 4)) & mu2 (byte counts); nu = ((a*y) mod 2^64) >> 56 with a = (11111111)_256: the multiplication adds the eight bytes, which cannot overflow 8 bits. Divide and conquer in O(log n) steps.
Sparse x: Wegner's loop nu += 1, y = y & (y-1) until y = 0 (eq. (63)), cost proportional to nu x; dense x: y = y | (y+1) counts zeros. Hardware: Ferranti Mark II/Mercury sideways-add instruction (p.2), MMIX SADD.
Open (exercise 129, [M46], no answer printed): does sideways addition need Omega(log n) broadword steps? Parity nu x mod 2 and majority [nu x > n/2] are open analogues (p.27; exercises 126-128).""",
  [R("requires", "magic-masks", "p.11 eq. (62)"),
   R("requires", "rightmost-bit-operations", "p.12 eq. (63)")],
  [O("A000120", "exactMatch"), M("68W01", "broadMatch")],
  aliases=["nu", "popcount", "population count", "Hamming weight", "sideways sum"])

# ---------------------------------------------------------------- reversal, swapping, permutation (pp.12-18)

C("bit-reversal", "Bit reversal x^R", "technique", """
x^R is the left-right mirror image of a fixed-width word (pf1a p.12). Divide and conquer, since (xy)^R = y^R x^R: swap adjacent bits, then 2-bit 'nyps', nybbles, bytes, ... halves; each stage is (x >> 2^k) & mu_k together with (x & mu_k) << 2^k, then OR; six stages for 64 bits (eq. (64)-(65); Strachey 1961 foresaw it, Baumgart 1973 ternary variant (exercise 49), mature form Warren 2002).
Fewer operations with delta-swaps: one 1-swap, then delta-swaps at distances 4, 8, 20 with special masks, then a 34/30 rotation (eq. (70)), saving two of the bitwise operations of (65).
MMIX: two MOR instructions with the constant #0102040810204080 reverse the bytes, then the bits within bytes (eq. (66)). With multiplication: Schroeppel's HAKMEM 167 computes g-bit reversal for n = g^2 with two multiplications (eq. (104)).
Lower bounds: at least floor((1/3) lg g) nonshift steps in an n-bit broadword chain (Theorem P), similarly on a basic RAM (Theorem P'). Hence Omega(log n) for general bit permutation.""",
  [R("requires", "magic-masks", "p.12 eq. (65)"),
   R("implements", "delta-swap", "p.13 eq. (70)"),
   R("specialises", "bit-permutation-by-delta-swaps", "judgement: reversal is one particular bit permutation (p.13)", "provisional")],
  [O("A030101", "relatedMatch"), M("68W01", "broadMatch")],
  aliases=["x^R", "bit reverse", "mirror image of a word"])

C("delta-swap", "Delta-swap", "technique", """
Swap every pair of bits that are delta places apart and flagged by a mask theta (1 in the lower position of each pair; pairs must not overlap): y = (x ^ (x >> delta)) & theta; x = x ^ y ^ (y << delta) (pf1a p.13, eq. (69)). Invariant: y holds x_{j+delta} ^ x_j at each flagged j, and XORing it into both positions exchanges them. Cost: 2 shifts and 4 Boolean operations, one mask.
Single swap x_i <-> x_j, delta = i - j: with an extra mask m = ~(2^i | 2^j) it takes 2 shifts and 5 Boolean ops and has circuit depth 4 (eq. (67)); the XOR form with theta = 2^j saves one operation and one constant but has depth 5 (eq. (68)). General lesson stated in the text: replace 'change x to f(x)' by 'change x to x ^ g(x)' when the difference g is easy.
Example: delta = 39, theta = 2^25 - 1 swaps the leftmost and rightmost 25 bits of a 64-bit word, leaving the middle 14 bits (p.13).""",
  [R("requires", "bitwise-boolean-operations", "p.13 eq. (69)")],
  [M("05A05", "relatedMatch"), M("68W01", "broadMatch")],
  aliases=["δ-swap", "bit swapping"])

C("bit-permutation-by-delta-swaps", "Arbitrary bit permutation by 2d-1 delta-swaps", "technique", """
Statement (pf1a p.13, eq. (71)): for every permutation of the 2^d bits of a register there are masks theta_0..theta_{d-1} and theta^_{d-2}..theta^_0 such that delta-swaps at distances 2^0, 2^1, ..., 2^(d-1), ..., 2^1, 2^0 with those masks produce it; for 64 bits, 11 swaps.
Proof and construction: the recursive permutation network of Fig. 12 (Duguid-Le Corre, Benes) routed at each level by following the even cycles of the input-pair/output-pair graph (pp.14-15); crossbar settings become mask bits; an all-zero mask lets its stage be skipped; positions where input equals output can be kept inactive, so the 64-bit method also serves a 60-bit register.
Special cases beat it: transposing an 8x8 bit matrix needs nine swaps by (71) (exercise 52) but three (distances 7, 14, 28) suffice (p.15); a perfect shuffle needs d-1 swaps (exercise 53). Exercise 61 [46] (no answer printed) asks whether deciding realizability with at least one zero mask in this recursive method is NP-hard.""",
  [R("implements", "delta-swap", "p.13 eq. (71)"),
   R("implements", "permutation-network", "p.13-15 Fig. 12"),
   R("requires", "magic-masks", "judgement: masks have the same distance structure; text uses general masks", "provisional")],
  [M("05A05", "relatedMatch"), A("10002950.10003624.10003625.10003627", "relatedMatch")],
  aliases=["Benes bit permutation", "eq. 7.1.3-(71)"])

C("permutation-network", "Permutation network P(2n) (Duguid-Le Corre / Benes)", "data-structure", """
A network of 2-element crossbars (each passes or exchanges its two lines) that can realise every permutation of its inputs: P(2n) is a first column of n crossbars, two copies of P(n) fed by the upper and lower outputs, and a last column of n crossbars (pf1a p.14, Fig. 12 for n = 4). Discovered independently by A. M. Duguid and J. Le Corre in 1959 after D. Slepian; see Benes 1965, Sec. 3.3 (p.13).
Routing (pp.14-15): build the multigraph whose vertices are input pairs {ab, cd, ...} and output pairs {AB, CD, ...}, with an edge when an input pair and an output pair share an element; every vertex has degree 2 and edges alternate lower/upper case, so it is a union of disjoint even cycles (double bonds allowed). Choosing one crossbar setting on a cycle forces the rest; k cycles give 2^k settings of the outer columns; recurse into the inner P(n). Worked example: route (0..7) to (3,2,4,1,6,0,5,7), forced chains (73)-(74), cycles (75).
For N = 2^d lines: 2d-1 columns, the source of the 2d-1 delta-swaps of (71); settings storable in about N lg N - N/2 bits (answer 62).""",
  [R("applied-to", "bit-permutation-by-delta-swaps", "p.13-15")],
  [A("10010520.10010521.10010528.10010530", "relatedMatch"), M("68M07", "relatedMatch"), M("05A05", "relatedMatch")],
  aliases=["Benes network", "rearrangeable network", "P(2n)"])

C("perfect-shuffle", "Perfect shuffle and the zipper function x zip y", "technique", """
x zip y = (...x2 y2 x1 y1 x0 y0)_2 interleaves the bits of two 2-adic integers (pf1a p.16, eq. (76)). Small changes in x or y cause small changes in x zip y, which suits 2-dimensional data (exercise 86). mu_k zip mu_k = mu_{k+1} (eq. (77)). A perfect shuffle of a register holding x in its left half and y in its right half produces x zip y.
Costs: d-1 delta-swaps shuffle a 2^d-bit register, in several ways (exercise 53); undoing them in reverse order unshuffles. To recover only y from z = x zip y, half the work: y = z & mu0, then y = (y + (y >> 2^(k-1))) & mu_k for k = 1..d-1 (p.16). With MMIX MOR and MUX: four MORs and a MUX, six cycles in all, against 30 cycles for five delta-swaps (p.50, eqs. (175)-(178); exercise 204).
0 zip n spreads n's bits onto even positions: the sums of distinct powers of 4.""",
  [R("requires", "magic-masks", "p.16 eq. (77) and the unshuffle recurrence"),
   R("specialises", "bit-permutation-by-delta-swaps", "p.16 (d-1 swaps instead of 2d-1)"),
   R("specialises", "bit-extraction-by-delta-shifts", "p.16 (extracting y is the case chi = mu0)")],
  [O("A000695", "relatedMatch"), M("05A05", "relatedMatch")],
  aliases=["zipper function", "bit interleaving", "x ‡ y"])

C("bit-extraction-by-delta-shifts", "Bit extraction (compress) by delta-shifts", "technique", """
Problem (pf1a p.16, eq. (78)): given a 2^d-bit word z and a mask chi with s 1s at positions j_{s-1} > ... > j_0, form y = (z_{j_{s-1}} ... z_{j_0})_2, the selected bits packed at the right in order.
Delta-shift with mask theta (eq. (79)): x = x ^ ((x ^ (x >> delta)) & theta) copies bit x_{j+delta} into x_j wherever theta_j = 1. Steele: there are masks theta_0..theta_{d-1} such that 2^k-shifts for k = 0..d-1 with final y = x (eq. (80)); a bit that must travel l = (l_{d-1}..l_0)_2 places to the right moves in exactly the stages k with l_k = 1, and travelling bits never collide (exercise 69). Masks can be computed from chi in O(d^2) steps (exercise 70). Data only moves right, so shifts replace the swaps of (71).
Worked example d = 3, chi = (10110010)_2 (p.17). The case chi = mu0 is extraction of y from x zip y.""",
  [R("generalises", "perfect-shuffle", "p.16 (unshuffle as special case)"),
   R("requires", "bitwise-boolean-operations", "p.16 eq. (79)")],
  [M("68W01", "broadMatch")],
  aliases=["compress", "delta-shift", "bit gather", "Steele's extraction"])

C("sheep-and-goats-operation", "Sheep-and-goats operation", "technique", """
A proposed hardware operation extending extraction (pf1a p.17, eq. (81)): given z and mask chi, output the bits at positions where chi = 0 (in order) to the left of the bits where chi = 1 (in order), i.e. a stable partition of the bit positions by the mask.
Fact: any permutation of 2^d bits is a composition of at most d sheep-and-goats operations (exercise 73). It would untangle a scattered accumulator, but the text shows cheaper arithmetic that avoids it (p.18).""",
  [R("generalises", "bit-extraction-by-delta-shifts", "p.17 (extends (78))")],
  [M("05A05", "relatedMatch")],
  aliases=["SAG", "unshuffle by mask"])

C("bit-mapping-by-cyclic-delta-shifts", "Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)", "technique", """
Transform x into x^phi = (x_{(2^d-1)phi} ... x_{0 phi})_2 for any of the (2^d)^(2^d) functions phi on bit positions, not only permutations (pf1a p.17, eq. (82)), in O(d) steps (K. M. Chung and C. K. Wong 1980).
Method: let c_l = number of j with j phi = l. Cyclic delta-shifts x = x ^ ((x ^ (x >> delta) ^ (x << (2^d - delta))) & theta) (eq. (83)), done for delta = 2^k, k = 0..d-1, with suitable masks, produce x' holding exactly c_l copies of each x_l; then a general permutation (71) rearranges x' into x^phi. Mask theta_0 comes from balancing: sum c_l = 2^d; if the even-indexed and odd-indexed totals differ, cyclically shift into a run of positions starting at an even l with c_l = 0 until both totals are 2^(d-1); then recurse on even and odd positions separately (exercise 74).
Worked example d = 3 with counts (1,2,0,2,0,2,0,1) (p.17). On MMIX at most 96 cycles for 64 bits; impressive for 256-bit registers.""",
  [R("generalises", "bit-permutation-by-delta-swaps", "p.17 (mappings, not only permutations)"),
   R("requires", "bit-permutation-by-delta-swaps", "p.17 (final permutation step uses (71))")],
  [M("68W01", "broadMatch")],
  aliases=["cyclic delta-shift", "Chung-Wong bit mapping"])

# ---------------------------------------------------------------- fragmented fields, SWAR (pp.18-21)

C("submask-enumeration", "Submask and subcube enumeration", "technique", """
Run through all subsets of a set U given as mask chi in increasing numeric (lexicographic) order: if x is contained in chi and x != chi, the next one is x' = (x - chi) & chi (pf1a p.18, eq. (84)); starting from x = 0 the first step gives the rightmost bit of chi; x' = 0 exactly when x = chi, signalling the wrap. Why: adding 1 to x | ~chi carries through the 1s of ~chi to the rightmost position where x has 0 and chi has 1, clearing everything to its right; and (x | ~chi) + 1 = x - chi when x is contained in chi. Two operations per step for any mask; going back to x from x' is exercise 79.
Subcube generalisation: patterns such as 10*1*01* given by asterisk code a and bit code b (7.1.1-30); the successor is x' = ((x - (a + b)) & a) + b (eq. (85)); subsets of a set are the case a = chi, b = 0.
Gosper's hack enumerates instead the subsets of fixed size.""",
  [R("requires", "rightmost-bit-operations", "p.18 (first step equals (37))"),
   R("specialises", "scattered-accumulator", "p.18 (successor is y + 1 inside a scattered accumulator)")],
  [A("10002950.10003624.10003625.10003627", "relatedMatch"), M("05A05", "relatedMatch")],
  aliases=["next submask", "subset enumeration by mask", "(x - chi) & chi"])

C("scattered-accumulator", "Scattered accumulator arithmetic", "technique", """
View z as y's bits scattered at the 1-positions of a mask chi among unrelated 'alien' bits x (pf1a p.18). Addition modulo 2^s of y and y' scattered by the same mask: ((z & chi) + (z' | ~chi)) & chi (eq. (86)): the 1s of ~chi let carries jump the gaps exactly as if the scattered bits were adjacent, and the final AND restores the gaps; x is untouched if one merges back with z & ~chi.
Generalises the submask successor (84) and subcube successor (85) (adding 1 inside the accumulator), and makes the sheep-and-goats untangling unnecessary for such arithmetic (p.18-19).""",
  [R("generalises", "submask-enumeration", "p.18-19 eqs. (84)-(86)")],
  [M("68W01", "broadMatch")],
  aliases=["masked addition", "addition in scattered fields"])

C("swar", "SWAR: SIMD within a register", "technique", """
Treat the bytes (or other subfields) of a word as independent synchronized processors (pf1a p.19-20; Lamport 1975, name by Fisher and Dietz 1999).
Bytewise addition mod 256 (eq. (87)): with h = #8080808080808080, z = (x ^ y) & h; z = ((x & ~h) + (y & ~h)) ^ z: add the low 7 bits of each byte without inter-byte carries, then fix the top bits by XOR. MMIX cost 6 (plus loads/store), against about 24 + 32 for eight separate byte adds. Subtraction similar (exercise 88).
Bytewise average floor((x_j + y_j)/2) (eq. (88), Dietz): with l = #0101010101010101, z = ((x ^ y) & ~l) >> 1; z = (x & y) + z, based on x + y = (x ^ y) + ((x & y) << 1) (eq. (89)); four MMIX instructions using MOR.
Bytewise comparison t_j = 128[x_j < y_j] in 8 steps, via the median <x ~y z> of x, ~y and an auxiliary word z formed from x | h and y & ~h (eq. (93); exercise 96); with y = l it reduces to (91). Turning a flag word t into the byte index j: j = table[((a*t) mod 2^64) >> 56] with a = (2^56 - 1)/(2^7 - 1), or three shift-adds (eq. (94)). Mixed-radix and modulo-m vector arithmetic in exercises 88-93, 100-104.""",
  [R("applied-to", "zero-byte-test", "p.20 eqs. (90)-(92)"),
   R("requires", "bitwise-boolean-operations", "p.19 eq. (89)")],
  [M("68W10", "relatedMatch"), A("10003752.10003809.10010170", "relatedMatch")],
  aliases=["SIMD within a register", "multibyte techniques", "parallel processing of subwords"])

C("zero-byte-test", "Zero-byte test (Mycroft)", "technique", """
Decide whether any byte of a word is zero, e.g. to find the end of a 0-terminated string 8 bytes at a time (pf1a p.20). With h = #80...80 and l = #01...01: t = h & (x - l) & ~x is zero iff every byte is nonzero (eq. (90), Mycroft 1987, three operations): for x_j != 0, (x_j - 1) & ~x_j = 2^(rho x_j) - 1 < #80; for the rightmost zero byte the subtraction yields #ff there. rho t = 8j + 7 locates the rightmost zero byte, but t does not determine the leftmost (exercise 94).
Exact flags t_j = 128[x_j = 0] in four operations: t = h & ~(x | ((x | h) - l)) (eq. (91)); then lambda t = 8j + 7 gives the leftmost zero byte. Variants: search for byte value c by testing x ^ (cc...c)_256; replace l by c*l (c <= 128) to flag bytes less than c; byte-difference mask '*' substitution example 'beaching'/'belching' (eq. (92)). MMIX 'BDIF t,l,x' does it in one instruction since 1 monus x_j = [x_j = 0].""",
  [R("specialises", "swar", "p.20"),
   R("requires", "ruler-function", "p.20 (rho t = 8j + 7)"),
   R("requires", "binary-logarithm-function", "p.20 (lambda t = 8j + 7)")],
  [M("68W01", "broadMatch"), M("68P10", "relatedMatch")],
  aliases=["haszero", "Mycroft's trick", "find zero byte"])

# ---------------------------------------------------------------- broadword computing and lower bounds (pp.21-27)

C("broadword-computing", "Broadword computing", "technique", """
The art of working with n-bit words when the width n is a parameter that is not tiny (pf1a p.21; term 'broadword' suggested by Lyle Ramshaw; motivation from Berlekamp's remark that only O(log N) of N flip-flops change at a time). Contrast: 2-adic methods are width-independent (x & -x), broadword ones exploit the width, e.g. O(d) steps for sideways addition or bit permutation of 2^d bits.
Some results are asymptotic curiosities (Fredman-Willard lambda in O(1) steps with multiplications, eq. (95); Paterson-Knuth 01^r detection, eq. (98)); others practical at n = 64. Formal models: n-bit broadword chains and the basic RAM, with matching lower bounds (Lemma B; Theorems R, P, R', P'). An mn-bit broadword chain can do m simultaneous evaluations of any function computable by an n-bit chain (exercise 114).""",
  [R("generalises", "swar", "judgement: SWAR is the byte-field case of broadword thinking (pp.19-21)", "provisional")],
  [M("68W01", "broadMatch"), M("68Q25", "relatedMatch")],
  aliases=["broadword", "wide-word computing"])

C("fredman-willard-msb", "Fredman-Willard constant-step binary logarithm", "algorithm", """
Statement (pf1a p.22, eq. (95)): O(1) broadword steps compute lambda x for any nonzero n-bit x, however large n, when n = g^2 with g a power of 2 (M. L. Fredman and D. E. Willard). The 29-step scheme treats the word as g fields of g bits: a field-wise nonzero test in the style of (91) (with l = (2^n - 1)/(2^g - 1) and h = 2^(g-1) l), multiplications by constants to gather the field flags into one field and to broadcast, a second field test to locate the leading nonzero field, extraction of that field, and a final combination of the two partial logarithms (exercise 106).
Caveat stated in the text: impractical, since five of the 29 steps are multiplications, and multiplication by a constant needs Omega(log n) bitwise steps (Corollary M).""",
  [R("solves", "binary-logarithm-function", "p.22 eq. (95)"),
   R("implements", "broadword-computing", "p.22")],
  [M("68Q25", "relatedMatch"), M("68W01", "broadMatch")],
  aliases=["fusion-tree MSB", "eq. 7.1.3-(95)"])

C("pattern-01r-detection", "Detecting all occurrences of 0 1^r (Paterson-Knuth)", "algorithm", """
Problem (pf1a p.22-23, eq. (97)): given an n-bit x, mark every occurrence of the pattern 0 followed by r 1s, i.e. q = ~x & (x << 1) & (x << 2) & ... & (x << r); related to storage allocation (finding r consecutive free slots). Example n = 16, r = 3, x = (1110111101100111)_2 gives q = (0001000000001000)_2.
Result (M. S. Paterson and D. E. Knuth, 2006): a fixed 20-step broadword computation (eq. (98)) works for all n > r > 0, with s = ceil(r/2), l = sum_{k>=0} 2^(ks) mod 2^n, h = 2^(s-1) l mod 2^n and a = sum_{k>=0} (-1)^(k+1) 2^(2ks) mod 2^n; correctness in exercise 111. Intuition would suggest Omega(log r) operations.
Practicality: the easy method takes 2 ceil(lg r) + 2 steps, so (98) wins only for r > 512 (p.23).""",
  [R("implements", "broadword-computing", "p.22-23")],
  [M("68R15", "relatedMatch"), M("68W01", "broadMatch")],
  aliases=["01^r pattern", "eq. 7.1.3-(98)"])

C("broadword-chain", "2-adic chains and n-bit broadword chains", "mathematical-object", """
A 2-adic chain is a sequence (x0, x1, ..., xr) of 2-adic integers in which each x_i (i > 0) is x_j op x_k, c op x_k or x_j op c for earlier elements and constants, op among +, -, &, |, ^, the other bitwise Boolean operators, left and right shifts (pf1a p.23, eq. (99)); shift amounts must be positive constants, since variable shifts would make every 0-1 function of x computable in two steps ((c >> x) & 1). An n-bit broadword chain has the same rules with all values taken mod 2^n; information lost at the left makes it subtly different (exercise 113). Both compute f(x) = x_r from x0 = x; the question is the shortest chain for f.
Shift sets and bounds (eq. (100)): S0 = {0}, B0 = 1; a binary step takes S_i = S_j U S_k and B_i = M_i B_j B_k with M_i = 2 for + and -, 1 otherwise; a step with a constant keeps one operand's S and multiplies B by M_i; shifting by c translates S_i by -c or +c and keeps B. Example (eq. (101)): a 7-step 8-bit chain computing floor(x/10) for 0 <= x < 160 (exercise 4.4-9) with its S and B columns.
These quantities drive Lemma A, Lemma B and the lower bounds. mn-bit chains simulate m n-bit chains in parallel (exercise 114).""",
  [R("requires", "bitwise-boolean-operations", "p.23 eq. (99)")],
  [M("68Q06", "relatedMatch"), M("68Q17", "relatedMatch"), A("10003752.10003777.10003781", "relatedMatch")],
  aliases=["2-adic chain", "broadword chain of width n", "shift sets", "bounds B_i"])

C("lemma-7-1-3a", "Lemma 7.1.3A (bit dependence through shifts)", "theorem", """
Statement (pf1a p.24): in a 2-adic or broadword chain, bit p of x_i can depend on bit q of the input x0 only if q <= p + max S_i. Stronger form proved by induction: if B_i = 1, only if q - p is in S_i. Reason: + and - (which force B_i > 1) let an operand bit influence all bits to its left in the result but none to its right; shifts translate the dependence.
Use: high-order input bits cannot influence low-order output bits without right shifts; source of Corollaries I and W.""",
  [R("proves", "corollary-7-1-3i", "p.24"),
   R("proves", "corollary-7-1-3w", "p.24"),
   R("requires", "broadword-chain", "p.24 (S_i, B_i of eq. (100))")],
  [M("68Q17", "relatedMatch")],
  aliases=["Lemma A (7.1.3)"])

C("corollary-7-1-3i", "Corollary 7.1.3I (functions no 2-adic chain computes)", "theorem", """
Statement (pf1a p.24): the function x monus 1 (that is, max(x - 1, 0)) cannot be computed by a 2-adic chain, nor can any function for which at least one bit of f(x) depends on an unbounded number of bits of x. Follows from Lemma A, since max S_i is bounded for every finite chain.""",
  [R("requires", "lemma-7-1-3a", "p.24")],
  [M("68Q17", "relatedMatch")],
  aliases=["Corollary I (7.1.3)"])

C("corollary-7-1-3w", "Corollary 7.1.3W (shift-free broadword chains)", "theorem", """
Statement (pf1a p.24): an n-bit function f can be computed by an n-bit broadword chain without shifts iff x = y (mod 2^p) implies f(x) = f(y) (mod 2^p) for 0 <= p < n, i.e. iff every output bit depends only on input bits at the same or lower positions.
Proof: without shifts every S_i = {0}, so Lemma A gives necessity; conversely the functions f_{py}(x) = 2^p [x mod 2^(p+1) = y] (0 <= p < n, 0 <= y < 2^(p+1)) have shift-free chains (eq. (102), exercise 119), and every admissible f is a sum of them (p.24-25). Warren (1977) generalised to functions of m variables.""",
  [R("requires", "lemma-7-1-3a", "p.24")],
  [M("68Q17", "relatedMatch"), M("06E30", "relatedMatch")],
  aliases=["Corollary W (7.1.3)"])

C("lemma-7-1-3b", "Lemma 7.1.3B (few output patterns when input windows are zero)", "theorem", """
Statement (pf1a p.25, eq. (103)): in an n-bit broadword chain let V_pqr = {x : x & floor(2^(p+s) - 2^(q+s)) = 0 for all s in S_r} and X_pqr = {x_r & floor(2^p - 2^q) : x0 in V_pqr}, with p > q (integers, possibly negative). Then |X_pqr| <= B_r: at most B_r different bit patterns can appear in positions q..p-1 of the output when the input windows shifted by the shift set are held at zero.
Proof by induction on r: for x_r = x_j + x_k, V_pqr is contained in V_pqj and V_pqk, at most B_j B_k patterns arise with no carry into position q and as many with a carry, total 2 B_j B_k = B_r; other operators in exercise 122.
The principal lower-bound tool of the section (Theorems R, P and corollaries; due to Brodnik, Miltersen and Munro 1997).""",
  [R("requires", "broadword-chain", "p.25"),
   R("proves", "theorem-7-1-3r", "p.25"),
   R("proves", "theorem-7-1-3p", "p.25-26")],
  [M("68Q17", "relatedMatch"), A("10003752.10003809.10010055.10010058", "relatedMatch")],
  aliases=["Lemma B (7.1.3)"])

C("theorem-7-1-3r", "Theorem 7.1.3R (ruler function needs Omega(log log n) steps)", "theorem", """
Statement (pf1a p.25): if n = d 2^d, every n-bit broadword chain that computes rho x for 0 < x < 2^n has more than lg d steps that are not shifts. Hence Omega(log log n).
Proof idea: with l nonshift steps, |S_r| <= 2^l and B_r <= 2^(2^l - 1). Apply Lemma B with p = d, q = 0: the 2^d powers of 2 whose d shifted copies avoid V_d0r give at least 2^d - 2^l d distinct outputs in the low d bits; if l <= lg d this exceeds B_r unless d <= 2.
Credited (p.27) to Brodnik, Miltersen and Munro (1997), after Miltersen (1996).""",
  [R("requires", "lemma-7-1-3b", "p.25"),
   R("analyses", "ruler-function", "p.25")],
  [M("68Q17", "relatedMatch")],
  aliases=["Theorem R (7.1.3)"])

C("corollary-7-1-3l", "Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)", "theorem", """
Statement (pf1a p.25): if n = d 2^d > 2, every n-bit broadword chain that computes lambda x for 0 < x < 2^n has more than lg d steps that are not shifts; the proof of Theorem R carries over. Brodal's Algorithm B (O(log log n) steps) shows the order is right.""",
  [R("requires", "theorem-7-1-3r", "p.25 (same proof)"),
   R("analyses", "binary-logarithm-function", "p.25")],
  [M("68Q17", "relatedMatch")],
  aliases=["Corollary L (7.1.3)"])

C("theorem-7-1-3p", "Theorem 7.1.3P (bit reversal needs Omega(log n) steps)", "theorem", """
Statement (pf1a p.25): if 2 <= g <= n, every n-bit broadword chain that computes the g-bit reversal x^R for 0 <= x < 2^g has at least floor((1/3) lg g) steps that are not shifts. Consequently bit permutation in general needs Omega(log n).
Proof idea (pp.25-26): let h = floor(g^(1/3)) and suppose l < floor(lg(h+1)) nonshifts, so |S_r| <= (h+1)/2. Apply Lemma B with p = q + h: reversal sends window [q, q+h) to a window that is independent of the shifted zeroed windows unless some index coincidence occurs; at most (h+1)h^2/2 < g - h choices of q are bad, so some good q gives |X_pqr| = 2^h > B_r, a contradiction.""",
  [R("requires", "lemma-7-1-3b", "p.25"),
   R("analyses", "bit-reversal", "p.25")],
  [M("68Q17", "relatedMatch")],
  aliases=["Theorem P (7.1.3)"])

C("corollary-7-1-3m", "Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)", "theorem", """
Statement (pf1a p.26): multiplication by certain constants, modulo 2^n, requires Omega(log n) steps in an n-bit broadword chain.
Proof: Schroeppel's HAKMEM 167 (1972) computes y = x^R for n = g^2 and 0 <= x < 2^g with two multiplications and a mask: t = ((a x) mod 2^n) & b, y = ((c t) mod 2^n) >> (n - g), with a = (2^(n+g) - 1)/(2^(g+1) - 1), b = 2^(g-1)(2^n - 1)/(2^g - 1), c = (2^(n-g) - 1)/(2^(g-1) - 1) (eq. (104); exercise 123). If both multiplications were cheap, Theorem P would be violated.""",
  [R("requires", "theorem-7-1-3p", "p.26"),
   R("requires", "bit-reversal", "p.26 eq. (104)")],
  [M("68Q17", "relatedMatch")],
  aliases=["Corollary M (7.1.3)"])

C("basic-ram", "Basic RAM (abstract reduced-instruction-set computer)", "machine", """
Model (pf1a p.26, eq. (105)): n-bit registers r1..rl and memory M[0..2^m - 1]; instructions ri = rj + rk, ri = rj - rk, ri = rj op rk for any bitwise Boolean op, ri = rj shifted by rk (rk read as a signed two's-complement amount), ri = constant, ri = M[rj mod 2^m], M[rj mod 2^m] = ri; branch if ri <= rj as unsigned. State: registers, memory and program counter; the program may start with precomputed tables in memory; input x in r1, output f(x) in r1. Q(x, t) is the state after t instructions; the question is the least t with r1 = f(x) for all x < 2^n.
Unlike chains it has branches, variable shifts and table lookup, yet lower bounds survive: Theorems R' and P', via an 'omniscient observer' that converts runs into broadword chains (exercises 124-125).""",
  [R("generalises", "broadword-chain", "p.26 (goes beyond chains: branches, tables)")],
  [M("68Q06", "relatedMatch"), A("10003752.10003753.10010622", "relatedMatch")],
  aliases=["basic n-bit RAM", "word RAM model (as defined in 7.1.3)"])

C("theorem-7-1-3r-prime", "Theorem 7.1.3R′ (ruler function on a basic RAM)", "theorem", """
Statement (pf1a p.26): let epsilon = 2^(-e). A basic n-bit RAM with memory parameter m <= n^(1 - epsilon) requires at least lg lg n - e steps to evaluate the ruler function rho x, as n -> infinity.
Proof sketch: with n = 2^(2^(e+f)), an omniscient observer constructs, for a suitable class of inputs that all take the same branches, shift amounts and memory addresses, a broadword chain (exercise 124), whose length is at least f by the earlier methods. The text concedes lg lg n never exceeds 6 in practice.""",
  [R("requires", "basic-ram", "p.26"),
   R("generalises", "theorem-7-1-3r", "p.26 (from chains to the RAM)"),
   R("analyses", "ruler-function", "p.26")],
  [M("68Q17", "relatedMatch")],
  aliases=["Theorem R' (7.1.3)"])

C("theorem-7-1-3p-prime", "Theorem 7.1.3P′ (bit reversal on a basic RAM)", "theorem", """
Statement (pf1a p.27, eq. (106)): a basic n-bit RAM requires at least (1/3) lg g steps to compute the g-bit reversal x^R for 0 <= x < 2^g, provided g <= n and max(m, 1 + lg n) < (h+1)/(2 floor(lg(h+1))) - 2, where h = floor(g^(1/3)). Proof parallels Theorem R' (exercise 125).
Lemma B, Theorems R, P, R', P' and their corollaries are due to A. Brodnik, P. B. Miltersen and J. I. Munro (LNCS 1272, 1997), building on Miltersen (LNCS 1099, 1996). Open questions follow (exercises 126-130): Omega(log n) for sideways addition? faster parity or majority?""",
  [R("requires", "basic-ram", "p.27"),
   R("generalises", "theorem-7-1-3p", "p.27 (from chains to the RAM)"),
   R("analyses", "bit-reversal", "p.27")],
  [M("68Q17", "relatedMatch")],
  aliases=["Theorem P' (7.1.3)"])

C("algorithm-7-1-3b", "Algorithm 7.1.3B (Binary logarithm, Brodal)", "algorithm", """
Contract (pf1a p.22): with n-bit operations, n = d 2^d, compute lambda x = floor(lg x) for 0 < x < 2^n, using no multiplication and O(log log n) broadword steps (G. Brodal 1997).
Steps: B1 scale down: lambda = 0; for k = ceil(lg n)-1 down to d, if x >= 2^(2^k) add 2^k to lambda and shift x right by 2^k (now x < 2^(2^d)). B2 replicate x into d fields of 2^d bits (x |= x << 2^(d+k), 0 <= k < ceil(lg d)). B3 y = x & (field-wise complemented masks ~mu_{d,d-1} ... ~mu_{d,0}), so field k holds x & ~mu_{d,k}. B4 compare all fields at once: an h-masked field test in the style of (91), h holding the top bit of each 2^d-bit field, applies Lynch's relation (58) to flag the fields where lambda(x & ~mu_k) = lambda x. B5 compress the d flags into adjacent bits by ceil(lg d) shift-add steps. B6 lambda += t >> (n - d).
Invariant: after B1, the remaining task is to add floor(lg x); B3-B6 evaluate eq. (96) bit by bit in parallel. Cost: almost competitive with (56) at n = 64 (exercise 107); O(log log n) in general (answer 108), matching Corollary L.""",
  [R("solves", "binary-logarithm-function", "p.22"),
   R("implements", "magic-masks", "p.22 step B3"),
   R("implements", "broadword-computing", "p.22"),
   R("implements", "swar", "judgement: step B4 is a field-parallel comparison (p.22)", "provisional")],
  [M("68W01", "broadMatch"), M("68Q25", "relatedMatch")],
  aliases=["Algorithm B (7.1.3)", "Brodal's algorithm"])

# ---------------------------------------------------------------- applications (pp.27-35)

C("reachability-problem", "Reachability problem in a digraph", "problem", """
Given a digraph on V and a set Q of vertices, find R = {v : u ->* v for some u in Q}, where u ->* v means an oriented path of t >= 0 arcs (pf1a p.27, eqs. (107)-(108)). Arises in garbage collection (marking all non-garbage list elements, Section 2.3.5, Algorithm 2.3.5E). For |V| <= 64 it is natural to work with vertex sets as words: successor sets S[u] = {v : u -> v} (eq. (109)) are the rows of the adjacency matrix in little-endian order.""",
  [],
  [M("05C85", "relatedMatch"), M("05C38", "relatedMatch"), A("10002950.10003624.10003633.10003640", "relatedMatch")],
  aliases=["transitive closure from a set", "marking"])

C("algorithm-7-1-3r", "Algorithm 7.1.3R (Reachability via bit sets)", "algorithm", """
Contract (pf1a p.27): given successor sets S[u] of a simple digraph, compute the set R of vertices reachable from Q.
Steps: R1 R = Q, X = empty (X = vertices whose successors were examined). R2 if X = R, stop. R3 pick u in R \\ X, X = X U {u}, R = R U S[u], go to R2. Correct because every element added is reachable, every vertex on a path from Q enters R by induction along the path, and |X| grows each time.
Bitwise implementation (Program R, MMIX, p.28): sets as 64-bit words; u = rho(R - X) chosen by SUBU/SADD (since X is contained in R, R - X is the set difference); running time (mu + 9)|R| + 7, against a linked-list version (exercise 131) that is much slower but scales to millions of vertices.""",
  [R("solves", "reachability-problem", "p.27"),
   R("implements", "ruler-function", "p.28 Program R (u = rho t via SADD)"),
   R("implements", "bitwise-boolean-operations", "p.28")],
  [M("05C85", "relatedMatch"), A("10002950.10003624.10003633.10010917", "relatedMatch")],
  aliases=["Algorithm R (7.1.3)", "Program R (7.1.3)"])

C("ternary-to-two-bit-encoding", "Encoding three-valued data in two bits", "technique", """
Problem (pf1a p.28-31): represent x in {a, b, c} by two bits x_l x_r so that a binary operation z = x op y becomes two cheap Boolean functions z_l = f_l(x_l, x_r, y_l, y_r), z_r = f_r(...) (eq. (110)).
Search space reduction: 4*3*2 = 24 injective codes fall into 3 classes I, II, III under '2-cube equivalence' (swap the two coordinates, complement either; 8 symmetries) (eqs. (117)-(119)); 36 one-to-many codes (one value gets two codes) give classes IVa, IVb, IVc (eq. (123)) and three classes Va, Vb, Vc of four mappings each whose indeterminacy is not mere don't-cares (eqs. (124)-(126)); nine representatives must be examined for an optimum (exercise 138: Va-Vc rarely win).
Worked case {-1, 0, +1} with multiplication: natural code x mod 3 (eq. (111)) needs 6 operations (eqs. (112)-(113)); +1 -> 00, 0 -> 01, -1 -> 10 (class I) needs 3 (eqs. (114)-(116)); the one-to-many code with 0 -> 01 or 11 (class IVb) needs 2: z_l = x_l ^ y_l, z_r = x_r | y_r (eqs. (120)-(122)). With max and min also required, the natural code (111) wins (p.31).
Vectors of ternary values: two parallel bit vectors (eq. (130)) usually beat interleaved 2-bit fields (eq. (131)), avoiding shifts and masks.""",
  [R("applied-to", "lukasiewicz-three-valued-logic", "p.31 eqs. (127)-(129)")],
  [M("06E30", "relatedMatch"), M("94C11", "relatedMatch")],
  aliases=["representing three states with two bits", "2-cube equivalence classes"])

C("lukasiewicz-three-valued-logic", "Łukasiewicz three-valued logic (bitwise encoding)", "mathematical-object", """
Values false 0, maybe *, true 1 with Łukasiewicz's 1917 conjunction (min), disjunction (max) and implication tables (pf1a p.31, eq. (127)). Encoding 0 -> 00, * -> 01, 1 -> 11 (eq. (128)) makes conjunction and disjunction componentwise AND and OR of the two bit planes and implication a three-operation formula (eq. (129)); with vectors stored as two bit planes (eq. (130)) a whole vector of ternary values is processed per instruction.""",
  [R("requires", "ternary-to-two-bit-encoding", "p.31")],
  [M("03B50", "broadMatch")],
  aliases=["Lukasiewicz logic", "three-valued logic"])

C("sideways-heap", "Sideways heap", "data-structure", """
An implicit binary tree on the positive integers (D. Harel 1980): leaves are the odd numbers, their parents the odd multiples of 2, grandparents odd multiples of 4, so node j stands at height rho j and the inorder (symmetric order) is 1, 2, 3, ... (pf1a p.32-33, Fig. (133) for n = 10, where reaching a parent may exceed n, e.g. 10 -> 12 -> 8). The n = 1 case has infinitely many leaves and no root.
Navigation with k = j & -j: parent (j - k) | (k << 1) (eq. (134)); children j - (k >> 1) and j + (k >> 1) for even j (eq. (135)); descendants form the interval [j - 2^(rho j) + 1 .. j + 2^(rho j) - 1], a complete tree of 2^(1 + rho j) - 1 nodes (eq. (136)); ancestor at height h >= rho j: (j | (1 << h)) & -(1 << h) = ((j >> h) | 1) << h (eq. (137)).
Nearest common ancestor l of nodes i <= j: rho l = max{rho x : i <= x <= j} = lambda(j & -i) (eq. (138), exercise 146), then apply (137). Contrast the ordinary heap (eq. (132)): parent j >> 1, children 2j, 2j + 1.""",
  [R("requires", "ruler-function", "p.32-33 eqs. (134)-(137)"),
   R("requires", "binary-logarithm-function", "p.33 eq. (138)"),
   R("applied-to", "nearest-common-ancestor-problem", "p.33 eq. (138)")],
  [M("68P05", "broadMatch"), M("05C05", "relatedMatch"), A("10003752.10003809.10010031", "relatedMatch")],
  aliases=["Harel's sideways heap", "implicit inorder tree"])

C("nearest-common-ancestor-problem", "Nearest common ancestor problem", "problem", """
In an oriented forest (acyclic digraph with at most one arc out of each vertex; roots have out-degree 0; m trees and n vertices have n - m arcs), w is the nearest common ancestor of u and v when u ->* z and v ->* z hold iff w ->* z (pf1a p.33, eq. (139)); it exists iff u and v lie in the same tree.
Known solutions cited: dynamic forests, asymptotically efficient (Harel and Tarjan 1984); fixed forests, simpler, by Schieber and Vishkin (1988) via sideways heaps, realised as Algorithm 7.1.3V with O(n) preprocessing (exercise 149) and constant-time queries. Equivalent in difficulty to range minimum queries (exercises 150-151).""",
  [R("reduces-to", "range-minimum-query", "exercise 151 p.64 (conversely RMQ solves NCA)", "provisional")],
  [M("05C05", "relatedMatch"), A("10002950.10003624.10003633.10003634", "relatedMatch")],
  aliases=["lowest common ancestor", "LCA", "NCA"])

C("algorithm-7-1-3v", "Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)", "algorithm", """
Contract (pf1a p.34-35): after preprocessing an oriented forest of n vertices, return the nearest common ancestor z of any two vertices x, y in O(1) bitwise steps, or the dummy Lambda if they lie in different trees.
Preprocessed tables (p.33-34, exercise 149 / Algorithm S in answer 149, O(n) time): pi v = preorder rank (1..n); beta v = the sideways-heap node that is the nearest common ancestor in S of {pi u : u a descendant of v}; alpha v = sum of 2^(rho beta w) over the ancestors w of v (eq. (140)); tau j = the vertex at the tail end of the forest path that maps into heap node j; lambda j for j <= n. Key facts: u -> v implies beta u is a descendant of beta v in S; vertices with equal beta form a path.
Steps: V1 common height h = lambda(beta y & -beta x) (or with x, y exchanged), by (138). V2 true height: k = alpha x & alpha y & -(1 << h), h = rho k. V3 j = ((beta x >> h) | 1) << h, which is beta z. V4 find x^, y^, the lowest ancestors of x and y lying in heap node j, using alpha and tau (x^ = x if beta x = j). V5 z = whichever of x^, y^ has the smaller preorder rank. Correctness in exercise 152; also answers range minimum queries via a Cartesian tree (exercise 150).""",
  [R("solves", "nearest-common-ancestor-problem", "p.34"),
   R("implements", "sideways-heap", "p.33-35"),
   R("implements", "ruler-function", "p.35 step V2"),
   R("implements", "binary-logarithm-function", "p.35 step V1"),
   R("solves", "range-minimum-query", "exercise 150 p.64; answer 150")],
  [M("05C85", "relatedMatch"), A("10003752.10003809.10010031", "relatedMatch")],
  aliases=["Algorithm V (7.1.3)", "Schieber-Vishkin algorithm"])

C("navigation-pile", "Navigation pile", "data-structure", """
A priority queue on a sideways heap (J. Katajainen and F. Vitale) (pf1a p.35, eq. (144) for n = 10): data elements, possibly wide and in any order, sit in the leaf positions 1, 3, ..., 2n - 1; each branch position j holds a pointer to its largest descendant leaf, which needs only rho j bits (one bit for 2, 6, 10, ..., two for 4, 12, 20, ...), fewer than two bits per item on average (exercise 153). Little extra memory and good cache behaviour.""",
  [R("implements", "sideways-heap", "p.35"),
   R("requires", "ruler-function", "p.35 (pointer j needs rho j bits)")],
  [M("68P05", "broadMatch"), A("10003752.10003809.10010031", "relatedMatch")],
  aliases=["Katajainen-Vitale navigation pile"])

# ---------------------------------------------------------------- hyperbolic plane (pp.35-39)

C("negafibonacci-number-system", "NegaFibonacci number system", "notation", """
NegaFibonacci numbers F_{-n} = (-1)^(n-1) F_n: F_{-1} = 1, F_{-2} = -1, F_{-3} = 2, F_{-4} = -3, ... (pf1a p.36, eq. (145)). Every integer, positive, negative or zero, has a unique representation as a sum of distinct negaFibonacci numbers F_{-k} (k >= 1) with no two consecutive indices (eq. (147); e.g. 4 = F_{-5} + F_{-2}); compare the Zeckendorf (Fibonacci) system for nonnegative integers (eq. (146), exercise 1.2.8-34).
Code: binary string alpha = ...a3 a2 a1 with N(alpha) = sum a_k F_{-k}, no two adjacent 1s; table of codes for -14..+15 on p.37 (e.g. 1 = 1, 2 = 100, 4 = 10010, -1 = 10, -2 = 1001). The sign is read from the parity of the code's length (odd length: positive), as in negadecimal.
Predecessor and successor by local rewriting rules (eq. (148), exercise 157) or by ten 2-adic steps on x = (alpha)_2: y = x ^ ~mu0; z = y ^ (y -/+ 1); z = z | (x & (z << 1)); w = x ^ z ^ ((z + 1) >> 2) gives the code of the predecessor (with y - 1) or successor (with y + 1) (eq. (149)).""",
  [R("requires", "magic-masks", "p.37 eq. (149)"),
   R("applied-to", "pentagrid", "p.38 eqs. (150)-(153)")],
  [O("A215022", "exactMatch"), O("A215023", "closeMatch"), M("11A67", "broadMatch"), M("11B39", "relatedMatch")],
  aliases=["negaFibonacci codes", "NegaFibonacci representation"])

C("pentagrid", "Pentagrid (right-angled pentagon tiling of the hyperbolic plane)", "mathematical-object", """
The hyperbolic plane (Poincare disk view: lines are arcs meeting the rim at right angles; distance d(z, z') = ln(|1 - conj(z) z'| + |z - z'|) - ln(|1 - conj(z) z'| - |z - z'|)) is tiled by regular pentagons with 90-degree corners, each made of ten 36-45-90 triangles, four pentagons meeting at each vertex; the edge lines are pairwise ultraparallel or perpendicular, a grid in which each cell has five neighbours (pf1a p.35-37, Figs. 13-14).
Navigation (Margenstern; Herrmann and Margenstern 2003) with negaFibonacci codes: neighbours n, s, e, w, o of a cell with code alpha are alpha^n = alpha >> 2, alpha^s = alpha << 2, alpha^e = (alpha^s)+ (successor), alpha^w = (alpha^s)- (predecessor) (eq. (150)); the 'other' neighbour is alpha^o = (alpha^n)+ if alpha is odd, (alpha^w)- if even (eq. (151)). Labelling any cell 0 with a clockwise n, e, s, w, o orientation gives consistent labels everywhere (exercise 160), e.g. the neighbourhood of 1000 (eq. (152)).
Codes are not unique (0^n = 0^s = 0, 1^w = 1^o = 1), so full names are pairs (alpha, y), each move adding to y a small increment delta(alpha) that depends only on the direction and on alpha (eq. (153), illustrated in (154)). Ignoring y gives a 'hyperbolic cylinder', a 5-regular multigraph on negaFibonacci codes (p.39).""",
  [R("requires", "negafibonacci-number-system", "p.38 eqs. (150)-(151)")],
  [M("52C20", "relatedMatch"), M("51M10", "relatedMatch"), M("05B45", "relatedMatch")],
  aliases=["{5,4} tiling", "hyperbolic pentagrid", "cells in the hyperbolic plane"])

# ---------------------------------------------------------------- bitmap graphics (pp.39-48)

C("pixel-algebra", "Pixel algebra on bitmaps (one-pixel shifts and custering)", "technique", """
Treat a raster as a bit matrix and operate on whole bitmaps: X^N, X^W, X^E, X^S are X shifted by one pixel so that each pixel sees its north, west, east, south neighbour (pf1a p.40, eq. (156)); shifts compose and commute (X^NE = (X^N)^E = (X^E)^N). Each pixel has four rook-neighbours (shared edge) and eight king-neighbours (shared corner).
Custering (Kirsch, Cahn, Ray and Urban 1957): custer(X) = X & ~(X^N & X^W & X^E & X^S) = X & (~X^N | ~X^W | ~X^E | ~X^S) keeps exactly the black pixels with a white rook-neighbour, i.e. the outline (eqs. (155)-(157), Fig. 15).
Symbolic expressions like X^N & (X^S | ~X^E) evaluate a local predicate at every pixel in parallel; the basis of 3x3 cellular automata.""",
  [R("applied-to", "cellular-automaton-3x3", "p.40 eq. (158)"),
   R("requires", "bitwise-boolean-operations", "p.40")],
  [M("68U10", "relatedMatch"), A("10010147.10010371.10010382.10010383", "relatedMatch")],
  aliases=["custering", "bitmap shifts X^N X^W X^E X^S", "king-neighbors", "rook-neighbors"])

C("cellular-automaton-3x3", "3x3 cellular automaton on a bitmap", "mathematical-object", """
A bitmap evolving by simultaneous local rules: X^(t+1) = f(X^(t)_NW, X^(t)_N, X^(t)_NE, X^(t)_W, X^(t), X^(t)_E, X^(t)_SW, X^(t)_S, X^(t)_SE) for a Boolean function f of nine variables, evaluated bitwise over whole rows (pf1a p.40, eq. (158)). There are 2^512 such automata; Conway's game of Life (Gardner 1970) is one (exercise 167). Useful practical cases: thinning (Guo-Hall) and shrinking (Levialdi).
Simulation on an M x N torus with few memory references: Algorithm C (answer 168) needs about two reads and two writes per raster word.""",
  [R("requires", "pixel-algebra", "p.40")],
  [M("68Q80", "broadMatch"), M("37B15", "relatedMatch")],
  aliases=["3x3 cellular automaton", "game of Life (as an instance)"])

C("guo-hall-thinning", "Guo-Hall thinning automaton", "algorithm", """
Problem: reduce each black component of an image to a thin skeleton without changing its connectivity, e.g. before character or fingerprint recognition (pf1a p.40-41). Earlier symmetric parallel schemes erred (e.g. erasing all four pixels of a 2x2 block); Rutovitz (1966) proposed a 4x4 scheme.
Rule (Z. Guo and R. W. Hall 1989): f = x AND NOT g(neighbours), where g = 1 in 37 specified configurations around a black pixel (eq. (159)); apply on odd steps, and its 180-degree rotation on even steps; stop when two consecutive cycles change nothing. Guo and Hall proved it preserves the connectivity structure; images with no three mutually king-adjacent pixels are left intact; four extra configurations (eq. (160)) thin slightly more. g is computable by a Boolean chain of length 25 (exercises 170-172). Fig. 16 shows an example.""",
  [R("implements", "cellular-automaton-3x3", "p.41 eq. (159)")],
  [M("68U10", "relatedMatch"), M("68T45", "relatedMatch"), M("54H30", "relatedMatch")],
  aliases=["thinning", "skeletonization (Guo-Hall)"])

C("levialdi-shrinking", "Levialdi shrinking transformation", "algorithm", """
Rule (S. Levialdi 1972; earlier with colours reversed in T. Beyer's 1969 thesis): f = (x AND (x_W OR x_SW OR x_S)) OR (x_W AND x_S) applied at each step (pf1a p.42, eq. (161)); a 2x2 rule, though a 3x3 window is needed to notice one-pixel components vanishing.
Behaviour: shrinks a picture while preserving connectivity, except that isolated black or white pixels disappear; distinct components never merge or interfere (exercises 176-177); at most M + N - 1 steps erase any M x N picture, because the lowest visible northwest-southeast diagonal moves up each step. Example: the Cheshire cat (Fig. 17) loses its last pixel at step 46; components vanish in a recorded order. Cubic-time, so not the fastest way to count components (p.42).""",
  [R("implements", "cellular-automaton-3x3", "p.42 eq. (161)")],
  [M("68U10", "relatedMatch"), M("54H30", "relatedMatch")],
  aliases=["Levialdi's algorithm", "Beyer-Levialdi shrinking"])

C("surroundedness-tree", "Surroundedness tree of a bitmap's components", "mathematical-object", """
For a picture with finitely many black pixels (pf1a p.41-43): black pixels form kingwise-connected components and white pixels rookwise-connected components (different adjacencies keep 'inside' and 'outside' meaningful, after Rosenfeld 1970; corner points imagined black). There is one infinite white component, the background. Components form an oriented tree rooted at the background: each component is surrounded by its parent; black components lie at odd levels, white at even; childless components are simply connected. Example: the Cheshire cat's labelled components and tree (eq. (162)).
Computation: online, one row at a time, merging and launching components as rows are compared (eq. (163)); Algorithm I in answer 179 maintains the tree with double-order traversal and can record area, first pixel, bounding box or centre of gravity on the fly.""",
  [R("requires", "rookwise-connectivity", "p.41 (white components are rookwise connected)")],
  [M("68U10", "relatedMatch"), M("54H30", "relatedMatch"), M("68U03", "relatedMatch")],
  aliases=["component hierarchy of an image", "connected-component tree"])

C("edge-parity-filling", "Filling contours from horizontal edge vectors", "technique", """
Work with pixel edges rather than pixels (pf1a p.44-45). Digitize a closed curve z(t) by round(z(t)) = (floor(x(t) + 1/2), floor(y(t) + 1/2)) (eq. (164)); after a slight perturbation the path runs along pixel edges and a pixel is inside iff its centre is inside the curve (Jordan curve theorem).
Store only horizontal edges as bit vectors H(y), one per row. Then H = B ^ B' where B' is the bitmap shifted by one row (eq. (166)), and conversely each row of the filled bitmap is a running XOR: B(y) = H(ymax) ^ H(ymax - 1) ^ ... ^ H(y+1) = H(ymin) ^ ... ^ H(y) (eq. (167)); the XOR of all H vectors is zero. Vertical edge vectors are redundant. Several contours superimposed toggle pixels at each crossing, giving even-odd fill (Fig. 18). Example: the ellipse (x/20)^2 + (y/10)^2 = 1 (eq. (165)).""",
  [R("applied-to", "algorithm-7-1-3t", "p.47 (moves of Algorithm T toggle H bits)")],
  [M("68U05", "relatedMatch"), A("10010147.10010371.10010372.10010373", "relatedMatch")],
  aliases=["even-odd fill", "H vectors", "edge-transition filling"])

C("algorithm-7-1-3t", "Algorithm 7.1.3T (Three-register algorithm for conics)", "algorithm", """
Contract (pf1a p.46-47): given integer points (x, y), (x', y') and an integer quadratic form Q(x, y) = a x^2 + b xy + c y^2 + d x + e y + f with Q(x, y) = F(x - 1/2, y - 1/2) for the conic F = 0 (eq. (168)), output the |x' - x| horizontal and |y' - y| vertical edges of the digitized arc from (x, y) to (x', y'). Assumptions: real endpoints on the conic; the arc is monotone in both coordinates; the integer endpoints are the rounded real ones; F < 0 on the left of travel; no grid edge contains two roots of Q (exercise 183).
Mechanism (Pitteway 1967): keep three registers Q, R, S holding Q and offset partial derivatives Q_x = 2ax + by + d, Q_y = bx + 2cy + e (eq. (169)); a unit move updates them by additions only (eq. (170)), e.g. a move up adds S to Q, b to R and 2c to S. T1 initialises according to the quadrant of travel; T2-T5 choose between the two allowed moves by the sign of Q; T6-T9 make the move and update; T10-T11 finish along a line when one coordinate is exhausted. Correctness in exercise 182.
Cost: one sign test and three additions per edge; faster when b = 0 (circles); straight lines need one register (exercise 185). Example: Q = 4x^2 + 16y^2 - 4x - 16y - 1595 from (20, 0) to (0, 10) (eqs. (171)). Moves right/left toggle a bit of H(y).""",
  [R("implements", "edge-parity-filling", "p.47 (H(y) update on horizontal moves)")],
  [M("68U05", "broadMatch"), A("10010147.10010371.10010372.10010373", "relatedMatch")],
  aliases=["Algorithm T (7.1.3)", "Pitteway's algorithm", "three-register algorithm"])

C("squine", "Squine (quadratic Bezier spline)", "mathematical-object", """
A closed piecewise-conic curve given by points z0, z1, ..., z_{2m} = z0 (pf1a p.48, Fig. 19 with 40 points): even-indexed points lie on the curve, odd-indexed ones are control points. Section S(z_{2j}, z_{2j+1}, z_{2j+2}) leaves z_{2j} heading toward z_{2j+1} and arrives at z_{2j+2} heading in direction z_{2j+2} - z_{2j+1}; if z_{2j} lies on the segment from z_{2j-1} to z_{2j+1} the curve passes smoothly. Exact definition in exercise 186; digitization by Algorithm T section by section (exercise 187), then filling. Drawing strokes of uniform apparent thickness is harder (Hobby 1989).""",
  [R("requires", "algorithm-7-1-3t", "p.48 (exercise 187)")],
  [M("65D17", "relatedMatch"), A("10010147.10010371.10010396.10010399", "relatedMatch")],
  aliases=["quadratic Bezier spline", "piecewise conic"])

# ---------------------------------------------------------------- branchless, MOR/MXOR, CRC (pp.48-51)

C("branchless-computation", "Branchless computation", "technique", """
Avoid unpredictable conditional branches on pipelined machines (pf1a p.48-49). Use conditional-set instructions (MMIX CSNZ, ZSZ) or masks: m = -[q != 0] by sign-smearing (NEGU m,q; OR m,m,q; SR m,m,63), then x = x ^ ((x ^ t) & m) installs t only when q != 0 (eq. (174)); eleven such instructions may beat three with a branch (eq. (173)).
Merge inner loop example: the straightforward loop has four conditional branches (three active per path); with CMP, CSN and arithmetic on the flag [x_i < y_j] the indices advance as i += [x_i < y_j], j += [x_i >= y_j], and a single combined test ii & jj & kk < 0 ends the loop (p.49).""",
  [R("requires", "bitwise-boolean-operations", "p.49 eq. (174)")],
  [M("68W01", "broadMatch"), M("68M07", "relatedMatch")],
  aliases=["branch-free code", "predication by masks"])

C("mor-mxor-instructions", "MMIX MOR and MXOR (8x8 Boolean matrix multiplication)", "machine", """
MMIX instructions treating an octabyte as an 8x8 bit matrix (pf1a p.50): for a byte a, MOR t,x,a sets t to the OR of the bytes x_j with a_j = 1, MXOR to their XOR; for a general octabyte y, byte t_j is that result for y_j, i.e. a Boolean (OR-AND) or GF(2) (XOR-AND) matrix product.
Uses in the section: with x = -1, MOR flags nonzero bytes in one instruction (replacing seven operations of (92)); two MORs reverse a word (eq. (66)); with permutation-matrix constants, MOR permutes bytes (t_j = x_{j pi}) or the bits inside every byte; four MORs and a MUX do a perfect shuffle in six cycles (eqs. (175)-(178)); XOR and MXOR implement addition and multiplication in GF(2^k), k <= 8 (exercise 1.3.1-37); MXOR carries the matrix steps of fast CRC computation (eq. (183)).""",
  [R("applied-to", "perfect-shuffle", "p.50 eq. (178)"),
   R("applied-to", "bit-reversal", "p.12 eq. (66)"),
   R("applied-to", "cyclic-redundancy-check", "p.51 eq. (183)")],
  [M("68M07", "relatedMatch"), M("12E20", "relatedMatch")],
  aliases=["MOR", "MXOR", "Boolean matrix multiplication instruction"])

C("cyclic-redundancy-check", "Cyclic redundancy check (CRC-16) by MXOR", "algorithm", """
Problem (pf1a p.51): append a 16-bit check to n bytes alpha_{n-1}..alpha_0 so that common transmission errors are detected (Peterson and Brown 1961). Read each byte as a polynomial alpha(x) = a7 x^7 + ... + a0 over GF(2) (eq. (179)) and take beta = (alpha_{n-1}(x) x^(8(n-1)) + ... + alpha_0(x)) x^16 mod p(x) with p(x) = x^16 + x^15 + x^2 + 1, as in MP3 (eq. (180)).
Bytewise method (Perez 1983; cf. Algorithm 4.6.1D): beta_m = ((beta_{m+1} << 8) & #ff00) ^ crc_table[(beta_{m+1} >> 8) ^ alpha_m] with a 256-entry table of alpha(x) x^16 mod p(x) (eq. (181)).
Eight bytes at a time: find 8x8 GF(2) matrices A and B with alpha(x) x^64 = (alpha A)(x) + (alpha B)(x) x^-8 (mod p(x) and 2) (eq. (182)), pad to a multiple of 8 bytes, and iterate: u = t A, v = t B (two MXORs), then form the new t by XOR-combining the next octabyte with u, a byte-shifted v and the carried byte c, and keep c = v & #ff (eq. (183)); the CRC is (t x^16 + c x^8) mod p(x). Running time (mu + 10) n/8 + O(1) (exercise 213).""",
  [R("implements", "mor-mxor-instructions", "p.51 eq. (183)")],
  [M("94B15", "relatedMatch"), A("10003033.10003083.10003095.10010752", "relatedMatch")],
  aliases=["CRC", "cyclic redundancy check"])

# ---------------------------------------------------------------- exercise-level concepts

C("nim", "Nim (game)", "puzzle", """
k piles of sticks; a move removes any positive number of sticks from one pile; a player with no move loses (pf1a exercise 9, p.52). The player to move can force a win iff a1 ^ ... ^ ak != 0 (answer 9, p.71, citing Bouton 1901-02): by the Sprague-Grundy rule of exercise 8 the piles are equivalent to a single pile of size a1 ^ ... ^ ak. The game gives the nim sum its name (p.2).""",
  [R("requires", "nim-sum", "exercise 9 p.52"),
   R("requires", "minimal-excludant", "answer 9 p.71")],
  [M("91A46", "broadMatch"), A("10003752.10010070.10010099.10010100", "relatedMatch")],
  aliases=["game of Nim"])

C("minimal-excludant", "Minimal excludant mex", "mathematical-object", """
mex(S) = min{k : k >= 0 and k not in S} for a finite set S of nonnegative integers (pf1a exercise 8, p.52). With x ^ S = {x ^ y : y in S}: if x = mex S and y = mex T then x ^ y = mex((S ^ y) U (x ^ T)) (exercise 8; answer p.71 cites Sprague 1936 and Grundy 1939). Basis of nim multiplication (exercise 10).""",
  [R("applied-to", "nim", "answer 9 p.71"),
   R("applied-to", "nim-multiplication", "exercise 10 p.52")],
  [M("91A46", "relatedMatch")],
  aliases=["mex", "Sprague-Grundy minimal excludant"])

C("nim-multiplication", "Nim multiplication (Conway's field)", "mathematical-object", """
x (x) y = mex{(x (x) j) ^ (i (x) y) ^ (i (x) j) : 0 <= i < x, 0 <= j < y} (pf1a exercise 10 [HM40], p.52). Claims to prove: nim sum ^ and nim product make the nonnegative integers a field (Conway's field); x, y < 2^(2^n) implies x (x) y < 2^(2^n), so there are subfields of order 2^(2^n); and 2^(2^n) (x) y = 2^(2^n) y for y < 2^(2^n); efficient computation is part of the exercise. The answer (p.71ff) builds the field laws step by step (cancellation, distributive law).""",
  [R("requires", "minimal-excludant", "exercise 10 p.52"),
   R("requires", "nim-sum", "exercise 10 p.52")],
  [O("A051775", "exactMatch"), M("12E20", "relatedMatch"), M("91A46", "relatedMatch")],
  aliases=["nim product", "Conway's field", "On_2"])

C("gospers-hack", "Gosper's hack", "algorithm", """
Seven operations u = x & -x; v = x + u; y = v + (((v ^ x) / u) >> 2) map a positive integer x to the least y > x with nu y = nu x (pf1a exercise 20 [21], p.54; answer 20, p.75). Use: generate all m-element subsets of an n-set (combinations), as bit patterns in increasing order. HAKMEM item 175 (MIT AI Memo 239, 1972); the text (p.4) credits it with opening eyes to fast nontrivial bitwise functions. Exercise 21 inverts it; exercise 22 asks for MMIX code without division.""",
  [R("requires", "rightmost-bit-operations", "exercise 20 (u = x & -x)"),
   R("requires", "sideways-addition", "answer 20 p.75 (nu y = nu x)")],
  [A("10002950.10003624.10003625.10003627", "relatedMatch"), M("05A05", "relatedMatch")],
  aliases=["HAKMEM 175", "snoob", "next combination bit trick"])

C("moody-hollis-maximal-cliques", "Moody-Hollis bitwise maximal-clique algorithm", "algorithm", """
Problem (pf1a exercise 132 [M27], p.62-63): list every maximal clique of a not-too-large graph on V = {0..n-1} (J. K. M. Moody and J. Hollis). Notation: rho_v = row v of the reflexive adjacency matrix (as a bit set), delta_v = 2^n - 1 - 2^v, sigma(U) = sum_{u in U} 2^u; tau(U) = AND over u of (rho_u if u in U, else delta_u). Part (a): U is a clique iff tau(U) = sigma(U).
Answer 132 (p.91-92): splitting each candidate word u into u & rho_k and u & delta_k vertex by vertex, keeping only maximal entries, leaves words that represent the maximal cliques; Algorithm M with subroutine Q does this in cache-friendly sequential workspace, partitioning like radix exchange sort (Algorithm 5.2.2R).""",
  [R("requires", "bitwise-boolean-operations", "exercise 132 p.62")],
  [M("05C69", "relatedMatch"), A("10002950.10003624.10003633.10010917", "relatedMatch")],
  aliases=["Algorithm M (7.1.3 answer 132)", "maximal cliques by bit vectors"])

C("range-minimum-query", "Range minimum query problem", "problem", """
Given A_1..A_n, determine k(i, j) with A_{k(i,j)} = min(A_i, ..., A_j) for any 1 <= i <= j <= n (pf1a exercise 150 [25], p.64). Algorithm 7.1.3V answers it after O(n) preprocessing: build the binary search tree of the keys in order of increasing value (a Cartesian tree, Vuillemin 1980); then k(i, j) is the nearest common ancestor of i and j (answer 150, treating equal elements as pairs (A_j, j)). Conversely any RMQ algorithm solves NCA (exercise 151).""",
  [R("reduces-to", "nearest-common-ancestor-problem", "answer 150 (via Cartesian tree)")],
  [M("68P05", "relatedMatch"), M("68P10", "relatedMatch")],
  aliases=["RMQ"])
