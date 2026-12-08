# pf1a-broadword-second-reader

> Investigation research/verify/pf1a-broadword-second-reader/ of the knuth-fascicles inventory: 4 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/research/verify/pf1a-broadword-second-reader/

Investigation `research/verify/pf1a-broadword-second-reader/`.

# pf1a-broadword-second-reader

- **Record**: [`research/verify/pf1a-broadword-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/verify/pf1a-broadword-second-reader/)
- **Programme**: `reproduce-and-verify`
- **Log**: [`research/verify/pf1a-broadword-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/README.md)
- **Data files**: 6

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/bit-permutation-by-delta-swaps/), [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/binary-logarithm-function/), [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/bytewise-comparison/), [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/fredman-willard-msb/), [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/nim/), [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/nim-multiplication/), [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/permutation-network/), [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/ruler-function/), [Scattered accumulator arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/scattered-accumulator/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/sideways-addition/), [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/swar/), [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-125/concepts/zero-byte-test/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/verify/pf1a-broadword-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | A second, independent computation reproduces every provisional computed assertion of the pf1a (7.1.3 draft) broadword concept records it attempted: de Bruijn multiplier counts 2^(2^(d-1)-d+1) for d = 2..5, the prefer-one constant #03f79d71b4cb0a89 differing from Martin's printed constant from bit 47, Lynch's test, (62)-(63), Fredman-Willard (95) with answer 106's variant, (86), the SWAR formulas, the Benes routing procedure and the worked masks #11 #00 #02 #13 #05. | [`research/verify/pf1a-broadword-second-reader/data/check_a-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_a-output.txt); data/check_b-output.txt — Assumes: fasc1a.ps.gz sha256 9c86bfde...; formulas typed from renders |
| [2](#finding-2) | observation | Answer 94's general clause (pf1a p.86: for any constant l, (90) gives t_j != 0 iff (x_j..x_0) < (l_j..l_0) and x_j < 128) is false, confirmed by a second independent computation: 1069531136 field mismatches over all two-byte x and L, 16384 of 131072 in the byte model, all with l_j >= 128; exact characterisation x_j < 128 and 0 < L_j - X_j <= 128 * 256^j holds with zero failures. | [`research/verify/pf1a-broadword-second-reader/data/check_b-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_b-output.txt) — Assumes: 2008 draft wording; printed Volume 4A wording unknown (not freely available) |
| [3](#finding-3) | observation | In the byte example L = 129, x = 0 for answer 94, only field 0 is a counterexample: t_0 = 0 while t = #8080808080808000 at 64 bits; the record text saying 't = 0' was corrected to 't_0 = 0'. | [`research/verify/pf1a-broadword-second-reader/data/check_b-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_b-output.txt) |
| [4](#finding-4) | observation | The printed pf1a values re-read on renders and recomputed: decode table (53) from #03f79d71b4ca8b09; Q_1, Q_2, Q_3 = R_2 of answer 10 from its recursion; MXOR constants q_1..q_7 of answer 10 (byte i = 2^i nim-times 2^j); 2(x)2 = 3, 2(x)4 = 8, 4(x)4 = 6, 2(x)8 = 12, 4(x)8 = 11, 8(x)8 = 13; exercise 13's example move (7,5,0,5) -> (7,5,6,3) is the only winning one. | [`research/verify/pf1a-broadword-second-reader/data/check_a-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_a-output.txt); data/check_c-output.txt |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/check_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_a.py)
- [`tools/check_b.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_b.c)
- [`tools/check_c.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_c.py)
