# Full adder, half adder and sideways addition chains

> The two-bit sum of three bits costs 5 jointly (versus 4 + 2 separately); chained full adders add n-bit numbers in 5n - 3 steps, which Red'kin proved optimal, and a tree of full adders computes the sideways sum of n bits in s(n) < 5n steps.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/full-adder/

Concept `full-adder`, type mathematical-object.

# Full adder, half adder and sideways addition chains

The two-bit sum of three bits costs 5 jointly (versus 4 + 2 separately); chained full adders add n-bit numbers in 5n - 3 steps, which Red'kin proved optimal, and a tree of full adders computes the sideways sum of n bits in s(n) < 5n steps.

- **Record**: `full-adder` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/full-adder.toml))
- **Type**: mathematical-object
- **Aliases**: binary addition circuit, sideways adder, carry bits

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/7.1.2/), p. 11 (draft pagination); observed): Multiple outputs: C(f1...fm) is the least length of one chain containing every nontrivial f_j or its complement; C(f1...fm) \<= C(f1) + ... + C(fm) (p.11).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz) p.11

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/7.1.2/), p. 11 (draft pagination); observed): Adding two n-bit numbers with carries c(j+1) = \<x_j y_j c_j\>, z_j = x_j xor y_j xor c_j (eq. (26)) costs 5n - 3 (a half adder then n - 1 full adders), and Red'kin \[Problemy Kibernetiki 38 (1981)\] proved 5n - 3 necessary; the depth 2n - 1 is too large for parallel use, hence O(log n)-depth adders (exercises 41-44: conditional-sum, Ladner-Fischer prefix and finite-state transduction).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz) p.11-12
- **formula** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/7.1.2/), p. 12 (draft pagination); observed): Sideways addition of n bits by full adders, recursively on the bits of weight 2: s(n) = 5 floor(n/2) - 3\[n even\] + s(floor(n/2)), s(0) = 0 (eq. (28)); s(1..20) = 0, 2, 5, 9, 12, 17, 20, 26, 29, 34, 37, 44, 47, 52, 55, 63, 66, 71, 74, 81 and s(n) \< 5n. For n = 5 it computes S45, S23 and S135 together in 12 steps (29). Any symmetric function of 15 variables costs \<= s(15) + 7 = 62; every symmetric f has C(f) \<= 5n + O(n/log n) (exercise 31).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz) p.12; recurrence and table recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)

### Examples

- **example** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/7.1.2/), p. 11 (draft pagination); observed): Full adder (z1 z0)_2 = x1 + x2 + x3: z1 = \<x1x2x3\>, z0 = x1 xor x2 xor x3, individual costs 4 and 2, joint cost 5 by chain (23) (exhaustive search shows \> 4). Half adder (x3 = 0): z1 = x1 and x2, z0 = x1 xor x2, cost 2; a full adder costs more than two half adders. A full adder fits in three registers with five minimum-memory steps (exercise 27).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz) p.11; chain (23) executed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py); answer 27 p.41

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f0/7.1.2/) |
| defined | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/sideways-addition/) | (observed) | pf0c p.12 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz)) |
| → exemplifies | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/boolean-chain/) | (observed) | pf0c p.11 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f0.textxt:92`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/errata/#err4f0-textxt-92) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f0/) | p. 192, new solution to exercise 61 | new-text | New solution to exercise 61: a 17-gate circuit (Stevenson) generalising to 8m+1 gates for addition mod 2^m+1, plus Lee's alternative. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (observed) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.11: 'electrical engineers traditionally call a circuit for (21) a full adder'; half adder likewise; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.11, p.12: multiple-output cost C(z1z0) = 5 and the 5n-3 cost of n-bit addition, with O(log n)-depth circuits; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q376953`](https://www.wikidata.org/wiki/Q376953) | close match | (observed) | item Q376953 labelled binary adder (enwiki 'Adder (electronics)'; [`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)) in the saved Wikidata Query Service answer; basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.11, p.12: full and half adders and their chaining into n-bit binary addition; the record also carries sideways addition built from them; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | [`en:Adder_(electronics)`](https://en.wikipedia.org/wiki/Adder_(electronics)) | close match | (observed) | article title is the enwiki sitelink of Q376953 ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.11, p.12: full and half adders and their chaining into n-bit binary addition; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
