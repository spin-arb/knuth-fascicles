# Stirling numbers of the second kind (set partitions into m blocks)

> The number of partitions of an n-set into exactly m blocks; pf3b pp.34-36 estimates them uniformly in m by the saddle point method (an asymptotic expansion first obtained by Moser and Wyman, 1957), locates the block count of the largest one (eq. (47)) and compares it with the Bell number.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/stirling-subset-number/

Concept `stirling-subset-number`, type sequence.

# Stirling numbers of the second kind (set partitions into m blocks)

The number of partitions of an n-set into exactly m blocks; pf3b pp.34-36 estimates them uniformly in m by the saddle point method (an asymptotic expansion first obtained by Moser and Wyman, 1957), locates the block count of the largest one (eq. (47)) and compares it with the Bell number.

- **Record**: `stirling-subset-number` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/stirling-subset-number.toml))
- **Type**: sequence
- **Aliases**: {n over m} for set partitions, Stirling subset numbers

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f3/7.2.1.5/) |
| defined | pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.5/) |
| defined | v4a [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/7.2.1.5/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf4b/7.2.1.7/) |
| occurs | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf6a/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Bell numbers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/bell-number/) | (observed) | pf3b p.34: summing over m gives varpi_n |
| ← required by | [Random k-SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/random-k-sat/) | (observed) | pf6a p.50 eq. (77) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/sources/#src-fasc6a-ps-gz)) |
| ← counted by | [Partition of a set](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/concepts/set-partition/) | (observed) | pf3b p.34: partitions with exactly m blocks |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/pf3b/7.2.1.4/exercises/#ex-1-about) | concerns | derive | (observed) |

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err1-2e.ps.gz:66`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err1-2e-ps-gz-66) | v1e2 | p. 65, more to come | new-text | Plan: introduce hypergeometric functions, rename Stirling numbers as cycle and subset numbers with Karamata's 1935 notation, and trim the expansion formulas. | (observed) |
| [`err1-2e.ps.gz:346`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err1-2e-ps-gz-346) | v1e2 | p. 496, new answer following line 4 | answer | New answer 20 expresses the coefficient by Stirling subset numbers, Eq. 1.2.6-(41). | (observed) |
| [`err4a.textxt:46`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4a-textxt-46) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/) | p. 505, line 15 | notation | "Stirling subset numbers" becomes "Stirling partition numbers". | (observed) |
| [`err4a.textxt:98`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4a-textxt-98) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4a/) | p. 824, line 16 | notation | "Stirling subset number" becomes "Stirling partition number" in the notation index. | (observed) |
| [`err4b.textxt:232`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4b-textxt-232) | [v4b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4b/) | p. 662, line 16 | wording | In the index to notations, 'Stirling subset number' becomes 'Stirling partition number'. | (observed) |
| [`err4f5.textxt:70`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/errata/#err4f5-textxt-70) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/works/v4f5/) | p. 136, in exercise 123 | math | Exercise 123: 'into m parts' becomes 'into parts', and a missing plus sign is restored in a sum of Stirling-number terms. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/oeis/) | [`A008277`](https://oeis.org/A008277) | exact match | (observed) | oeis.org A008277 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); triangle of Stirling numbers of the second kind, S2(n,k) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikidata/) | [`Q2601117`](https://www.wikidata.org/wiki/Q2601117) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'Stirling number of the second kind' with OEIS ID (P829) A008277 |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/wikipedia/) | [`en:Stirling_numbers_of_the_second_kind`](https://en.wikipedia.org/wiki/Stirling_numbers_of_the_second_kind) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); same numbers |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/msc2020/) | [`11B73`](https://zbmath.org/classification/?q=cc%3A11B73) Bell and Stirling numbers | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; label names Bell and Stirling numbers |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-195/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003632` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a counting array; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
