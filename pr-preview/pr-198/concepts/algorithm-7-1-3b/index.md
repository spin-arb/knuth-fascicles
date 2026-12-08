# Algorithm 7.1.3B (Binary logarithm, Brodal)

> Brodal's multiplication-free broadword computation of floor(lg x) in O(log log n) steps: scale down, replicate into fields, test all candidate bit positions of the answer in parallel, compress the flags.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-1-3b/

Concept `algorithm-7-1-3b`, type algorithm.

# Algorithm 7.1.3B (Binary logarithm, Brodal)

Brodal's multiplication-free broadword computation of floor(lg x) in O(log log n) steps: scale down, replicate into fields, test all candidate bit positions of the answer in parallel, compress the flags.

- **Record**: `algorithm-7-1-3b` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-3b.toml))
- **Type**: algorithm
- **Aliases**: Algorithm B (7.1.3), Brodal's algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 22 (draft pagination); observed): Contract (pf1a p.22): with n-bit operations, n = d 2^d, compute lambda x = floor(lg x) for 0 \< x \< 2^n, using no multiplication and O(log log n) broadword steps (G. Brodal 1997).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz) p.22

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 20 (draft pagination); observed): Steps: B1 scale down: lambda = 0; for k = ceil(lg n)-1 down to d, if x \>= 2^(2^k) add 2^k to lambda and shift x right by 2^k (now x \< 2^(2^d)). B2 replicate x into d fields of 2^d bits (x |= x \<\< 2^(d+k), 0 \<= k \< ceil(lg d)). B3 y = x & (field-wise complemented masks ~mu_{d,d-1} ... ~mu_{d,0}), so field k holds x & ~mu_{d,k}. B4 compare all fields at once: an h-masked field test in the style of (91), h holding the top bit of each 2^d-bit field, applies Lynch's relation (58) to flag the fields where lambda(x & ~mu_k) = lambda x. B5 compress the d flags into adjacent bits by ceil(lg d) shift-add steps. B6 lambda += t \>\> (n - d).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz) p.20, p.11
- **invariant** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 22 (draft pagination); observed): Invariant: after B1, the remaining task is to add floor(lg x); B3-B6 evaluate eq. (96) bit by bit in parallel. Cost: almost competitive with (56) at n = 64 (exercise 107); O(log log n) in general (answer 108), matching Corollary L.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz) p.22, p.10

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/) |
| defined | `v4f1:7.1.3:alg-B` (no unit record yet) |
| defined | `v4a:7.1.3:alg-B` (no unit record yet) |
| defines (unit record) | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/binary-logarithm-function/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz)) |
| → implements | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/magic-masks/) | (observed) | pf1a p.22 step B3 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz)) |
| → implements | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/broadword-computing/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz)) |
| → implements | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/swar/) | (provisional) | judgement: step B4 is a field-parallel comparison (p.22); second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), p.20, p.22: kept provisional: step B4 compares all d-bit fields at once, but the text does not call it SWAR; p.20 gives that name to the bytewise computations (87)-(89) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.22: Algorithm B computes lambda x = floor(lg x) with n-bit broadword steps (scale down, replicate into fields, compare all fields, compress), an algorithm whose cost in steps is the point; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.22: Algorithm B computes lambda x = floor(lg x) with n-bit broadword steps (scale down, replicate into fields, compare all fields, compress), an algorithm whose cost in steps is the point; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q581168`](https://www.wikidata.org/wiki/Q581168) | related | (observed) | Wikidata item 'binary logarithm' (mathematical function), enwiki sitelink en:Binary_logarithm, fetched from Special:EntityData rev 2519354821 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: computes floor(lg x), the binary logarithm; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q581168 label 'binary logarithm' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.22 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | [`en:Binary_logarithm`](https://en.wikipedia.org/wiki/Binary_logarithm) | related | (observed) | enwiki sitelink of Wikidata Q581168 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: computes floor(lg x), the binary logarithm; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_logarithm re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1a p.22 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
