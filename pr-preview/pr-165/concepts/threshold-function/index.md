# Threshold functions

> Functions [w1x1 + ... + wnxn >= t] with integer weights; with nonnegative weights they are majorities of a multiset of variables and constants, every one is determined by its Chow parameters, and they are counted for n <= 6 in Table 3.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/threshold-function/

Concept `threshold-function`, type mathematical-object.

# Threshold functions

Functions [w1x1 + ... + wnxn >= t] with integer weights; with nonnegative weights they are majorities of a multiset of variables and constants, every one is determined by its Chow parameters, and they are counted for n <= 6 in Table 3.

- **Record**: `threshold-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/threshold-function.toml))
- **Type**: mathematical-object
- **Aliases**: linearly separable Boolean function, majority function with weights, pure majority function, Chow parameters, positive threshold function

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 29 (draft pagination); observed): f(x) = \[w1x1 + ... + wnxn \>= t\] with integer weights and threshold (75); AND, OR, the medians of odd multisets (76)-(78), NOT x = \[-x \>= 0\] (79) and lexicographic comparison \[(x1...xn)_2 \>= (t1...tn)_2\] with weights 2^(n-1)..1 (80) are examples; knapsack feasibility and McCulloch-Pitts neurons are others.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.29

### How it works

- **method** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 29 (draft pagination); observed): A negative weight wj is removed by replacing xj with NOT xj, wj with -wj and t with t + |wj|, giving a positive threshold function.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.29

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 30 (draft pagination); observed): Every positive threshold function of n variables is the pure majority g(x0, x1..xn) = \<x0^(a+b) x1^w1 ... xn^wn\> (86) with x0 set to 0 or 1, so threshold functions of n variables come from the median-of-odd functions of n + 1 variables; the 12 monotone self-dual functions of Table 2 give all 20 positive threshold functions of three variables (87), and the self-dual majorities of answer 84 give all 150 of four variables.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.30
- **formula** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 29 (draft pagination); observed): \<0^a 1^b x1^w1 ... xn^wn\> = \[b + w.x \>= b + t\] (81) with a = max(0, 2t - 1 - w), b = max(0, w + 1 - 2t), w = w1 + ... + wn (82); one of a, b is 0, and the left side is a median of 2T - 1 values with T = b + t = max(t, w + 1 - t) (84); constants cancel in pairs (85).
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.29-30

### Cost and measurements

- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 30 (draft pagination); provisional): Executed: (81)-(82) on 300 random positive cases; b = 2^20 - 2t = 225028 for the 20-bit example; (89) equals the lexicographic test on all 2^20 inputs (x20 has weight 0, a median of 2173 values); (88) on 64 inputs; 20 and 150 positive threshold functions of 3 and 4 variables by LP.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) (tools/readback.py); second reading 2026-12-08: (81)-(82) on 2000 random cases, b = 225028, (89) on all 2^20 inputs, (88) on 64, and 20 and 150 by weight enumeration reproduced ([`research/verify/pf0b-readbacks-second-reader/data/threshold-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-readbacks-second-reader/data/threshold-output.txt))
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 33 (draft pagination); observed): Table 3: 2, 4, 14, 104, 1882, 94572, 15028134 threshold functions for n = 0..6; Table 4 (permutation classes) 2, 4, 10, 34, 178, 1720, 590440; Table 5 (complementation/permutation classes) 1, 2, 3, 6, 15, 63, 567.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.33
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 33 (draft pagination); provisional): Recomputed for n \<= 5: every threshold function is unate, so complementing its decreasing variables makes it positive; 3287 of the 7581 monotone 5-variable functions pass an LP feasibility test with margin 1 and their variable complementations give 94572 functions in 1720 and 63 classes, as printed; enumerating integer weights |wj| \<= 5 reaches the same set while |wj| \<= 4 reaches only 62572.
  Evidence: [`research/inventory/pf0b-boolean-basics/data/boolcount-n5-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/boolcount-n5-output.txt); tools/threshold5.py; second reading 2026-12-08: 3287 positive (LP), 94572, 1720, 63 and the |w| <= 4 / 5 reach (62572 / 94572) reproduced ([`research/verify/pf0b-content-second-reader/data/extras-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/extras-output.txt), orb6-reach-output.txt, tables-output.txt); 3287 and the reach counts are not printed
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 30 (draft pagination); provisional): Independent extension: the least B such that every threshold function of n variables has integer weights with max |wj| \<= B is 1, 1, 2, 3, 5 for n = 1..5; at n = 5 exactly 32000 functions need 5, for example \[5x1 + 3x2 + 2x3 + 2x4 + x5 \>= 9\].
  Evidence: [`research/inventory/pf0b-boolean-basics/data/min_weights-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/min_weights-output.txt) (tools/min_weights.py); second reading 2026-12-08: 1, 1, 2, 3, 5, the 32000 and the example reproduced ([`research/verify/pf0b-content-second-reader/data/orb6-reach-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf0b-content-second-reader/data/orb6-reach-output.txt), extras-output.txt); an extension, not printed
