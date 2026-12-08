# Algorithm 7.2.2.9P (Path sampling)

> One random root-to-leaf walk through a tree T that returns X with E X = cost(T), the sum of a node cost c(s) over all nodes: at each node add W times its cost, then move to a uniformly random child and multiply W by the number of children. A reformulation of Algorithm 7.2.2E for any tree given top-d

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-2-9p/

Concept `algorithm-7-2-2-9p`, type algorithm.

# Algorithm 7.2.2.9P (Path sampling)

One random root-to-leaf walk through a tree T that returns X with E X = cost(T), the sum of a node cost c(s) over all nodes: at each node add W times its cost, then move to a uniformly random child and multiply W by the number of children. A reformulation of Algorithm 7.2.2E for any tree given top-down.

- **Record**: `algorithm-7-2-2-9p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-9p.toml))
- **Type**: algorithm
- **Aliases**: Algorithm P (Section 7.2.2.9), path sampling, Knuth's path estimator

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/), p. 2 (draft pagination); observed): Input: a tree T (or a top-down generator for it) and a cost function c on its nodes, scalar or vector-valued. Output: a random X with E X = cost(T) = sum over s in T of c(s).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) p.2

### How it works

- **method** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/), p. 2 (draft pagination); observed): Start at the root with weight W = 1 and X = 0. Repeatedly add W\*c(s) to X; stop at a leaf; otherwise let d be the number of children, pick one uniformly and independently, multiply W by d and continue from it.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) p.2 (steps P1-P4)
- **construction** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/), p. 4 (draft pagination); observed): Independent sets of a graph: binary search tree (each node is a candidate vertex set; branch on its largest vertex v, excluding v or including it and deleting its neighbours; leaves are the independent sets, c = \[leaf\]) or multiway tree (a child for each choice of the largest vertex to include next; every node is an independent set, c = 1). Vector costs e_k give the counts by size in one run.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) pp.1, 4
- **invariant** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/), p. 2 (draft pagination); observed): When node s is visited, W equals w(s), where w(root) = 1 and w(s) = d(parent) \* w(parent); s is visited with probability 1/w(s), which gives E X = sum Pr(s) w(s) c(s) = cost(T).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) p.2

### Results

- **formula** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/), p. 5 (draft pagination); observed): Exact variance (exercise 8, by the law of total variance): var(X) = sum over nodes s of w(s) \* sum over pairs j \< k of children of s of (cost(sj) - cost(sk))^2, where cost(s) is the total cost of the subtree at s. So the variance is small iff siblings have nearly equal subtree costs.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) p.5; answer 8 p.16; recomputed for Pi8 and Pi64 in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)

### Cost and measurements

- **cost** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/), p. 7 (draft pagination); observed): Very fast: with the bitwise representation of answer 6 a multiway probe of Pi4096 costs about 550 mems and a binary probe about 2700 mems; one gigamem gives 372,646 binary or 2,019,383 multiway probes, the latter estimating (3.85 +- 0.41)e16.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) pp.4, 7-8; answer 6 p.16
- **data** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/), p. 5 (draft pagination); observed): Pi8 (26 independent sets): binary tree path variance 1440, multiway 439; the multiway tree has 17 leaves and estimates from 9 to 105. Pi64 (33607 sets): binary 262,248,355,250,929,018,767, multiway 40,836,274,204.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) pp.4-5; every number recomputed exactly in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)
- **data** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/exercises/), p. 16 (draft pagination); observed): Exercise 9-10 (answers): for K_n the multiway tree has variance 0; for the empty graph the binary tree is exact but the multiway trees are binomial trees with superexponential variance (v_k \> (k+1)! for k \>= 4); for the path graph P_n the binary tree is the Fibonacci tree of order n+1 with variance growing slightly faster than the squared mean.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) answers 9-10 pp.16-17

### Limitations

- **limitation** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/), p. 3 (draft pagination); observed): Variance can be astronomically large: for the complete graph K_n the binary tree is maximally unbalanced and X = 2^l with probability 2^-l, so mu = n+1 while var = 2^(n+1) + 2^n - 2 - (n+1)^2. On Pi4096 a billion binary probes gave (2.0 +- 0.8)e11, nowhere near the truth (about 3.59e16).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz) p.3, p.8; K_n formula recomputed for n = 3, 5, 10 in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)

## Where it is treated

| How | Section |
|---|---|
| defined | `pf9c:7.2.2.9:alg-P` (no unit record yet) |
| defines (unit record) | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/backtrack-cost-estimation/) | (observed) | pf9c:7.2.2.9 p.2 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2E (Estimated cost of backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-2e/) | (observed) | pf9c:7.2.2.9 p.2: Algorithm 7.2.2E 'slightly reformulated' ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz)) |
| → requires | [Theorem 7.2.2E and Corollary 7.2.2E (unbiased Monte Carlo cost of a backtrack tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/theorem-7-2-2e/) | (observed) | pf9c:7.2.2.9 p.2: unbiasedness via Pr(s) = 1/w(s), the argument of Theorem 7.2.2E ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz)) |
| → requires | [Backtrack tree (search tree) and its profile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/backtrack-tree/) | (observed) | pf9c:7.2.2.9 pp.1-2 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz)) |
| ← generalised by | [Algorithm 7.2.2.9C (Chen subset sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/algorithm-7-2-2-9c/) | (observed) | pf9c:7.2.2.9 p.6 and exercise 16: with h = depth every Chen subset is a path and C reduces to P ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz)) |
| ← generalised by | [Theorem 7.2.2.9V (variance of Chen's estimator via critical pairs and hefts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/theorem-7-2-2-9v/) | (observed) | read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.12: Theorem V is introduced as 'a sweeping generalization' of the exact variance formula for Algorithm P (p.5), and with depth as stratum Chen's method reduces to Algorithm P (p.6); the target is the algorithm because its variance formula has no record of its own (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader); first reading: pf9c:7.2.2.9 p.12 ('a sweeping generalization' of the Algorithm P variance formula) and answer 33; recorded as theorem-to-algorithm since the P formula has no record of its own ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz))) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-backtrack-estimation-9c: concept layer for Section 7.2.2.9 (pre-fascicle 9c)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/inventory/concepts-backtrack-estimation-9c/) | `research/inventory/concepts-backtrack-estimation-9c/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) Monte Carlo methods | broader external class | (observed) | code and label 'Monte Carlo methods' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.2: Algorithm P is introduced as 'this Monte Carlo algorithm' computing an unbiased estimate of cost(T); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (observed) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.2: step P4 chooses a uniformly random child index J, the choices independent of each other; a randomized algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
