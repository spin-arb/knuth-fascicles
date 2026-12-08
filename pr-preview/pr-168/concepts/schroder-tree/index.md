# Schroder trees and Schroder numbers

> Binary trees whose nonnull right links are coloured white or black; S_n = 1, 1, 3, 11, 45, 197, ...; shrinking white links gives ordinary trees with n+1 leaves and no unary nodes, and a Gray code mixes rotations with Gray binary recolouring.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/schroder-tree/

Concept `schroder-tree`, type mathematical-object.

# Schroder trees and Schroder numbers

Binary trees whose nonnull right links are coloured white or black; S_n = 1, 1, 3, 11, 45, 197, ...; shrinking white links gives ordinary trees with n+1 leaves and no unary nodes, and a Gray code mixes rotations with Gray binary recolouring.

- **Record**: `schroder-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/schroder-tree.toml))
- **Type**: mathematical-object
- **Aliases**: little Schroder numbers, super-Catalan numbers

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf4a/) [§7.2.1.6, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf4a/7.2.1.6/exercises/), p. 39 (draft pagination); observed): A Schroder tree is a binary tree in which every nonnull right link is white or black; S_n for n = 0..12 is 1, 1, 3, 11, 45, 197, 903, 4279, 20793, 103049, 518859, 2646723, 13648869.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc4a-ps-gz) p.39; exercise 66 p.39

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf4a/7.2.1.6/exercises/), p. 63 (draft pagination); observed): Gray code (answer 66(b)): run Algorithm L's rotations and, between rotations, run a Gray binary code through the colours of the right links present.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc4a-ps-gz) p.63; answer 66(b) p.63
- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf4a/7.2.1.6/exercises/), p. 63 (draft pagination); observed): Shrinking the white links (merging their endpoints) gives a bijection with ordered trees having n+1 leaves and no node of degree one: a left link means 'a child', a white right link 'more children follow', a black right link 'last child'.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc4a-ps-gz) p.63; answer 66(a) p.63

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4f4/7.2.1.6/) |
| defined | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/works/v4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Natural correspondence between forests and binary trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/forest-binary-tree-correspondence/) | (observed) | pf4a exercise 66 p.39 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc4a-ps-gz)) |
| → implements | [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/concepts/gray-binary-code/) | (observed) | pf4a answer 66(b) p.63 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | broader external class | (observed) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/oeis/) | [`A001003`](https://oeis.org/A001003) | exact match | (observed) | entry name 'Schroeder's second problem (generalized parentheses); also called super-Catalan numbers or little Schroeder numbers.' read at oeis.org (JSON, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: entry and name re-read in the pinned file (oeis.org entry JSON, fetched afresh, digest checked) and the match judged agree-with-note ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/wikidata/) | [`Q15264444`](https://www.wikidata.org/wiki/Q15264444) | close match | (observed) | Wikidata item for the English Wikipedia article 'Schröder–Hipparchus number' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Schröder–Hipparchus number' (number in combinatorics), enwiki sitelink Schröder–Hipparchus number, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: the item is the number sequence (1, 1, 3, 11, 45, 197 as recorded); the trees are what it counts, so closeMatch holds ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-168/classifications/wikipedia/) | `en:Schröder–Hipparchus number` | close match | (observed) | article title confirmed as a sitelink of Q15264444 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Schröder–Hipparchus number' is an article, not a redirect, with wikibase_item=Q15264444 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: the article is the number sequence the trees are counted by; closeMatch holds ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