- **data** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/exercises/), p. 75 (draft pagination); observed): Answer 123: self-dual regular functions number 319,124 for n = 9 (Muroga, Tsuboi and Baugh 1967) and 1,214,554,343 for n = 10; for n \< 9 all are threshold functions, with 135 classes for n = 7 and 2470 for n = 8; the threshold test can be restricted to the majorization-minimal true vectors.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.75

### Examples

- **example** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/), p. 30 (draft pagination); observed): Equivalent weights: \<x1^2 x2^3 x3^5 x4^7 x5^11 x6^13\> = \<x1 x2^2 x3^2 x4^3 x5^4 x6^5\> (88); the 20-bit lexicographic test against (01100100100001111110)_2 is \<1^225028 x1^524288 x2^262144 ... x20\> and also the much smaller (89); exercise 103 finds minimum weights by linear programming.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz) p.30

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf0b/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Theorem T (Chow: threshold functions are determined by N and Sigma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/theorem-7-1-1t/) | (observed) | pf0b p.31 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| → requires | [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/median-algebra/) | (observed) | pf0b p.29 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| → specialises | [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/monotone-boolean-function/) | (provisional) | positive threshold functions are monotone (pf0b p.29); the relation holds for the positive ones only |
| ← required by | [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/boolean-function-classification/) | (observed) | pf0b p.33 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/symmetric-boolean-function/) | (observed) | pf0b p.31 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |
| ← proved by | [Theorem T (Chow: threshold functions are determined by N and Sigma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/theorem-7-1-1t/) | (observed) | pf0b p.31 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:79`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#all4a-pre-ps-gz-79) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4a/) | p. 93, replacement for part (d) of exercise 110 | exercise | Part (d) of exercise 110 is replaced: for a pure majority (threshold) function, ordered signature values imply ordered weights. | (observed) |
| [`err4f0.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/errata/#err4f0-textxt-42) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4f0/) | p. 75, line 21 | typo | Spelling of McCulloch (of the McCulloch-Pitts threshold model) corrected. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [pf0b-boolean-basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/inventory/pf0b-boolean-basics/) | `research/inventory/pf0b-boolean-basics/` | 6 observation, 4 next, 2 operation | 12 |
| [pf0b-content-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/verify/pf0b-content-second-reader/) | `research/verify/pf0b-content-second-reader/` | 3 observation | 5 |
| [pf0b-readbacks-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/verify/pf0b-readbacks-second-reader/) | `research/verify/pf0b-readbacks-second-reader/` | 4 observation | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Boolean functions' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Switching theory, applications of Boolean algebras to circuits and networks' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`92B20`](https://zbmath.org/classification/?q=cc%3A92B20) Neural networks for/in biological studies, artificial life and related topics | related | (observed) | code and label 'Neural networks for/in biological studies, artificial life and related topics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Neural networks for/in biological studies, artificial life and related topics' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree with a note: threshold functions as neuron models; association only ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`90C05`](https://zbmath.org/classification/?q=cc%3A90C05) Linear programming | related | (observed) | code and label 'Linear programming' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched again 2026-12-06 with the same digest); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): code and label 'Linear programming' re-read in the pinned MSC_2020.csv (sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/oeis/) | [`A000609`](https://oeis.org/A000609) | related | (observed) | entry name 'Number of threshold functions of n or fewer variables.' read in the OEIS JSON response of 2026-12-06 ([`research/inventory/pf0b-boolean-basics/data/oeis/A000609.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/oeis/A000609.json)); terms compared in data/oeis_match-output.txt; match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): entry name 'Number of threshold functions of n or fewer variables.' re-read in the OEIS JSON fetched 2026-12-08 (digest in [`research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikidata/) | [`Q1064600`](https://www.wikidata.org/wiki/Q1064600) | related | (provisional) | Wikidata item 'linear separability' (geometric property of a pair of sets of points in Euclidean geometry), enwiki sitelink en:Linear_separability, fetched from Special:EntityData rev 2541588226 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the record's alias names linearly separable Boolean functions; the item is the geometric property |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikipedia/) | [`en:Linear_separability`](https://en.wikipedia.org/wiki/Linear_separability) | related | (provisional) | enwiki sitelink of Wikidata Q1064600 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the record's alias names linearly separable Boolean functions; the item is the geometric property |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/oeis/) | [`A001529`](https://oeis.org/A001529) | related | (provisional) | entry name 'Number of NPN-equivalence classes of threshold functions of n or fewer variables.' (offset 0,2) read in the OEIS JSON fetched 2026-12-08T05:18:04Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json)); terms compared mechanically by tools/oeis_compare.py (data/oeis-compare-output.txt): the record's Table 5 counts of threshold functions up to complementation and permutation, n = 0..6 (pf0b p.33), are A001529(0..6), 'NPN-equivalence classes of threshold functions of n or fewer variables'; counts instances of the concept; match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
