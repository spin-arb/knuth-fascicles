# Theorem 7.2.1.4H (cost bound for Algorithm H)

> The accumulated cost measure c_m(n) of Algorithm 7.2.1.4H, the sum of j - 1 over its outputs, is at most 3 times the number of partitions it generates plus m, so H's time per partition is bounded although the ratio of cost to output can be m in degenerate cases (pf3b p.14).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/theorem-7-2-1-4h/

Concept `theorem-7-2-1-4h`, type theorem.

# Theorem 7.2.1.4H (cost bound for Algorithm H)

The accumulated cost measure c_m(n) of Algorithm 7.2.1.4H, the sum of j - 1 over its outputs, is at most 3 times the number of partitions it generates plus m, so H's time per partition is bounded although the ratio of cost to output can be m in degenerate cases (pf3b p.14).

- **Record**: `theorem-7-2-1-4h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-4h.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.4:thm-H` (no unit record yet) |
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/) |
| defined | `v4a:7.2.1.4:thm-H` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.1.4H (Partitions into m parts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/concepts/algorithm-7-2-1-4h/) | (observed) | pf3b p.14 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 50](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/#ex-50-about) | establishes | prove, derive | (observed) |
| pf3b [§7.2.1.4 exercise 51](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/works/pf3b/7.2.1.4/exercises/#ex-51-about) | concerns | analyse, open problem | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Analysis of algorithms' covers it, broadMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/classifications/acm-ccs-2012/) | `10003752.10003809` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a running-time bound for an algorithm; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
