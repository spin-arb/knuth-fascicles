# Ruler function rho x

> rho x, the number of trailing zeros of x (largest k with 2^k dividing x), with its recurrences, its link to sideways addition and three computation methods; needs Omega(log log n) broadword steps.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/ruler-function/

Concept `ruler-function`, type mathematical-object.

# Ruler function rho x

rho x, the number of trailing zeros of x (largest k with 2^k dividing x), with its recurrences, its link to sideways addition and three computation methods; needs Omega(log log n) broadword steps.

- **Record**: `ruler-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ruler-function.toml))
- **Type**: mathematical-object
- **Aliases**: rho, trailing zero count, 2-adic valuation, binary valuation, ctz

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 8 (draft pagination); observed): rho x = number of trailing zeros = largest k with 2^k dividing x (x != 0); rho 0 = infinity (pf1a p.8). Recurrence rho(2x+1) = 0, rho(2x) = rho(x) + 1 (eq. (44)); rho(x - y) = rho(x ^ y) (eq. (45)); with sideways addition rho x = 1 + nu(x-1) - nu x, hence sum_{1\<=k\<=n} rho k = n - nu n (p.11, eq. (61)). Dual of lambda (leftmost 1). For a bit set X, rho gives min X.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.8, p.11
- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 10 (draft pagination); observed): De Bruijn multiplication (52): with y = x & -x = 2^(rho x), (a\*y mod 2^64) \>\> 58 is the 6-bit window of the multiplier a that starts rho x places below its top bit (zeros entering from the right); a works exactly when the 64 windows for rho = 0..63 are distinct, and decode is then the inverse of the window map. The printed 64-entry table (53) for a = #03f79d71b4ca8b09 was re-derived entry for entry as that inverse, and (52)+(53) returned rho x on all 64 powers of 2 and random words.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.10 (52)-(53); executed in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)
- **assumption** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/exercises/), p. 77 (draft pagination); observed): x = 0: the mask method (49)/(50) returns 2^d - 1 (63 at 64 bits) and (52) returns decode\[0\] = 0 (the latter derived by execution). Answer 30 repairs (50) either by a final conditional set of 64 when x = 0, or by replacing its last two mask steps (mu_1, mu_0) with a 4-entry nibble table packed in the constant #300020104 indexed by four times the residual power of 2; for (51) it suffices that rhotab\[0\] = 8. All three were executed: rho 0 = 64 and rho unchanged elsewhere.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.77 answer 30; executed in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 9 (draft pagination); observed): Computation (p.9-10): (a) MMIX two instructions SUBU t,x,1; SADD rho,t,x (Dallos; popcount of ~x & (x-1)) (eq. (46)); (b) with y = x & -x, binary search with magic masks: rho x = \[y & mu0 = 0\] + 2\[y & mu1 = 0\] + 4\[y & mu2 = 0\] + ... (eq. (49)), 2^d-bit version in d conditional sets, MMIX (50) or a short table finish (51); (c) de Bruijn multiplication: decode\[((a\*y) mod 2^64) \>\> 58\] with a 64-bit de Bruijn-cycle constant a (e.g. Martin's #03f79d71b4ca8b09) and a 64-byte decode table (eqs. (52)-(53); Lauter 1997, Leiserson-Prokop-Randall, Seal 1994). Anomaly at x = 0 needs correction (exercise 30). Also via Lynch's lambda test and broadword methods.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.9-10

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 8 (draft pagination); observed): Lower bounds: more than lg d nonshift steps in an n-bit broadword chain when n = d 2^d (Theorem R); at least lg lg n - e steps on a basic RAM with memory n^(1-2^-e) (Theorem R').
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.8
- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 10 (draft pagination); provisional): Derived (not in the source): the number of 2^d-bit multipliers a for which (52) is a valid ruler-function method is 2^(2^(d-1)-d+1); for 64-bit words (d = 6) this is 2^27 = 134,217,728. Proof idea: the 2^d windows are those of the string a followed by d-1 zeros, so a is valid iff that string is a linearised binary de Bruijn sequence of order d; each of the 2^(2^(d-1)-d) de Bruijn cycles (BEST theorem, exercise 2.3.4.2-23) contains the (d-1)-string 0...0 exactly twice, giving two cut points. The two cases are the multipliers whose top d bits are 0^d and those whose top d bits are 0^(d-1)1, in equal numbers. Checked by exhaustive search for d = 2, 3, 4 (2, 4, 32) and depth-first search for d = 5 (4096).
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)

### History

- **history** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 10 (draft pagination); provisional): Derived finding: the constant the draft attributes to M. H. Martin (#03f79d71b4ca8b09, with reference to exercise 3.2.2-17) is a valid de Bruijn multiplier but is not the greedy prefer-one sequence of order 6 started from 000000 (Martin's 1934 rule as usually stated): the two agree on their leading 47 bits and differ from bit 47 on (prefer-one gives #03f79d71b4cb0a89, also a valid multiplier). The printed cycle is also no rotation of the lexicographically least (FKM, Algorithm F of 7.2.1.1) cycle, its complement, its reversal or its complemented reversal. What exercise 3.2.2-17 says about the constant is unknown here (Volume 2 is not a freely available source).
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt)
- **history** ([pf1a](https://spin-arb.github.io/knuth-fascicles/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/), p. 10 (draft pagination); observed): Errata: the printed fascicle amends the attribution after (53) (err4f1, amendment for 4f1 p.10 dated 2010-05-26): the technique is credited to Luther Woodrum of IBM in 1967 (unpublished), with many later independent rediscoveries, replacing the draft's credit to Lauter (1997), Leiserson-Prokop-Randall and Seal (1994).
  Evidence: sources/knuth/errata/err4f1.textxt (\amendpage 4f1.10, 10.05.26); draft wording at [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz) p.10

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/concepts/magic-masks/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| → requires | [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/concepts/de-bruijn-cycle/) | (observed) | pf1a p.10 eq. (52) (exercise 2.3.4.2-23) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| → requires | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/concepts/rightmost-bit-operations/) | (observed) | pf1a p.9 eq. (37) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-3r/) | (observed) | pf1a p.28 Program R (u = rho t via SADD) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.35 step V2 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← has variant | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/concepts/binary-logarithm-function/) | (provisional) | judgement: dual function (leftmost versus rightmost 1), p.10; second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), p.10, p.11: kept provisional: 'variant-of' relates algorithms ([`inventory/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/README.md)) and both records are functions; p.11 presents the leftmost 1 bit as the harder analogue of the rightmost, a dual rather than a variant |
| ← approached by | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/concepts/magic-masks/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Navigation pile](https://spin-arb.github.io/knuth-fascicles/concepts/navigation-pile/) | (observed) | pf1a p.35 (pointer j needs rho j bits) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/concepts/rightmost-bit-operations/) | (observed) | pf1a p.8-9 (x & -x then identify the bit) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/concepts/sideways-heap/) | (observed) | pf1a p.32-33 eqs. (134)-(137) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-3r-prime/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-3r/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/concepts/zero-byte-test/) | (observed) | pf1a p.20 (rho t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:106`](https://spin-arb.github.io/knuth-fascicles/errata/#all4a-pre-ps-gz-106) | [v4a](https://spin-arb.github.io/knuth-fascicles/works/v4a/) | p. 140, replacement for line -3 | math | Line -3 of page 140 is replaced by formula (44) defining the ruler function recursively on even and odd arguments. | (observed) |
| [`err4b.textxt:6`](https://spin-arb.github.io/knuth-fascicles/errata/#err4b-textxt-6) | [v4b](https://spin-arb.github.io/knuth-fascicles/works/v4b/) | p. x, line $-3$ | math | Changes the worked example of the nu, lambda and rho functions from the argument 10 to 18 (whose binary logarithm is 4 rather than 3); the old values were also correct, so this is an amelioration. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [broadword-operative-readback](https://spin-arb.github.io/knuth-fascicles/research/inventory/broadword-operative-readback/) | `research/inventory/broadword-operative-readback/` | 3 observation, 2 operation, 1 obstruction | 1 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A007814`](https://oeis.org/A007814) | exact match | (observed) | OEIS A007814 name 'Exponent of highest power of 2 dividing n, a.k.a. the binary carry sequence, the ruler sequence, or the 2-adic valuation of n.' read 2026-12-08 (oeis.org JSON); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: the ruler function rho x, the number of trailing zeros of x; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A007814 name read 2026-12-04: 'Exponent of highest power of 2 dividing n, a.k.a. the binary carry sequence, the ruler sequence, or the 2-adic valuation of n.'; match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A001511`](https://oeis.org/A001511) | close match | (observed) | OEIS A001511 name 'The ruler function: exponent of the highest power of 2 dividing 2n. Equivalently, the 2-adic valuation of 2n.' read 2026-12-08 (oeis.org JSON); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: the ruler function rho x, the number of trailing zeros of x; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A001511 name read 2026-12-04: 'The ruler function: exponent of the highest power of 2 dividing 2n. Equivalently, the 2-adic valuation of 2n.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | related | (observed) | code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: the ruler function rho x, the number of trailing zeros of x; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q5449888`](https://www.wikidata.org/wiki/Q5449888) | broader external class | (observed) | item Q5449888 'find first set and related operations', enwiki sitelink 'Find first set', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: the ruler function rho x, the number of trailing zeros of x; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Find first set' is about Q5449888 ('find first set and related operations') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Find_first_set`](https://en.wikipedia.org/wiki/Find_first_set) | broader external class | (observed) | 'Find first set' is the enwiki sitelink of Q5449888 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.8: the ruler function rho x, the number of trailing zeros of x; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
