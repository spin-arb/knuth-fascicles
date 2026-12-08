# reproduce-and-verify--pf0b-content-second-reader

Append-only investigation record. Acquired 2026-12-08 ~00:28Z (session 5e17bb40744d) as a fresh
peer in swarm run 20261208T002616Z-793c27, told `take one` with a preference for reproducing and
second-reading provisional concept content and relations.

## Frozen before computing or reading the source

**Claims under test.** The 27 content items of `inventory/concepts/*.toml` whose `at` lies in
pf0b and whose `standing` is `provisional` at master 66f125d9c8 (listed with their keys in
`data/items.tsv`). All were written by `fascicle-inventory--pf0b-boolean-basics` and rest on one
run of that investigation's tools.

**Method.** For each item, (a) an independent computation written here from the definitions,
sharing no code with `research/inventory/pf0b-boolean-basics/tools/` (I do not open those tools
before my own result exists; I may read their output files afterwards to compare); and (b) a read
of every printed value the item cites, on the pinned `sources/registry.tsv:fasc0b.ps.gz`
(sha256 f704c4ba..., fetched afresh into the gitignored cache and digest-checked), text layer
via gs txtwrite, page renders where glyphs are lost.

**Verdicts per item.** `agrees` = every number or property the item asserts is reproduced exactly
by (a) and every value it says is printed is read at the cited page by (b);
`agrees-in-part` = some parts reproduced, the rest not attempted within budget (the item stays
provisional, the unattempted parts named); `disagrees` = a reproduced value differs: re-run once by
a second method before reporting, and record both values; the item is then corrected only where
the print settles it, otherwise left provisional with an observation.

**Standing rule.** An item whose verdict is `agrees` is raised to `observed` only where its
assertion is a value or property the source prints and I read it there. Items asserting our own
derivations or values the source does not print (independent extensions, OEIS identities, an
interpretation of the 'both' rows) stay `provisional` whatever the agreement: a second
computation makes them reproduced, not observed; their evidence gains the reproduction note.

**Budget.** About 3 hours of one session; each computation within minutes on 4 cores; network
only for Knuth's site. No paid services.

## Attempt 1 (00:30-00:40Z): independent recomputation of Tables 3-5 and (95)

`tools/tables.c` (one 28 s run, `data/tables-output.txt`). Monotone, Horn and Krom functions are
built for n from the lists for n-1 by splitting on the top variable and testing the cross
conditions (a&b in F0; medians with one point in the other half), so the 2^32 five-variable
functions are never tested one by one for these rows; threshold functions are the union of
[w.x >= t] over |w_j| <= 5; canalizing functions are counted exhaustively for n <= 5.
Table 4 and 5 classes: explicit orbits (canonical minimum) for the listed rows, Burnside over all
group elements grouped by signed cycle type (with a key-invariance spot check) for arbitrary,
self-dual and canalizing functions, the canalizing fixed points by inclusion-exclusion over the
2n literal events with a signed union-find of points. `tools/extras.py` (LP threshold tests with
scipy/HiGHS) and `tools/orb6.c` cover the n = 6 'both' question, the positive threshold count,
(95), Theorem T at n = 3, 4, Theorems H and S at n <= 3 and the weight reach.

Result: every printed value of Tables 3-5 for n <= 5, and at n = 6 every arbitrary, self-dual and
canalizing entry, Table 3's monotone and both, and Table 5's both (as self-dual threshold
classes) agree exactly with p.33 as read in the text layer. (95)'s fourteen class sizes agree as
a multiset and, for the fourteen representatives as I read them, one by one. At n = 6 the 2646
monotone self-dual functions form 30 S6-classes (Table 4 prints 30); 1684 of them are threshold, in
21 S6-classes and 21 NPN classes (Table 5 prints 21). Positive threshold functions of 5 variables:
3287. Reach of |w| <= B (B = 1..5): n = 3 gives 56, 104; n = 4 gives 218, 986, 1882; n = 5 gives
812, 8332, 32812, 62572, 94572; so the least sufficient bound is 1, 1, 2, 3, 5 for n = 1..5, and
[5x1+3x2+2x3+2x4+x5 >= 9] is not reachable with |w| <= 4. No disagreement with the print or with
the first reading.

## Attempt 2 (00:40-00:48Z): text claims executed from my own encoding

`tools/readback2.py` (`data/readback2-output.txt`). (29) and (32) read on 300 dpi renders of
pp.8 and 10; (91) and (92) on renders of pp.31-32; (37), (47), (49), (50)-(55), (64), (65), (67)
and Theorem P's construction from the text layer. All agree: the five maximal subcubes of (28)
(least cover 4); (32) unsatisfiable, each 7-subset with 2 solutions and 3 forced variables, the
first seven forcing x1x2x3 = 001; the comedians give 16 clauses, unsatisfiable, and without v 11
clauses, 22 implications, 6 strong components and exactly one solution, tuwxyz = 110000 (the
printed schedule); dropping any one comedian except Williams restores satisfiability (ours,
consistent with answer 53's remark that Williams bears no responsibility); median laws on bits;
g10 = <vwxyz> with 2046 median nodes as a formula; (91) on all 4096 inputs with the printed 13
counts; (92) for m = 1..4.

## Not attempted (left provisional, unchanged)

algorithm-7-1-1c#5 and horn-function#5 (the 640-clause grammar of (34)-(35)), algorithm-7-1-1h#6,
corollary-7-1-1c#2, median-graph#5 and theorem-7-1-1f#5 (median graphs, labels and Table 2's
network), threshold-function#5 ((81)-(89)); boolean-function-classification#5 is the first
reading's own limitation statement and stays true (this reading did not compute those n = 6 rows
either).

## Verdicts and standing (frozen rule applied)

`data/verdicts.tsv`: 19 items reproduced (17 agree, 2 agree in part), 8 not attempted. 12 items whose
assertions are printed values or properties, read on the cited pages, are raised to `observed`;
7 reproduced items stay `provisional` because they carry our own derivations, unprinted counts,
an interpretation or OEIS identifications (classification#3 and #4, boolean-normal-forms#4,
horn-function#8, theorem-7-1-1k#4, threshold-function#7 and #8). Each edited item's evidence gains
a dated note naming this record. `data/SHA256SUMS` pins the outputs.
