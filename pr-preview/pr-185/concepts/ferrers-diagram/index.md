# Ferrers diagram

> The array of n dots with a_j dots in row j that pictures a partition, named after N. M. Ferrers (1853); its largest square subarray is the Durfee square, after W. P. Durfee (1882) (pf3b p.3, Fig. 28). Replacing dots by boxes gives the tableau shape behind the rim representation (p.4).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/ferrers-diagram/

Concept `ferrers-diagram`, type notation.

# Ferrers diagram

The array of n dots with a_j dots in row j that pictures a partition, named after N. M. Ferrers (1853); its largest square subarray is the Durfee square, after W. P. Durfee (1882) (pf3b p.3, Fig. 28). Replacing dots by boxes gives the tableau shape behind the rim representation (p.4).

- **Record**: `ferrers-diagram` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ferrers-diagram.toml))
- **Type**: notation

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/) |
| defined | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/integer-partition/) | (observed) | pf3b p.3 |
| ← required by | [Conjugate of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/conjugate-partition/) | (observed) | pf3b p.4 |
| ← required by | [Durfee square](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/durfee-square/) | (observed) | pf3b:7.2.1.4 p.3 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc3b-ps-gz)): a square inside the diagram |
| ← required by | [Hook (of a Ferrers diagram)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/hook/) | (observed) | pf3b:7.2.1.4 p.53 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc3b-ps-gz)): hooks are taken in the diagram |
| ← required by | [Limit shape of a random partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/limit-shape/) | (observed) | pf3b:7.2.1.4 p.12 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc3b-ps-gz)): a shape of diagrams |
| ← required by | [Rim representation of a partition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/rim-representation/) | (observed) | pf3b:7.2.1.4 p.4 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc3b-ps-gz)): the rim is the boundary of the diagram |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 8](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/exercises/#ex-8-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/exercises/#ex-9-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 14](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/exercises/#ex-14-about) | concerns | construct | (observed) |
| pf3b [§7.2.1.4 exercise 16](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/exercises/#ex-16-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 17](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/exercises/#ex-17-about) | concerns | derive | (observed) |
| pf3b [§7.2.1.4 exercise 57](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/exercises/#ex-57-about) | concerns | prove | (observed) |
| pf3b [§7.2.1.4 exercise 70](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/exercises/#ex-70-about) | concerns | prove, characterise | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:420`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#all4a-pre-ps-gz-420) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/) | p. 755, a better solution to answer 54(b) | answer | A better solution to answer 54(b): via the Ferrers diagram, majorization implies an inequality between sums of min(k, a_j) and min(k, b_j), proved for all k. | (observed) |
| [`err4f3.textxt:144`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f3-textxt-144) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/) | p. 111, replacement for second paragraph of answer 14 | answer | Second paragraph of answer 14 is replaced with a Durfee-rectangle parametrisation of distinct parts. | (observed) |
| [`err4f3.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f3-textxt-39) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/) | p. 40, line 5 before {\eq(11)} | wording | Replaces rows-and-columns transposition by reflecting the Ferrers diagram about its main diagonal. | (observed) |
| [`err4f3.textxt:102`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f3-textxt-102) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/) | p. 81, line 7 after the illustration | wording | "Ferrers diagram" is replaced by "tableau shape". | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q20202373`](https://www.wikidata.org/wiki/Q20202373) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'Ferrers diagram' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:Ferrers_diagram`](https://en.wikipedia.org/wiki/Ferrers_diagram) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); enwiki sitelink of that item |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q5316364`](https://www.wikidata.org/wiki/Q5316364) | related | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Durfee square, defined on the same page |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, broadMatch confirmed |
