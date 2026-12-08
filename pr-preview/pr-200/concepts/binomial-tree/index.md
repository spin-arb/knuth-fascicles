# Binomial tree T_n

> The trees T_n in which T_n is T_{n-1} with an extra copy of T_{n-1} attached (pf3a p.6, eq. (21)), so level t has C(n,t) nodes and root-to-node label paths list the t-combinations in lexicographic order; Algorithms 7.2.1.3L and T traverse one level, and Algorithm F explores the tree in preorder (pp.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/binomial-tree/

Concept `binomial-tree`, type data-structure.

# Binomial tree T_n

The trees T_n in which T_n is T_{n-1} with an extra copy of T_{n-1} attached (pf3a p.6, eq. (21)), so level t has C(n,t) nodes and root-to-node label paths list the t-combinations in lexicographic order; Algorithms 7.2.1.3L and T traverse one level, and Algorithm F explores the tree in preorder (pp.6-7).

- **Record**: `binomial-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binomial-tree.toml))
- **Type**: data-structure
- **Aliases**: binomial trees

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf3a/7.2.1.3/) |
| defined | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.2.1.3/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/combination/) | (observed) | pf3a p.6: level-t paths of T_n are the t-combinations |
| ← implemented by | [Algorithm 7.2.1.3F (Filling a rucksack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-1-3f/) | (observed) | pf3a p.7: the algorithm implicitly visits nodes of T_n in preorder |
| ← implemented by | [Algorithm 7.2.1.3L (Lexicographic combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-1-3l/) | (provisional) | pf3a p.6 says L and T can be regarded as traversing level t of T_n; a reading, not the stated mechanism |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q3607994`](https://www.wikidata.org/wiki/Q3607994) | close match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); item 'binomial tree' with the same recursive shape (B_k's root has children B_{k-1}, ..., B_0); our record also carries the combination labelling |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Trees' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked), which gives 'Data structures'; match judged agree-with-note ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003634` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Trees' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): a family of rooted trees; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
