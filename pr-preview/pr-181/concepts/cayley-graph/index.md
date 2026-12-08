# Cayley graph

> For a permutation group G with generators alpha_1..alpha_k, the directed graph on G with arcs from pi to pi alpha_j; 7.2.1.2 recasts Gray cycles for permutations as Hamiltonian cycles of Cayley graphs, with Rankin's Theorem R and exercises 68-75 and 112.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/cayley-graph/

Concept `cayley-graph`, type mathematical-object.

# Cayley graph

For a permutation group G with generators alpha_1..alpha_k, the directed graph on G with arcs from pi to pi alpha_j; 7.2.1.2 recasts Gray cycles for permutations as Hamiltonian cycles of Cayley graphs, with Rankin's Theorem R and exercises 68-75 and 112.

- **Record**: `cayley-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cayley-graph.toml))
- **Type**: mathematical-object

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/7.2.1.2/) |
| defined | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf2b/7.2.1.2/) |
| occurs | `pf2b:7.2.1.2:thm-R` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ex-112` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-73` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-74` (no unit record yet) |
| occurs | `v4a:7.2.1.2:thm-R` (no unit record yet) |
| occurs | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf0a/7/) |
| uses (unit record) | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4a/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Universal cycle of permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/universal-cycle-of-permutations/) | (observed) | err4f2.textxt:67 (sources/knuth/errata/err4f2.textxt): exercise 112(a) equates universal cycles with Cayley-graph Hamiltonian cycles |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:137`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-137) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 111, bottom line of answer 68 | bibliography | Answer 68 (Kompel'makher-Liskovets): page range 17-25 corrected to 17-21. | (observed) |
| [`err4f2.textxt:140`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-140) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 112, lines 9--13 of answer 73 | math | Answer 73 (Theorem R's hypotheses): the argument is redone with induced permutations alpha-hat and beta-hat on the vertex set, whose cycle counts give the odd-cycle conclusion. | (observed) |
| [`err4f2.textxt:141`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-141) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 112, replacement for lines 4--10 of answer 74 | math | Answer 74 (Rankin's criterion): lines 4-10 replaced by a corrected argument with gamma-hat = alpha-hat beta-hat^-, ending in the coprimality condition. | (observed) |
| [`err4f2.textxt:142`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-142) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 112, line $-1$ | typo | Answer 75: Erdős is spelled with an umlaut, as in the cited paper. | (observed) |
| [`err4f2.textxt:143`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-143) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 113, last line of answer 75 | notation | Answer 75: the directed torus is written with oriented-cycle symbols. | (observed) |
| [`err4f2.textxt:156`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-156) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 120, new answer 112 | new-text | New answer 112: Ruskey and Williams's (2010) recursive sigma/rho construction of explicit universal cycles of permutations, with the n = 4 example. | (observed) |
| [`err4f2.textxt:62`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-62) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 71, line 2 of exercise 74 | wording | Exercise 74 (Rankin): the Hamiltonian cycle is said to be in the Cayley graph for G. | (observed) |
| [`err4f2.textxt:63`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-63) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 72, line 1 of exercise 75 | exercise | Exercise 75 (directed torus) re-rated from M25 to M26. | (observed) |
| [`err4f2.textxt:64`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-64) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 72, line 1 of exercise 75 | notation | Exercise 75: the directed torus is written with oriented-cycle symbols. | (observed) |
| [`err4f2.textxt:67`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f2-textxt-67) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f2/) | p. 75, replacement for exercise 112 | new-exercise | Exercise 112 replaced by Williams's (2007) explicit universal cycles of permutations via Hamiltonian cycles in a two-generator Cayley graph; the old 112 becomes exercise 113 (HM43). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Cayley_graph`](https://en.wikipedia.org/wiki/Cayley_graph) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q859174); title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q859174`](https://www.wikidata.org/wiki/Q859174) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Cayley_graph; title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`05C25`](https://zbmath.org/classification/?q=cc%3A05C25) Graphs and abstract algebra (groups, rings, fields, etc.) | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C25 'Graphs and abstract algebra (groups, rings, fields, etc.)'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 05C45 'Eulerian and Hamiltonian graphs'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
