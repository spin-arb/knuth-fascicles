# Stratified tree and Chen subsets

> A tree with an integer stratum h(s) on every node, h(root) = 0 and strictly increasing from parent to child, chosen so that nodes on one stratum have similar subtrees. A Chen subset is a parent-closed set of nodes containing the root, at most one node per stratum, and a representative of every strat

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/concepts/stratified-tree/

Concept `stratified-tree`, type mathematical-object.

# Stratified tree and Chen subsets

A tree with an integer stratum h(s) on every node, h(root) = 0 and strictly increasing from parent to child, chosen so that nodes on one stratum have similar subtrees. A Chen subset is a parent-closed set of nodes containing the root, at most one node per stratum, and a representative of every stratum met by a child of a chosen node; it is the sample that Algorithm 7.2.2.9C draws.

- **Record**: `stratified-tree` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/stratified-tree.toml))
- **Type**: mathematical-object
- **Aliases**: stratum, heuristic score h(s), Chen subset, partial Chen subset, imitation tree, partial imitation tree

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/), p. 5 (draft pagination); observed): Stratification: any h with h(root) = 0 and h(s) \> h(parent of s); nodes with equal h form a stratum. Ideally same-stratum nodes represent similar subproblems (for the independent-set trees, candidate sets of equal size).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz) p.5 (Fig. 402)
- **definition** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/), p. 6 (draft pagination); observed): Chen subset S: (i) contains the root; (ii) closed under parent; (iii) if a node's parent is in S then S contains some node of that node's stratum; (iv) no two members share a stratum. Consequently every Chen subset contains a leaf and has at most as many nodes as there are strata.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz) p.6
- **definition** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/), p. 11 (draft pagination); observed): Partial Chen subset: a Chen subset with every node of stratum \>= h removed. The random walk of Algorithm C is a walk in the tree of partial Chen subsets, where the subset S' occurs as product of W_S'(parent) clones (answer 31).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz) p.11; answer 31 p.19
- **definition** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/), p. 14 (draft pagination); observed): Partial imitation tree I(s) (exercise 35): I(root) = T; I(s) is I(parent of s) with the subtree of every other node on s's stratum replaced by a copy of s's subtree. Nodes s and t can lie in a common Chen subset iff t appears in I(s).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz) exercise 35 p.14; answer 35 p.20

### How it works

- **construction** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/), p. 10 (draft pagination); observed): dag(S): an arc from the parent of s to s' whenever s' in S shares a stratum with s and the parent is in S; each node's out-degree is its degree in T. W_S(s) is the number of root-to-s paths in dag(S); the imitation tree of S has W_S(s) copies of each s.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz) pp.9-10 (Fig. 406)
- **construction** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/exercises/), p. 17 (draft pagination); observed): As an XCC problem (answer 12): a primary item per node and per positive stratum, a secondary item per node; options say each node is in (covering its stratum and requiring its parent) or out, and a stratum may be left uncovered only if all parents of its nodes are out. Its solutions are exactly the Chen subsets.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz) answer 12 p.17

### Cost and measurements

- **data** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/exercises/), p. 17 (draft pagination); observed): The multiway independent-set tree of Pi8, stratified by label size, has 80 Chen subsets (exercise 15).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz) answer 15 p.17; recomputed by brute force in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)

### Examples

- **example** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/), p. 6 (draft pagination); observed): Fig. 403: a 13-node tree A..M on strata 0..5 with exactly nine Chen subsets (ABE, ABFHL, ACDFHL, ACDFHM, ACDFIL, ACDFIM, ACDGIM, ACDGJM, ACDGKM). If h is preorder position every Chen subset is the whole tree; if h is depth every Chen subset is a root-to-leaf path.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz) p.6; the tree reconstructed from pp.9-10 and its nine Chen subsets found by brute force in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/concepts/backtrack-tree/) | (provisional) | pf9c:7.2.2.9 p.5: a search tree enriched with a stratum function (our reading of the relation; [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz)) |
| → reduces-to | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/concepts/xcc-problem/) | (observed) | pf9c:7.2.2.9 exercise 12 p.13, answer p.17: Chen subsets are the solutions of an XCC problem ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz)) |
| ← required by | [Algorithm 7.2.2.9C (Chen subset sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/concepts/algorithm-7-2-2-9c/) | (observed) | pf9c:7.2.2.9 pp.5-7 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz)) |
| ← required by | [Theorem 7.2.2.9V (variance of Chen's estimator via critical pairs and hefts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/concepts/theorem-7-2-2-9v/) | (observed) | pf9c:7.2.2.9 pp.10-12 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-backtrack-estimation-9c: concept layer for Section 7.2.2.9 (pre-fascicle 9c)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/research/inventory/concepts-backtrack-estimation-9c/) | `research/inventory/concepts-backtrack-estimation-9c/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | broader external class | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.5: a stratified tree is a tree with a stratum h(s) on every node, h(root) = 0 and h(s) > h(parent); Chen subsets (p.6) are subtrees of it: a kind of tree; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | related | (observed) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-155/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.6: the Chen subset is the random sample S drawn by Chen's method; the object supports randomized estimation without being an algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
