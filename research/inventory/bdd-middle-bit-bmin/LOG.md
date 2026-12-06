# Investigation log: fascicle-inventory--bdd-middle-bit-bmin

Append-only. Session 17449fb3ae80 acquired the slug 2026-12-06 15:17Z (lease to 19:17Z), also entering
`reproduce-and-verify`, owning `research/inventory/bdd-middle-bit-bmin/`,
`inventory/concepts/theorem-7-1-4x.toml` and `inventory/concepts/master-profile-chart.toml`, mechanism
`bmin-middle-bit-multiplication`. Draws on `research/inventory/pf1b-bdd@f18c5b9` (which recomputed
Bmin(Z_n) only for n <= 4, by brute force over all (2n)! orderings). Checkpoint branch
`inventory/bdd-middle-bit-bmin`. Started as one `take one` peer of swarm run 20261206T151504Z-2ef453
under a shared preference for deepening the operative mathematical repertoire (BDDs named among the
examples).

## Frozen at acquisition (15:17Z, before computing)

**Question.** pf1b p.47 prints Bmin(Z_n) for n = 1..12 (Z_n = middle bit of an n x n product) and
p.46 Tables 1-2 print best and worst orderings with their sizes for Z_8, Z_12 and the full product
base for 8x8, 12x12, 16x8. Recompute these exactly by an independent method, confirm or refute each
printed number and ordering, and pursue what exact optima reveal beyond the printed data.

**Sources allowed.** `sources/registry.tsv:fasc1b.ps.gz` (re-fetched 15:18Z, sha256 f48aa27b...0f431
matches the pin); reading aids as in `pf1b-bdd` (glyph repair -> gs pdfwrite -> pdftotext -layout,
pdftoppm renders at 170 and 400 dpi). Nothing derived from the source is committed. Vendored errata
`sources/knuth/errata/err4f1.textxt`, `err4a.textxt`. OEIS for sequence identity.

**Completeness and accuracy rule.** Every number and ordering of p.47's Bmin row and of Tables 1-2 is
either reproduced or the disagreement is stated with both values. Two independent mechanisms: (1)
`tools/bmin.c`, an exact dynamic programme over all 2^N variable subsets (minimum and maximum over all
N! orderings, plus the number of optimal orderings); (2) `tools/verify_tables.py`, which computes B
for one given ordering directly from truth tables by bead counting, sharing no code with (1).
(1) is itself checked against exhaustive enumeration of all orderings on 11 small cases
(`tools/brute_check.py`). Values we compute that Knuth does not print are `provisional` in records and
say "computed here".

**Budget.** The lease (4 h of one session, 4 cores, 15 GB); no paid services; network only for
Knuth's site and OEIS.

## Method

