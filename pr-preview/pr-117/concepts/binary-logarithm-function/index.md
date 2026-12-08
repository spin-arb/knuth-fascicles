# Binary logarithm lambda x = floor(lg x)

> lambda x = floor(lg x), the position of the leftmost 1, computed by floating-point conversion, binary reduction, smearing or broadword methods; Lynch's test decides lambda x = lambda y in two operations.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/binary-logarithm-function/

Concept `binary-logarithm-function`, type mathematical-object.

# Binary logarithm lambda x = floor(lg x)

lambda x = floor(lg x), the position of the leftmost 1, computed by floating-point conversion, binary reduction, smearing or broadword methods; Lynch's test decides lambda x = lambda y in two operations.

- **Record**: `binary-logarithm-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binary-logarithm-function.toml))
- **Type**: mathematical-object
- **Aliases**: lambda, floor lg, most significant bit position, clz complement

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/), p. 10 (draft pagination); observed): lambda x = floor(lg x), the position of the leftmost 1, defined for positive integers (pf1a p.10; 4.6.3-(6)). Recurrence lambda 1 = 0, lambda(2x) = lambda(2x+1) = lambda(x) + 1 (eq. (54)). For a bit set X it gives max X.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.10
- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/), p. 22 (draft pagination); observed): Brodal's Algorithm B (p.22) restated: input 0 \< x \< 2^n with n = d 2^d. B1 reduces x below 2^(2^d) by conditional halvings of the exponent range, accumulating their sizes in lambda; B2 replicates the residue into d fields of 2^d bits; B3 clears in field j the positions marked by mu_{d,j}; B4 applies Lynch's test (58) in all fields at once, so the high bit of field j is bit j of lambda of the residue, by (96); B5 gathers the d flags into the top d bits with ceil(lg d) shift-adds; B6 adds them. Executed exactly as printed: exhaustive for d = 2 (n = 8) and d = 3 (n = 24), edge and random words for d = 4 (n = 64) and d = 5 (n = 160); answer 109 (rho via Algorithm B on x & -x) also executed.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.22 Algorithm B; p.88 answers 108-109; executed in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)
- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 88 (draft pagination); observed): Algorithm K (answer 110): for n = 2^(2^e) and 0 \<= x \< n it forms 2^x in O(e) steps using only constant shifts, with s-bit fields, s = 2^d, d = 2^e - e: stretch the low d bits of x so bit j fills field j (K1), XOR with the minterm masks mu_{d,j} (K2), AND-compress so that one bit 2^(x mod s) survives (K3), then replicate and select by the high bits of x with masks mu_{2^e,j} (K4). Executed as printed for e = 2 (n = 16) and e = 3 (n = 256) on every x, and for e = 4 (n = 65536) on 4696 values of x.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.88-89 answer 110; executed in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/), p. 10 (draft pagination); observed): Computation: float and extract the exponent (MMIX FLOTU, SUB, SR; 6 cycles; eq. (55)); binary reduction on a 2^d-bit word: lambda += 2^k and x \>\>= 2^k whenever x \>\> 2^k != 0, k = d-1 down to 0, finishing with a 256-entry table (eq. (56)); isolate the leftmost 1 by smearing right y |= y \>\> 2^k (0 \<= k \< d) then y ^ (y \>\> 1) (eq. (57), Warren). Lynch's test (2006): for unsigned x, y, lambda x = lambda y iff x ^ y \<= x & y (eq. (58)). Broadword: Fredman-Willard O(1) with multiplications (eq. (95)); Brodal's multiplication-free O(log log n) Algorithm B, based on lambda x = \[lambda x = lambda(x & ~mu0)\] + 2\[lambda x = lambda(x & ~mu1)\] + ... (eq. (96)); Algorithm K (answer 110) computes 1 \<\< lambda x in O(log log n) constant-shift steps.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.10, p.11, p.2, p.22
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/exercises/), p. 88 (draft pagination); observed): Memory-free finish for (56) (answer 107): one more conditional 4-bit reduction leaves 1 \<= y \< 16, and lambda y is read from a 2-bit-per-entry table packed into the 32-bit constant #ffffaa50, shifted right by 2y; executed, equal to lambda on all test words.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.88 answer 107; executed in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/), p. 11 (draft pagination); observed): Lower bound: more than lg d nonshift steps when n = d 2^d \> 2 (Corollary L). No two-operation analogue of x & -x exists for the leftmost 1 (p.11).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz) p.11
- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/), p. 11 (draft pagination); provisional): Lynch's test (58) was executed exhaustively on all pairs of positive 10-bit integers and on random 64-bit pairs, including pairs forced to share lambda. Derived remark: at x = y = 0 the test returns true although lambda 0 is undefined, so a caller must exclude 0.
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/magic-masks/) | (observed) | pf1a p.22 eq. (96) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| → variant-of | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/ruler-function/) | (provisional) | judgement: dual function (leftmost versus rightmost 1), p.10 |
| ← solved by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/algorithm-7-1-3b/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.35 step V1 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/corollary-7-1-3l/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| ← solved by | [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/fredman-willard-msb/) | (observed) | pf1a p.22 eq. (95) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/sideways-heap/) | (observed) | pf1a p.33 eq. (138) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/concepts/zero-byte-test/) | (observed) | pf1a p.20 (lambda t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4b.textxt:6`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/errata/#err4b-textxt-6) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/works/v4b/) | p. x, line $-3$ | math | Changes the worked example of the nu, lambda and rho functions from the argument 10 to 18 (whose binary logarithm is 4 rather than 3); the old values were also correct, so this is an amelioration. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [broadword-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/research/inventory/broadword-operative-readback/) | `research/inventory/broadword-operative-readback/` | 3 observation, 2 operation, 1 obstruction | 1 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/oeis/) | [`A000523`](https://oeis.org/A000523) | exact match | (provisional) | OEIS A000523 name read 2026-12-04: 'a(n) = floor(log_2(n)).'; match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/oeis/) | [`A053644`](https://oeis.org/A053644) | related | (provisional) | OEIS A053644 name read 2026-12-04: 'Most significant bit of n, msb(n); largest power of 2 less than or equal to n; write n in binary and change all but the first digit to zero.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | related | (provisional) | code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/wikidata/) | [`Q5449888`](https://www.wikidata.org/wiki/Q5449888) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Find first set' is about Q5449888 ('find first set and related operations') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/wikipedia/) | [`en:Find_first_set`](https://en.wikipedia.org/wiki/Find_first_set) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/wikidata/) | [`Q581168`](https://www.wikidata.org/wiki/Q581168) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Binary logarithm' is about Q581168 ('binary logarithm') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-117/classifications/wikipedia/) | [`en:Binary_logarithm`](https://en.wikipedia.org/wiki/Binary_logarithm) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
