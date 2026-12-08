# Algorithm 7.2.1.2L (Lexicographic permutation generation)

> Visits all permutations of a multiset in lexicographic order by finding the rightmost ascent, swapping in the next larger element and reversing the suffix; analysed for multisets in exercises 6-7. Heading at pf2b p.1 = v4f2 p.39.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2l/

Concept `algorithm-7-2-1-2l`, type algorithm.

# Algorithm 7.2.1.2L (Lexicographic permutation generation)

Visits all permutations of a multiset in lexicographic order by finding the rightmost ascent, swapping in the next larger element and reversing the suffix; analysed for multisets in exercises 6-7. Heading at pf2b p.1 = v4f2 p.39.

- **Record**: `algorithm-7-2-1-2l` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2l.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-L` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-L` (no unit record yet) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/) |
| occurs | `v4f2:7.2.1.2:ans-1` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-2` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-6` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-7` (no unit record yet) |
| occurs | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf3a/7.2.1.3/) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/) |
| defines (unit record) | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← has variant | [Algorithm 7.2.1.2X (Lexicographic permutations with restricted prefixes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-1-2x/) | (provisional) | pf2b p.16 = v4f2 p.54 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): lexicographic order with prefix cutoffs |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:113`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-113) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 101, in step L2.2$@'$ of answer 1 | algorithm | Step L2.2' of the streamlined Algorithm L in answer 1 restated as a while loop. | (observed) |
| [`err4f2.textxt:114`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-114) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 101, line 13 of answer 1 | math | Answer 1: the reversed segment is a_{j+2}..a_{n-1}, not a_{j+1}..a_{n-1}. | (observed) |
| [`err4f2.textxt:115`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-115) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 101, in step L4.1$'$ of answer 1 | algorithm | Step L4.1' of answer 1 restated as a while loop. | (observed) |
| [`err4f2.textxt:116`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-116) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 101, in answer 2 | notation | The reverse-colex variant of Algorithm L in answer 2 has steps renamed L1-L4 to M1-M4. | (observed) |
| [`err4f2.textxt:118`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-118) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 102, line 2 of answer 6(b) | math | Answer 6(b) (comparisons in Algorithm L on multisets): the Iverson bracket is [n_l > n'_l], not <. | (observed) |
| [`err4f2.textxt:119`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-119) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 102, replacement for line 2 of answer 7 | math | Answer 7: line 2's expansion of the mean comparison count is replaced by a corrected series. | (observed) |
| [`err4f2.textxt:45`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-45) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 39, or 40, in step L4 | algorithm | Step L4's reversal loop is restated as a while loop. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-oeis-pf3b-pf0a-v1f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/) | `research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/` | 4 observation | 12 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Permutation#Generation_in_lexicographic_order`](https://en.wikipedia.org/wiki/Permutation#Generation_in_lexicographic_order) | close match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) article Permutation (Wikidata Q161519); section anchor not machine-checked; match strength is a classification judgement; second reading 2026-12-08: agree, page checked, section anchor not checked (Wikipedia parse API refused this client) ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) article 'Permutation' heading or anchor 'Generation in lexicographic order' found in its raw wikitext (rev 1384190504, sha256 b9952675945a…, 2026-12-08; [`research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikipedia-structure.tsv)); read on pf2b ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc2b-ps-gz), sha256 78f5235f…, digest checked) p.1: the anchor is the heading 'Generation in lexicographic order' of the article's raw wikitext; that section gives the next-permutation-in-lexicographic-order method, handling repeated values, as Algorithm L (p.1) does for multisets; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q161519`](https://www.wikidata.org/wiki/Q161519) | related | (provisional) | Wikidata item 'permutation' (change of ordering in a (mathematical) set), enwiki sitelink en:Permutation, fetched from Special:EntityData rev 2573815137 2026-12-08T13:16:53Z ([`research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/items-20261208.json)); match strength is a classification judgement: the algorithm generates permutations in lexicographic order; the record's Wikipedia facet is on a section of the same article |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
