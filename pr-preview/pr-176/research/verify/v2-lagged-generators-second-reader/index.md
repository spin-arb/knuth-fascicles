# v2-lagged-generators-second-reader

> Investigation research/verify/v2-lagged-generators-second-reader/ of the knuth-fascicles inventory: 2 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/verify/v2-lagged-generators-second-reader/

Investigation `research/verify/v2-lagged-generators-second-reader/`.

# v2-lagged-generators-second-reader

- **Record**: [`research/verify/v2-lagged-generators-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/v2-lagged-generators-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/v2-lagged-generators-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-lagged-generators-second-reader/README.md)
- **Data files**: 7

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Buffered ran_array and ranf_array generators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/ran-array-generator/), [Initialization and separation of lagged-generator streams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/lagged-generator-stream-separation/), [Subtractive lagged Fibonacci generator (lags 100 and 37)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/subtractive-lagged-fibonacci-generator/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/v2-lagged-generators-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-lagged-generators-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second, independent model of Knuth's 2002 ran_array/ranf_array (Python, fractional values as exact integers in units of 2^-52) reproduces the pinned TestU01 copy's post-seeding state and first 1000 scalars bit for bit for 7 seeds, and the 310952 batching check values 995235265 and 0.36410514377569680455 (= 1639783789831909/2^52 rounded), which Knuth's own current rng.c and rng-double.c also print; all 23 provisional v2:3.6 content items agree. | [`research/verify/v2-lagged-generators-second-reader/data/check-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-lagged-generators-second-reader/data/check-output.txt); data/oracle_int.txt; data/rng_main.txt; data/rng_double_main.txt — Assumes: uknuth.c sha256 f0d76a4b...; rng.c ea8943f0... and rng-double.c e8bc0a86... fetched 2026-12-08, not registry pins |
| [2](#finding-2) | observation | Own reconstruction, low bit plane only: ran_start's preparation buffer has parity vector z^e mod (z^100 + z^37 + 1) over GF(2), with e = 2^69 (2^L + bitrev_L(seed)), L the seed's bit length; checked on 51 seeds by independent GF(2) exponentiation. 2^L + bitrev_L(seed) is odd and distinct for seeds below 2^12, so distinct seeds' exponents differ by a nonzero multiple of 2^70. | [`research/verify/v2-lagged-generators-second-reader/data/check-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-lagged-generators-second-reader/data/check-output.txt) (ext rows); tools/check.py — Assumes: our derivation; says nothing about stream positions or the other 29 bits, and is not Knuth's TT = 70 theorem |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-lagged-generators-second-reader/tools/check.py)
- [`tools/harness_flt.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-lagged-generators-second-reader/tools/harness_flt.c)
- [`tools/harness_int.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-lagged-generators-second-reader/tools/harness_int.c)
- [`tools/run_oracles.sh`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/v2-lagged-generators-second-reader/tools/run_oracles.sh)
