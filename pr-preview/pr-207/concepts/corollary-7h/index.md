# Corollary 7H (Algorithm H succeeds on every graphical sequence)

> Algorithm 7H never fails on a graphical sequence: the reduced sequence it leaves is majorized by the reduced sequence of any graph realising the input, so Lemma 7M keeps it graphical and induction on n finishes.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/corollary-7h/

Concept `corollary-7h`, type theorem.

# Corollary 7H (Algorithm H succeeds on every graphical sequence)

Algorithm 7H never fails on a graphical sequence: the reduced sequence it leaves is majorized by the reduced sequence of any graph realising the input, so Lemma 7M keeps it graphical and induction on n finishes.

- **Record**: `corollary-7h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7h.toml))
- **Type**: theorem
- **Aliases**: Corollary H (Section 7)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 30 (draft pagination); observed): Algorithm H succeeds whenever d1...dn is graphical.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.30
- **proof** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/), p. 30 (draft pagination); observed): Removing vertex n from any realisation lowers dn of the other entries; H3-H4 lower the largest dn entries, giving a sequence majorized by every such reduction, hence graphical by Lemma M; induct on n.
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz) p.30-31

## Where it is treated

| How | Section |
|---|---|
| defined | `pf0a:7:cor-H` (no unit record yet) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7/) |
| occurs | `pf0a:7:alg-H` (no unit record yet) |
| defines (unit record) | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf0a/7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → proves | [Algorithm 7H (Graph generator for specified degrees)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7h/) | (observed) | pf0a:7 pp.30-31 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |
| → requires | [Lemma 7M (majorized degree sequences stay graphical)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7m/) | (observed) | pf0a:7 pp.30-31 ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C07`](https://zbmath.org/classification/?q=cc%3A05C07) Vertex degrees | broader external class | (observed) | code and label 'Vertex degrees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.30, p.31: states that Algorithm H succeeds on every graphical degree sequence, proved by majorization of reduced sequences; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q18207665`](https://www.wikidata.org/wiki/Q18207665) | related | (provisional) | Wikidata item 'Havel–Hakimi algorithm' (algorithm in graph theory), enwiki sitelink en:Havel–Hakimi_algorithm, fetched from Special:EntityData rev 2387189702 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the corollary justifies Algorithm 7H, Havel's method |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Havel–Hakimi_algorithm`](https://en.wikipedia.org/wiki/Havel–Hakimi_algorithm) | related | (provisional) | enwiki sitelink of Wikidata Q18207665 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the corollary justifies Algorithm 7H, Havel's method |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
