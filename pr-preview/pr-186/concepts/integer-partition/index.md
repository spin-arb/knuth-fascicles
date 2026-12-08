# Partition of an integer

> A way to write n as a sum of positive integers without regard to order, formally a nonincreasing sequence a_1 >= a_2 >= ... summing to n; the number of nonzero terms is its number of parts (pf3b p.1). Other representations: part counts c_1...c_n (p.3), Ferrers diagrams, conjugates, and the rim as an

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/integer-partition/

Concept `integer-partition`, type mathematical-object.

# Partition of an integer

A way to write n as a sum of positive integers without regard to order, formally a nonincreasing sequence a_1 >= a_2 >= ... summing to n; the number of nonzero terms is its number of parts (pf3b p.1). Other representations: part counts c_1...c_n (p.3), Ferrers diagrams, conjugates, and the rim as an (n,n)-combination with n inversions (pp.3-5). Five of Stanley's Twelvefold Way entries involve partitions (pp.0-1).

- **Record**: `integer-partition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/integer-partition.toml))
- **Type**: mathematical-object
- **Aliases**: partition, integer partition

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/7.2.1.4/) |
| occurs | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.5/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf4b/7.2.1.7/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → counts | [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/partition-function/) | (observed) | pf3b p.5: p(n) is the number of partitions of n |
| → counts | [Partitions of n into m parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/partition-into-m-parts/) | (observed) | pf3b p.9 |
| ← required by | [Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/algorithm-7-2-1-4p/) | (observed) | pf3b p.2 |
| ← solved by | [Boscovich's partition generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/boscovich-partition-algorithm/) | (observed) | pf4b:7.2.1.7 p.21: generates all partitions of n ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc4b-ps-gz)) |
| ← exemplified by | [Bulgarian solitaire](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/bulgarian-solitaire/) | (observed) | pf3b:7.2.1.4 p.25 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc3b-ps-gz)): a dynamical system on partitions of n |
| ← specialised by | [Partition into distinct parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/distinct-part-partition/) | (provisional) | classification judgement: a partition with the extra condition that parts differ |
| ← required by | [Ferrers diagram](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/ferrers-diagram/) | (observed) | pf3b p.3 |
| ← required by | [Finite abelian group](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/finite-abelian-group/) | (observed) | pf3b:7.2.1.4 p.63 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc3b-ps-gz)): classified by partitions of the exponents |
| ← required by | [Majorization of partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/majorization/) | (observed) | pf3b p.22, exercise 54: defined on partitions alpha = a1 a2 ... |
| ← generalised by | [Partitions of a multiset (multipartitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/multiset-partition/) | (observed) | pf3b p.38: partitions of n are partitions of a multiset of n equal elements |
| ← approached by | [Bijective proof of a partition identity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/partition-bijection/) | (provisional) | classification judgement: bijections between partition classes |
| ← required by | [Gray codes for integer partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/partition-gray-code/) | (observed) | pf3b p.15 |
| ← approached by | [Random generation of combinatorial objects](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/random-generation/) | (provisional) | classification judgement: exercise 47 samples partitions |
| ← approached by | [Ranking and unranking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/ranking-and-unranking/) | (provisional) | classification judgement: exercises 52-53 rank partitions |
| ← specialised by | [Partition with restricted parts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/restricted-partition/) | (provisional) | classification judgement: parts limited to a set |
| ← required by | [Theorem 7.2.1.4C (Cauchy's formula for doubly bounded partitions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/theorem-7-2-1-4c/) | (observed) | pf3b p.13 |
| ← required by | [The Twelvefold Way](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/twelvefold-way/) | (observed) | pf3b:7.2.1.4 p.1 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc3b-ps-gz)): the five remaining entries all involve partitions |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-1-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-3-about) | concerns | prove, derive | (observed) |
| pf3b [§7.2.1.4 exercise 4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-4-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-5-about) | concerns | design, analyse | (observed) |
| pf3b [§7.2.1.4 exercise 10](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-10-about) | concerns | characterise | (observed) |
| pf3b [§7.2.1.4 exercise 11](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-11-about) | concerns | compute | (observed) |
| pf3b [§7.2.1.4 exercise 12](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-12-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 13](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-13-about) | concerns | construct | (observed) |
| pf3b [§7.2.1.4 exercise 29](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-29-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 43](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-43-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 44](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-44-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 47](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-47-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 68](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-68-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 69](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-69-about) | concerns | compute | (observed) |
| pf3b [§7.2.1.4 exercise 72](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf3b/7.2.1.4/exercises/#ex-72-about) | concerns | prove, derive | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:194`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#all4a-pre-ps-gz-194) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/) | p. 399, line 11 | bibliography | An O(n^{1/2}) statement gains a citation to the Handbook of Combinatorics 2 (MIT Press, 1995). | (observed) |
| [`all4a-pre.ps.gz:421`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#all4a-pre-ps-gz-421) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/) | p. 759, replacement for last three lines of answer 64 | history | The end of answer 64 credits the construction to T. Colthurst and M. Kleber (arXiv) and notes that Euler counted such partitions in 1750. | (observed) |
| [`all4a-pre.ps.gz:422`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#all4a-pre-ps-gz-422) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/) | p. 761, end of answer 73 | bibliography | Answer 73 notes a generalization by N. J. Fine (1959), citing R. A. Gilbert, AMM 122 (2015). | (provisional) |
| [`err4a.textxt:47`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4a-textxt-47) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/) | p. 505, new intro to the subsection on integer partitions | history | New opening of the integer-partitions subsection: partitions already appear in Chapter 12, Part 4 of the Bhagavati Sutra, a Jain canonical text completed before AD 500, replacing an earlier attribution. | (observed) |
| [`err4a.textxt:94`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4a-textxt-94) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/) | p. 816, append to answer 32 | new-text | Answer 32 gains an appended note on partitions into parts from a given set of integers. | (observed) |
| [`err4f3.textxt:142`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f3-textxt-142) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f3/) | p. 111, replacement for answer 13 | answer | Replacement answer 13: an explicit bijection with a worked example and 1882 citation. | (observed) |
| [`err4f3.textxt:172`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f3-textxt-172) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f3/) | p. 124, lines 12--13 | history | Records that the Bulgarian solitaire problem is said to come from Russia via Bulgaria and Sweden. | (observed) |
| [`err4f3.textxt:173`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f3-textxt-173) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f3/) | p. 124, new answer | new-text | New answer 72 for the Bulgarian solitaire exercise, with a Hopkins-Sellers reference; former 72 becomes 73. | (observed) |
| [`err4f3.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f3-textxt-43) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f3/) | p. 41, lines 10 and 11 | wording | Rephrases the definition of t as the number of distinct parts. | (observed) |
| [`err4f3.textxt:59`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f3-textxt-59) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f3/) | p. 51, line 4 after Table~3 | notation | Subscript range of the partition notation is replaced by an open-ended form. | (observed) |
| [`err4f3.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f3-textxt-62) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f3/) | p. 54, new wording for exercise 13 | exercise | Rewords exercise 13 (Franklin, 1882) as a bijection between partitions with k repeated parts and with k even parts, with an example. | (observed) |
| [`err4f3.textxt:81`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f3-textxt-81) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f3/) | p. 61, new exercise | new-exercise | New exercise 72 (Bulgarian solitaire: partitions with no predecessor); the old 72 becomes 73. | (observed) |
| [`err4f4.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f4-textxt-34) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f4/) | p. 67, line $-14$ or $-15$ | history | Prefixes 'We saw above that' to a statement about Bishop Wibold. | (observed) |
| [`err4f4.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f4-textxt-35) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f4/) | p. 67, line $-11$ | history | Adds a sentence that Thomas Harriot, in unpublished work a few years earlier, had considered up to six dice, citing Stedall in Historia Math. 34 (2007). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q1082910`](https://www.wikidata.org/wiki/Q1082910) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'integer partition' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | [`en:Integer_partition`](https://en.wikipedia.org/wiki/Integer_partition) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); same notion |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; label names combinatorial aspects of partitions of integers |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`11P81`](https://zbmath.org/classification/?q=cc%3A11P81) Elementary theory of partitions | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; label names the elementary theory of partitions |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/oeis/) | [`A000041`](https://oeis.org/A000041) | related | (observed) | oeis.org A000041 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); the partition numbers count this object; the entry cites Section 7.2.1.4 |
