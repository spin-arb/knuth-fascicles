# Algorithm 7.2.2.4F (Long paths by flipping)

> Grows long simple paths by reversing ('flipping') subpaths, a method the text traces to Euler.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/algorithm-7-2-2-4f/

Concept `algorithm-7-2-2-4f`, type algorithm.

# Algorithm 7.2.2.4F (Long paths by flipping)

Grows long simple paths by reversing ('flipping') subpaths, a method the text traces to Euler.

- **Record**: `algorithm-7-2-2-4f` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4f.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-F` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/hamiltonian-cycle-problem/) | (provisional) | pf8a:7.2.2.4 pp.9-11 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc8a-ps-gz)): F extends a path until no flip helps and finds Hamiltonian paths in practice (p.11), but does not decide whether one exists; 'solves' is our reading |
| → attributed-to | `person:leonhard-euler` (no concept record yet) | (observed) | pf8a:7.2.2.4 p.9 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc8a-ps-gz)) subsection 'Path flipping'; programs.html entry HAM-EULER ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-programs-html)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`05C38`](https://zbmath.org/classification/?q=cc%3A05C38) Paths and cycles | broader external class | (observed) | code and label 'Paths and cycles' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.10: grows simple paths by reversing subpaths; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | related | (observed) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.9; p.11: the section 'Path flipping' (p.9) is within Hamiltonian paths and cycles; p.11 reports it finding all 9862 closed 6x6 knight's tours from one; locator p.9, not p.10 (as the earlier reader noted); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003640` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Paths and connectivity problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf8a p.10: a path problem; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/wikidata/) | [`Q273037`](https://www.wikidata.org/wiki/Q273037) | related | (observed) | item Q273037 labelled Hamiltonian path (enwiki 'Hamiltonian path'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf8a p.10: the paths it tries to reach; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
