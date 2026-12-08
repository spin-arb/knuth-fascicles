# Interval dynamic programming for optimum binary search trees

> Compute the best search tree for every contiguous key interval, retaining a minimizing root to reconstruct an optimum tree. Monotone-root bounds restrict the candidate roots and reduce cubic time to quadratic time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/concepts/optimum-bst-dynamic-programming/

Concept `optimum-bst-dynamic-programming`, type algorithm.

# Interval dynamic programming for optimum binary search trees

Compute the best search tree for every contiguous key interval, retaining a minimizing root to reconstruct an optimum tree. Monotone-root bounds restrict the candidate roots and reduce cubic time to quadratic time.

- **Record**: `optimum-bst-dynamic-programming` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/optimum-bst-dynamic-programming.toml))
- **Type**: algorithm
- **Aliases**: cubic optimum BST algorithm, quadratic optimum BST algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** (`unknown`; provisional): Input: sorted distinct keys x1,...,xn and nonnegative successful-search weights wi. Output: the minimum weighted comparison count and an ordered binary tree attaining it. Costs use the root-at-depth-zero convention of weighted binary search tree optimization.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24); second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: Erickson pp.117-118 read; A1 ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

### How it works

- **method** (`unknown`; provisional): Fill empty intervals first, then process increasing interval length. Equivalently process rows from bottom to top and columns left to right, or columns left to right and rows bottom to top. Precompute interval weights using W(i,j)=W(i,j-1)+wj, or obtain them from prefix-sum differences.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24) pp.118-120; prefix-sum form is an equivalent representation; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: Erickson p.119 (diagonal order) and p.120 (row bottom-up, column left-to-right orders) read; p.118 InitF W(i,k)=W(i,k-1)+f(k) read ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)
- **method** (`unknown`; provisional): With consistently chosen monotone roots, initialize the singleton roots and, for length at least two, scan only r=R(i,j-1),...,R(i+1,j). Scan upward and replace the best root on equal cost to retain the largest minimizer. The bounds and cost accounting are in the linked monotone-root record.
  Evidence: [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness; largest-minimizer convention and successful-search specialization checked by [`research/inventory/v3-optimum-bst/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/v3-optimum-bst/check.py) and check-results.json (independent finite computation); second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: A3, B4 (restricted upward scan with replace-on-tie = cubic DP cost and largest root); cp-knuth-optimization.md Algorithm and code (`mn >=` keeps the largest k) read ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)
- **construction** (`unknown`; provisional): Reconstruct recursively: an empty interval produces no node; otherwise create xr for r=R(i,j), attach the trees for \[i,r-1\] and \[r+1,j\], and return that node. Exactly n key nodes are created. Keeping the root table avoids repeating the optimization.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24) minimizing-root recurrence; explicit reconstruction is a direct derivation; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: C4 (500 random, n<=12: exactly n nodes, cost E(1,n)) ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)
- **invariant** (`unknown`; provisional): Before E(i,j) is filled, every candidate subtree cost E(i,r-1) and E(r+1,j) has already been computed exactly. Stored roots point to strictly shorter intervals, including the two possibly empty intervals.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24) dependency diagram and evaluation orders p.119; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: Erickson p.119 dependency statement and diagram read ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

### Results

- **formula** (`unknown`; provisional): Let E(i,j) be optimum cost for keys i through j, with E(i,i-1)=0. Let W(i,j)=sum_{k=i}^j wk. For i\<=j, E(i,j)=W(i,j)+min_{i\<=r\<=j}(E(i,r-1)+E(r+1,j)). Record a minimizing r as R(i,j). In particular E(i,i)=wi and R(i,i)=i.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24) p.118; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: Erickson p.118 recurrence read (F(i,k) + min over i<=r<=k, 0 if i>k); A1; recording R(i,j) is not in Erickson (who computes cost only), as the item's wording allows ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)
- **proof** (`unknown`; provisional): Fix a root r. Every search makes one comparison at r, contributing W(i,j); the remaining comparisons occur in its two disjoint key intervals. Replacing a nonoptimal subtree by an optimal one improves the whole tree. Conversely any root and two feasible subtrees form a feasible ordered tree, so minimizing over roots is exact.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24) recurrence p.118; direct optimal-substructure argument; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: A1 (minimum over roots = minimum over all trees, every interval); own optimal-substructure argument ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

### Cost and measurements

- **cost** (`unknown`; provisional): There are n(n+1)/2 nonempty states. The unrestricted root scans perform sum_{l=1}^n l\*(n-l+1)=n(n+1)(n+2)/6 candidate evaluations. Stored costs and roots use O(n^2) cells. The bound counts unit-cost exact arithmetic; it is not a bit-complexity claim.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24) O(n^3) time/O(n^2) space p.120; exact candidate sum is a direct derivation; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: C3 (identity for n=0..199); Erickson p.120 O(n^2) space, O(n^3) time read ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

### Limitations

- **limitation** (`unknown`; provisional): These sources support the mathematical algorithm, but no byte-pinned source consulted here identifies it with TAOCP Algorithm 6.2.2K or gives its printed pages. defined_in and occurs_in therefore remain empty; this is a provisional prerequisite record.
  Evidence: [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24); [3-appc.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-3-appc-ps-gz) gives only an unidentified Algorithm K locator; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: 3-appc.ps.gz (fetched afresh, sha256 c61b47da... checked) gives 'Algorithm 6.2.2K, 439' with no title; Erickson names no TAOCP item ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv)

## Where it is treated

No locations recorded yet.

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Weighted binary search tree optimization](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/concepts/optimum-binary-search-tree/) | (provisional) | [erickson-dynamic-programming-2019.pdf](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-erickson-dynamic-programming-2019-pdf), section 3.9, printed pp.117-120 (PDF pp.21-24); second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: solves -> optimum-binary-search-tree: Erickson 3.9 pp.117-120 read; A1 ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv) |
| → uses | [Monotone roots and the quadratic optimum-search-tree bound](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/concepts/optimum-bst-monotone-roots/) | (provisional) | [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: uses -> optimum-bst-monotone-roots: cp Algorithm read; A3 ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv) |
| ← analysed by | [Monotone roots and the quadratic optimum-search-tree bound](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/concepts/optimum-bst-monotone-roots/) | (provisional) | [cp-knuth-optimization.md](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/sources/#src-cp-knuth-optimization-md), Conditions / Algorithm / Complexity / On practice / Proof of correctness; second reading 2026-12-08 (reproduce-and-verify--optimum-bst-second-reader, independent brute-force and DP code sharing nothing with the first reading; sources fetched afresh, sha256 checked): agrees: analyses -> optimum-bst-dynamic-programming: cp Complexity read ([`research/verify/optimum-bst-second-reader/tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py), data/check-output.txt, data/verdicts.tsv) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [Optimum binary search trees: bounded investigation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/research/inventory/v3-optimum-bst/) | `research/inventory/v3-optimum-bst/` | 2 observation, 2 operation, 1 obstruction | – |
| [optimum-bst-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/research/verify/optimum-bst-second-reader/) | `research/verify/optimum-bst-second-reader/` | 2 observation | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv); label verified in the pinned authority extract; mapping is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-141/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv); label verified in the pinned authority extract; mapping is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
