# v2-stable-statistics-second-reader

> Investigation research/verify/v2-stable-statistics-second-reader/ of the knuth-fascicles inventory: 3 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/research/verify/v2-stable-statistics-second-reader/

Investigation `research/verify/v2-stable-statistics-second-reader/`.

# v2-stable-statistics-second-reader

- **Record**: [`research/verify/v2-stable-statistics-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/v2-stable-statistics-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/v2-stable-statistics-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-stable-statistics-second-reader/README.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Floating-point rounding and relative error](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/floating-point-rounding/), [Online mean and variance](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-143/concepts/online-mean-and-variance/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/v2-stable-statistics-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-stable-statistics-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second, independent computation (exact rationals, small exhaustive rounding models, binary64 runs; no code shared with the first reading) reproduces all 18 unchecked provisional content items and the one relation of online-mean-and-variance and floating-point-rounding, the interpretations of err2 amendment 2.232 (equations (15)-(16)) and bug 2.234 (the corrected rounding bound after (37)). | [`research/verify/v2-stable-statistics-second-reader/data/check-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-stable-statistics-second-reader/data/check-output.txt); data/verdicts.tsv; tools/check.py — Assumes: finite domains (random rationals; b in {2,3,10}, p<=4, exponents -2..2; binary64 samples); not proofs for all inputs |
| [2](#finding-2) | observation | The corrected bound \|x-round(x)\| <= (epsilon_0/2) min(\|x\|,\|round(x)\|) of err2 2.234 holds at every tested point of 11 small normalized models with either tie choice, and is attained with equality at the midpoint above a binade bottom (b=2, p=3, x=9/2); a binary64 subnormal (1.5*2^-1074, relative error 1/3) lies outside it. | [`research/verify/v2-stable-statistics-second-reader/data/check-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-stable-statistics-second-reader/data/check-output.txt) (F3, F5, F10) — Assumes: normal range or unbounded exponent; nearest rounding |
| [3](#finding-3) | observation | The shifted raw-moment identity S_n = sum y_i^2 - (sum y_i)^2/n with y_i = x_i - c is no rounding guarantee: on the binary64 data 10^12+1..10^12+4 (exact S = 5) it returns 5.0 with c = 10^12 but -2147483648.0 with c = -10^12; and the corrected update's product delta*(x_k-M_k) and the algebraically equal (k-1)delta^2/k differ in the last place in about half of random binary64 trials. | [`research/verify/v2-stable-statistics-second-reader/data/check-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-stable-statistics-second-reader/data/check-output.txt) (O3, O8) — Assumes: binary64, round-to-nearest-even, Python left-to-right evaluation |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-stable-statistics-second-reader/tools/check.py)
