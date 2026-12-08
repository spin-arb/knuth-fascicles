# Nim multiplication (Conway's field)

> Conway's recursive nim product, defined with mex and nim sums, which with nim addition makes the nonnegative integers a field with subfields of order 2^(2^n); computed by Fermat-power splitting, by Knuth's recursive GF(2) matrices Q_n or by one MXOR per power of two, with Lenstra's halving division 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/nim-multiplication/

Concept `nim-multiplication`, type mathematical-object.

# Nim multiplication (Conway's field)

Conway's recursive nim product, defined with mex and nim sums, which with nim addition makes the nonnegative integers a field with subfields of order 2^(2^n); computed by Fermat-power splitting, by Knuth's recursive GF(2) matrices Q_n or by one MXOR per power of two, with Lenstra's halving division and his criterion for when the nim and ordinary products agree.

- **Record**: `nim-multiplication` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nim-multiplication.toml))
- **Type**: mathematical-object
- **Aliases**: nim product, Conway's field, On_2

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 52 (draft pagination); observed): x (x) y = mex{(x (x) j) ^ (i (x) y) ^ (i (x) j) : 0 \<= i \< x, 0 \<= j \< y} (pf1a exercise 10 \[HM40\], p.52). Claims to prove: nim sum ^ and nim product make the nonnegative integers a field (Conway's field); x, y \< 2^(2^n) implies x (x) y \< 2^(2^n), so there are subfields of order 2^(2^n); and 2^(2^n) (x) y = 2^(2^n) y for y \< 2^(2^n); efficient computation is part of the exercise. The answer (p.71ff) builds the field laws step by step (cancellation, distributive law).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.52, p.71
- **assumption** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 72 (draft pagination); provisional): Convention not stated in the source and fixed by execution: block bits are listed most significant first and Q_n multiplies ROW vectors (y = x Q_n), so row i of Q_n is the image of the i-th most significant bit of the block, the same layout as an MXOR matrix operand. The column-vector reading y = Q_n x agrees for the symmetric Q_1 but fails from Q_2 on. Under the row-vector reading the recursion reproduces x (x) 2^n for all n \< 32 on random 64-bit words.
  Evidence: [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt (first attempt failed under the column reading; see LOG.md)

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 73 (draft pagination); observed): Division (exercise 12 \[M26\]; answer 12, due to H. W. Lenstra, Jr., Seminaire de Theorie des Nombres, Bordeaux 1977-1978, expose 11, exercise 5): for x = F a + b with F = 2^(2^n) and a, b \< F, the conjugate-like product x' = x (x) (x XOR a) lies below F, and x' = (2^(2^n - 1) (x) a (x) a) XOR (b (x) (a XOR b)). So 1/x = (1/x') (x) (x XOR a): one multiplication halves the width, and recursion reaches a bit. Exercise 12's hint states the same bound as x (x) (x XOR (x \>\> 2^n)) \< 2^(2^n) for x \< 2^(2^(n+1)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.52 (exercise 12), p.73 (answer 12)
- **construction** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 72 (draft pagination); observed): Multiplication by 2^n as a GF(2) matrix: write n = 2^m + r with 0 \<= r \< 2^m; Q_n is 2^(m+1) x 2^(m+1) and acts independently on every block of 2^(m+1) bits. Q_0 = R_0 = (1); Q_(2^m + r) = \[\[I, R_m\], \[I, 0\]\] times the block diagonal of copies of Q_r; R_(m+1) = \[\[R_m, R_m^2\], \[R_m, 0\]\] = Q_(2^(m+1) - 1). Printed values: Q_1 = ((1,1),(1,0)), so (...x1 x0) (x) 2 has y0 = x1, y1 = x1 XOR x0, y2 = x3, y3 = x3 XOR x2, ...; Q_2 = (1011, 0110, 1000, 0100) and Q_3 = Q_2 diag(Q_1, Q_1) = (1101, 1011, 1100, 1000) = R_2 (rows listed top to bottom).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.72 (answer 10)
- **construction** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 73 (draft pagination); observed): One MMIX instruction per power of two: for any 64-bit x and 1 \<= j \<= 7, MXOR y,q_j,x gives y = x (x) 2^j with q_1 = #c08030200c080302, q_2 = #b06080400b060804, q_3 = #d0b0c0800d0b0c08, q_4 = #8d4b2c1880402010, q_5 = #c68d342cc0803020, q_6 = #b9678d4bb0608040, q_7 = #deb9c68dd0b0c080. Executed: all seven correct on every byte and 500 random octabytes.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.73 (answer 10); executed by [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 72 (draft pagination); observed): With F = 2^(2^n): if 0 \<= x, y \< F then x (x) y \< F (so {0..F-1} is a subfield of order 2^(2^n)); F (x) y = F y (ordinary product) for y \< F; and F (x) F = (3/2) F. Proof idea: reduce to x = 2^a, y = 2^b by distributivity, split a = 2^p + a', b = 2^q + b' and induct on n; for F (x) y choose x' per y' to exclude each block \[F y', F(y'+1) - 1\]; for F (x) F use that x (x) x = y (x) y forces x = y and that msb(x (x) x) = msb(x).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.72 (answer 10 (v))
- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 73 (draft pagination); observed): Lenstra's characterisation (exercise 11 \[M26\], H. W. Lenstra 1978): for m = 2^(a_s) + ... + 2^(a_1) and n = 2^(b_t) + ... + 2^(b_1) (distinct exponents), m (x) n = mn (ordinary product) iff (a_s | ... | a_1) & (b_t | ... | b_1) = 0: the bitwise OR of m's exponents and that of n's exponents share no bit.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.52 (exercise 11), p.73 (answer 11); checked for all 1 <= m, n < 256 and 3000 random 20-bit pairs by [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 72 (draft pagination); provisional): Consequences used for computation (derived by us from answer 10 (v), checked by execution): for x = a F + b, y = c F + d with a, b, c, d \< F = 2^(2^n), F (x) F = F + F/2 gives x (x) y = ((ac + ad + bc) F) XOR (bd + ac (x) 2^(2^n - 1)), all products of half-width operands being nim products; recursing on halves down to single bits (where F (x) F = 3 = F XOR 1) gives a complete multiplier using four half-width products plus one product by the constant 2^(2^n - 1) per level. Also every 2^(8k) is the ordinary product of distinct Fermat 2-powers, so x (x) c = XOR_k (x_k (x) c) 2^(8k) for a byte c and bytes x_k: multiplication by a byte constant acts bytewise.
  Evidence: [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt (mex table == recursion for x, y < 64; field laws on 0..255 and 300 random 64-bit triples)
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 73 (draft pagination); provisional): Why the constants are what they are (derived by us): byte i of q_j is 2^i (x) 2^j, i.e. q_j is the 8 x 8 GF(2) matrix of multiplication by 2^j on a byte, and MXOR applies it to every byte of x at once (valid because byte constants act bytewise, see above). The same recipe, byte i = 2^i (x) c, gives a single-MXOR multiplier for any byte constant c (checked for all 256 c).
  Evidence: [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 71 (draft pagination); observed): Field laws, in the order answer 10 builds them (writing xy, x+y for nim product and sum): (i) commutativity, 0y = 0, 1y = y; (ii) for x' \< x, y' \< y the mex definition forces xy + xy' + x'y + x'y' != 0, so xy != 0 when x, y != 0, and more generally xy = mex{xj + iy + ij : i in S, j in T} whenever x = mex S, y = mex T for arbitrary finite S, T; (iii) distributivity (x+y)z = xz + yz by induction on the ordinary sum x + y + z, giving cancellation xz = yz =\> x = y or z = 0; (iv) associativity by a similar induction. (Our gloss: inverses then exist inside each finite subfield by cancellation, since x -\> xz is injective there.)
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) pp.71-72 (answer 10 (i)-(iv))

