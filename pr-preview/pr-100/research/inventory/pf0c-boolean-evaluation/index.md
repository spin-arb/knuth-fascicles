# pf0c-boolean-evaluation

> Investigation research/inventory/pf0c-boolean-evaluation/ of the knuth-fascicles inventory: 10 recorded findings, 14 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/research/inventory/pf0c-boolean-evaluation/

Investigation `research/inventory/pf0c-boolean-evaluation/`.

# pf0c-boolean-evaluation

- **Record**: [`research/inventory/pf0c-boolean-evaluation/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf0c-boolean-evaluation/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf0c-boolean-evaluation/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [4 x 4-bit S-boxes whose coordinates all have cost 7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/cost-seven-s-box/), [Algorithm L (Find normal lengths)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/algorithm-7-1-2l/), [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/boolean-chain/), [Exact minimum cost via top-down, bottom-up and special chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/top-down-bottom-up-chain-search/), [Footprint heuristic (upper bounds U(f) and footprints phi(f))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/footprint-heuristic/), [Full adder, half adder and sideways addition chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/full-adder/), [Functional (Ashenhurst-Curtis) decomposition](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/functional-decomposition/), [Minimum-memory evaluation Cm(f)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/minimum-memory-computation/), [n-to-2^n binary decoder (all minterms)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/binary-decoder/), [Partial Boolean function (don't-cares)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/partial-boolean-function/), [Theorem L (Shannon-Lupanov: C(n) ~ 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/theorem-7-1-2l/), [Theorem S (almost every Boolean function costs more than 2^n/n)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/theorem-7-1-2s/), [Tic-tac-toe as a Boolean chain](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/concepts/tic-tac-toe-boolean-player/).

Sections: pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/works/pf0c/7.1.2/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf0c-boolean-evaluation/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 0c (revision 8, 30 Jan 2008) prints Section 7.1.2 as pp.0-28 of main text, 16 run-in subsections, exercises 1-88 on pp.29-37, answers pp.38-57, index pp.58-61; printed page = PDF page - 6 after glyph repair. | [`inventory/units/pf0c/7.1.2.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0c/7.1.2.toml); [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc0c-ps-gz) |
| [2](#finding-2) | observation | Table 1 (n = 4 costs, lengths, depths by class and function), Table 3 (don't-care costs, 17 rows) and answer 20's canalizing columns are reproduced entry for entry by an exhaustive canonical chain enumeration independent of the footprint and special-chain method. | [`research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt) — Assumes: canonical-order completeness argument in tools/chains4.c |
| [3](#finding-3) | observation | Algorithm U as read from answer 11 gives U(f) = C(f) for all 65536 four-variable functions, confirming the text's claim that the footprint heuristic is exact for n = 4. | [`research/inventory/pf0c-boolean-evaluation/tools/footprint.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/footprint.c); data/reproduction-run.txt — Assumes: our reading of steps U1-U6 |
| [4](#finding-4) | finding | New: for n = 4, 32 of 222 classes (11456 functions) have no minimum-cost chain of minimum depth; the penalty is exactly one level; minimum depth costs C+1 for 30 classes and C+2 for 06b9 and 07f1; all 12 cost-7 classes attain minimum depth. | [`research/inventory/pf0c-boolean-evaluation/data/cost-depth-n4.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/cost-depth-n4.tsv) — Assumes: SAT models decoded and executed; lower bounds from enumeration |
| [5](#finding-5) | disagreement | Answer 58 prints 9656 classes of 4x4 S-boxes whose four coordinates all have cost 7; exact enumeration gives 890880 normalized coordinate sets and 2338 classes under permutation/complementation of inputs and outputs (Burnside-confirmed). Restricted groups give 37130 and 55680. Cause unknown. | [`research/inventory/pf0c-boolean-evaluation/tools/sbox58.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/sbox58.c); data/reproduction-run.txt; [`inventory/concepts/cost-seven-s-box.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cost-seven-s-box.toml) — Assumes: our reading of the stated equivalence |
| [6](#finding-6) | observation | Answer 46's alpha(11) < 7.6 x 10^7 is what (32) gives (7.57e7); the bound is vacuous at n = 11, not a sign error; alpha(12) and alpha(13) also match. | [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py) |
| [7](#finding-7) | observation | Volume 4A errata replace answer 59's 17-step greedy chain for the cost-7 S-box with a 15-step chain by Runge's hungry search (4a.572, 25.03.24) and change a cost in line 2 of answer 55 from 29 to 28 (4a.571). | sources/knuth/errata/err4a.textxt — Assumes: alignment of 4A answers 55 and 59 with draft answers 55 and 59 by number and content |
| [8](#finding-8) | next | Exercise 58's count: read the printed Fascicle 0 (2008) or Volume 4A answer to see whether 9656 survives and what equivalence it uses; our enumeration tools/sbox58.c can test any stated reading in seconds. | [`inventory/concepts/cost-seven-s-box.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cost-seven-s-box.toml) — Assumes: needs a freely available copy of the printed answer |
| [9](#finding-9) | next | Pre-fascicle 0b (Section 7.1.1, Boolean basics) is pinned and uninventoried; 7.1.2 relies on it (Table 7.1.1-1 operators, Table 7.1.1-5 class counts, normal forms). | [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-100/sources/#src-fasc0b-ps-gz) — Assumes: same glyph repair likely needed |
| [10](#finding-10) | next | Table 2 (n = 5) beyond C <= 5: the canonical enumeration reaches C <= 6 at roughly 200x the cost; class counts need 5-variable NPN canonical forms; answer 18's minimum-memory tally for n = 5 is a natural target for the backward principle with 2^31-entry tables. | [`research/inventory/pf0c-boolean-evaluation/tools/chains5.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains5.c) — Assumes: memory about 2 GB per byte table |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/accuracy_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/accuracy_check.py)
- [`tools/analyse_n4.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/analyse_n4.py)
- [`tools/build_unit.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/build_unit.py)
- [`tools/chains4.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains4.c)
- [`tools/chains5.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/chains5.c)
- [`tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)
- [`tools/cost_depth.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/cost_depth.py)
- [`tools/footprint.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/footprint.c)
- [`tools/mixed_n4.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/mixed_n4.py)
- [`tools/run_all.sh`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/run_all.sh)
- [`tools/sat_depth.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/sat_depth.py)
- [`tools/sbox58.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/sbox58.c)
- [`tools/table3.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/table3.c)
- [`tools/write_concepts.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/write_concepts.py)
