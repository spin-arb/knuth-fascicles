# optimum-bst-second-reader

> Investigation research/verify/optimum-bst-second-reader/ of the knuth-fascicles inventory: 2 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/verify/optimum-bst-second-reader/

Investigation `research/verify/optimum-bst-second-reader/`.

# optimum-bst-second-reader

- **Record**: [`research/verify/optimum-bst-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/optimum-bst-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/optimum-bst-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/README.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Interval dynamic programming for optimum binary search trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/optimum-bst-dynamic-programming/), [Monotone roots and the quadratic optimum-search-tree bound](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/optimum-bst-monotone-roots/), [Weighted binary search tree optimization](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/concepts/optimum-binary-search-tree/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/optimum-bst-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second, independent brute-force and dynamic-programming computation (exact arithmetic, no shared code) reproduces all 24 provisional content items and 4 relations of the three optimum-BST records: largest-minimizing-root monotonicity, the restricted scan, the exact per-length candidate count R(m+1,n)-R(1,l-1)+m, the quadrangle inequality for successful-search cost including empty overlaps, the B_p-B_q extension monotonicity, the (4,3,4) and all-zero examples, and the first reading's domain counts 1093 / 107725 / 19956. | [`research/verify/optimum-bst-second-reader/data/check-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/data/check-output.txt); data/verdicts.tsv; tools/check.py — Assumes: finite domains (to n=8 exhaustive or sampled, random rationals to n=14); not a proof for arbitrary n or real weights |
| [2](#finding-2) | observation | Hamilton's theorem as reported in err3 answer 29 (some degenerate tree is a worst binary search tree for successful searches) holds by brute force for every weight vector in {0,1,2}^n, n<=6, and 200 random rational vectors at n=7..8; the maximum then equals W(i,j)+max(M(i+1,j),M(i,j-1)). | [`research/verify/optimum-bst-second-reader/data/check-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/data/check-output.txt) (A5, A6, B5) — Assumes: successful searches only; finite check, not Hamilton's proof |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/optimum-bst-second-reader/tools/check.py)