### Cost and measurements

- **data** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 73 (draft pagination); provisional): Checks of the division method (ours): x' \< F and both expressions for x' agree for every x \< 2^16; x (x) (1/x) = 1 for all 0 \< x \< 2^16 and 500 random 64-bit x; the result equals x^(2^64 - 2) computed by repeated squaring in GF(2^64) for 60 random x.
  Evidence: [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 72 (draft pagination); observed): Inside {0..15}, distributivity reduces x (x) y to sums of x (x) 1, 2, 4, 8, with 2 (x) 2 = 3, 2 (x) 4 = 8, 4 (x) 4 = 6, and 8 = 2 (x) 4 so 2 (x) 8 = 12, 4 (x) 8 = 11, 8 (x) 8 = 13. Reproduced by the literal mex definition, which also reproduces the first 55 terms of OEIS A051775.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.72; reproduced by [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt

### History

- **history** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 73 (draft pagination); observed): Conway, On Numbers and Games (1976), Chapter 6, shows that these definitions give an algebraically closed field over the ordinal numbers (cited in answer 10).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.73

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/minimal-excludant/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| → requires | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/nim-sum/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Minimal excludant mex](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/minimal-excludant/) | (observed) | pf1a exercise 10 p.52 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/nim/) | (observed) | pf1a exercise 13 p.52; answer 13 p.73 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [nim-field-operative](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/research/inventory/nim-field-operative/) | `research/inventory/nim-field-operative/` | 1 observation, 1 obstruction, 1 operation, 1 conjecture | 1 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/oeis/) | [`A051775`](https://oeis.org/A051775) | exact match | (provisional) | OEIS A051775 name read 2026-12-04: 'Table T(n,m) = Nim-product of n and m, read by antidiagonals, for n >= 0, m >= 0.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/msc2020/) | [`12E20`](https://zbmath.org/classification/?q=cc%3A12E20) Finite fields (field-theoretic aspects) | related | (provisional) | code and label 'Finite fields (field-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/msc2020/) | [`91A46`](https://zbmath.org/classification/?q=cc%3A91A46) Combinatorial games | related | (provisional) | code and label 'Combinatorial games' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/wikidata/) | [`Q2392819`](https://www.wikidata.org/wiki/Q2392819) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Nimber' is about Q2392819 ('nimber') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/wikipedia/) | [`en:Nimber`](https://en.wikipedia.org/wiki/Nimber) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
