# Combination of a multiset (multicombination)

> A t-element submultiset of a multiset (pf3a p.16, the 37 five-ball draws of (51)); counted by Bernoulli's generating-function argument (Ars Conjectandi, 1713) and equivalent to bounded compositions, which are special contingency tables (pp.16-18). Combinations with repetition of s+1 kinds (p.2, eqs.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/multiset-combination/

Concept `multiset-combination`, type mathematical-object.

# Combination of a multiset (multicombination)

A t-element submultiset of a multiset (pf3a p.16, the 37 five-ball draws of (51)); counted by Bernoulli's generating-function argument (Ars Conjectandi, 1713) and equivalent to bounded compositions, which are special contingency tables (pp.16-18). Combinations with repetition of s+1 kinds (p.2, eqs. (6)-(7)) are the unbounded case.

- **Record**: `multiset-combination` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/multiset-combination.toml))
- **Type**: mathematical-object
- **Aliases**: multicombination, combination with repetitions, bounded composition

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3a/7.2.1.3/) |
| defined | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.2.1.3/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf4b/7.2.1.7/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/combination/) | (observed) | pf3a p.16 |
| ← specialised by | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/combination/) | (observed) | pf3a p.16: combinations of a multiset generalise those of a set |
| ← exemplified by | [Ludus Clericalis (Wibold's game of virtues)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/ludus-clericalis/) | (observed) | pf4b:7.2.1.7 p.7: the 56 throws are the 3-combinations of 6 with repetition ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc4b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f3.textxt:38`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f3-textxt-38) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f3/) | p. 39, line $-16$ | wording | Clarifies "n-multicombinations of N" as "of N things". | (observed) |
| [`err4f3.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f3-textxt-12) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f3/) | p. 2, line 7 | notation | The term "multicombination" is italicised as the defined term and the sentence adds that it is a choice from s+1 kinds of things. | (observed) |
| [`err4f3.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f3-textxt-18) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f3/) | p. 8, near the bottom | wording | Replaces "increasing/decreasing" by "nondecreasing/nonincreasing" where equal elements are allowed. | (observed) |
| [`err4f4.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f4-textxt-39) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f4/) | p. 74, new wording for exercise 15 | exercise | Gives a new wording for exercise 15, which counts multicombinations (with repetition) in lexicographic order that begin with a given number j. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement (enumeration by generating functions); second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Exact enumeration problems, generating functions' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05A17`](https://zbmath.org/classification/?q=cc%3A05A17) Combinatorial aspects of partitions of integers | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorial aspects of partitions of integers' covers it, relatedMatch confirmed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q2985052`](https://www.wikidata.org/wiki/Q2985052) | close match | (observed) | Wikidata item 'repeated combination' (no English description), enwiki sitelink none, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item 'repeated combination' (alias multicombination; frwiki 'Combinaison avec répétition'), no enwiki sitelink; close, not exact, because the record's multicombinations are of a given multiset (bounded multiplicities); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree-with-note ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): combinations of a multiset; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
