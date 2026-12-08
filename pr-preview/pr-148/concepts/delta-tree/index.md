# Delta tree

> Knuth's tree of rotor-offset sequences used to enumerate feasible Enigma settings.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/delta-tree/

Concept `delta-tree`, type data-structure.

# Delta tree

Knuth's tree of rotor-offset sequences used to enumerate feasible Enigma settings.

- **Record**: `delta-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/delta-tree.toml))
- **Type**: data-structure

## Where it is treated

| How | Section |
|---|---|
| defined | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/works/pf9b/7.2.2.8/) |
| occurs | `pf9b:7.2.2.8:ex-14` (no unit record yet) |
| occurs | `pf9b:7.2.2.8:ex-15` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Enigma machine](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/concepts/enigma-machine/) | (observed) | pf9b:7.2.2.8 p.5 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc9b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/msc2020/) | [`94A60`](https://zbmath.org/classification/?q=cc%3A94A60) Cryptography | broader external class | (observed) | code and label 'Cryptography' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.5: the delta tree characterises valid rotor-offset sequences, and paths in it drive the brute-force recovery of Enigma configurations from known plaintext; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | broader external class | (observed) | first reading, as 68P05 relatedMatch: code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a tree data structure; second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader:) code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.5: placement corrected from 68P05 relatedMatch to 05C05 broadMatch ('Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)): the delta tree is a rooted tree (Fig. 296) whose root-to-level paths are exactly the valid offset sequences mod 26; it is a combinatorial characterisation enumerated by brute force, not a data structure for storing or retrieving; code corrected to 05C05 'Trees' (read in MSC_2020.csv), which contains it; kept provisional (one reader for the correction); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…, digest checked) p.5: the delta tree is a rooted labelled tree (Fig. 296) built level by level, whose root paths characterise valid offset sequences; a tree, so the trees class is broader; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/acm-ccs-2012/) | `10002978.10002979` | broader external class | (observed) | concept 'Security and privacy → Cryptography' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.5: used in cryptanalysis of the Enigma (finding the rotors, offsets and path that map CHAOS to XYZZY); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/wikidata/) | [`Q150758`](https://www.wikidata.org/wiki/Q150758) | related | (observed) | item Q150758 labelled Enigma (enwiki 'Enigma machine'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.5: the machine whose stepping produces the valid offset sequences the tree describes; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/classifications/wikipedia/) | `en:Enigma machine` | related | (observed) | article title is the enwiki sitelink of Q150758 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-148/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.5: the machine whose stepping produces the valid offset sequences the tree describes; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0b-pf9b-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0b-pf9b-facets-second-reader)) |
