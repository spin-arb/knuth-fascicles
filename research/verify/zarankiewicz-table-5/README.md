# reproduce-and-verify--zarankiewicz-table-5

Append-only investigation record. Acquired 2026-12-08 12:58Z (session 9144ef97372b) from a scheduled owner routine in run 20261208T125217Z-28d94c: `take one` with a preference for reproduce-and-verify. Mechanisms `verify:err4b:83` and `verify:pf6a:table-5`. No earlier investigation had computed anything in Section 7.2.2.2's Table 5 (`grep -rl Zarankiewicz research/` before acquiring: only an errata annotation for answer 448 and pf6a's margin-index terms).

## Sources

- **pf6a**, `fasc6a.ps.gz` (sources/registry.tsv: sha256 `a2004921…9e634cbf`, re-fetched 2026-12-08 12:57Z and the digest matched), Section 7.2.2.2, draft dated 23 September 2015. Table 5 is on the draft's p.107 (text p.106 introduces it), read from a Ghostscript pdfwrite rendering plus `pdftotext -layout`. The 390 printed values (m = 2..16, n = 2..27) are restated as numbers in `data/printed-pf6a.tsv`; the table's caption defines Z(m,n) as the minimum number of 1s for which the quad-free clauses (184) plus a cardinality constraint are unsatisfiable, that is, **one more than the maximum number of 1s in an m × n 0-1 matrix with no 2 × 2 all-ones submatrix**. The text (p.106) says the values were found by combinatorial reasoning without computers and cites Guy (1968) and Nowakowski (1978).
- **err4b.textxt:83** (vendored `sources/knuth/errata/err4b.textxt` line 615, dated 26.03.17): Volume 4B p.291, Table 5, the entry for Z(13,22) becomes 70 instead of 80. The printed v4b table is not freely available; the draft table is the freely available witness, and its m = 13, n = 22 entry is 80, so the bug was already present in 2015.

## Frozen rule and budget (written 2026-12-08 ~13:05Z, before any computation)

