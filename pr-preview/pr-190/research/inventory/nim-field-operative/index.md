# nim-field-operative

> Investigation research/inventory/nim-field-operative/ of the knuth-fascicles inventory: 4 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/research/inventory/nim-field-operative/

Investigation `research/inventory/nim-field-operative/`.

# nim-field-operative

- **Record**: [`research/inventory/nim-field-operative/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/nim-field-operative/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/nim-field-operative/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Nim (game)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/nim/), [Nim multiplication (Conway's field)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/concepts/nim-multiplication/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/nim-field-operative/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | The Conway-field records gave the definition and field claim but no way to compute: the operative machinery (F (x) F = 3F/2, the Q_n matrix recursion, seven one-instruction MXOR multipliers, Lenstra's halving division and product criterion, second-order nim) sits entirely in answers 10-13, not in the section text. | [`research/inventory/nim-field-operative/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/LOG.md) attempts 1-2; [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-190/sources/#src-fasc1a-ps-gz) pp.52, 71-73 — Assumes: readback by one implementer |
| [2](#finding-2) | obstruction | The printed Q_n recursion does not state whether the matrices act on row or column vectors and its only worked instance (Q_1) is symmetric; only the row-vector reading (MXOR layout) yields x (x) 2^n, fixed by execution. | [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py); data/readback-run.txt — Assumes: pdf renders at 150 dpi |
| [3](#finding-3) | operation | All printed nim data execute: six small products, Q_1-Q_3, q_1-q_7 (byte i of q_j = 2^i (x) 2^j, derived), Lenstra's division and criterion, exercise 13's unique winning move; 50 checks, 0 failures. | [`research/inventory/nim-field-operative/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/data/readback-run.txt) — Assumes: finite exhaustive ranges plus random 64-bit samples |
| [4](#finding-4) | conjecture | Second-order nim's losing positions with piles below F = 2^(2^r) form a linear [k, k-2, 3] MDS code over GF(F) for k - 2 < F; minimum distance 3 is the statement that no move joins two losing positions. Verified for (k,F) = (4,16), (5,16), (5,4); literature status unknown. | [`inventory/concepts/nim.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/nim.toml); [`research/inventory/nim-field-operative/tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py) — Assumes: interpretation (ours), not in pf1a |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/nimfield.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/nim-field-operative/tools/nimfield.py)
