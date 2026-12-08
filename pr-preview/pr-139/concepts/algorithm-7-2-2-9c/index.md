# Algorithm 7.2.2.9C (Chen subset sampling)

> P. C. Chen's unbiased estimator of the total cost of a stratified tree: it grows a random Chen subset (at most one representative node per stratum), giving each representative the total weight of all the same-stratum nodes it stands for, so that X = sum of W(s) c(s) over the sample has E X = cost(T)

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-9c/

Concept `algorithm-7-2-2-9c`, type algorithm.

# Algorithm 7.2.2.9C (Chen subset sampling)

P. C. Chen's unbiased estimator of the total cost of a stratified tree: it grows a random Chen subset (at most one representative node per stratum), giving each representative the total weight of all the same-stratum nodes it stands for, so that X = sum of W(s) c(s) over the sample has E X = cost(T). With depth as stratum it reduces to Algorithm P; with good strata its variance can be far smaller.

- **Record**: `algorithm-7-2-2-9c` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-9c.toml))
- **Type**: algorithm
- **Aliases**: Algorithm C (Section 7.2.2.9), Chen's heuristic sampling, stratified sampling of a backtrack tree, Chen's method

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 7 (draft pagination); observed): Input: a tree T given top-down, node costs c, and a stratum function h with h(root) = 0 and h(child) \> h(parent). Output: a random X with E X = cost(T). Uses arrays S\[h\] (representative) and W\[h\] (accumulated weight), one entry per possible stratum.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) p.7

### How it works

- **method** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 7 (draft pagination); observed): Process strata in increasing order: take the stratum's representative s with weight W, add W\*c(s) to X, stop if s is a leaf on the highest stratum seen so far, otherwise merge each child of s into its own stratum with weight W. Merging into an empty stratum makes the child the representative; otherwise the stratum's weight grows by W and the child replaces the representative with probability W divided by the new total.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) p.7 (steps C1-C5 and the merge operation)
- **construction** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/exercises/), p. 17 (draft pagination); observed): Vector costs (answer 17): carry the size k (binary tree: rightward branches) or level l (multiway) of each representative in an extra array, so a run estimates the number of independent sets of every size; zero estimates for unseen sizes must be included when accumulating statistics over runs.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) answer 17 pp.17-18
- **invariant** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 10 (draft pagination); observed): After merging nodes s(1..k) of weights w(1..k) into one stratum, the representative is s(i) with probability w(i)/(w(1)+...+w(k)) and the stratum carries the total weight. The nodes chosen form a Chen subset S, and the weight of s in S equals W_S(s), the number of paths from the root to s in dag(S).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) pp.7, 10

### Results

- **formula** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 11 (draft pagination); observed): Outcome law: S is produced with probability p(S) = product over s in S other than the root of W_S(parent of s)/W_S(s), and then X(S) = sum over s in S of W_S(s) c(s). For Fig. 403 the nine Chen subsets arise with probabilities 1/3, 1/6, 3/50, 1/25, 1/25, 2/75, 1/12, 1/8, 1/8.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) pp.9-11 (Fig. 406); exact distribution of Algorithm C recomputed in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)
- **proof** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 10 (draft pagination); observed): Unbiasedness: running Algorithm C is a random walk down a tree T' of partial Chen subsets (Fig. 405); Z = (cost already counted) + (weighted pending subtree costs) is a martingale, equal to cost(T) at the start and to X at the end. Equivalently Algorithm C is Algorithm P on T' with suitable costs (exercises 31, 34).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) pp.9-10; answers 30, 34 pp.19-20

### Cost and measurements

