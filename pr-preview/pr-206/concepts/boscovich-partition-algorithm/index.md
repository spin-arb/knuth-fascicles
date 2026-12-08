# Boscovich's partition generation

> R. J. Boscovich's 1747 method, the first published direct (successor-step) algorithm for integer partitions, visiting them in exactly the reverse of Algorithm 7.2.1.4P's order; his 1748 sequels restricted parts to a set S and generated partitions into m parts.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/boscovich-partition-algorithm/

Concept `boscovich-partition-algorithm`, type algorithm.

# Boscovich's partition generation

R. J. Boscovich's 1747 method, the first published direct (successor-step) algorithm for integer partitions, visiting them in exactly the reverse of Algorithm 7.2.1.4P's order; his 1748 sequels restricted parts to a set S and generated partitions into m parts.

- **Record**: `boscovich-partition-algorithm` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/boscovich-partition-algorithm.toml))
- **Type**: algorithm
- **Aliases**: Boscovich's algorithm (1747), partitions with parts in a set S

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/exercises/), p. 33 (draft pagination); observed): Answer 32, parts in {1, 7, 10}: write the current partition as a.10 + b.7 + c.1, starting from c = n; if c \>= 7 trade seven 1s for a 7; else if c + 7b \>= 10 add a 10 and keep only 1s for the rest (c + 7b - 10 of them); else stop. For n = 20 this lists 20x1, 7+13x1, 2x7+6x1, 10+10x1, 10+7+3x1, 2x10.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.33 (answer 32); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) the six partitions for n = 20 agree; the rule visits every partition of n into {1, 7, 10} exactly once for n = 1..299

### History

- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 21 (draft pagination); observed): Giornale de' Letterati (Rome, 1747): for n = 6 the outputs (32) run 111111, 11112, 1122, 222, 1113, 123, 33, 114, 24, 15, 6, precisely the reverse of Algorithm 7.2.1.4P's order, which Knuth preferred as slightly easier and faster.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.21 (display (32)); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) (32) is the reverse of decreasing lexicographic order
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 21 (draft pagination); observed): 1748 sequels: partitions with parts in a given set S (for raising sparse multinomials to powers; he required gcd(S) = 1, though the method can fail when 1 is not in S), and partitions of n into m parts, a task done slightly better by Hindenburg's Algorithm 7.2.1.4H.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.21
- **history** ([pf4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/) [§7.2.1.7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/), p. 20 (draft pagination); observed): Predecessors listed partitions only by building on lists of smaller cases: de Moivre (1697) in increasing colex order (30), Montmort (1708) in increasing lexicographic order (31), the reverse of Algorithm 7.2.1.4P.
  Evidence: [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz) p.20 (displays (30), (31); answer 31); recomputed in [`research/inventory/pf4b-history-concepts/data/recompute.txt:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4b-history-concepts/data/recompute.txt:) (30) is increasing colex and (31) is the reverse of decreasing lexicographic order

## Where it is treated

| How | Section |
|---|---|
| defined | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf4b/7.2.1.7/) |
| defined | v4f4 [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f4/7.2.1.7/) |
| defined | v4a [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/integer-partition/) | (observed) | pf4b:7.2.1.7 p.21: generates all partitions of n ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |
| → variant-of | [Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-1-4p/) | (observed) | pf4b:7.2.1.7 p.21: visits the same partitions in exactly the reverse order ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |
| → attributed-to | `person:roger-joseph-boscovich` (no concept record yet) | (observed) | pf4b:7.2.1.7 p.21: Giornale de' Letterati 1747-1748 ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz)) |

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
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (provisional) | code and label 'Combinatorial aspects of partitions of integers' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.21: generation of integer partitions; match strength is a classification judgement, not yet second-read |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`01A50`](https://zbmath.org/classification/?q=cc%3A01A50) History of mathematics in the 18th century | related | (provisional) | code and label 'History of mathematics in the 18th century' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc4b-ps-gz), sha256 95204027…) p.21: 1747-1748; match strength is a classification judgement, not yet second-read |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | related | (provisional) | Wikidata item 'integer partition' (decomposition of an integer as a sum of positive integers), enwiki sitelink en:Integer_partition, fetched from Special:EntityData rev 2552845175 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the algorithm generates integer partitions |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | related | (provisional) | enwiki sitelink of Wikidata Q1082910 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the algorithm generates integer partitions |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
