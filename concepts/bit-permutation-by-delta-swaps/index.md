# Arbitrary bit permutation by 2d-1 delta-swaps

> Any permutation of the 2^d bits of a register is achieved by 2d-1 delta-swaps at distances 1, 2, ..., 2^(d-1), ..., 2, 1, with masks read off a Benes permutation network.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/bit-permutation-by-delta-swaps/

Concept `bit-permutation-by-delta-swaps`, type technique.

# Arbitrary bit permutation by 2d-1 delta-swaps

Any permutation of the 2^d bits of a register is achieved by 2d-1 delta-swaps at distances 1, 2, ..., 2^(d-1), ..., 2, 1, with masks read off a Benes permutation network.

- **Record**: `bit-permutation-by-delta-swaps` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bit-permutation-by-delta-swaps.toml))
- **Type**: technique
- **Aliases**: Benes bit permutation, eq. 7.1.3-(71)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 13 (draft pagination); provisional): From permutation to masks (editorial bridge, pp.13-15 with exercise 51): route the permutation through P(2^d) as in permutation-network (bit j = line j; new bit j must be old bit j pi); the first-column crossbars give theta_0, the middle column theta_{d-1}, the last column theta^_0, and in general a crossbar exchanging lines j and j + 2^k sets bit j of the mask of the corresponding 2^k-swap (bit k of j is 0, so every mask is a submask of mu_{d,k}). Inner masks interleave by the zipper (answer 51(b)). Execute the eleven (in general 2d-1) delta-swaps (69) in the order theta_0, ..., theta_{d-1}, theta^_{d-2}, ..., theta^_0; skip any stage whose mask is 0; to invert, run the same stages in reverse order.
  Evidence: editorial reconstruction from [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.13 (71), p.14-15, p.56 (exercise 51 statement), p.80 (answer 51(b)), p.82 (answer 62); executed by [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py) on all 8-bit and random 16- to 64-bit permutations, bitwise (69)/(71) agreeing with a line simulation; no second reader; second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: a router written from this procedure realises random permutations for d = 1..6 (300 each, 200 at d = 6) with 2d-1 delta-swaps (69), every mask a submask of mu_(d,k), inverse by reversed stages; (69) and (71) read on the p.13 render; stays provisional (editorial reconstruction) ([`research/verify/pf1a-broadword-second-reader/tools/check_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_a.py), [`research/verify/pf1a-broadword-second-reader/data/check_a-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_a-output.txt))
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 80 (draft pagination); observed): Fewer swaps for permutations of index digits (answer 53): if j pi permutes the d binary digits of j by a digit permutation with t cycles, write it as d - t transpositions (u v), u \< v; each is one (2^v - 2^u)-swap with mask mu_{d,v} & ~mu_{d,u}. So the 8x8 transpose (transpositions (0,3), (1,4), (2,5)) is the 7-, 14- and 28-swap of p.15, in any order, and a 2^d-bit perfect shuffle takes d - 1 swaps; Steele's alternative does a 2^k-swap with mask mu_{d,k+1} & ~mu_{d,k} for d-1 \> k \>= 0 (executed in decreasing k).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.56 (exercise 53), p.80 (answer 53), p.15; the 8x8 case and Steele's shuffle for d = 2..6 executed by [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py)

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 13 (draft pagination); observed): Statement (pf1a p.13, eq. (71)): for every permutation of the 2^d bits of a register there are masks theta_0..theta_{d-1} and theta^_{d-2}..theta^_0 such that delta-swaps at distances 2^0, 2^1, ..., 2^(d-1), ..., 2^1, 2^0 with those masks produce it; for 64 bits, 11 swaps.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.13
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): Proof and construction: the recursive permutation network of Fig. 12 (Duguid-Le Corre, Benes) routed at each level by following the even cycles of the input-pair/output-pair graph (pp.14-15); crossbar settings become mask bits; an all-zero mask lets its stage be skipped; positions where input equals output can be kept inactive, so the 64-bit method also serves a 60-bit register.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.14-15

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 80 (draft pagination); observed): Index-digit masks (answer 52), with j = (j5 ... j0)_2, mu_k = mu_{6,k} and mu_{-1} = 0. (a) Perfect shuffle j pi = (j0 j5 j4 j3 j2 j1)_2: theta_k = mu_{6,k} & mu_5 and theta^_k = mu_{6,k} & (mu_{k+1} xor mu_{k-1}) for 0 \<= k \< 5, theta_5 = theta_4; the other shuffle (x31 x63 ... x0 x32)_2 changes only theta^_0 to mu_{6,0} & ~mu_1. (b) 8x8 transpose j pi = (j2 j1 j0 j5 j4 j3)_2: theta_0 = theta_3 = theta^_0 = mu_{6,0} & mu_3, theta_1 = theta_4 = theta^_1 = mu_{6,1} & mu_4, theta_2 = theta_5 = theta^_2 = mu_{6,2} & mu_5, theta^_3 = theta^_4 = 0. (c) 4x16 transpose (j1 j0 j5 j4 j3 j2)_2: theta_0 = mu_{6,0} & mu_4, theta_1 = mu_{6,1} & mu_5, theta_2 = theta_4 = mu_{6,2} & mu_4, theta_3 = theta_5 = mu_{6,3} & mu_5, theta^_0 = mu_{6,0} & mu_2, theta^_1 = mu_{6,1} & mu_3, theta^_2 = theta^_0 xor theta_2, theta^_3 = theta^_1 xor theta_3, theta^_4 = 0. (d) digit reversal (j0 j1 j2 j3 j4 j5)_2 (the FFT permutation): theta_k = mu_{6,k} & mu_{5-k} for 0 \<= k \<= 5, theta^_k = theta_k for 0 \<= k \<= 2, theta^_3 = theta^_4 = 0. Example of the mu form: mu_{6,5} & mu_0 = #55555555.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.56 (exercise 52), p.80 (answer 52, glyphs read in a 300 dpi render); every listed sequence was executed through (71) and produces its stated permutation ([`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py)); the theta_5 glyph reads theta_4 (theta^_4 would violate theta_5 within mu_{6,5})
- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 80 (draft pagination); observed): XOR and rotation (answer 51): for j pi = j xor c with c = (c_{d-1} ... c_0)_2, necessarily theta_{d-1} = c_{d-1} mu_{d,d-1}, and theta_k = c_k mu_{d,k} xor theta^_k with theta^_k any submask of mu_{d,k}; taking all theta^_k = 0 omits the second half of (71). Reversal is c = 2^d - 1. For the cyclic right shift j pi = (j + c) mod 2^d the mask sets Theta(d,c) satisfy the zipper recursion of permutation-network, with (theta_0, theta^_0, c', c'') = (mu_{d,0}, 0, ceil(c/2), floor(c/2)) or (0, mu_{d,0}, floor(c/2), ceil(c/2)) when c is odd (one cycle) and theta_0 = theta^_0 any submask of mu_{d,0}, c' = c'' = c/2 when c is even (2^(d-1) double bonds); lg |Theta(d,c)| = 2^(d-1)(d-1) - sum_{k=1}^{d-1} (2^(d-k) - 1)(2^(k-1) - |2^(k-1) - c mod 2^k|). Here too theta^_k = 0 suffices.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.56 (exercise 51), p.80 (answer 51); part (a) with theta^ = 0 executed for c = 0, 1, 37, 63 by [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py)

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 15 (draft pagination); observed): Special cases beat it: transposing an 8x8 bit matrix needs nine swaps by (71) (exercise 52) but three (distances 7, 14, 28) suffice (p.15); a perfect shuffle needs d-1 swaps (exercise 53). Exercise 61 \[46\] (no answer printed) asks whether deciding realizability with at least one zero mask in this recursive method is NP-hard.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.15

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Delta-swap](https://spin-arb.github.io/knuth-fascicles/concepts/delta-swap/) | (observed) | pf1a p.13 eq. (71) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| → implements | [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/concepts/permutation-network/) | (observed) | pf1a p.13-15 Fig. 12 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/concepts/magic-masks/) | (observed) | pf1a p.56 exercise 51 (theta_k, theta^_k contained in mu_{d,k}) and p.80 answers 51-53 (masks written in mu form) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/concepts/bit-mapping-by-cyclic-delta-shifts/) | (observed) | pf1a p.17 (mappings, not only permutations) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)](https://spin-arb.github.io/knuth-fascicles/concepts/bit-mapping-by-cyclic-delta-shifts/) | (observed) | pf1a p.17 (final permutation step uses (71)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/concepts/bit-reversal/) | (provisional) | judgement: reversal is one particular bit permutation (p.13); second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), p.12, p.13: kept provisional: p.13 says the reversal methods 'can be extended' to arbitrary bit permutations, but this record also covers reversal by MOR and by multiplications, so it is not a strict special case of the delta-swap technique |
| ← specialised by | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/concepts/perfect-shuffle/) | (observed) | pf1a p.16 (d-1 swaps instead of 2d-1) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/concepts/permutation-network/) | (observed) | pf1a p.13-15 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [benes-operative-readback](https://spin-arb.github.io/knuth-fascicles/research/inventory/benes-operative-readback/) | `research/inventory/benes-operative-readback/` | 2 observation, 1 operation, 1 obstruction | 1 |
| [pf1a-broadword-second-reader](https://spin-arb.github.io/knuth-fascicles/research/verify/pf1a-broadword-second-reader/) | `research/verify/pf1a-broadword-second-reader/` | 4 observation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.13: 'Bit permutation in general': the delta-swap methods extend to any permutation of the bits of a register, with masks from a permutation network; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.13: 'Bit permutation in general': the delta-swap methods extend to any permutation of the bits of a register, with masks from a permutation network; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q4418086`](https://www.wikidata.org/wiki/Q4418086) | related | (provisional) | Wikidata item 'Clos network' (kind of multistage circuit-switching network), enwiki sitelink en:Clos_network, fetched from Special:EntityData rev 2571852225 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: masks read off a Benes network; enwiki 'Beneš network' redirects to the Clos network article (data/wikidata-pages-lookup.json) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Clos_network`](https://en.wikipedia.org/wiki/Clos_network) | related | (provisional) | enwiki sitelink of Wikidata Q4418086 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: masks read off a Benes network; enwiki 'Beneš network' redirects to the Clos network article (data/wikidata-pages-lookup.json) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
