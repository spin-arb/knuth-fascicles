# Theorem 7.2.2.9V (variance of Chen's estimator via critical pairs and hefts)

> The variance of Algorithm 7.2.2.9C's estimate is a weighted sum of squared differences of subtree costs over critical pairs of same-stratum nodes, each weighted by the heft of the pair's lowest common ancestor; it generalises the exact variance formula for Algorithm P and can be evaluated in one pas

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/theorem-7-2-2-9v/

Concept `theorem-7-2-2-9v`, type theorem.

# Theorem 7.2.2.9V (variance of Chen's estimator via critical pairs and hefts)

The variance of Algorithm 7.2.2.9C's estimate is a weighted sum of squared differences of subtree costs over critical pairs of same-stratum nodes, each weighted by the heft of the pair's lowest common ancestor; it generalises the exact variance formula for Algorithm P and can be evaluated in one pass over the tree.

- **Record**: `theorem-7-2-2-9v` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-9v.toml))
- **Type**: theorem
- **Aliases**: Theorem V (Section 7.2.2.9), heft, critical pair

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/7.2.2.9/), p. 11 (draft pagination); observed): Crux and critical pair: in the walk tree T' of partial Chen subsets, the crux of a label is the set of nodes awaiting a choice on the lowest unrepresented stratum; two same-stratum nodes form a critical pair if they occur together in some crux, and the pair is critical for its lowest common ancestor. Equivalently (answer 32) same-stratum nodes are critical iff no two nodes on the paths from them up to their lca (excluding the lca) share a stratum.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz) pp.11-12; answer 32 p.19

### How it works

- **method** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/7.2.2.9/exercises/), p. 21 (draft pagination); observed): Evaluating the variance (answer 37): compute subtree costs bottom-up, chain the nodes of each stratum, then for each stratum in increasing order initialise each node's heft to its parent's, and for every pair in the stratum climb both parent chains until they reach a common stratum; if they meet in one node (the lca) the pair is critical: add heft(lca) times the squared cost difference to V and heft(lca) to both nodes' hefts. Quadratic in the stratum sizes.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz) answer 37 p.21 (steps V1-V11); implemented in [`research/inventory/concepts-backtrack-estimation-9c/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/tools/readback.py) and agreeing with every printed variance checked in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)

### Results

- **theorem** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/7.2.2.9/), p. 12 (draft pagination); observed): var(X) = sum over nodes s of sum over pairs {s', s''} critical for s of w(s) (cost(s') - cost(s''))^2, where cost is subtree cost and the heft w is defined by w(root) = 1, w(s) = w(parent of s) + sum over critical pairs {s, s'} of w(lca(s, s')).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz) p.12
- **formula** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/7.2.2.9/exercises/), p. 19 (draft pagination); observed): Special case: with depth as stratum only siblings are critical, the heft of s is d(parent) \* w(parent), and the theorem becomes the path-sampling variance formula of exercise 8 (answer 33).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz) answer 33 p.19
- **formula** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/7.2.2.9/exercises/), p. 20 (draft pagination); observed): Coefficients: in var(X) as a quadratic form in the node costs, c(s)^2 has coefficient w(s) - 1, and c(s)c(t) for s != t has coefficient twice the number of t's in I(s) minus 2.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz) answer 36 p.20
- **proof** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/7.2.2.9/exercises/), p. 20 (draft pagination); observed): View Algorithm C as Algorithm P on T' with costs c'(S') = p'(S') W_S'(s) c(s) (answer 34); sibling differences in T' are multiples of cost differences of critical pairs (answer 36a); the coefficient is the number of clones of s in the partial imitation tree I(s), which satisfies the heft recurrence (answers 35g, 36b), using E\[W_S(s) W_S(t)\] = number of clones of t in I(s).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz) exercises 34-36 p.14-15; answers pp.20

### Cost and measurements

- **data** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/7.2.2.9/), p. 12 (draft pagination); observed): Hefts of Fig. 403's nodes A..M: 1, 2, 2, 2, 3, 3, 3, 4, 7, 8, 8, 4, 3; its critical pairs are {B,C}, {E,F}, {F,G}, {H,I}, {I,J}, {I,K}, {J,K}, {L,M}.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz) pp.11-12; hefts recomputed and the formula checked against the exact distribution of Algorithm C for random integer costs in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf9c:7.2.2.9:thm-V` (no unit record yet) |
| defines (unit record) | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2.9C (Chen subset sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/algorithm-7-2-2-9c/) | (observed) | pf9c:7.2.2.9 p.12 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz)) |
| → generalises | [Algorithm 7.2.2.9P (Path sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/algorithm-7-2-2-9p/) | (observed) | read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.12: Theorem V is introduced as 'a sweeping generalization' of the exact variance formula for Algorithm P (p.5), and with depth as stratum Chen's method reduces to Algorithm P (p.6); the target is the algorithm because its variance formula has no record of its own (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader); first reading: pf9c:7.2.2.9 p.12 ('a sweeping generalization' of the Algorithm P variance formula) and answer 33; recorded as theorem-to-algorithm since the P formula has no record of its own ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz))) |
| → requires | [Stratified tree and Chen subsets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/stratified-tree/) | (observed) | pf9c:7.2.2.9 pp.10-12 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz)) |
| ← required by | [Corollary 7.2.2.9V (integrality of the variance)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/corollary-7-2-2-9v/) | (observed) | pf9c:7.2.2.9 p.12; answer 35 p.20 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-backtrack-estimation-9c: concept layer for Section 7.2.2.9 (pre-fascicle 9c)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/inventory/concepts-backtrack-estimation-9c/) | `research/inventory/concepts-backtrack-estimation-9c/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.12: Theorem V gives var(X) for Algorithm C as a heft-weighted sum over critical pairs; analysis of an algorithm's estimate; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`68Q87`](https://zbmath.org/classification/?q=cc%3A68Q87) Probability in computer science (algorithm analysis, random structures, phase transitions, etc.) | related | (observed) | code and label 'Probability in computer science (algorithm analysis, random structures, phase transitions, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.12: the variance of a random estimator over a tree is probability in algorithm analysis, though the theorem is combinatorial in form; related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
