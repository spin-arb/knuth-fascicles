# Combinatorial number system

> Every nonnegative N is written uniquely as a sum of binomial coefficients C(c_t,t)+...+C(c_1,1) with c_t > ... > c_1 >= 0; Theorem 7.2.1.3L shows this sum is the rank of c_t...c_1 in lexicographic order (pf3a p.6, eq. (20)), with a citation to Ernesto Pascal (1887). An 'alternating' variant ranks co

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/combinatorial-number-system/

Concept `combinatorial-number-system`, type notation.

# Combinatorial number system

Every nonnegative N is written uniquely as a sum of binomial coefficients C(c_t,t)+...+C(c_1,1) with c_t > ... > c_1 >= 0; Theorem 7.2.1.3L shows this sum is the rank of c_t...c_1 in lexicographic order (pf3a p.6, eq. (20)), with a citation to Ernesto Pascal (1887). An 'alternating' variant ranks combinations in revolving-door order (p.9).

- **Record**: `combinatorial-number-system` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/combinatorial-number-system.toml))
- **Type**: notation
- **Aliases**: combinatorial representation of degree t, combinadic

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf3a/7.2.1.3/) |
| defined | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/combination/) | (observed) | pf3a p.6: the representation is read off a t-combination |
| ← required by | [Shadow (and upper shadow) of a set of combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/shadow/) | (observed) | pf3a p.19: kappa_t N is defined from the degree-t representation of N |
| ← proved by | [Theorem 7.2.1.3L (rank of a combination in lexicographic order)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-1-3l/) | (observed) | pf3a p.6 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:85`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all1-prepre-ps-gz-85) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v1/) | p. 73, line 2 of exercise 56 | math | The representation stated in exercise 56 (n as a sum of three binomial coefficients) is corrected with a different ordering of the parameters (a > b > c >= 0). | (observed) |
| [`all1-prepre.ps.gz:415`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#all1-prepre-ps-gz-415) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v1/) | p. 489, replacement for answer 56 | answer | Answer 56 is replaced to fit the revised exercise: it lists the representations, describes them as combinations, gives the greedy method and points to Section 7.2.1.3. | (observed) |
| [`err1-2e.ps.gz:322`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err1-2e-ps-gz-322) | v1e2 | p. 488, additional material for answer 56 | answer | Answer 56 adds the greedy method for finding the representation and a pointer to Section 7.2.1. | (observed) |
| [`err1-2e.ps.gz:428`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err1-2e-ps-gz-428) | v1e2 | p. 556, new answer | answer | New answer 22 allocates tetrahedral arrays via the binomial number system. | (observed) |
| [`err4f3.textxt:41`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/errata/#err4f3-textxt-41) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f3/) | p. 40, line 3 before {\eq(13)} | bibliography | Adds Comet (1959) as a reference for the representation just defined. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q5150829`](https://www.wikidata.org/wiki/Q5150829) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item labelled 'Combinatorial number system' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Combinatorial_number_system`](https://en.wikipedia.org/wiki/Combinatorial_number_system) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); article on the same representation |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/oeis/) | [`A194847`](https://oeis.org/A194847) | related | (observed) | oeis.org A194847 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); gives the leading digit i of n = C(i,3)+C(j,2)+C(k,1) and cites Section 7.2.1.3 eq. (20); its data start 2,3,3,3, the degree-3 representation of 0,1,2,3 |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`05A10`](https://zbmath.org/classification/?q=cc%3A05A10) Factorials, binomial coefficients, combinatorial functions | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Factorials, binomial coefficients, combinatorial functions' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement (a radix-like representation of integers); second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Radix representation; digital problems' covers it, relatedMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): ranks combinations; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree-with-note ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
