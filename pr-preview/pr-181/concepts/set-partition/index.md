# Partition of a set

> A way to write a set as a union of nonempty disjoint blocks; equivalent to an equivalence relation (Section 2.3.3) and encoded canonically by a restricted growth string (pf3b pp.25-26). Appears as coalitions, cache-hit patterns and rhyme schemes (p.26).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/set-partition/

Concept `set-partition`, type mathematical-object.

# Partition of a set

A way to write a set as a union of nonempty disjoint blocks; equivalent to an equivalence relation (Section 2.3.3) and encoded canonically by a restricted growth string (pf3b pp.25-26). Appears as coalitions, cache-hit patterns and rhyme schemes (p.26).

- **Record**: `set-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/set-partition.toml))
- **Type**: mathematical-object
- **Aliases**: set partition, equivalence relation (as classes)

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f3/7.2.1.5/) |
| defined | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf3b/7.2.1.5/) |
| defined | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4a/7.2.1.5/) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf4a/7.2.1.6/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf4b/7.2.1.7/) |
| occurs | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → counts | [Bell numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/bell-number/) | (observed) | pf3b p.28 |
| → counts | [Stirling numbers of the second kind (set partitions into m blocks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/stirling-subset-number/) | (observed) | pf3b p.34: partitions with exactly m blocks |
| ← exemplified by | [Genji-ko diagrams (set partitions of five)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/genji-ko/) | (observed) | pf4b:7.2.1.7 p.17: the 52 partitions of a 5-set ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc4b-ps-gz)) |
| ← specialised by | [Indecomposable set partition (complete rhyme scheme)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/indecomposable-set-partition/) | (observed) | pf4b:7.2.1.7 p.32: a set partition with no proper prefix block-union ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc4b-ps-gz)) |
| ← required by | [Kreweras lattice of forests (noncrossing partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/kreweras-lattice/) | (observed) | pf4a exercise 26 p.34 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc4a-ps-gz)) |
| ← generalised by | [Partitions of a multiset (multipartitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/multiset-partition/) | (observed) | pf3b p.38: the other extreme case |
| ← required by | [Random set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/random-set-partition/) | (observed) | pf3b p.36 |
| ← required by | [Restricted growth string](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/restricted-growth-string/) | (observed) | pf3b p.26 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:196`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#all4a-pre-ps-gz-196) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4a/) | p. 418, line -14 | cross-ref | A list of exercises 26-31 adds exercise 33. | (observed) |
| [`err4f3.textxt:31`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f3-textxt-31) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f3/) | p. 37, line 12 | wording | Set partitions are said to be into nonempty, disjoint subsets. | (observed) |
| [`err4f3.textxt:82`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f3-textxt-82) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f3/) | p. 62, line 18 | wording | Adds "of nonnegative integers" to a description of the sequences. | (observed) |
| [`err4f3.textxt:92`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f3-textxt-92) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f3/) | p. 74, line 18 | wording | Phrase "k-block partition" replaced by "set partition that has k blocks". | (observed) |
| [`err4f4.textxt:74`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f4-textxt-74) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f4/) | p. 110, line $-3$ of answer 26 | new-text | Answer 26: remarks that the generating function has no closed form but satisfies a functional relation, 1+zB(z)=B(z/(1+z)). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q381060`](https://www.wikidata.org/wiki/Q381060) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'partition of a set' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Partition_of_a_set`](https://en.wikipedia.org/wiki/Partition_of_a_set) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); same notion |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`05A18`](https://zbmath.org/classification/?q=cc%3A05A18) Partitions of sets | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; label names partitions of sets |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/oeis/) | [`A000110`](https://oeis.org/A000110) | related | (observed) | oeis.org A000110 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Bell numbers count set partitions; entry cites Section 7.2.1.5 |
