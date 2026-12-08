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