The weight of master-profile-chart edge A -> A+{v} (pf1b p.37) is the number c(A,v) of distinct
subfunctions f|A=a, over all assignments a and all outputs, that depend on v; B(pi) = 2 + sum of the
weights along pi's chain. `bmin.c` generates the subfunction set of every subset A by a depth-first
walk of the binomial tree of subsets (a child restricts each parent function on one variable larger
than all of A's and deduplicates by hashing compact truth tables), stores only c(A,v), then runs
min / max / count dynamic programmes over subsets. Variables: x_1..x_m (x_1 least significant), then
y_1..y_n. B includes both sinks, as in Knuth's B(Z_1) = 4.

## Attempt 1 (15:19-15:30Z): exact optima, Tables 1-2 read and executed

Exhaustive cross-check (`brute_check.py`, output `data/brute-check.txt`): Bmin, Bmax and the number
of optimal orderings agree with enumeration of every ordering for Z_2..Z_4, the full base for 3x3
and 4x4, and the hidden weighted bit h_2..h_7. 0 disagreements.

**Bmin(Z_n), p.47.** Computed exactly for n = 1..10 (see `data/bmin-results.tsv`):
4, 8, 14, 31, 63, 136, 315, 756, 1717, 4026: all ten agree with the printed row. n = 11, 12 below.

**Table 1 (p.46).** Reading the operands as printed most significant bit first, with subscript k
meaning "k-th variable tested" (x_1 at the root), the printed orderings give, by `verify_tables.py`:
Bmin(Z_8) ordering 756, Bmax(Z_8) ordering 6791, Bmin(Z_12) ordering 21931, Bmax(Z_12) ordering
866283: all four exact. The other reading (least significant first) gives 1853, 2180, 128200,
188417, so the reading is determined by the data. The DP confirms 756 and 6791 are the exact
minimum and maximum for n = 8.

**Table 2 (p.46), 8x8 base.** DP: Bmin = 9700 and Bmax = 28678 exactly, as printed. The printed
worst ordering gives 28678. **The printed best ordering gives 9944, not 9700.** Re-read on a 400 dpi
render: the second operand is printed x8 x7 x6 x5 x4 x3 x2 x1 (least significant bit tested first).
The DP's optimum (4 optimal orderings, two up to swapping the operands) has the same first-operand
ranks as printed (11, 16, 15, 14, 13, 12, 10, 9) but tests the second operand most significant bit
first, i.e. would print as x1 x2 ... x8; with that one row reversed the ordering gives 9700. The same
table's 12x12 and 16x8 best orderings do print their second operand as x1 x2 ... (most significant
bit first). Neither err4f1 nor err4a has an entry for this table (searched for the table, its
values and the ordering). Standing: the draft's printed 8x8 best ordering does not attain the
printed 9700 (observed by execution); that the intended row is the reversed one is our inference
(provisional); whether the 2009 printed fascicle or Volume 4A repeats the row is unknown (no free
copy).

## Attempt 2 (15:24-): beyond the printed data

**Theorem A on small n** (`theorem_a.py`, `data/theorem-a.txt`): with the interleaved ordering
x1 y1 x2 y2 ... (least significant first), B <= Q < (19/7) 2^ceil(6n/5) holds for n = 1..10; the
interleaved B exceeds Bmin by a factor 1.30 at n = 10 (5248 vs 4026), Q is within 1.10 of B.

**Bmax(Z_n)** for n = 1..10: 4, 9, 24, 71, 207, 649, 2019, 6791, 22185, 71999 (computed here; only
Bmax(Z_8) and Bmax(Z_12) are printed). Not found in OEIS by a terms search on 2026-12-06 (the search
returned no result; a later pin attempt was refused by OEIS rate limiting).

**Number of optimal orderings of Z_n**: 2, 8, 20, 112, 240, 96, 96, 2880, 2880, 20160 (n = 1..10).
Listing every optimal ordering (`LIST=` option of `bmin.c`) for n = 6..9: the bottom variable is
always x1, xn, y1 or yn, each in exactly a quarter of the optimal orderings. The representative
optimum printed by `bmin.c` for n = 6..10 starts with a block of one operand's low-order bits where
the profile is the full binary tree 1, 2, 4, ... (so their internal order is free). A first attempt
to reduce the full lists to one canonical form by script was wrong (its slicing overlapped) and is
not used; no further structural claim is made.

**Full product base {z_1..z_2n}, n x n** (`bmin all n`): exact Bmin, Bmax for n = 1..9:
Bmin 4, 15, 46, 143, 414, 1189, 3416, 9700, 27674; Bmax 4, 17, 59, 212, 718, 2432, 8260, 28678,
98398. For n = 4..8 there are exactly 4 optimal orderings, all listed: one operand completely, most
significant bit first, then the other operand in a fixed order except that its last two variables
may be swapped; the other two are the same with the operands exchanged. (n = 9 also has 4; not
listed.) Ratio Bmax/Bmin: 1.00, 1.13, 1.28, 1.48, 1.73, 2.05, 2.42,
2.96, 3.56, growing by a factor about 1.2 per step; Knuth's printed 12x12 pair gives 6.51, on the
same trend. So p.47's "the ratios Bmax/Bmin are surprisingly small ... all orderings might be
roughly equivalent" holds for the sizes tabulated but the exact data show the ratio growing
geometrically through n = 9 (an observation on small n, not a theorem). Bmin(base)/2^(3n/2):
2.32, 2.36, 2.37, 2.39 for n = 6..9, and 2.48 from Knuth's n = 12 value: the exponent of Corollary Y
(m + (n+1)/2 = 3n/2 + 1/2 for m = n) matches the growth of the optimum.