- **Claims.** T(m,n): each of the 390 printed draft entries equals 1 + max{ones in a quad-free m × n 0-1 matrix}. E83: the v4b value of Z(13,22) is 70 (equivalently the maximum is 69), and 80 is wrong.
- **Method M1 (bounds meet constructions).** Upper bound: the double-counting bound on the maximum, i.e. the largest r for which some column-sum vector with total r has sum of C(c_j,2) ≤ C(m,2) and some row-sum vector with total r has sum of C(r_i,2) ≤ C(n,2) (both evaluated at their balanced minimum). Lower bound: an explicit quad-free matrix, found by any search (local search or SAT), checked by an independent verifier and stored. Where they meet, the entry is settled.
- **Method M2 (exact, for every entry where M1's bounds do not meet).** A SAT proof that no quad-free m × n matrix has L + 1 ones, where L is the best construction: clauses (184) plus a sequential/totaliser cardinality encoding, with row/column lexicographic symmetry breaking, solved by CaDiCaL through PySAT. This is the same general strategy as Knuth's text describes (his Algorithm C), but a different solver, encoding and implementation; where it is used the record says so, and where time allows a second, structurally different argument (a hand or computer argument about forced column-sum patterns) is recorded too.
- **External cross-check.** The OEIS table of Zarankiewicz numbers z(m,n;2,2) (maximum convention), fetched and pinned with its revision; agreement means OEIS value + 1 = printed value.
- **Agreement.** Exact equality per entry. A disagreement is re-run with a second method before it is reported and is recorded as an observation with both values; nothing in the inventory is "corrected". Any new discrepancy (other than E83, which Knuth already published) would be a candidate report to Knuth and goes to needs_louis, not outward.
- **Budget.** 2 hours wall, 4 cores, 15 GB. An entry not settled within budget is recorded as `infeasible within budget` with its bounds.

## Results (2026-12-08, about 13:10-14:45Z)

Every one of the 390 entries is settled exactly, inside the budget. For each entry the maximum L is pinned by a witness with L ones (checked by `tools/final.py` with no SAT code: every two rows share at most one column) and a proof that L + 1 ones are impossible. Data: `data/results.tsv` (one verdict per entry), `data/witnesses.tsv` (one witness per entry).

| | entries |
|---|---|
| computed Z(m,n) equals the draft's printed value | **389** |
| computed Z(m,n) differs from the draft | **1**: Z(13,22), printed 80, computed 70 |
| upper bound from the counting bound alone | 305 |
| upper bound by SAT split on column sizes (M2) | 71 |
| by M2 and, separately, by the row-type split (M2b) | 5 (13x22, 13x25, 14x23, 16x21, 16x22) |
| by M2b alone (M2 timed out at 300 s, or was not run) | 9 (15x22, 15x23, 15x24, 15x26, 15x27, 16x23, 16x24, 16x26, 16x27) |
| lower bound found by both SAT (M2) and annealing (M3) | 388 |
| by M2 alone / M3 alone | 1 (13x22 at 69, M3 added after) / 1 (16x23 at 85: M2 stalled for 10 min on every column-size case; annealing found it in seconds) |

Two upper bounds need no solver: for 13 x 25 at 76 and 16 x 21 at 82 there is no admissible way to give every row a type (zero cases), so the refined count already excludes them. Every M2b bound took under 7 s; M2's column-only split had needed minutes or failed on the same cases.

**E83 (err4b.textxt:83) agrees: Z(13,22) = 70.** Three independent pieces:
1. *Counting.* 80 cannot be right on its face: 71 ones in 22 columns already force sum C(c_j,2) >= 17·3 + 5·6 = 81 > C(13,2) = 78, so no 13 x 22 quad-free matrix has more than 70 ones and Z(13,22) <= 71.
2. *70 is impossible (by hand, checked by `tools/e83_lemma.py`).* With 70 ones, the only column sizes with sum C(c,2) <= 78 are 4^4 3^18, with equality, so every pair of the 13 rows shares exactly one column. A row lying in a size-4 columns then lies in (12 - 3a)/2 size-3 columns, so a is even, and four 4-sets with every point in an even number of them and no two sharing two points do not exist in a 13-set (brute force, 0 found). The same bound follows from SAT twice (M2: one case, UNSAT in 1.7 s; M2b: five cases, UNSAT).
3. *69 is possible:* witnesses from SAT and from annealing, both re-checked.
So the maximum is 69 and Z(13,22) = 70, as the erratum says. The draft table of 23 September 2015 already printed 80, so the slip predates Volume 4B. It also stands out within the draft table itself: the m = 13 row reads 68, 80, 72 for n = 21, 22, 23, while every row of the table is non-decreasing elsewhere.

**OEIS (external).** A376167 (revision 18; T(n,k) = z(n,k;2,2) + 1, Knuth's convention, its example citing Volume 4B Table 5 p.291) and A001197 (revision 63; the diagonal Z(n,n)) overlap the table in 88 entries (data limited to antidiagonals n + k <= 14 and n <= 24 respectively); all 88 agree with the computation. A400558 (revision 14, the maximum convention) carries the same 78 values minus one. Pinned in `data/oeis-pin.tsv` with their data fields as fetched 2026-12-08. None of them reaches m = 13, n = 22.

**Draft-internal symmetry.** Wherever both Z(m,n) and Z(n,m) are printed (m, n <= 16) they agree.

**What this does and does not establish.** The computation fixes the mathematical value of all 390 entries; it says nothing about which printing of Volume 4B carries which value (the printed v4b table is not freely available, and the errata file does not say which printings are corrected). Nothing in the inventory is changed. No new discrepancy, so nothing for needs_louis. The text's statement that the values were found without computer assistance, and its attributions to Guy (1968) and Nowakowski (1978), were not checked.

**Budget.** About 1 h 40 min wall on 4 cores, within the frozen 2 hours. The one stalled search (M2 on 16 x 23 at 85) cost 10 minutes plus a further abandoned 12 minutes before annealing replaced it.
