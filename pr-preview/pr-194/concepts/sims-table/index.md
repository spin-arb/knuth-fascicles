# Sims table

> Sets S_1..S_{n-1} of permutations (after Charles C. Sims) such that every element of a permutation group is uniquely a product of one member of each; Lemma S characterises them, and they parameterise the general permutation generator Algorithm 7.2.1.2G and its dual H.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/sims-table/

Concept `sims-table`, type data-structure.

# Sims table

Sets S_1..S_{n-1} of permutations (after Charles C. Sims) such that every element of a permutation group is uniquely a product of one member of each; Lemma S characterises them, and they parameterise the general permutation generator Algorithm 7.2.1.2G and its dual H.

- **Record**: `sims-table` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sims-table.toml))
- **Type**: data-structure
- **Aliases**: table of coset representatives

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f2/7.2.1.2/) |
| defined | `pf2b:7.2.1.2:lemma-S` (no unit record yet) |
| defined | `v4a:7.2.1.2:lemma-S` (no unit record yet) |
| occurs | `pf2b:7.2.1.2:alg-G` (no unit record yet) |
| occurs | `pf2b:7.2.1.2:alg-H` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-36` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-37` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-43` (no unit record yet) |
| occurs | `v4a:7.2.1.2:alg-G` (no unit record yet) |
| occurs | `v4a:7.2.1.2:alg-H` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf2b/7.2.1.2/) |
| defines (unit record) | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← implemented by | [Algorithm 7.2.1.2G (General permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-1-2g/) | (observed) | pf2b p.9 = v4f2 p.47 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) (Lemma S) and p.11 |
| ← implemented by | [Algorithm 7.2.1.2H (Dual permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/algorithm-7-2-1-2h/) | (observed) | pf2b p.17 = v4f2 p.55 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:131`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f2-textxt-131) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f2/) | p. 106, in answer 36 | math | Answer 36 (Sims table for 4x4 tic-tac-toe automorphisms): two cycle notations corrected. | (observed) |
| [`err4f2.textxt:132`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f2-textxt-132) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f2/) | p. 106, in answer 37 | math | Answer 37 (number of Sims tables usable with Algorithms G and H): count corrected to k!^k ways and A_n restated as a product with A_10 ~ 1.148 x 10^170. | (observed) |
| [`err4f2.textxt:133`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f2-textxt-133) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f2/) | p. 107, line 4 of answer 43 | math | Answer 43 (Sims table of short cycles): the missing definitions of alpha(k,1) and alpha(k,j) are supplied. | (observed) |
| [`err4f2.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/errata/#err4f2-textxt-51) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f2/) | p. 52, line 6 after the illustration | math | In the tree view of the general permutation generator, the move to a right sibling goes from c_{n-1}..c_{k+1}(j-1) to c_{n-1}..c_{k+1}j (indices shifted by one). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Schreier–Sims_algorithm`](https://en.wikipedia.org/wiki/Schreier–Sims_algorithm) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q7432874); builds the base and strong generating set a Sims table records; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Strong_generating_set`](https://en.wikipedia.org/wiki/Strong_generating_set) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q7624555); match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`20B35`](https://zbmath.org/classification/?q=cc%3A20B35) Subgroups of symmetric groups | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 20B35 'Subgroups of symmetric groups'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q7432874`](https://www.wikidata.org/wiki/Q7432874) | related | (observed) | Wikidata item 'Schreier–Sims algorithm' (Polynomial algorithm for order of permutation group computation), enwiki sitelink en:Schreier–Sims_algorithm, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item of the record's en:Schreier–Sims_algorithm facet (relatedMatch); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q7624555`](https://www.wikidata.org/wiki/Q7624555) | related | (observed) | Wikidata item 'Strong generating set' (concept in the group theory of mathematics), enwiki sitelink en:Strong_generating_set, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item of the record's en:Strong_generating_set facet (relatedMatch); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
