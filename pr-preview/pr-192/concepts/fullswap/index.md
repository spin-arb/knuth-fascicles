# Fullswap

> Knuth's term for a fixed-point-free involution (a permutation made only of 2-cycles), as in Enigma's reflector.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/fullswap/

Concept `fullswap`, type mathematical-object.

# Fullswap

Knuth's term for a fixed-point-free involution (a permutation made only of 2-cycles), as in Enigma's reflector.

- **Record**: `fullswap` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fullswap.toml))
- **Type**: mathematical-object

## Where it is treated

| How | Section |
|---|---|
| defined | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Involution](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/involution/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.1: a permutation is a fullswap iff it is a derangement as well as an involution (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader); first reading: pf9b p.1 margin index hints: fullswap; 2-cycles; derangement; involution; perfect matchings) |
| ← required by | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/concepts/enigma-machine/) | (observed) | pf9b:7.2.2.8 p.1 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc9b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [oeis-facets-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/crosswalk/oeis-facets-second-reader/) | `research/crosswalk/oeis-facets-second-reader/` | 3 observation, 1 operation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.1: a fullswap is a permutation consisting of disjoint 2-cycles (a derangement that is an involution); 26!/(2^13 13!) of them on 26 letters; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/msc2020/) | [`20B30`](https://zbmath.org/classification/?q=cc%3A20B30) Symmetric groups | related | (observed) | code and label 'Symmetric groups' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.1: an element of order 2 of the symmetric group with no fixed points; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003627` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Permutations and combinations' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.1: a class of permutations; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikidata/) | [`Q846862`](https://www.wikidata.org/wiki/Q846862) | broader external class | (observed) | item Q846862 labelled involution (enwiki 'Involution (mathematics)'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.1: p.1 defines a fullswap as a derangement and an involution; involution is the broader notion; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/wikipedia/) | `en:Involution (mathematics)` | broader external class | (observed) | article title is the enwiki sitelink of Q846862 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.1: as for the Wikidata item: fixed-point-free involutions are a subclass; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/classifications/oeis/) | [`A001147`](https://oeis.org/A001147) | related | (observed) | OEIS A001147 name read 2026-12-07: 'Double factorial of odd numbers: a(n) = (2*n-1)!! = 1*3*5*...*(2*n-1).' ([`research/crosswalk/facetless-first-placements/data/oeis/A001147.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/oeis/A001147.json)); pf9b p.1 counts the fullswaps on 26 letters as 25*23*...*3*1 = 7,905,853,580,625; A001147 = (2n-1)!! lists 7905853580625 as a(13) (data/oeis/A001147.json), so A001147(n) counts fullswaps on 2n letters; second reading 2026-12-07 ([`research/crosswalk/oeis-facets-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/README.md)): 7,905,853,580,625 read on pf9b p.1 (fasc9b.ps.gz digest matches the registry) and equal to A001147(13) in the oeisdata record |
