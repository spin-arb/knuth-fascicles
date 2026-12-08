# Indecomposable set partition (complete rhyme scheme)

> A partition of {1,...,n} that is not the union of a partition of {1,...,k} and one of {k+1,...,n} for any 0 < k < n; with no singleton blocks it is a 'complete' rhyme scheme that does not split into two poems. Counts 1, 1, 2, 6, 22, 92, 426, ... with generating function 1 - 1/B(z) in terms of the Be

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/indecomposable-set-partition/

Concept `indecomposable-set-partition`, type mathematical-object.

# Indecomposable set partition (complete rhyme scheme)

A partition of {1,...,n} that is not the union of a partition of {1,...,k} and one of {k+1,...,n} for any 0 < k < n; with no singleton blocks it is a 'complete' rhyme scheme that does not split into two poems. Counts 1, 1, 2, 6, 22, 92, 426, ... with generating function 1 - 1/B(z) in terms of the Bell numbers.

- **Record**: `indecomposable-set-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/indecomposable-set-partition.toml))
- **Type**: mathematical-object
- **Aliases**: atomic set partition, rhyme scheme, complete indecomposable partition

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/exercises/), p. 27 (draft pagination); observed): Exercises 25-26: a rhyme scheme for n lines is a set partition (lines in a block rhyme); complete means no singleton (every line rhymes with another, exercise 7.2.1.5-35), indecomposable means no split into a k-line and an (n-k)-line poem (exercise 7.2.1.2-100), and the single-block scheme is excluded as trivial.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.27 (exercises 25-26)

### How it works

- **construction** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/exercises/), p. 32 (draft pagination); observed): Indecomposable set partitions with n \> 1 correspond to vacillating tableau loops with no three consecutive zero shapes (exercise 7.2.1.5-27).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.32 (answer 26)

### Results

- **formula** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/exercises/), p. 32 (draft pagination); observed): With B(z) the ordinary generating function of the Bell numbers, A(z) B(z) = B(z) - 1, so A(z) = 1 - 1/B(z); and the sum of a'_n z^n is z(B(z) - 1)/(1 + z B(z)). B(z) has no especially nice closed form.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.32 (answer 26); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) both identities checked on the first 9 coefficients

### Cost and measurements

- **data** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/exercises/), p. 32 (draft pagination); observed): Indecomposable partitions a_n = 1, 1, 2, 6, 22, 92, 426 (n = 1..7); also complete a'_n = 0, 1, 1, 3, 9, 33, 135; the count asked for in exercise 26 is a'_n - 1 for n \>= 2. a_n also counts symmetric polynomials of degree n in noncommuting variables (Wolf 1936).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.32 (answer 26); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) brute force for n <= 9: a = 1,1,2,6,22,92,426,2146,11624 and a' = 0,1,1,3,9,33,135,609,2985

### Examples

- **example** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/exercises/), p. 32 (draft pagination); observed): Puttenham's Arte of English Poesie (1589) drew seven such 5-line schemes (28); there are eight, and the missing one is 14|235, the reflection of its second pattern.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.32 (answer 25; display (28) p.19); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) the eight complete indecomposable non-trivial partitions of {1..5} include 14|235

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/set-partition/) | (observed) | pf4b:7.2.1.7 p.32: a set partition with no proper prefix block-union ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |
| → requires | [Bell numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bell-number/) | (observed) | pf4b:7.2.1.7 p.32: its generating function is 1 - 1/B(z) ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | broader external class | (provisional) | code and label 'Partitions of sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.32: a class of set partitions; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (provisional) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.32: counts and generating functions; match strength is a classification judgement, not yet second-read |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/oeis/) | [`A074664`](https://oeis.org/A074664) | close match | (observed) | OEIS A074664 name read 2026-12-08: 'Number of algebraically independent elements of degree n in the algebra of symmetric polynomials in noncommuting variables.' ([`research/inventory/pf4b-history-concepts/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/oeis-20261208.json)); its comments identify it also as the number of indecomposable (atomic) set partitions; terms 1, 1, 2, 6, 22, 92, 426 agree with answer 26 (pf4b p.32) and with the brute force to n = 9; close rather than exact because the entry is named for the polynomial interpretation |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/oeis/) | [`A098742`](https://oeis.org/A098742) | related | (observed) | OEIS A098742 name read 2026-12-08: 'Number of indecomposable set partitions of (1..n) without singletons.' ([`research/inventory/pf4b-history-concepts/data/oeis-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/oeis-20261208.json)); a'_n of answer 26 (0, 1, 1, 3, 9, 33, 135), the complete indecomposable subclass; terms agree with the brute force to n = 9 |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q3264652`](https://www.wikidata.org/wiki/Q3264652) | related | (provisional) | Wikidata item 'rhyme scheme' (pattern of rhymes at the end of each line of a poem or song), enwiki sitelink en:Rhyme_scheme, fetched from Special:EntityData rev 2554013845 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the record's alias and Knuth's interpretation of set partitions |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Rhyme_scheme`](https://en.wikipedia.org/wiki/Rhyme_scheme) | related | (provisional) | enwiki sitelink of Wikidata Q3264652 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the record's alias and Knuth's interpretation of set partitions |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
