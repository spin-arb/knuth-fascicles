# Knight's tour

> A Hamiltonian path or cycle in the graph of knight moves on a board; 7.2.2.4 treats its history, heuristics and censuses.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/knights-tour/

Concept `knights-tour`, type puzzle.

# Knight's tour

A Hamiltonian path or cycle in the graph of knight moves on a board; 7.2.2.4 treats its history, heuristics and censuses.

- **Record**: `knights-tour` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/knights-tour.toml))
- **Type**: puzzle

## Where it is treated

| How | Section |
|---|---|
| defined | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf8a/7.2.2.4/) |
| occurs | `pf8a:7.2.2.4:ex-160` (no unit record yet) |
| occurs | `pf8a:7.2.2.4:ex-161` (no unit record yet) |
| occurs | `pf8a:7.2.2.4:ex-210` (no unit record yet) |
| occurs | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf2b/7.2.1.2/) |
| occurs | v4f2 [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/7.2.1.2/) |
| occurs | v4a [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.2.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.3 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz)) subsection 'Hamiltonian paths in antiquity' (from p.2): the knight's tour as a Hamiltonian cycle of the chessboard |
| → exemplifies | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/hamiltonian-cycle-problem/) | (observed) | pf8a:7.2.2.4 p.18 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz)) subsection 'A census of knight's tours' |
| ← approached by | [Algorithm 7.2.2.4E+ (Hamiltonian paths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4e-plus/) | (observed) | pf8a:7.2.2.4:ex-210 p.61 (open m x n knight's tours counted through Algorithm E+) ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz)); second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader) |
| ← approached by | [Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4e/) | (observed) | pf8a:7.2.2.4:ex-210 p.61 (generating functions of closed m x n knight's tours via Algorithm E) |
| ← approached by | [Algorithm 7.2.2.4W (Warnsdorf's rule)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-4w/) | (observed) | pf8a:7.2.2.4 p.6 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz)) subsection 'A greedy heuristic' |
| ← approached by | [Transfer-matrix method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/transfer-matrix-method/) | (observed) | pf8a:7.2.2.4 p.45 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:359`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all4a-pre-ps-gz-359) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/) | p. 668, replacement for second paragraph of answer 232 | answer | The second paragraph of answer 232 is replaced: essentially only two king's tours reach length 8+56 sqrt 2, and Nikolai Beluhov proved the longest n x n king's tours for even n have length n + n(n-1) sqrt 2. | (observed) |
| [`err4f2.textxt:144`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-144) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 113, last line of answer 76 | math | Answer 76 (toroidal knight's tours): summation range k = 1..d-1 corrected to k = 0..d. | (observed) |
| [`err4f2.textxt:65`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#err4f2-textxt-65) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f2/) | p. 72, line 3 of exercise 76 | notation | Exercise 76 (northeasterly knight's tour on a torus): the step relation is a congruence, not an equality. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [prefascicle-corrections-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/prefascicle-corrections-second-reader/) | `research/crosswalk/prefascicle-corrections-second-reader/` | 5 observation, 1 negative | 2 |
| [printed-mcr-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-mcr-concept-locators/) | `research/inventory/printed-mcr-concept-locators/` | 5  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | broader external class | (observed) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.3: treated as a puzzle with its history in the subsection 'Hamiltonian paths in antiquity' (from p.2); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Knight's_tour`](https://en.wikipedia.org/wiki/Knight's_tour) | exact match | (observed) | article title is the enwiki sitelink of Q12524 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf8a p.3: enwiki sitelink of Q12524; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q12524`](https://www.wikidata.org/wiki/Q12524) | exact match | (observed) | item Q12524 labelled knight's tour (enwiki 'Knight's tour'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; added by second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader); placement is a classification judgement (one reader): the same puzzle (pf8a p.3); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) item Q12524 'knight's tour' (sequence of moves of a knight on a chessboard to visit each square exactly once; aliases none; enwiki 'Knight's tour', rev 2542394819) in this reading's Special:EntityData answer ([`research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader/data/wikidata-items.json)); read on pf8a ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz), sha256 edf5e819…, digest checked) p.3: p.3: a closed knight's tour is a Hamiltonian cycle on the chessboard and an open one a Hamiltonian path; the item is the same puzzle (sequence of knight moves visiting each square once); match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (provisional) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); added by second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader); placement is a classification judgement (one reader): a knight's tour is a Hamiltonian path or cycle of the knight graph (pf8a p.3); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf8a ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc8a-ps-gz), sha256 edf5e819…, digest checked) p.3: match corrected from relatedMatch to broadMatch: p.3 defines the closed and open knight's tour as a Hamiltonian cycle and path of the knight-move graph, so the Hamiltonian-graph class contains the concept; balanced-gray-code and monotonic-gray-code (Hamiltonian cycles and paths of the n-cube) carry observed 05C45 broadMatch on the same footing; kept provisional (one reader for this correction) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
