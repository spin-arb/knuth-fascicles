# Wallis's algorithm for listing factorizations

> John Wallis's 1685 method for listing all factorizations of an integer, equivalently all partitions of a multiset of primes: order the divisors by number of prime factors and then colexicographically, take each divisor in decreasing order as first factor and recursively list the cofactor's factoriza

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/wallis-factorization-algorithm/

Concept `wallis-factorization-algorithm`, type algorithm.

# Wallis's algorithm for listing factorizations

John Wallis's 1685 method for listing all factorizations of an integer, equivalently all partitions of a multiset of primes: order the divisors by number of prime factors and then colexicographically, take each divisor in decreasing order as first factor and recursively list the cofactor's factorizations whose first factor does not exceed it. With lexicographic divisor order it would be Algorithm 7.2.1.5M.

- **Record**: `wallis-factorization-algorithm` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/wallis-factorization-algorithm.toml))
- **Type**: algorithm
- **Aliases**: Wallis's aliquot-parts listing, factorizations of an integer (Wallis 1685)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/7.2.1.7/exercises/), p. 32 (draft pagination); observed): Answer 28: rank the divisors of n (as prime words like cbbaaa) by number of prime factors, then colex; for each divisor d in decreasing rank make d the first factor and append every factorization of n/d whose first factor ranks \<= d.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz) p.32 (answer 28); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) this rule reproduces Wallis's 52 factorizations of a^3 b^2 c in exercise 28 in exactly his order

### Cost and measurements

- **data** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/) [§7.2.1.7, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/7.2.1.7/exercises/), p. 27 (draft pagination); observed): For a^3 b^2 c Wallis listed 52 factorizations, starting cbbaaa, cbbaa.a and ending c.b.b.a.a.a.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz) p.27 (exercise 28); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) 52 distinct factorizations, equal in number and order to the rule's output

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/7.2.1.7/exercises/), p. 33 (draft pagination); observed): With the divisors in lexicographic order the procedure is Algorithm 7.2.1.5M on multiplicities (1, 2, 3); Wallis's ranking tends to follow numerical order when a, b, c are of similar size, exactly so for (a, b, c) = (7, 11, 13); generating the divisors amounts to generating multiset combinations (bounded compositions).
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz) p.33 (answer 28); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) the divisor ranking is increasing numerically for (a, b, c) = (7, 11, 13)
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/7.2.1.7/), p. 19 (draft pagination); observed): Factorizations of p^3 q^2 r are the partitions of the multiset {p,p,p,q,q,r}; Wallis's generality kept him from the special cases (prime powers: integer partitions; squarefree: set partitions) and so from partition numbers, Bell numbers and Stirling numbers.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz) p.19

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Partitions of a multiset (multipartitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/multiset-partition/) | (observed) | pf4b:7.2.1.7 p.19: lists all factorizations, equivalent to multiset partitions ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz)) |
| → variant-of | [Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-1-5m/) | (observed) | pf4b:7.2.1.7 p.33: equivalent to Algorithm 7.2.1.5M under lexicographic divisor order ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz)) |
| → attributed-to | `person:john-wallis` (no concept record yet) | (observed) | pf4b:7.2.1.7 p.19: Discourse of Combinations (1685), chapter 3 ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf4b-history-concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf4b-history-concepts/) | `research/inventory/pf4b-history-concepts/` | – | 3 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | related | (provisional) | code and label 'Partitions of sets' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.19: multiset partitions, of which set partitions are the squarefree case; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | related | (provisional) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.19: prime-power case gives integer partitions; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`01A45`](https://zbmath.org/classification/?q=cc%3A01A45) History of mathematics in the 17th century | broader external class | (provisional) | code and label 'History of mathematics in the 17th century' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.19: Wallis 1685; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q6935002`](https://www.wikidata.org/wiki/Q6935002) | related | (provisional) | Wikidata item 'multiplicative partition' (way to write a number as a product of other numbers), enwiki sitelink en:Multiplicative_partition, fetched from Special:EntityData rev 2437500974 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the algorithm lists all factorizations (multiplicative partitions) of an integer; the item is the notion, not the listing method |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Multiplicative_partition`](https://en.wikipedia.org/wiki/Multiplicative_partition) | related | (provisional) | enwiki sitelink of Wikidata Q6935002 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the algorithm lists all factorizations (multiplicative partitions) of an integer; the item is the notion, not the listing method |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
