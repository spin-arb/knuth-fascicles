# broadword-operative-readback

> Investigation research/inventory/broadword-operative-readback/ of the knuth-fascicles inventory: 6 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/broadword-operative-readback/

Investigation `research/inventory/broadword-operative-readback/`.

# broadword-operative-readback

- **Record**: [`research/inventory/broadword-operative-readback/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/broadword-operative-readback/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/broadword-operative-readback/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/binary-logarithm-function/), [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/fredman-willard-msb/), [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/ruler-function/), [Scattered accumulator arithmetic](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/scattered-accumulator/), [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/sideways-addition/), [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/submask-enumeration/), [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/zero-byte-test/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/broadword-operative-readback/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Readback of nine broadword records exposed six gaps (decode rule and x=0 behaviour of de Bruijn rho; Algorithm B, Algorithm K and answer 107 absent; Fredman-Willard constants absent; (93)/(94) and answer 94 absent; no inverse for (84)/(85); rank/select status unstated); pf1a supplies all but rank/select | LOG.md attempt 1; [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) pp.8-22, 77-89 — Assumes: records as on master f18c5b9 |
| [2](#finding-2) | operation | Every printed broadword algorithm in the neighbourhood ((49)-(53), (56)-(58), (61)-(63), (84)-(86), (90)-(95), Algorithm B, answers 30, 79, 94, 106-110) executes correctly as printed at its stated widths; 66 checks, 0 failures | data/readback-run.txt; tools/broadword.py — Assumes: formulas read from page renders where the text layer drops operators |
| [3](#finding-3) | obstruction | Answer 94 (p.86) general-l characterisation of (90) is false: correct rule t_j != 0 iff x_j < 128 and x_j < l_j + b_j <= x_j + 128; 16384 of 131072 per-byte cases disagree, all with l_j >= 128; counterexample x = 0, l = #c80a; no err4f1/err4a entry | data/readback-run.txt (FINDING lines); [`inventory/concepts/zero-byte-test.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/zero-byte-test.toml) — Assumes: assumes printed v4f1 status unknown; candidate erratum only |
| [4](#finding-4) | operation | Number of 2^d-bit multipliers valid for de Bruijn rho (52) is 2^(2^(d-1)-d+1) (2^27 at 64 bits), split evenly by top window 0^d vs 0^(d-1)1; proof via linearised de Bruijn strings and BEST count | data/readback-run.txt; [`inventory/concepts/ruler-function.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ruler-function.toml) — Assumes: derived, not in the source; checked d = 2..5 |
| [5](#finding-5) | observation | The constant pf1a p.10 calls Martin's agrees with the prefer-one (Martin 1934 greedy) order-6 sequence on 47 leading bits only and is no rotation of the FKM cycle or its complement/reversal | data/readback-run.txt; [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py) — Assumes: what exercise 3.2.2-17 says is unknown |
| [6](#finding-6) | observation | err4f1 amends the attribution of (52)/(53) (4f1 p.10, 2010-05-26) to Luther Woodrum 1967; the draft's Lauter/LPR/Seal credit is superseded in print | sources/knuth/errata/err4f1.textxt — Assumes: draft and printed p.10 assumed to correspond, as the errata locator states |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/broadword.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/tools/broadword.py)
