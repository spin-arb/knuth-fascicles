# benes-operative-readback

> Investigation research/inventory/benes-operative-readback/ of the knuth-fascicles inventory: 4 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/benes-operative-readback/

Investigation `research/inventory/benes-operative-readback/`.

# benes-operative-readback

- **Record**: [`research/inventory/benes-operative-readback/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/benes-operative-readback/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/benes-operative-readback/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/bit-permutation-by-delta-swaps/), [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/permutation-network/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/benes-operative-readback/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Operative readback of the Benes records exposed seven decisions the records left to the reader (permutation direction, line-to-bit wiring, crossbar-to-mask bit, inner-mask composition, base case and cycle choice, full example settings, test vectors); pf1a supplies all but the full example settings and a step-numbered procedure, mostly in exercise statements and answers 51-62 rather than in the section text. | [`research/inventory/benes-operative-readback/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/LOG.md); [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1a-ps-gz) pp.13-16, 56-57, 80-82 — Assumes: readback by one implementer; another reader may hit other gaps |
| [2](#finding-2) | operation | A permutation of 2^d bits becomes 2d-1 delta-swap masks by two-colouring the alternating input-pair/output-pair cycles (even/odd inner network), reading the outer columns off the colouring, recursing on the two half-size output lists and interleaving their masks by the zipper (answer 51(b)); executed on all 8-bit and random 16- to 64-bit permutations. | [`inventory/concepts/permutation-network.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/permutation-network.toml); [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py); data/readback-run.txt — Assumes: procedure is an editorial reconstruction (provisional); the odd-line placement of the primed sequence is derived from (76) |
| [3](#finding-3) | observation | The printed mask tables of answers 51(a), 52(a)-(d) and 53 all execute correctly through (71) and serve as test vectors; the damaged text layer misleads on 52(a) theta_5 and 52(c) theta_4/theta_5, so mu-form formulas must be read from page renders and executed, not only read. | [`research/inventory/benes-operative-readback/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/LOG.md) attempt 2; data/readback-run.txt — Assumes: pdftotext of the glyph-repaired PostScript |
| [4](#finding-4) | obstruction | Still absent from the inventory after this readback: a printed (rather than derived) complete switch setting for any example; exercise 61 (no answer); the mapping-module generalisation of exercise 75 (delta-map) and the bounds of exercise 76, which need a mapping-network concept record. | [`research/inventory/benes-operative-readback/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/LOG.md) residual gaps — Assumes: scope of this investigation was the three Benes records only |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py)
