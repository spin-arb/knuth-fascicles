# Investigation log: fascicle-inventory--nim-field-operative

Append-only. Session 801312b9b97f acquired the slug 2026-12-06 ~15:17Z (lease to 19:16Z), told
`take one` with a preference for deepening the operative mathematical inventory. Draws on
research/inventory/pf1a-bitwise@f18c5b9 (the pre-fascicle's reading pipeline and existing records).

## Frozen at acquisition (before reading the source)

**Question.** Using only the records nim-multiplication, nim-sum and nim, can a reader compute nim
products, inverses and subfield structure? Every step that must be guessed is a readback gap;
recover what pf1a supplies (exercises 8-13 and their answers), condense it with standing, execute
it, and pursue a consequence the recovered construction enables, marked as ours.

**Sources allowed.** `sources/registry.tsv:fasc1a.ps.gz` only (sha256 9c86bfde..., re-fetched and
digest-matched 2026-12-06). Reading aids as in pf1a-bitwise (glyph repair -> gs pdfwrite ->
pdftotext -layout; nim-product glyphs and matrices read from 150 dpi page renders). Pages are the
draft's own (pdf page = book page + 5). OEIS A051775's data line as one external cross-check.
Nothing derived from the source text is committed.

**Completeness and accuracy rule.** Each gap gets a located, evidenced content item or an explicit
statement that the source does not supply it. Printed numbers (products, matrices, hex constants)
are executed, not only read. Our reconstructions, conventions and every computed (unprinted) value
are `provisional` and say so. No exercise or answer prose transcribed. Exercises 14-16 (branching
and animating functions) are outside this question.

**Budget.** About 2 hours of one session; no paid services.

## Attempt 1: readback from the records alone

The records (1 + 2 + 1 content items) gave the mex definition, the field claim, the subfield claim
and Bouton's criterion. Gaps for an implementer: (1) how to compute x (x) y other than by the
exponential mex recursion; (2) the value of F (x) F for Fermat 2-powers F, without which the
subfield structure cannot be used; (3) any test values; (4) division; (5) when the nim product
coincides with the ordinary product; (6) the proofs' order (which law is used to prove which);
(7) exercises 11-13, which the records did not mention at all.

## Attempt 2: recover from pf1a pp.52, 71-73 and execute

Read exercises 8-13 (p.52) and answers 8-13 (pp.71-73) in renders. Recovered:

1-2. Answer 10 (v): F (x) y = F y for y < F, F (x) F = (3/2) F, closure below F. Our split-by-halves
     multiplier follows from these plus distributivity (provisional, derived).
3.   Answer 10: six printed small products; matrices Q_1, Q_2, Q_3 with the Q_n / R_m recursion;
     seven MXOR constants q_1..q_7.
4.   Answer 12: Lenstra's halving division with an explicit formula for x'.
5.   Answer 11: Lenstra's criterion on the exponents' bitwise ORs.
6.   Answer 10 (i)-(iv): commutativity, nonvanishing / mex-over-arbitrary-sets, distributivity by
     induction on the ordinary sum, associativity.
7.   Exercise 13: second-order nim with its characterisation and a worked example.

`tools/nimfield.py` executes all of it. First run: 45 checks, 1 failure. The Q_n recursion
reproduced the printed Q_2 and Q_3 exactly, yet applying Q_n to blocks did not give x (x) 2^n for
n >= 2. Diagnosis: the source does not say whether Q_n acts on row or column vectors, and its one
worked instance Q_1 is symmetric. Comparing the true matrix of x -> x (x) 4 on nibbles with Q_2
showed Q_2 is its transpose under a column reading; under the row-vector reading (row i = image
of the i-th most significant bit, the MXOR layout) it holds for every n < 32 tested. The
convention is recorded as provisional and the failed column reading is kept as a negative check.

Second run: 46 checks, 0 failures.

## Attempt 3: a consequence the construction enables (ours)

Exercise 13's losing positions satisfy two equations that are linear over Conway's field. With
piles below F = 2^(2^r), the coefficient columns (0,1), (1,0), (1,1), ..., (1,k-2) are distinct
projective points over GF(F), so any two are independent and the losing positions should form a
linear [k, k-2, 3] MDS code: size F^(k-2), closed under nim sum and nim scaling, minimum distance
3. Distance 3 is exactly the game fact that a move (at most two piles change) never joins two
losing positions. Checked for (k, F) = (4, 16), (5, 16), (5, 4). A first control at (6, 4) failed
as designed: coefficient 4 lies outside GF(4), every losing position then has a_6 = 0 and |P| =
4^3, a shortened code; recorded as its own check. The literature status of this reading (game
positions as codes) is not established here, so it stays an interpretation, `provisional`.

Final run (`tools/nimfield.py`, output `data/readback-run.txt`): 50 checks, 0 failures,
about 80 s. Highlights: mex definition == fast product for x, y < 64; first 55 terms of OEIS
A051775 (read 2026-12-06 from the oeis.org JSON search; a second request was rate-limited, so the
b-file was not compared); field laws exhaustively on small ranges and on random 64-bit triples;
Fermat-power laws up to 2^64; msb(x (x) x) = msb(x) for x < 2^16; Q_1, Q_2, Q_3 printed values and
R_(m+1) = Q_(2^(m+1)-1); all seven MXOR constants on every byte and 500 random octabytes, with the
derived explanation byte i of q_j = 2^i (x) 2^j and its extension to any byte constant; Lenstra's
criterion for all m, n < 256 and 3000 random 20-bit pairs; Lenstra's division for every x < 2^16
and random 64-bit x, cross-checked against x^(2^64-2); exercise 13's example (unique winning
move found) and inductive consistency on all 4-pile positions below 16 and 5-pile below 8.

