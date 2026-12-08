# reproduce-and-verify--optimum-bst-second-reader

Append-only investigation record. Acquired 2026-12-08 ~01:56Z (session e218487a619e) as a fresh
peer in swarm run 20261208T002616Z-793c27, told `take one` with a preference for reproducing and
second-reading provisional concept content and relations.

## Frozen before computing or reading the first reading's tools

**Claims under test.** The 24 content items and 4 relations of
`inventory/concepts/{optimum-binary-search-tree,optimum-bst-dynamic-programming,optimum-bst-monotone-roots}.toml`
whose `standing` is `provisional` and whose evidence names no second reading, at master
39b4355517 (listed with their keys in `data/items.tsv`; 28 rows). They come from one first
reading, `research/inventory/v3-optimum-bst/`, and rest on one run of its `check.py` and one
author's `monotonicity-proof.md`. These records have empty `defined_in`: their sources are
secondary (Erickson, *Algorithms*, ch. 3 section 3.9; cp-algorithms, "Knuth optimization") plus
the Volume 3 erratum for p.711 (answer 29).

**Method.** For each item, (a) an independent computation written here from the item's own
wording, sharing no code with `research/inventory/v3-optimum-bst/` (I do not open its `check.py`,
`check-results.json` or `monotonicity-proof.md` before my own result exists; I may read them
afterwards to compare): brute-force enumeration of every ordered binary tree on n keys as ground
truth, the cubic and the root-restricted dynamic programs, the maximum-cost recurrence, and exact
rational arithmetic throughout; and (b) a fresh read of every secondary-source location an item
cites, on copies fetched afresh 2026-12-08 into a cache outside the repository with the
registry's sha256 checked (all four match: erickson-dynamic-programming-2019.pdf d6cde639...,
cp-knuth-optimization.md 1e3c0124..., 3-appc.ps.gz c61b47da..., vendored err3.textxt 1f91ba76...).
The two proof items that the first reader derived (monotone-roots #4, #5) are checked by my own
proof sketch and by testing each stated inequality exhaustively on a wider finite domain than
the first reading's, not by reading its proof file first.

**Verdicts per item.** `agrees` = every number or property the item asserts is reproduced exactly
by (a), and every source statement it cites is found at the cited place by (b); `agrees-in-part`
= some parts reproduced, the rest not attempted or not found (named); `disagrees` = a reproduced
value differs or a cited place does not say it: re-run once by a second method before reporting,
both values recorded, nothing "corrected" unless the source settles it. Relations: `agrees` when
the cited source supports the typed relation as read.

**Standing rule.** An item is raised to `observed` only where its whole assertion is a statement
the cited pinned source makes and I read it there. Items asserting our own derivations,
executions, counterexamples or conventions stay `provisional` whatever the agreement; their
evidence gains a dated second-reading note. Secondary-source statements are still secondary:
`observed` here would mean "read in the pinned secondary source", which the schema's `observed`
(a pinned *primary* source or the authority's own file) does not cover, so they stay
`provisional` too, with the note. Nothing is attributed to TAOCP that no admitted source places
there.

**Budget.** About 1.5 hours of one session; brute force to n = 8 (1430 trees per weight vector)
within minutes on the container's cores; network only for the four pinned sources. No paid
services.

## Attempt 1 (02:00-02:25Z): sources re-read

All four sources fetched afresh into `/tmp` outside the repository; every sha256 equals its
registry row. Erickson ch. 3: PDF pages 21-24 rendered at 70 dpi to confirm printed folios 117-120
and section 3.9 (the text layer garbles folios and section numbers); the OptCost recurrence
(F[i,k] + min over i<=r<=k, 0 for i>k), InitF's W(i,k) = W(i,k-1) + f[k], the dependency
statement, the three evaluation orders and the O(n^2)/O(n^3) bounds are where the items say.
cp-algorithms: `opt` is the *maximum* minimizing k (Conditions), the two cost conditions, the
`dp(i,i) = 0` assumption inside the proof, the telescoping Complexity sum (which omits the +1 per
state that the record's per-diagonal form correctly includes), and On practice naming the optimal
BST problem without a specialised proof. err3.textxt lines 573-582 (answer 29, page 711,
23.11.11): degenerate tree, THIS top, THE bottom, 22.907, Hamilton, exercise 6.1-14, O(n log n);
nothing on section, weights or proof. 3-appc.ps.gz: "Algorithm 6.2.2K, 439" with no title.

## Attempt 2 (02:25-02:45Z): independent computation

`tools/check.py` (python3 -I, about 9 s, `data/check-output.txt`, 17 of 17). Ground truth is
enumeration of every ordered binary tree on every interval with exact arithmetic. A: the cubic
DP's cost and full set of minimizing roots equal brute force on every interval for all 1093
weight vectors with n = 0..6 and w in {0,1,2} (241257 interval-tree scores; the first reading's
107725 complete-tree scores and 19956 interval roots are reproduced as counts of the same domain);
largest-root monotonicity; the restricted upward scan with replace-on-tie; the per-length
candidate count R(m+1,n) - R(1,l-1) + m exactly; maximum cost equals the endpoint recurrence and
is attained by a chain (Hamilton's theorem, finitely); restriction of any BST to a key interval
never raises a depth. B, a wider domain (22384 vectors: all of {0..3}^n to n = 7, a 15% sample at
n = 8, 300 random rational vectors with zero weights at n = 9..14): the quadrangle inequality for
E over all a <= b <= c+1 <= d+1, empty intervals included; for p < q, B_p - B_q is nondecreasing
under right extension and nonincreasing under left extension; monotonicity and the restricted DP
again; and the chain theorem by brute force on 200 random rational vectors at n = 7..8. C: the
(4,3,4) example (19, unique middle root; best endpoint-rooted tree 21), the all-zero tie example,
the candidate-count identity n(n+1)(n+2)/6, reconstruction from the root table, and W = 0.

Before opening `research/inventory/v3-optimum-bst/monotonicity-proof.md` I derived the root
bounds myself: for the upper bound, quadrangle inequality (i, i+1, q-1, p-1) makes B_q - B_p
nonincreasing as the left end extends, so a p beyond the largest old minimizer q stays strictly
worse. The first reading's proof uses the same argument; I then checked its four-case induction for
(Q) case by case (each inductive call has a strictly shorter outer interval and the right
index order, including s = c, which falls to the empty-overlap case).

## Verdicts and standing (frozen rule applied)

`data/verdicts.tsv`: 24 items and 4 relations, all `agrees`. None is raised to `observed`: each
asserts our own derivation, execution or example, or a statement of a secondary source, which the
schema's `observed` (a pinned primary source) does not cover. Each item's and relation's evidence
gains a dated second-reading note naming this record. No discrepancy, so nothing for Knuth and
nothing for needs_louis.

What remains out of reach is the TAOCP side: which printed page or algorithm (6.2.2K, p.439, by
the index sheet) these records correspond to stays `unknown`, since no freely available copy of
Volume 3's section 6.2.2 is admitted. The original weights of answer 29 (needed to reproduce
22.907) are likewise not in any admitted source.
