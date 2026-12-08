# Optimally balanced partition

> The partition of n into m parts whose parts differ by at most 1, namely ceil(n/m) ... floor(n/m); it is unique, the smallest partition into m parts in the majorization order, and maximises the product of the parts.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/optimally-balanced-partition/

Concept `optimally-balanced-partition`, type mathematical-object.

# Optimally balanced partition

The partition of n into m parts whose parts differ by at most 1, namely ceil(n/m) ... floor(n/m); it is unique, the smallest partition into m parts in the majorization order, and maximises the product of the parts.

- **Record**: `optimally-balanced-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/optimally-balanced-partition.toml))
- **Type**: mathematical-object
- **Aliases**: balanced partition

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 17 (draft pagination); observed): Exercise 3: a_1 + ... + a_m is optimally balanced if |a_i - a_j| \<= 1 for all i, j; there is exactly one such partition for each n and m.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.17

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 64 (draft pagination); observed): Answer 68: the largest product of m parts summing to n is attained only by the optimally balanced partition.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.64

### Examples

- **example** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 23 (draft pagination); observed): Exercise 56 uses ceil(n/m)...floor(n/m) as the bottom of a majorization interval.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.23

## Where it is treated

| How | Section |
|---|---|
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/partition-into-m-parts/) | (observed) | pf3b:7.2.1.4 p.17 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): one distinguished partition into m parts |
| → requires | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/majorization/) | (observed) | pf3b:7.2.1.4 p.23 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): it is the minimum in the dominance order |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-3-about) | concerns | prove, derive | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: partitions of integers; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial aspects of partitions of integers' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.17 (sha256 27406c17…, fetched afresh, digest checked): exercise 3 defines a partition of n into m parts with \|ai - aj\| <= 1; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | broader external class | (provisional) | Wikidata item 'integer partition' (decomposition of an integer as a sum of positive integers), enwiki sitelink en:Integer_partition, fetched from Special:EntityData rev 2552845175 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: an integer partition |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | broader external class | (provisional) | enwiki sitelink of Wikidata Q1082910 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: an integer partition |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1994695`](https://www.wikidata.org/wiki/Q1994695) | related | (provisional) | Wikidata item 'majorization' (preorder on vectors of real numbers), enwiki sitelink en:Majorization, fetched from Special:EntityData rev 2451538485 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the record places it in the majorization order |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Majorization`](https://en.wikipedia.org/wiki/Majorization) | related | (provisional) | enwiki sitelink of Wikidata Q1994695 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: the record places it in the majorization order |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
