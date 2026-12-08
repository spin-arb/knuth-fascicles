# Combination ((s,t)-combination)

> A choice of t of n things, written (s,t)-combination with s = n - t to stress the symmetry (pf3a p.1); the text treats it in at least eight equivalent guises: bit strings with s 0s and t 1s, index lists c_t...c_1, dual lists, multicombinations, two kinds of compositions and lattice paths, all tabula

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/combination/

Concept `combination`, type mathematical-object.

# Combination ((s,t)-combination)

A choice of t of n things, written (s,t)-combination with s = n - t to stress the symmetry (pf3a p.1); the text treats it in at least eight equivalent guises: bit strings with s 0s and t 1s, index lists c_t...c_1, dual lists, multicombinations, two kinds of compositions and lattice paths, all tabulated for s = t = 3 in Table 1 (pp.2-3).

- **Record**: `combination` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/combination.toml))
- **Type**: mathematical-object
- **Aliases**: t-combination of n things, (s,t)-combination, k-subset

## Where it is treated

| How | Section |
|---|---|
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3a/7.2.1.3/) |
| defined | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/7.2.1.3/) |
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf3b/7.2.1.4/) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4a/7.2.1.6/) |
| occurs | pf4b [§7.2.1.7 History and further references](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf4b/7.2.1.7/) |
| occurs | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Permutation of a multiset](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/multiset-permutation/) | (observed) | pf3a p.4: (s,t)-combinations as bit strings are the permutations of the multiset {s*0, t*1} |
| → specialises | [Combination of a multiset (multicombination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/multiset-combination/) | (observed) | pf3a p.16: combinations of a multiset generalise those of a set |
| ← required by | [Algorithm 7.2.1.3L (Lexicographic combinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/algorithm-7-2-1-3l/) | (observed) | pf3a p.4 |
| ← required by | [Binomial tree T_n](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/binomial-tree/) | (observed) | pf3a p.6: level-t paths of T_n are the t-combinations |
| ← required by | [Combinatorial number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/combinatorial-number-system/) | (observed) | pf3a p.6: the representation is read off a t-combination |
| ← required by | [Composition of an integer](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/integer-composition/) | (observed) | pf3a:7.2.1.3 p.2 ([fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc3a-ps-gz)): equivalent to an (s,t)-combination |
| ← exemplified by | [Llull's combinatorial art (ars combinatoria)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/llull-combinatorial-art/) | (observed) | pf4b:7.2.1.7 p.8: systematic contemplation of all pairs and triples ([fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4b-ps-gz)) |
| ← generalised by | [Combination of a multiset (multicombination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/multiset-combination/) | (observed) | pf3a p.16 |
| ← required by | [Near-perfect (and homogeneous, perfect) schemes for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/near-perfect-combination-scheme/) | (observed) | pf3a pp.9-15 |
| ← required by | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/nested-parentheses/) | (observed) | pf4a p.3 eq. (8): z1...zn is a constrained n-combination of {1..2n} ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/revolving-door-gray-code/) | (observed) | pf3a p.8 |
| ← required by | [Shadow (and upper shadow) of a set of combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/shadow/) | (observed) | pf3a p.18 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:182`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#all4a-pre-ps-gz-182) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/) | p. 357, after Table 1 | wording | After Table 1, positions is glossed as subscripts, and leftmost position refers to (13). | (observed) |
| [`all4a-pre.ps.gz:183`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#all4a-pre-ps-gz-183) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/) | p. 358, line -13 | wording | This algorithm generates becomes This algorithm visits. | (observed) |
| [`all4a-pre.ps.gz:184`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#all4a-pre-ps-gz-184) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/) | p. 359, line 18 | math | A condition t < n is corrected to 0 < t < n. | (observed) |
| [`all4a-pre.ps.gz:185`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#all4a-pre-ps-gz-185) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/) | p. 361, line 19 | wording | This algorithm generates becomes This algorithm visits. | (observed) |
| [`all4a-pre.ps.gz:188`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#all4a-pre-ps-gz-188) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/) | p. 365, line 13 | typo | Typographic change to genlex methods. | (observed) |
| [`err4f3.textxt:112`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f3-textxt-112) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/) | p. 87, last line of answer 6 | math | A binomial coefficient in answer 6 has its upper index corrected. | (observed) |
| [`err4f3.textxt:134`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f3-textxt-134) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/) | p. 108, line 2 of answer 107 | math | 3-combinations becomes 2-combinations in answer 107. | (observed) |
| [`err4f3.textxt:135`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f3-textxt-135) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/) | p. 109, new answer | new-text | New answer 111 to the added Erdos-Ko-Rado exercise. | (observed) |
| [`err4f3.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f3-textxt-29) | [v4f3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f3/) | p. 35, new exercise | new-exercise | New exercise 111 (Erdos-Ko-Rado theorem for intersecting families of r-combinations, rated M26) added with a hint. | (observed) |
| [`err4f4.textxt:39`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/errata/#err4f4-textxt-39) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f4/) | p. 74, new wording for exercise 15 | exercise | Gives a new wording for exercise 15, which counts multicombinations (with repetition) in lexicographic order that begin with a given number j. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [v4f3-concepts-printed: Fascicle 3 concepts located in print, facets second-read](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/v4f3-concepts-printed/) | `research/inventory/v4f3-concepts-printed/` | 3 observation | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q202805`](https://www.wikidata.org/wiki/Q202805) | exact match | (observed) | Wikidata SPARQL ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); label 'combination', described as a selection where order does not matter |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:Combination`](https://en.wikipedia.org/wiki/Combination) | exact match | (observed) | enwiki sitelink of the Wikidata item (Wikidata SPARQL, [`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); article on the same notion |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/oeis/) | [`A007318`](https://oeis.org/A007318) | related | (observed) | oeis.org A007318 JSON ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)); Pascal's triangle; pf3a p.1 counts the t-combinations of n by the binomial coefficient |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`05A10`](https://zbmath.org/classification/?q=cc%3A05A10) Factorials, binomial coefficients, combinatorial functions | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement (binomial coefficients and combinatorial functions); second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Factorials, binomial coefficients, combinatorial functions' covers it, broadMatch confirmed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement (generation of combinations as combinatorics in computer science); second reading 2026-12-07 ([`research/inventory/v4f3-concepts-printed/data/facet-review.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/facet-review.tsv)): scope 'Combinatorics in computer science' covers it, broadMatch confirmed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); first placement ([`research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v4f3-concepts-printed/data/ccs-placements.tsv)): combinations are the class's own subject; the class also covers permutations; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
