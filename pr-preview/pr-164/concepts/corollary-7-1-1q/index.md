# Corollary Q (recognising a monotone prime form)

> A DNF is the disjunctive prime form of a monotone function iff it has no complemented literals and no implicant contains another.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/corollary-7-1-1q/

Concept `corollary-7-1-1q`, type theorem.

# Corollary Q (recognising a monotone prime form)

A DNF is the disjunctive prime form of a monotone function iff it has no complemented literals and no implicant contains another.

- **Record**: `corollary-7-1-1q` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-1-1q.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/) [§7.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/), p. 9 (draft pagination); observed): A DNF is the disjunctive prime form of a monotone function iff it uses no complemented literal and none of its implicants is contained in another.
  Evidence: [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf0b/7.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Theorem Q (shortest DNF of a monotone function)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/theorem-7-1-1q/) | (observed) | pf0b p.9 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz)) |
| ← required by | [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/theorem-7-1-1p/) | (observed) | pf0b p.18 ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | broader external class | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0b ([fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc0b-ps-gz), sha256 f704c4ba…) p.9: Corollary Q characterises the disjunctive prime form of a monotone Boolean function; a statement inside the Boolean-functions class; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/wikidata/) | [`Q16843005`](https://www.wikidata.org/wiki/Q16843005) | related | (provisional) | Wikidata item 'Blake canonical form' (Canonical form of Boolean function), enwiki sitelink en:Blake_canonical_form, fetched from Special:EntityData rev 1620155198 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: the corollary's subject, the disjunctive prime form, is the item's Blake canonical form |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/wikipedia/) | [`en:Blake_canonical_form`](https://en.wikipedia.org/wiki/Blake_canonical_form) | related | (provisional) | enwiki sitelink of Wikidata Q16843005 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: the corollary's subject, the disjunctive prime form, is the item's Blake canonical form |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
