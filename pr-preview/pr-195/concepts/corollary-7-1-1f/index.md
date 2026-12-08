# Corollary F (comparators suffice for AND/OR-closed labels)

> If the median labels are closed under bitwise AND and OR, then after permuting coordinates a network of comparators alone realises the retraction.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/corollary-7-1-1f/

Concept `corollary-7-1-1f`, type theorem.

# Corollary F (comparators suffice for AND/OR-closed labels)

If the median labels are closed under bitwise AND and OR, then after permuting coordinates a network of comparators alone realises the retraction.

- **Record**: `corollary-7-1-1f` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-1-1f.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 28 (draft pagination); observed): If X is closed under bitwise AND and OR, there is a permutation of coordinates under which a comparator-only network represents X.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.28
- **proof** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/), p. 28 (draft pagination); observed): The AND of all labels is 0..0 and the OR 1..1, so only relations i -\> j occur; renumbering columns topologically makes every relation i -\> j with i \< j, and the construction then never inverts.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz) p.28

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf0b/7.1.1/) |
| defined | v4f0 [§7.1.1 Boolean basics (with the opening of Section 7.1)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f0/7.1.1/) |
| defined | `v4a:7.1.1:cor-F` (no unit record yet) |
| defines (unit record) | v4a [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Theorem F (median labels are retracts by comparator-inverter networks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/theorem-7-1-1f/) | (observed) | pf0b p.28 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.28: Corollary F: with AND/OR-closed median labels the retraction is realised by a network of comparator modules only, after permuting coordinates; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
