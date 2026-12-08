# Rookwise connectivity

> Connectivity of a pixel set through edge-adjacent cells, as opposed to kingwise (diagonal) adjacency.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/rookwise-connectivity/

Concept `rookwise-connectivity`, type mathematical-object.

# Rookwise connectivity

Connectivity of a pixel set through edge-adjacent cells, as opposed to kingwise (diagonal) adjacency.

- **Record**: `rookwise-connectivity` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/rookwise-connectivity.toml))
- **Type**: mathematical-object
- **Aliases**: 4-connectivity

## Where it is treated

| How | Section |
|---|---|
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf9b/7.2.2.8/) |
| occurs | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/pf1a/7.1.3/) |
| occurs | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/discrete-dissection/) | (observed) | pf9b:7.2.2.8 p.21 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc9b-ps-gz)) |
| ← required by | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/discrete-dissection/) | (observed) | pf9b:7.2.2.8 p.21 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc9b-ps-gz)) |
| ← required by | [Surroundedness tree of a bitmap's components](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/concepts/surroundedness-tree/) | (observed) | pf1a p.41 (white components are rookwise connected) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (observed) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.21: dissections counted by whether pieces are rookwise connected, contrasted with kingwise connectivity; a connectivity notion on the grid graph; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/msc2020/) | [`05B50`](https://zbmath.org/classification/?q=cc%3A05B50) Polyominoes | related | (observed) | code and label 'Polyominoes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.21: rookwise-connected pieces of a discrete dissection are polyominoes; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003640` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Paths and connectivity problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.21: connectivity of cell sets, counted for 1,042,383 four-colour dissections (51,472 rookwise connected); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikidata/) | [`Q7199712`](https://www.wikidata.org/wiki/Q7199712) | broader external class | (observed) | item Q7199712 labelled Pixel connectivity (enwiki 'Pixel connectivity'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.21: pixel connectivity covers both 4-adjacency (rookwise) and 8-adjacency (kingwise), which p.21 contrasts; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/classifications/wikipedia/) | `en:Pixel connectivity` | broader external class | (observed) | article title is the enwiki sitelink of Q7199712 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.21: as for the Wikidata item; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
