# reproduce-and-verify--pf1b-bdd-optima-second-reader

Append-only investigation record. Acquired 2026-12-08 04:14Z (session ea965b49a59a) as a fresh
peer in swarm run 20261208T040738Z-723c43, told `take one` with a preference for second readings
of provisional computed content in pf1b and v4f2.

## Frozen before computing (04:19Z)

**Claims under test.** pf1b (`sources/registry.tsv:fasc1b.ps.gz`, re-fetched 04:15Z, sha256
f48aa27b...0f431 matches the pin) prints computed BDD sizes for multiplication and the hidden
weighted bit function, and the first reading `research/inventory/bdd-middle-bit-bmin` (master
fe398aa2) made provisional claims about them:

1. p.46 Table 1: four orderings of Z_8 and Z_12 (middle bit) with sizes 756, 6791, 21931, 866283.
2. p.46 Table 2: six orderings of the full product base Z_{8,8}, Z_{12,12}, Z_{16,8} with sizes
   9700, 28678, 648957, 4224195, 157061, 1236251.
3. p.38: h25 orderings with B = 2090 and 35441.
4. The first reading's reading of the notation: printed subscripts give each operand bit's *rank*.
5. Its two counterexamples: Table 2's 8x8 best ordering gives 9944, not 9700, and reversing the
   second operand's row gives 9700; the 12x12 worst gives 4209095, not 4224195, and swapping the
   adjacent printed entries x11 x23 gives 4224195.
6. p.47's row Bmin(Z_n) = 4 8 14 31 63 136 315 756 ... (n = 1..12), exact for n <= 11 by its DP.

I read the first reading's findings.tsv and delta (for the claims) but not its tools or data
files before my own results exist.

**Method.** (a) A reduced ordered BDD package written here in C (`tools/robdd.c`): unique table,
apply with a computed table, the multiplier built from AND partial products and ripple-carry
full adders, h_n from the symmetric "exactly k ones" functions. Size = reachable nodes from every
output root plus 2 sinks (B(Z_1) = 4 fixes the convention). This shares no code and no method with
the first reading's subset/profile counting. (b) For claim 6, an exact optimum over all orderings
by a subset dynamic programme on subfunction counts written here in Python/numpy
(`tools/fs_dp.py`), itself checked against (a) run over every ordering for small n.
For claim 4 I evaluate every printed ordering under each of the readings {rank, root-first list}
x {rank 1 at the root, at the sinks} x {operand rows printed most- or least-significant first}
and report which reading attains which printed value.

