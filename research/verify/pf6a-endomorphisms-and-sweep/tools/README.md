# Tools for `reproduce-and-verify--pf6a-endomorphisms-and-sweep`

All scripts and C code are completely self-contained and require **no external SAT solver**.

## Reproducing every table and verdict

From the repository root:

```bash
# 1. Endomorphism counting formulas (p. 108) and Exercises/Answers 455-457 + errata
python3 research/verify/pf6a-endomorphisms-and-sweep/tools/verify_endomorphisms.py

# 2. p. 108 10x10 sweep(X) matrix, Stanley RSK, tau_1/tau_2/tau_3, and Answers 460-462
python3 research/verify/pf6a-endomorphisms-and-sweep/tools/verify_sweep.py

# 3. Independent C cross-check (0 shared code): Ex 455-456, p. 108 10x10 matrix,
#    and exhaustive sweep/RSK/tau/Ans 462-464 checks across 2,237,642 binary matrices
gcc -O3 -Wall -Wextra -Werror \
  research/verify/pf6a-endomorphisms-and-sweep/tools/independent_check.c \
  -o /tmp/independent_check
/tmp/independent_check research/verify/pf6a-endomorphisms-and-sweep/data/sweep-exhaustive-c.tsv
```

Outputs are written to `research/verify/pf6a-endomorphisms-and-sweep/data/`:
- `ex455-456.tsv`: exhaustive check of all 4 clauses in Ex 455 across all 405 functions compatible with (187).
- `ex457-n4.tsv`: exact values of $K^K 16^{16-K}$ for $K = 0..16$.
- `ex457-general.tsv`: exact minimizers and exponent deficits $x_n$ for $n = 1..12$.
- `p108-matrix-check.tsv`: independent checks on the p. 108 $10 \times 10$ matrix.
- `ans460-461-encoding-check.tsv`: exhaustive check of corrected vs literal `pf6a` clauses in Answers 460–461.
- `sweep-exhaustive-c.tsv`: exhaustive C verification over 20 matrix shapes (2,237,642 matrices total).
- `verdicts.tsv`: summary table of all 17 verified claims, errata, and draft slips.
