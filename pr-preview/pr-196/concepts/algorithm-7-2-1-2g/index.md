# Algorithm 7.2.1.2G (General permutation generator)

> Given a Sims table for a permutation group, visits every group element by a mixed-radix counter c_k whose increments apply table entries; bypass steps G2.0-G2.2 skip unwanted blocks. Heap's method is one choice of table. Heading at pf2b p.11 = v4f2 p.49.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-1-2g/

Concept `algorithm-7-2-1-2g`, type algorithm.

# Algorithm 7.2.1.2G (General permutation generator)

Given a Sims table for a permutation group, visits every group element by a mixed-radix counter c_k whose increments apply table entries; bypass steps G2.0-G2.2 skip unwanted blocks. Heap's method is one choice of table. Heading at pf2b p.11 = v4f2 p.49.

- **Record**: `algorithm-7-2-1-2g` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-2g.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.2:alg-G` (no unit record yet) |
| defined | `pf2b:7.2.1.2:alg-G` (no unit record yet) |
| defined | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4a/7.2.1.2/) |
| occurs | `v4f2:p52:l6` (no unit record yet) |
| occurs | `v4f2:7.2.1.2:ans-37` (no unit record yet) |
| defines (unit record) | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/pf2b/7.2.1.2/) |
| defines (unit record) | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → implements | [Sims table](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/sims-table/) | (observed) | pf2b p.9 = v4f2 p.47 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) (Lemma S) and p.11 |
| ← has variant | [Algorithm 7.2.1.2H (Dual permutation generator)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/concepts/algorithm-7-2-1-2h/) | (observed) | pf2b p.17 = v4f2 p.55 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): given a Sims table as in Algorithm G |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:132`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f2-textxt-132) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/) | p. 106, in answer 37 | math | Answer 37 (number of Sims tables usable with Algorithms G and H): count corrected to k!^k ways and A_n restated as a product with A_10 ~ 1.148 x 10^170. | (observed) |
| [`err4f2.textxt:49`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f2-textxt-49) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/) | p. 49, in step G3 | algorithm | Step G3's carry loop on c_k restated as a while loop. | (observed) |
| [`err4f2.textxt:50`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f2-textxt-50) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/) | p. 51, in step G2.1 | algorithm | Bypass step G2.1 restated as a while loop. | (observed) |
| [`err4f2.textxt:51`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/errata/#err4f2-textxt-51) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/works/v4f2/) | p. 52, line 6 after the illustration | math | In the tree view of the general permutation generator, the move to a right sibling goes from c_{n-1}..c_{k+1}(j-1) to c_{n-1}..c_{k+1}j (indices shifted by one). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikipedia/) | [`en:Heap's_algorithm`](https://en.wikipedia.org/wiki/Heap's_algorithm) | narrower external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (Wikidata Q16907296); pf2b p.13 = v4f2 p.51 ([fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/sources/#src-fasc2b-ps-gz); page zone offset +38, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Heap's method as a Sims-table choice; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-196/classifications/wikidata/) | [`Q16907296`](https://www.wikidata.org/wiki/Q16907296) | narrower external class | (observed) | Wikidata item 'Heap's algorithm' (combinatorial algorithm), enwiki sitelink en:Heap's_algorithm, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: item of the record's en:Heap's_algorithm facet (narrowMatch); second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