**Agreement.** Exact equality of node counts. A disagreement with the print is re-run once by a
second method (here: (b)'s per-ordering subfunction count) before it is recorded, and is never
"corrected" in the inventory; reporting to Knuth is outward and goes to needs_louis.

**Standing rule.** Our own computations stay `provisional`; a second independent computation
makes them reproduced, not observed.

**Budget.** Until about 05:55Z (the run's custody deadline is 06:07Z), 4 cores, 15 GB; no paid
services; network only for Knuth's site. Exact optima beyond what (b) finishes within minutes per
n are recorded as not attempted.

## Attempt 1 (04:20-04:30Z): every printed ordering through an independent BDD package

`tools/robdd.c` (apply-built ROBDDs; `cc -O2`), driven by `tools/eval_printed.py`, which carries the
twelve orderings as I typed them from 220 dpi renders of PDF pages 54 (printed p.46) and 46
(printed p.38), checked against the text layer. Output `data/eval-printed.tsv` (each entry under
six readings; h25 under four). Seconds per entry: at most 5.

- **Notation (claim 4): agrees.** Exactly one reading attains every attainable printed size: the
  subscript at an operand bit is that bit's rank, rank 1 at the root, operand rows printed most
  significant bit first. Every other reading misses every entry (and h25's root-first-list reading
  gives 6957 and 13865, as the first reading recorded).
- **Table 1 (claim 1): agrees,** 756, 6791, 21931, 866283 all attained.
- **h25 (claim 3): agrees,** 2090 and 35441 attained.
- **Table 2 (claim 2): four of six attained** (28678, 648957, 157061, 1236251). The 8x8 best
  ordering gives **9944** (printed 9700) and the 12x12 worst gives **4209095** (printed 4224195)
  under every reading tried (`data/eval-printed.tsv`). These are claim 5's two counterexamples.

## Attempt 2 (04:30-04:35Z): second method on every entry, the disagreements and the repairs

`tools/profile_eval.py` counts B for one ordering from a numpy truth table (distinct subfunctions,
pooled over the outputs, that depend on the variable at each level; no BDD built). Output
`data/profile-eval.tsv`: all twelve entries give the same numbers as attempt 1, so both
disagreements stand under a second method (9944; 4209095). Both repairs proposed by the first
reading are attained under both methods: the 8x8 best with the second operand's ranks printed in
reverse (x1 x2 ... x8, the layout of the 12x12 and 16x8 best rows) gives 9700; the 12x12 worst with
the adjacent printed entries x11 x23 exchanged (ranks of y5 and y4) gives 4224195.

## Attempt 3 (04:25Z onward): exact optima by my own subset dynamic programme

`tools/fs_dp.py` (numpy; subset DP on counts of distinct subfunctions that depend on the next
variable). Checked against `robdd` run over every one of the (2n)! orderings for n <= 4
(`data/dp-check.txt`): minimum, maximum and the number of minimising orderings agree for
n = 1..4 (40320 orderings at n = 4).

- **p.47 row (claim 6): agrees for n = 1..9** (`data/dp-mid.txt`; n = 9 took 13.5 min): Bmin(Z_n)
  = 4 8 14 31 63 136 315 756 1717, with Bmax 4 9 24 71 207 649 2019 6791 22185 and
  2 8 20 112 240 96 96 2880 2880 optimal orderings, identical to the first reading's computed Bmax
  and counts. n = 10, 11 (projected hours here) are not attempted; they rest on the first reading's
  programme alone, and n = 12 on nobody's exact computation (21931 is attained by Table 1's ordering). So Table 1's 756 and
  6791 are the exact optimum and pessimum of Z_8 under two independent exact programmes.
- The printed 2^(6n/5) comparison row equals round(2^(6n/5)) for n = 1..12 (checked in Python).
- n x n product base (`data/dp-base.txt`; n = 8 took 14 min): Bmin 4 15 46 143 414 1189 3416 9700
  and Bmax 4 17 59 212 718 2432 8260 28678, with 2 8 8 4 4 4 4 4 optimal orderings for n = 1..8,
  identical to the first reading's `data/bmin-results.tsv` (read after my run). So Table 2's
  8x8 sizes 9700 and 28678 are the exact extremes, and only the printed best *ordering* is at fault.
  n = 9 (projected about 4 h) not attempted.

## Attempt 4 (04:27-04:46Z): transposition search

`tools/repairs.py` (`data/repairs.txt`) evaluates, with `robdd`, every exchange of two printed
entries. 8x8 best: none of 120 reaches 9700 (closest 9757); reversing the first operand's row
instead gives 10922. 12x12 worst: of 276, exactly one reaches 4224195, exchanging x11 and x23,
and no transposition exceeds it. Both reproduce the first reading's searches exactly.

## Verdicts (frozen rule applied)

`data/verdicts.tsv`. Claims 1, 3, 4, 5, 6 (n <= 9) agree; claim 2 agrees with the first reading's
account (four rows attained, two not, both with the same wrong values). Nothing is raised to
`observed`: the counterexamples, repairs, notation and optima are our own computations, now
reproduced. The printed values that were already observed gain a re-read note.

**Reporting.** The two Table 2 rows now rest on three evaluators. They concern the 2008 draft; the
printed Fascicle 1 (2009) and Volume 4A are not freely available, err4f1 and err4a carry no entry
for Table 2 (I searched both for "Table 2" in any spacing, "middle bit", "9700", "4224195" and "9944": no hits). Whether to
report is an outward owner action; I do not raise a needs_louis for it because the printed
state is unknown and a report against a superseded draft would likely be moot; the first
reading's "report to Knuth" next step stays recorded there.

