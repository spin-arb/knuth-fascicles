# Index (major index) of a permutation

> The sum of the positions j at which a permutation has a descent x_j > x_(j+1); Knuth calls it the index (Section 5.1.1). It is the exponent in the generating function of P-partitions.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/major-index/

Concept `major-index`, type mathematical-object.

# Index (major index) of a permutation

The sum of the positions j at which a permutation has a descent x_j > x_(j+1); Knuth calls it the index (Section 5.1.1). It is the exponent in the generating function of P-partitions.

- **Record**: `major-index` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/major-index.toml))
- **Type**: mathematical-object
- **Aliases**: major index, ind

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/), p. 63 (draft pagination); observed): Answer 66: t is the index of x1...xm (Section 5.1.1), the sum of the positions of its descents; for 314592687, t = 1 + 5 + 8 = 14.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.63

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [P-partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/p-partition/) | (observed) | pf3b:7.2.1.4 p.63 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz)): the exponent |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 66](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf3b/7.2.1.4/exercises/#ex-66-about) | uses | derive, design | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a permutation statistic; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Permutations, words, matrices' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc3b-ps-gz) p.63 (sha256 27406c17…, fetched afresh, digest checked): answer 66 uses the index (Section 5.1.1) of a permutation, the sum of descent positions; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q6738350`](https://www.wikidata.org/wiki/Q6738350) | exact match | (provisional) | Wikidata item 'major index' (mathematical measure of a permutation, in combinatorics), enwiki sitelink en:Major_index, fetched from Special:EntityData rev 2478659626 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: same concept |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Major_index`](https://en.wikipedia.org/wiki/Major_index) | exact match | (provisional) | enwiki sitelink of Wikidata Q6738350 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: same concept |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
