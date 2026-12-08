# n-to-2^n binary decoder (all minterms)

> Computes all 2^n minterms of n variables by divide and conquer, t(n) = 2^n + t(ceil(n/2)) + t(floor(n/2)) = 2^n + O(2^(n/2)) gates, about one per minterm; it yields the multiplexer in 3n + O(sqrt n) steps.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/binary-decoder/

Concept `binary-decoder`, type mathematical-object.

# n-to-2^n binary decoder (all minterms)

Computes all 2^n minterms of n variables by divide and conquer, t(n) = 2^n + t(ceil(n/2)) + t(floor(n/2)) = 2^n + O(2^(n/2)) gates, about one per minterm; it yields the multiplexer in 3n + O(sqrt n) steps.

- **Record**: `binary-decoder` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binary-decoder.toml))
- **Type**: mathematical-object
- **Aliases**: minterm generator, decoder

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/), p. 13 (draft pagination); observed): Multiplexer M_m = OR over k of (d_k AND y_k) with d_k the decoder outputs (eq. (31)), costing 2^m + (2^m - 1) + t(m) = 3n + O(sqrt n); Paterson and Klein (exercise 39) reach C(M_m) \<= 2n + O(sqrt n) with depth m + O(log m).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz) p.13

### Results

- **formula** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/), p. 13 (draft pagination); observed): t(0) = t(1) = 0, t(n) = 2^n + t(ceil(n/2)) + t(floor(n/2)) for n \>= 2 (eq. (30)); t(n) = 2^n + O(2^(n/2)) (exercise 32). All n + 1 symmetric functions S_k follow as the first n + 1 minterms of the sideways-sum bits (p.13).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz) p.13; (t(n) - 2^n)/2^(n/2) tabulated for n = 10..40 by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py) (3.0, 2.19, 2.03, 2.00)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f0/7.1.2/) |
| defined | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [2^m-way multiplexer M_m](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/multiplexer-function/) | (observed) | pf0c p.13 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz)) |
| ← required by | [Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/theorem-7-1-2l/) | (observed) | pf0c p.15 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.13: 'electrical engineers call this function an n-to-2^n binary decoder', built from 2^n AND gates by divide and conquer; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q745243`](https://www.wikidata.org/wiki/Q745243) | close match | (observed) | item Q745243 labelled decoder (enwiki 'Binary decoder'; [`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)) in the saved Wikidata Query Service answer; basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.13: the n-to-2^n binary decoder converting n bits into 2^n bits of which exactly one is 1; the record adds its cost t(n) and the multiplexer use; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:Binary_decoder`](https://en.wikipedia.org/wiki/Binary_decoder) | close match | (observed) | article title is the enwiki sitelink of Q745243 ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.13: the n-to-2^n binary decoder converting n bits into 2^n bits of which exactly one is 1; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
