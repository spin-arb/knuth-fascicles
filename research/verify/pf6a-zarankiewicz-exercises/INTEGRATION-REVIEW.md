# Integration review, 10 December 2026

Reviewed preserved PR #217 at d9a34cdbd462ab6e00aba93f14f916615462a275.
This addendum supersedes the broad “all sub-claims settled” interpretation in
README.md, findings.tsv and the 9 December delta. Those frozen records, code,
outputs and SHA256SUMS remain unchanged as historical evidence.

## Scope correction: finite equality versus a general bound

Reuse #218, merged on master at 61ed678, and its completed independent reading
in `research/verify/err4f6-1430-second-reader/README.md` (SHA-256
c749c39103193302b7825ee1a5abf9334299f4f3a0e36b1c638021530feb373a).
No repeat source reading or even-m witness run was performed here.

For admissible even m, the certificate proves the general upper bound
Z(m,n) <= 3n + floor(1-m/14). It independently establishes equality only for
m = 4, 6, 10, 12, 16. At m=16,n=40 the witness has **118 ones**, while
**Z=119** is the first forced-quad threshold. General equality is a source
assertion attributed to Horsley; this certificate supplies no general lower
construction. The source amendment changes attribution, not the formula.
This is a limitation of the evidence, not a counterexample to the equality.

The same finite/general discipline applies to the odd-m portion: this code
checks STS witnesses for m=3,7,9,13,15 and gives the pair-counting upper bound.
General equality would additionally invoke or prove the existence theorem for
Steiner triple systems at every admissible odd m; these five constructors alone
do not prove that theorem. No new general construction is claimed here.

## Independent review and reproduction

All 19 hashes in the original SHA256SUMS passed. Ran the preserved
`ex447_verify.py`, `ex449_verify.py`, `ex450_451_verify.py` and `ex497_verify.py`
in a temporary copy so their output writers could not alter frozen evidence.
Every resulting JSON matched its archived counterpart exactly as parsed JSON.
Logs are in `review-2026-12-10/`.

Reviewed the enumeration invariants: Ex447 records column co-occurrence and
forbids distance-one/two pairs to exclude 4/6-cycles; its canonical first two
rows leave the remaining equal-weight row ordering free. Ex449's independent
checker assigns the symmetric upper triangle with exact row/column lex and
pair-intersection constraints; the convexity pruning minimizes remaining
column-pair demand. Ex450 enumerates the four heavy lines and all six-triple
completions; its degree restriction follows the recorded no-heavy/no-light
line argument. Ex451 branches over every coloring of a selected remaining row,
using only pair budgets and repeated-pair exclusions. Ex497's tie mask retains
exactly the adjacent rows whose order remains undecided; the last column mask
suffices to enforce column order. Its Burnside exponent is the sum of gcds of
row and column permutation-cycle lengths.

The default Ex449 JSON omits the reported n=15 independent second search.
Compiled `ex449_sym_crosscheck.c` with `gcc -O3 -Wall -Wextra` and ran
`15 61 5` separately: **0 solutions, 147257678 nodes**, matching the historical
report. The n=16,k=5 primary search counts 18 solutions and archives one
explicit witness; the independent direct checks validate that witness. Thus
existence, not a file containing 18 matrices, is what refutes impossibility.

Independently checked only the five odd-m STS constructors using column bit
masks and pairwise intersection <= 1, without the original checker or main:
(m,n,ones) = (3,1,3), (7,7,21), (9,12,36), (13,26,78), (15,35,105).

No new source work, inventory change, or claim about printed v4f6/v4b is made.
The four draft discrepancies retain their original located source evidence;
this review reproduces their mathematical checks, not a fresh source reading.
The BDD node count remains unverified. Review fits the original remaining
90-minute cumulative budget (original about 35 minutes; this review under
20 minutes). Local frontier and inventory validation passed before amendment;
exact amended-head gates are required before merge.
