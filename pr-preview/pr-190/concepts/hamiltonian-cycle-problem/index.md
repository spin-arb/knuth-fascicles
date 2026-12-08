# Hamiltonian path and cycle problems

> Find, list or count paths or cycles that visit every vertex of a graph exactly once; the subject of Section 7.2.2.4.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/hamiltonian-cycle-problem/

Concept `hamiltonian-cycle-problem`, type problem.

# Hamiltonian path and cycle problems

Find, list or count paths or cycles that visit every vertex of a graph exactly once; the subject of Section 7.2.2.4.

- **Record**: `hamiltonian-cycle-problem` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/hamiltonian-cycle-problem.toml))
- **Type**: problem
- **Aliases**: Hamiltonian circuit, spanning cycle, HC, HP

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf0a/7/), p. 15 (draft pagination); observed): Section 7 defines a Hamiltonian path or cycle as a spanning path or cycle, and a Hamiltonian graph as one with a Hamiltonian cycle; named for Hamilton's 1859 dodecahedron puzzle, studied earlier for polyhedra by Kirkman (1858), and in knight's-tour form going back to ninth-century India (Section 7.3.3).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc0a-ps-gz) p.15

### Examples

- **example** ([pf0a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf0a/) [§7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf0a/7/), p. 15 (draft pagination); observed): The Petersen graph is the smallest 3-regular graph that is neither planar nor Hamiltonian (de Polignac 1899).
  Evidence: [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc0a-ps-gz) p.15

## Where it is treated

| How | Section |
|---|---|
| defined | pf0a [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf0a/7/) |
| defined | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf8a/7.2.2.4/) |
| defined | v4f0 [§7 Introduction to combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4f0/7/) |
| defined | v4a [§7 Combinatorial searching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/7/) |
| occurs | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/satisfiability-problem/) | (observed) | pf8a:7.2.2.4 p.37 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) subsection 'SAT encodings' |
| ← solved by | [Algorithm 7.2.2.4B (All directed or bidirected Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-2-4b/) | (observed) | pf8a:7.2.2.4 p.34 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4C (CEGAR cuts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-2-4c/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-2-4e/) | (observed) | pf8a:7.2.2.4 p.26 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4F (Long paths by flipping)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-2-4f/) | (provisional) | pf8a:7.2.2.4 pp.9-11 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)): F extends a path until no flip helps and finds Hamiltonian paths in practice (p.11), but does not decide whether one exists; 'solves' is our reading |
| ← solved by | [Algorithm 7.2.2.4H (All Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-2-4h/) | (observed) | pf8a:7.2.2.4 p.14 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.4W (Warnsdorf's rule)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/algorithm-7-2-2-4w/) | (provisional) | pf8a:7.2.2.4 pp.7-8 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)): a heuristic whose path is only 'hopefully' Hamiltonian (p.7) and which can fail (p.8); 'solves' is our reading |
| ← approached by | [Counterexample-guided abstraction refinement (CEGAR)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/cegar/) | (observed) | pf8a:7.2.2.4 p.40 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) |
| ← approached by | [Color coding](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/color-coding/) | (provisional) | pf8a:7.2.2.4 p.42 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) placement as a subsection of 7.2.2.4 only; body is a placeholder |
| ← generalised by | [Cycle cover](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/cycle-cover/) | (provisional) | pf8a:7.2.2.4 p.38 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) Fig. 127 |
| ← exemplified by | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4 p.3 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) subsection 'Hamiltonian paths in antiquity' (from p.2): the knight's tour as a Hamiltonian cycle of the chessboard |
| ← exemplified by | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4 p.18 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) subsection 'A census of knight's tours' |
| ← exemplified by | [SB(m, n), shift and save or bump](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/shift-and-save-or-bump-digraph/) | (observed) | pf8a:7.2.2.4:ex-223 to ex-225 p.63, answers p.109 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc8a-ps-gz)) |
| ← approached by | [SIMPATH (ZDDs of simple paths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/simpath/) | (observed) | programs.html entry SIMPATH ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-programs-html)) change files for Hamiltonian paths |
| ← approached by | [Sparse-set data structures](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/sparse-set/) | (observed) | programs.html entry SSHAM ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-programs-html)) |
| ← generalised by | [Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/theorem-7-2-1-6s/) | (observed) | pf4a p.30: Hamiltonicity of G^3 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:317`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#all1-prepre-ps-gz-317) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v1/) | p. 374, and the next few pages too | wording | Note: starting with the 17th printing, Eulerian circuit became Eulerian trail and Hamiltonian circuit became Hamiltonian cycle, about thirty changes on pages 374-380, 581 and 584. | (observed) |
| [`all4a-pre.ps.gz:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#all4a-pre-ps-gz-26) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/) | p. 15, lines -19 and -18 | notation | The terms spanning path and spanning cycle are given their symbols P_n and C_n. | (observed) |
| [`all4a-pre.ps.gz:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#all4a-pre-ps-gz-28) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/) | p. 15, line -11 | wording | A phrase calling something the combinatorial problem of all is changed to call it a problem of graph theory. | (observed) |
| [`all4a-pre.ps.gz:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/errata/#all4a-pre-ps-gz-29) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/works/v4a/) | p. 15, line -10 | cross-ref | A forward reference to Section 7.3.3 is retargeted to Section 7.2.2.4 (Hamiltonian paths and cycles). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.1: the section's subject; the MSC class is broader (graphs, not the search problem); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.11: the section's algorithms; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikipedia/) | [`en:Hamiltonian_path_problem`](https://en.wikipedia.org/wiki/Hamiltonian_path_problem) | close match | (observed) | article title is the enwiki sitelink of Q987652 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf8a p.8: the article (enwiki sitelink of Q987652) is the decision problem; the record also covers listing and counting; p.8 calls it 'the NP-complete Hamiltonian path problem'; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/classifications/wikidata/) | [`Q987652`](https://www.wikidata.org/wiki/Q987652) | close match | (observed) | item Q987652 labelled 'Hamiltonian path problem' with sitelink enwiki 'Hamiltonian path problem' in the saved Wikidata Query Service answer ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf0a ([fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc0a-ps-gz), sha256 3fc8eac4…) p.15: the task of finding a spanning path or cycle (Hamiltonian path, Hamiltonian cycle); the item is the decision problem while the record also covers listing and counting (pf8a), so close rather than exact; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0a-facets-second-reader)); first placed by second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader) (pf8a pp.1, 8) |
