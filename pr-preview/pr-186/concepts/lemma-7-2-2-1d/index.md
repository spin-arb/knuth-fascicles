# Lemma 7.2.2.1D (dominant nodes of a direct-sum search tree)

> Lemma D: in the MRV search tree of two independent exact cover problems, every node pairs nodes of the two separate trees, at least one of which is dominant; so MRV stays focused when trees have few dominant nodes.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/lemma-7-2-2-1d/

Concept `lemma-7-2-2-1d`, type theorem.

# Lemma 7.2.2.1D (dominant nodes of a direct-sum search tree)

Lemma D: in the MRV search tree of two independent exact cover problems, every node pairs nodes of the two separate trees, at least one of which is dominant; so MRV stays focused when trees have few dominant nodes.

- **Record**: `lemma-7-2-2-1d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/lemma-7-2-2-1d.toml))
- **Type**: theorem
- **Aliases**: Lemma D, focus lemma

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 40 (draft pagination); observed): Search tree T of an exact cover problem: a solution leaf when no items remain, otherwise a node with subtrees T_1..T_d for the d options of the item chosen in X3 (with MRV, the minimum active list length, leftmost on ties).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.40
- **definition** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 41 (draft pagination); observed): deg(alpha) is the number of children, or infinity at a solution; alpha is dominant if its degree exceeds the degree of every proper ancestor (the root and every solution are dominant).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.41

### How it works

- **method** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 42 (draft pagination); observed): Remedies for poor focus: the sharp preference heuristic (exercise 10), an experimental recency weighting (exercise 207, no spectacular successes yet), and bipairs (local equivalence, p.43).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.42

### Results

- **theorem** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 41 (draft pagination); observed): Every node of T + T' corresponds to an ordered pair (alpha, alpha') of nodes of T and T', with parent (parent(alpha), alpha') or (alpha, parent(alpha')); alpha or alpha' is dominant in its tree, or both. Proof: exercise 205.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.41
- **formula** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 41 (draft pagination); observed): For independent problems A, A' (direct sum A + A'), the MRV tree T + T' depends only on T and T': a solution leaf is an identity, and otherwise, with root degrees d and d', T + T' branches as T (subtrees T_k + T') if d \<= d' and as T' (subtrees T + T'_k) if d \> d'.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.41

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 41 (draft pagination); observed): Langford-pair and n-queens trees are minimally dominant (only the root and the solutions dominate), so MRV keeps such searches well focused.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.41

### Examples

- **example** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/), p. 40 (draft pagination); observed): Loss of focus: n copies of an unsolvable 7-item, 13-option 2DM problem give 10 \* 2^n - 1 nodes rather than 19; n copies of an 11-option problem with one solution give 8 \* 2^n - 7 nodes rather than 8n + 1.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz) p.40

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf5c/7.2.2.1/) |
| defined | `v4f5:7.2.2.1:lemma-D` (no unit record yet) |
| defined | `v4b:7.2.2.1:lemma-D` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4b/7.2.2.1/) |
| defines (unit record) | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f5/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 pp.40-41 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz)) |
| → analyses | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 pp.40-41 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.41: Lemma D describes the nodes of the MRV search tree of a direct sum, a statement in the analysis of Algorithm X; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.41: the consequence drawn is that the MRV heuristic keeps the search focused; search heuristics are related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q6424025`](https://www.wikidata.org/wiki/Q6424025) | related | (observed) | item Q6424025, Knuth's Algorithm X: Algorithm for exact cover problem (enwiki 'Knuth's Algorithm X', rev 2570665542), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.40: the search tree is the one traversed by Algorithm X and MRV; a lemma about the item's algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | [`en:Knuth's_Algorithm_X`](https://en.wikipedia.org/wiki/Knuth's_Algorithm_X) | related | (observed) | article title is the enwiki sitelink of Q6424025 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.40: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
