# Lemma 7M (majorized degree sequences stay graphical)

> If a degree sequence is graphical, so is every partition of the same sum that it majorizes; proved by reducing to a single unit transfer between two entries and swapping one edge.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/lemma-7m/

Concept `lemma-7m`, type theorem.

# Lemma 7M (majorized degree sequences stay graphical)

If a degree sequence is graphical, so is every partition of the same sum that it majorizes; proved by reducing to a single unit transfer between two entries and swapping one edge.

- **Record**: `lemma-7m` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7m.toml))
- **Type**: theorem
- **Aliases**: Lemma M (Section 7)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 30 (draft pagination); observed): If d1...dn is graphical and majorizes d'1...d'n, then d'1...d'n is graphical.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.30
- **proof** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/), p. 30 (draft pagination); observed): It suffices to move one unit from entry i to entry j \> i (55); then d_i \> d_j, so some vertex v is adjacent to i but not to j; replacing edge v -- i by v -- j gives the new sequence.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz) p.30

## Where it is treated

| How | Section |
|---|---|
| defined | `pf0a:7:lemma-M` (no unit record yet) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7/) |
| occurs | `pf0a:7:cor-H` (no unit record yet) |
| defines (unit record) | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf0a/7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/majorization/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| → applied-to | [Graphical degree sequence](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graphical-degree-sequence/) | (observed) | pf0a:7 p.30 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |
| ← required by | [Corollary 7H (Algorithm H succeeds on every graphical sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/corollary-7h/) | (observed) | pf0a:7 pp.30-31 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C07`](https://zbmath.org/classification/?q=cc%3A05C07) Vertex degrees | broader external class | (observed) | code and label 'Vertex degrees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.30: a lemma that graphical degree sequences stay graphical under majorization; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1994695`](https://www.wikidata.org/wiki/Q1994695) | related | (provisional) | Wikidata item 'majorization' (preorder on vectors of real numbers), enwiki sitelink en:Majorization, fetched from Special:EntityData rev 2451538485 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the lemma is stated with majorization |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Majorization`](https://en.wikipedia.org/wiki/Majorization) | related | (provisional) | enwiki sitelink of Wikidata Q1994695 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the lemma is stated with majorization |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
