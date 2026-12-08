# Algorithm 7.2.2.8P (Perfect digital invariants)

> Search over digit multisets for perfect digital invariants (Knuth's related program BACK-PDI is on his programs page).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/algorithm-7-2-2-8p/

Concept `algorithm-7-2-2-8p`, type algorithm.

# Algorithm 7.2.2.8P (Perfect digital invariants)

Search over digit multisets for perfect digital invariants (Knuth's related program BACK-PDI is on his programs page).

- **Record**: `algorithm-7-2-2-8p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-8p.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf9b:7.2.2.8:alg-P` (no unit record yet) |
| defines (unit record) | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Perfect digital invariant (PDI)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/perfect-digital-invariant/) | (observed) | pf9b:7.2.2.8 p.13 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9b-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/backtracking/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.12: the method is introduced as 'a nice backtrack algorithm' (choose x_m, then x_(m-1), ..., ruling out bad cases early) and stated as Algorithm P on p.13 (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader); first reading: pf9b p.12 margin index hints: backtrack algorithm) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [oeis-facets-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/crosswalk/oeis-facets-second-reader/) | `research/crosswalk/oeis-facets-second-reader/` | 3 observation, 1 operation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | broader external class | (observed) | code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.11: perfect digital invariants (numbers equal to the sum of mth powers of their decimal digits) are a digital problem; Algorithm P is stated on p.13; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (observed) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.13: Algorithm P generates the (m+1)-digit PDIs by finding the appropriate multicombinations of digits; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: pf9b p.12 calls it 'a nice backtrack algorithm'; second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader:) concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.12: match corrected from relatedMatch to broadMatch: p.12 introduces the method as 'a nice backtrack algorithm' choosing x_m, x_(m-1), ... and pruning early, and p.13 states it as Algorithm P; the algorithm is an instance of backtracking, so the CCS concept is broader, not merely related; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) concept 'Theory of computation > Design and analysis of algorithms > Algorithm design techniques > Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…, digest checked) pp.12-13: p.12 introduces 'a nice backtrack algorithm' choosing x_m, x_(m-1), ... and backing up when a forbidden digit appears; p.13 states it as Algorithm P; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/wikidata/) | [`Q85792806`](https://www.wikidata.org/wiki/Q85792806) | related | (observed) | item Q85792806 labelled perfect digital invariant (enwiki 'Perfect digital invariant'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.11: the item is the perfect digital invariant, the object the algorithm finds; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/wikipedia/) | `en:Perfect digital invariant` | related | (observed) | article title is the enwiki sitelink of Q85792806 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.11: the article is the object the algorithm finds; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/oeis/) | [`A023052`](https://oeis.org/A023052) | related | (observed) | OEIS A023052 name read 2026-12-07: 'Perfect Digital Invariants: numbers that are the sum of some fixed power of their digits.' ([`research/crosswalk/facetless-first-placements/data/oeis/A023052.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/oeis/A023052.json)); pf9b p.11 prints 153, 370, 371, 407 (order 3) and 8208 (order 4) as perfect digital invariants; all are terms of A023052 (data/oeis/A023052.json); OEIS counts each number once across orders and lists Knuth's order-100 example only if within its terms (not checked); second reading 2026-12-07 ([`research/crosswalk/oeis-facets-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/README.md)): 153, 370, 371, 407 and 8208 read on pf9b p.11 (fasc9b.ps.gz digest matches the registry) and all five are terms of A023052 in the oeisdata record |
