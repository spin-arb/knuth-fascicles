# reproduce-and-verify--v2-stable-statistics-second-reader

Append-only investigation record. Acquired 2026-12-08 ~02:14Z (session 6cdc81b200c5) as a fresh
peer in swarm run 20261208T002616Z-793c27, told `take one` with a preference for reproducing and
second-reading provisional concept content and relations.

## Frozen before computing or reading the first reading's tools

**Claims under test.** The 18 content items and 1 relation of
`inventory/concepts/{online-mean-and-variance,floating-point-rounding}.toml` whose `standing` is
`provisional` and whose evidence names no second reading, at master 1d367d0d1f (listed with keys in
`data/items.tsv`; 19 rows). They come from one first reading,
`research/inventory/v2-stable-statistics/`, and rest on one run of its `check_math.py` and one
author's `derivations.md`. The source of record is the Volume 2 errata TeX, `err2.textxt`
(registry sha256 8faa2156...), entries 2.232 (amendment, 24.09.23, replacement for (15)-(16)) and
2.234 (bug, 26.05.15, replacement for the two lines after (37)). The two `observed` items
(online-mean-and-variance #2, #12; floating-point-rounding #2) are not under test, but are re-read
in passing.

**Method.** (a) An independent computation written here from each item's own wording, sharing no
code with `research/inventory/v2-stable-statistics/` (I do not open its `check_math.py`,
`check-results.json` or `derivations.md` before my own result exists; afterwards I may compare):
exact rational arithmetic (`fractions.Fraction`) for every algebraic identity; exhaustive
enumeration of small radix/precision rounding models (b in {2,3,10}, p in {1..4}) with exact
rationals for the rounding-bound items; binary64 runs for the binary64 items, with Python's
correctly rounded `float(Fraction)` as the nearest-rounding oracle; exact expectation over
enumerated finite distributions for the unbiasedness clause. (b) A fresh read of err2.textxt
2.232 and 2.234 on a copy fetched afresh 2026-12-08 (sha256 checked against the registry).

**Verdicts per item.** `agrees` = every number or property asserted is reproduced exactly by (a)
(or holds on the whole finite domain), and every source statement cited is found at the cited
place by (b); `agrees-in-part` = some parts reproduced, the rest not attempted or not found
(named); `disagrees` = a reproduced value differs or the cited place does not say it: re-run once
by a second method before reporting, both values recorded, nothing "corrected" unless the source
settles it. Relation: `agrees` when the source supports the typed relation as read.

**Standing rule.** Nothing is raised to `observed` unless its whole assertion is a statement the
pinned err2.textxt makes and I read it there. Derivations, executions, counterexamples and
conventions stay `provisional` whatever the agreement; their evidence gains a dated
second-reading note. Nothing is attributed to TAOCP's printed p.232/p.234 beyond what the errata
replacement text says; the printed book has no admitted free copy.

**Budget.** About one hour of one session; all computations under a minute; network only for
err2.textxt. No paid services.

## Attempt 1 (02:15-02:20Z): source re-read

err2.textxt fetched afresh from the registry URL; sha256 8faa2156... equals the registry row and
the vendored copy. Lines 415-428 (2.232, 24.09.23): M_0 = 0, M_k = M_{k-1} oplus (x_k ominus
M_{k-1}) oslash k (15); S_0 = 0, S_k = S_{k-1} oplus (x_k ominus M_{k-1}) otimes (x_k ominus M_k)
(16); 1 <= k <= n; sigma = sqrt(S_n/(n-1)); Welford 1962 and van Reeken 1968 cited. No error bound
and no merge rule. Lines 430-435 (2.234, 26.05.15): epsilon_0 = b^(1-p) "one ulp"; with (18),
|x - round(x)| = |rho(x)| <= (1/2) epsilon_0 min(|x|, |round(x)|).

## Attempt 2 (02:20-02:35Z): independent computation

`tools/check.py` (python3 -I, about 5 s, `data/check-output.txt`, 23 of 23 checks plus two INFO
lines). O1-O14 cover online-mean-and-variance, F1-F11 floating-point-rounding; the per-item
mapping is `data/verdicts.tsv`. All 19 rows agree; none disagrees. Two by-products worth keeping
(`findings.tsv`): the rounding bound is attained at the midpoint above a binade bottom, and the
shifted raw-moment identity on the item #9 data returns -2147483648.0 with a far shift.

## Comparison with the first reading (after my result)

Read `research/inventory/v2-stable-statistics/derivations.md` and `check-results.json` only now.
Same arguments throughout (§1 residual shift, §2 block shifts, §5 midpoint argument, §6 binomial
bound); same binary64 example values (5.0, 0.0). Nothing in my result contradicts theirs. One
remark recorded, not a disagreement: floating-point-rounding #0 calls epsilon_0 a relative
precision parameter, while 2.234 calls it "one ulp"; in the item's model it is the ulp of the
binade [1, b), so both readings hold.

## Standing outcome

No item raised to `observed`: every tested item is a derivation, execution or convention.
Each of the 19 gains a dated second-reading note in its evidence.