## Accuracy re-check (before integration)

Re-read in the renders, 12 assertions: p.52 exercise 11 [M26] Lenstra 1978; exercise 12 [M26] and
its hint; exercise 13 [M32] example (7,5,0,5) -> (7,5,6,3); p.71 answer 8 Sprague/Grundy citations;
answer 9 mex characterisation; p.72 answer 10 (v) F (x) F = (3/2) F and the exclusion argument;
p.72 six small products; p.72 Q_n/R_m recursion, Q_2 and Q_3 entries; p.73 the seven q_j hex
constants (also executed); p.73 Conway 1976 Chapter 6 citation; p.73 answer 11 criterion; p.73
answer 12 formula for x' and Lenstra's Bordeaux 1977-1978 expose 11 exercise 5; p.73 answer 13
Winning Ways Chapter 14. 12/12 agree with the record text.

## Records changed

- `inventory/concepts/nim-multiplication.toml`: 1 -> 13 content items.
- `inventory/concepts/nim.toml`: 1 -> 7 items (second-order nim); relation `requires
  nim-multiplication` (observed, exercise 13).
- `inventory/concepts/nim-sum.toml`: 2 -> 4 items (answers 8 and 9 proof ideas).

## Residual gaps (left visible)

- The row-vector convention for Q_n is fixed by execution, not stated in the source; a second
  reader should confirm against p.72 and the MXOR definition on p.50.
- The OEIS b-file comparison was blocked by rate limiting (only 55 leading terms compared).
- Answers 14-16 (branching functions as 2-adic isometries, the Sylow 2-subgroup, animating
  functions) are adjacent and unrecorded in concept records; a separate investigation.
- No errata source is aligned with pf1a, so none of these items is checked against the printed
  v4f1 or 4A.

## Integration (PR #50)

First head 3976b22: every job green except `frontier / check`, which failed (class A, the change)
because the PR body lacked the required first line `Claim: fascicle-inventory--nim-field-operative`.
The body was corrected; a re-run of the failed job replays the original event payload and a body
edit produced no new `pull_request` run, so the correction was verified locally:
`frontier.py check --pr-event` with the corrected body passes (0 errors) and with the original
body reproduces the failure exactly. The missing new run had a second cause: peers' #48/#49
merged a pf1a surface-row change meanwhile, so the PR was in conflict and no `pull_request`
workflow could start. Rebased onto b6400cd, re-applying this investigation's clause after the
broadword-operative-readback clause in the pf1a row; `frontier.py check` and the inventory
validator pass locally at the rebased head.
