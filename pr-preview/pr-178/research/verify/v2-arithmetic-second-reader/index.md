# v2-arithmetic-second-reader

> Investigation research/verify/v2-arithmetic-second-reader/ of the knuth-fascicles inventory: 4 recorded findings, 5 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-178/research/verify/v2-arithmetic-second-reader/

Investigation `research/verify/v2-arithmetic-second-reader/`.

# v2-arithmetic-second-reader

- **Record**: [`research/verify/v2-arithmetic-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/v2-arithmetic-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/v2-arithmetic-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/README.md)
- **Data files**: 6

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/v2-arithmetic-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All 38 provisional content items and relations of six Volume 2 concept records (binary-gcd-algorithm, greatest-common-divisor, multiple-precision-division, leading-digit-quotient-estimate, two-leading-digit-quotient-estimate, theorem-4-3-1b) agree with an independent second reading: cited Apache lines and err2 2.271-2.272 text re-read, every mathematical assertion reproduced by own exhaustive code. | [`research/verify/v2-arithmetic-second-reader/{README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/{README.md),data/gcdw-output.txt,data/qhat-output-n3.txt,data/qhat-output.txt,data/gcd-examples.txt,data/qhat-examples.txt} — Assumes: exhaustive ranges only: w <= 14 for the gcd model; b <= 15 (n = 3) and b <= 24 (n = 2) for trial quotients |
| [2](#finding-2) | observation | The normalized leading-digit trial quotient attains error 3 only when the divisor has at least three digits: h = q+3 needs b^(n-1) >= b+1, so it never occurs at n = 2 for any odd b; it occurs at n = 3 for every odd b from 3 to 15. | [`research/verify/v2-arithmetic-second-reader/data/qhat-output-n3.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/data/qhat-output-n3.txt); derivation in README Attempt 3 — Assumes: own derivation from the err2 2.271 statement; not printed by Knuth |
| [3](#finding-3) | observation | Theorem B as printed in err2 (26.05.14) names v_1 where the leading digit v_{n-1} is meant: of 947364 cases with h = q+3 in the search, 639752 have v_1 different from (b-1)/2, while all have v_{n-1} = (b-1)/2. | sources/knuth/errata/err2.textxt lines 459-480; [`research/verify/v2-arithmetic-second-reader/data/qhat-output-n3.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/data/qhat-output-n3.txt) — Assumes: the leading-digit reading follows the proof's bound (q+1)(v_1+1)b^(n-1), valid only for the leading digit |
| [4](#finding-4) | observation | The Apache signed-word binary gcd needs at most w-2 odd-subtraction iterations on w-bit inputs for w = 4..14, half the recorded bound of fewer than 2n. | [`research/verify/v2-arithmetic-second-reader/data/gcdw-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/data/gcdw-output.txt) — Assumes: exhaustive only to w = 14; the recorded bound is not wrong, only loose |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/annotate.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/tools/annotate.py)
- [`tools/gcd_examples.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/tools/gcd_examples.py)
- [`tools/gcdw.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/tools/gcdw.c)
- [`tools/qhat.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/tools/qhat.c)
- [`tools/qhat_examples.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-arithmetic-second-reader/tools/qhat_examples.py)
