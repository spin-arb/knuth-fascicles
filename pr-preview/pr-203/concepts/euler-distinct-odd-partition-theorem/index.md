# Euler's theorem on distinct and odd parts

> The number of partitions of n into distinct parts equals the number into odd parts (Euler 1750); Franklin's and Sylvester's refinements, exercises 13-14, give bijections that refine it.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/euler-distinct-odd-partition-theorem/

Concept `euler-distinct-odd-partition-theorem`, type theorem.

# Euler's theorem on distinct and odd parts

The number of partitions of n into distinct parts equals the number into odd parts (Euler 1750); Franklin's and Sylvester's refinements, exercises 13-14, give bijections that refine it.

- **Record**: `euler-distinct-odd-partition-theorem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/euler-distinct-odd-partition-theorem.toml))
- **Type**: theorem
- **Aliases**: distinct parts equals odd parts

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/), p. 18 (draft pagination); observed): Exercise 12: the counts agree for every n; for n = 5 both are 3.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.18
- **proof** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 52 (draft pagination); observed): Answer 12: write (1+z^k) = (1-z^2k)/(1-z^k) and cancel, or multiply instances of (1+z)(1+z^2)(1+z^4)... = 1/(1-z) with z replaced by odd powers.
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.52

### History

- **history** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/) [§7.2.1.4, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/), p. 52 (draft pagination); observed): Novi Commentarii Academiae Scientiarum Petropolitanae 3 (1750).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.52

## Where it is treated

| How | Section |
|---|---|
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/) |
| occurs | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f3/7.2.1.4/) |
| occurs | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partition into distinct parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/distinct-part-partition/) | (observed) | pf3b:7.2.1.4 p.18 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz)): one side of the identity |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 12](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3b/7.2.1.4/exercises/#ex-12-about) | establishes | prove | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`11P84`](https://zbmath.org/classification/?q=cc%3A11P84) Partition identities; identities of Rogers-Ramanujan type | broader external class | (observed) | code and label 'Partition identities; identities of Rogers-Ramanujan type' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: a partition identity; second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Partition identities; identities of Rogers-Ramanujan type' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.18 (sha256 27406c17…, fetched afresh, digest checked): exercise 12: partitions into distinct parts and into odd parts are equinumerous, a partition identity; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A19`](https://zbmath.org/classification/?q=cc%3A05A19) Combinatorial identities, bijective combinatorics | related | (observed) | code and label 'Combinatorial identities, bijective combinatorics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: it has bijective proofs (exercises 13-14); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Combinatorial identities, bijective combinatorics' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.18 (sha256 27406c17…, fetched afresh, digest checked), [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc3b-ps-gz) p.52 (sha256 27406c17…, fetched afresh, digest checked): exercises 13-14 (Franklin, Sylvester) and their answers give bijections refining it; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | related | (provisional) | Wikidata item 'integer partition' (decomposition of an integer as a sum of positive integers), enwiki sitelink en:Integer_partition, fetched from Special:EntityData rev 2552845175 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: a theorem about integer partitions |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | related | (provisional) | enwiki sitelink of Wikidata Q1082910 ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); same match as the item: a theorem about integer partitions |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A000009`](https://oeis.org/A000009) | related | (provisional) | OEIS A000009 'Expansion of Product_{m >= 1} (1 + x^m); number of partitions of n into distinct parts; number of partitions of n into odd parts.' (revision 609, fetched 2026-12-08T13:05:56Z, [`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json)); terms compared by tools/compare_oeis.py against tools/terms.py's computation from the record's own definition, n=0..30 31 terms agree; match strength is a classification judgement: the common count of the theorem's two classes (distinct parts, odd parts); both computed from the record's generating functions and equal to the entry |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
