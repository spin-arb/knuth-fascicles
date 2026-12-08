# Theorem 7.2.1.4D (Dedekind's functional equation for P(z))

> The partition generating function satisfies a functional relation (31) expressing ln P(e^-t) through ln P(e^(-4 pi^2/t)) for Re t > 0, so its behaviour near z = 1 follows from its behaviour near 0; derived in the text by Poisson summation (pf3b p.7) and credited to Richard Dedekind (1877), who state

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/theorem-7-2-1-4d/

Concept `theorem-7-2-1-4d`, type theorem.

# Theorem 7.2.1.4D (Dedekind's functional equation for P(z))

The partition generating function satisfies a functional relation (31) expressing ln P(e^-t) through ln P(e^(-4 pi^2/t)) for Re t > 0, so its behaviour near z = 1 follows from its behaviour near 0; derived in the text by Poisson summation (pf3b p.7) and credited to Richard Dedekind (1877), who stated it for his eta function, z^(1/24)/P(z) (p.8). It is the starting point of the Hardy-Ramanujan asymptotics.

- **Record**: `theorem-7-2-1-4d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-4d.toml))
- **Type**: theorem
- **Aliases**: Dedekind's transformation for the partition generating function

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.4:thm-D` (no unit record yet) |
| defined | v4f3 [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f3/7.2.1.4/) |
| defined | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/) |
| defined | `v4a:7.2.1.4:thm-D` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Partition numbers p(n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/partition-function/) | (observed) | pf3b p.8 |
| ← required by | [Hardy-Ramanujan-Rademacher formula](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/hardy-ramanujan-rademacher-formula/) | (observed) | pf3b:7.2.1.4 p.8 ([fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc3b-ps-gz)): the asymptotics rest on the behaviour of P(z) near z = 1 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Exercises

Exercises that the inventory's exercise-semantics records link to this concept, with what each asks. Problems and results are summarised on the exercise pages, in the inventory's own words.

| Exercise | Link | Task | Standing |
|---|---|---|---|
| pf3b [§7.2.1.4 exercise 27](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf3b/7.2.1.4/exercises/#ex-27-about) | establishes | derive | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q1182161`](https://www.wikidata.org/wiki/Q1182161) | related | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Dedekind eta function; pf3b p.8 says Dedekind wrote eta for z^(1/24)/P(z) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`11F20`](https://zbmath.org/classification/?q=cc%3A11F20) Dedekind eta function, Dedekind sums | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Dedekind eta function, Dedekind sums' covers it, relatedMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`11P82`](https://zbmath.org/classification/?q=cc%3A11P82) Analytic theory of partitions | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Analytic theory of partitions' covers it, broadMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003629` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Generating functions' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a functional equation for a generating function; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