- **cost** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 8 (draft pagination); observed): Each step examines every child of the representative, so a run costs much more than a probe of Algorithm P; compare at fixed work. With one gigamem on Pi4096: 672 binary runs give (3.58 +- 0.05)e16, 5 multiway runs (3.35 +- 0.22)e16; a teramem (671,784 binary runs) gives (3.5882 +- 0.0016)e16 against the exact 35,856,268,459,815,803.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) pp.7-8; exact total = sum of answer 20's counts, checked in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)
- **data** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 7 (draft pagination); observed): Stratifying the independent-set trees by label size: variance falls from 1440 to 2 (binary) and from 439 to 0 (multiway) for Pi8; for Pi64 to 137,328,404 (binary) and 24,847,958 (multiway).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) p.7; recomputed exactly via Theorem V and, for Pi8, the exact Algorithm C distribution in [`research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-backtrack-estimation-9c/data/readback-run.txt)
- **data** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 8 (draft pagination); observed): On the 676,157 oriented binary trees with 20 nodes, stratum h = 3\*depth + degree (shifted so the root is 0): path variance is typically about 10 times the stratified variance; 62% have varP \< 1000 and varC \< 100; only 82 have both zero; extremes (varP, varC) = (8255, 0), (751, 735) and (215, 443).
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) p.8 (Fig. 404)
- **data** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/exercises/), p. 18 (draft pagination); observed): Queen graphs (answer 22): on 8x8 the 118,969 sets of nonattacking queens are estimated within +-40 by Algorithm C in a gigamem (exact variances by Theorem V 842,451,990 binary and 159,706,980 multiway) while binary Algorithm P is far worse; on 64x64 only Algorithm C helps, suggesting about (3.79 +- .02)e78 placements, mostly with 45 to 54 queens.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) answer 22 pp.18-19 (not recomputed: the vertex order of the queen graph is not stated)

### Limitations

- **limitation** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 6 (draft pagination); observed): Strata must be chosen so that same-stratum nodes have similar subtrees; badly matched strata (Fig. 403: B with C, E with F or G) give little gain, and an oriented binary tree with varP = 0 \< varC exists (exercise 25, varC = 8). With every node in its own stratum the method is an exhaustive search.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) p.6; answer 25 p.19

### History

- **history** ([pf9c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/) [§7.2.2.9](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/), p. 6 (draft pagination); observed): Pang C. Chen, SICOMP 21 (1992), 295-315; the variance theory goes back to Chen's Stanford Ph.D. thesis, Heuristic Sampling on Backtrack Trees (1989), section 3.3.
  Evidence: [fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz) p.6; answer 35 p.20

## Where it is treated

| How | Section |
|---|---|
| defined | `pf9c:7.2.2.9:alg-C` (no unit record yet) |
| defines (unit record) | pf9c [§7.2.2.9 Estimating backtrack costs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/works/pf9c/7.2.2.9/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/backtrack-cost-estimation/) | (observed) | pf9c:7.2.2.9 pp.6-7 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz)) |
| → generalises | [Algorithm 7.2.2.9P (Path sampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/algorithm-7-2-2-9p/) | (observed) | pf9c:7.2.2.9 p.6 and exercise 16: with h = depth every Chen subset is a path and C reduces to P ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz)) |
| → requires | [Stratified tree and Chen subsets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/stratified-tree/) | (observed) | pf9c:7.2.2.9 pp.5-7 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz)) |
| → attributed-to | `person:pang-c-chen` (no concept record yet) | (observed) | pf9c:7.2.2.9 p.6 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz)) |
| ← analysed by | [Corollary 7.2.2.9V (integrality of the variance)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/corollary-7-2-2-9v/) | (observed) | pf9c:7.2.2.9 p.12 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.9V (variance of Chen's estimator via critical pairs and hefts)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/concepts/theorem-7-2-2-9v/) | (observed) | pf9c:7.2.2.9 p.12 ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [concepts-backtrack-estimation-9c: concept layer for Section 7.2.2.9 (pre-fascicle 9c)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/research/inventory/concepts-backtrack-estimation-9c/) | `research/inventory/concepts-backtrack-estimation-9c/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/msc2020/) | [`65C05`](https://zbmath.org/classification/?q=cc%3A65C05) Monte Carlo methods | broader external class | (observed) | code and label 'Monte Carlo methods' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.7: Algorithm C is introduced as 'this Monte Carlo algorithm' computing X with E X = cost(T); an instance of the Monte Carlo class; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/msc2020/) | [`68W20`](https://zbmath.org/classification/?q=cc%3A68W20) Randomized algorithms | broader external class | (observed) | code and label 'Randomized algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.7: the merge operation draws U uniform in (0..1) and keeps the new node as stratum representative with probability W/W' ('this is where the randomization occurs'); a randomized algorithm; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.5: the strata are a heuristic score h(s) chosen so that same-stratum nodes have similar subtrees; the algorithm uses a search heuristic without being a problem-solving method itself, so related rather than narrower; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/wikidata/) | [`Q1517706`](https://www.wikidata.org/wiki/Q1517706) | related | (observed) | item Q1517706, stratified sampling: type of sampling (enwiki 'Stratified sampling', rev 2530569639), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.6: nodes are grouped into strata and a Chen subset keeps at most one representative per stratum, weighted for the nodes it stands for (pp.5-7): the stratified-sampling idea carried to trees; Knuth does not use the term 'stratified sampling', so related, not exact; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/classifications/wikipedia/) | [`en:Stratified_sampling`](https://en.wikipedia.org/wiki/Stratified_sampling) | related | (observed) | article title is the enwiki sitelink of Q1517706 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf9c ([fasc9c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-139/sources/#src-fasc9c-ps-gz), sha256 db40a834…) p.6: as for the Wikidata facet: one weighted representative per stratum; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5b-pf9c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5b-pf9c-facets-second-reader)) |