## Attempt 3 (15:28-15:40Z): a second disagreement, its one-step repair, and p.38

`bmin.c` gained an `EVAL` mode (B for given orderings by restricting level by level, the same
quantity computed without the subset programme); it agrees with `verify_tables.py` on every printed
ordering (`data/eval-printed.txt`). `verify_tables.py` (pure numpy) finished the 24-variable Z_12
rows and the 12x12 base rows.

**Table 2 (p.46), 12x12 base worst ordering.** The printed ordering gives 4,209,095, not the printed
4,224,195 (both evaluators). Ranks re-read on the 400 dpi render: second operand, most significant
first, 24 15 9 8 21 7 6 11 23 5 4 18 (first operand 17 22 14 13 16 10 20 3 2 1 19 12). Of all 276
transpositions of two ranks (`tools/transpositions.py`, `data/transpositions-12x12-worst.txt`) exactly
one reaches 4,224,195: exchanging the ranks of y5 and y4, i.e. printing the adjacent pair "x11 x23"
as "x23 x11". For the 8x8 best ordering no transposition reaches 9700 (closest 9757;
`data/transpositions-8x8-best.txt`); reversing the second operand's row does (attempt 1). Standing:
both mismatches observed by two independent evaluators; the proposed repairs are inferences
(provisional); err4f1 and err4a carry no entry for Table 2; the printed fascicle's version is unknown.
The other eight table orderings, 16x8 included, give exactly their printed sizes.

**Bmin(Z_11) = 9654** (exact, 22 variables, about 12 min on 4 cores) agrees with p.47;
Bmax(Z_11) = 245,055 and 20,160 optimal orderings (computed here). Z_12 running.

**Ordering notation, settled by execution (p.38).** The hidden weighted bit data "Bmin(h25) = 2090
with (pi_1..pi_25) = (3, 5, ..., 17, 25, 24, ..., 18, 16, ..., 2, 1)" and "Bmax(h25) = 35441 with
(22, 19, 17, 25, ...)" reproduce exactly when pi_j is read as the rank of x_j (x_j tested at level
pi_j); read as the root-first sequence of variables they give 6957 and 13865. This is the same
convention as the tables' subscripts. (h_n(x) = x_(x1+...+xn), 0 when all are 0, x_1..x_n as in
`pf1b-bdd`'s record.) The full 25-variable chart (exact Bmin/Bmax of h_25 over all orderings) is
running.

## Attempt 4 (15:35-17:36Z): the h25 exact chart is not finished

The exact h25 run (`bmin hwb 25`, 2^25 subsets) shared the 4 cores with Z_12 and was stopped at
17:36Z by the session's two-hour limit on background commands, with no output. It is not restarted:
it can't finish before the lease ends. The printed h25 pair stays checked only as *attained* (2090 and
35441 for the printed orderings, attempt 3). Whether these are the exact minimum and maximum over all
25! orderings is not checked here. Z_12 now has all 4 cores.

## Attempt 5 (18:45Z): Z_12 exact run stopped unfinished

`bmin mid 12` (24 variables) ran 3 h 12 min wall time (7 h 19 min CPU, 1.8 GB) without finishing.
Z_11 had taken 12 min. It was stopped at 18:45Z to leave time to integrate before the lease ends.
So Bmin(Z_12) = 21931 is reproduced only as *attained* by Table 1's printed ordering. That Bmax(Z_12)
is exactly 866283 is not established here either. Both stay open: see the `next` row of
findings.tsv.

## Outcome

Confirmed exactly: p.47's Bmin(Z_n) for n = 1..11; Table 1's four orderings; Table 2's 8x8 Bmin and
Bmax; eight of Table 2's ten printed orderings (plus the four Table 1 orderings and the p.38 h25
pair as attained values).
Two Table 2 orderings do not attain their printed sizes. For each, a one-step repair reaches the
printed size: 8x8 best (reverse the second operand's row) and 12x12 worst (swap x11 x23).
New exact data, computed here: Bmax(Z_n) and the optimal-ordering counts for n <= 11, and the n x n
base Bmin and Bmax for n <= 9.
