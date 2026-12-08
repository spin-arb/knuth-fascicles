# concepts-satisfiability

> Investigation research/inventory/concepts-satisfiability/ of the knuth-fascicles inventory: 4 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/research/inventory/concepts-satisfiability/

Investigation `research/inventory/concepts-satisfiability/`.

# concepts-satisfiability

- **Record**: [`research/inventory/concepts-satisfiability/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/concepts-satisfiability/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/concepts-satisfiability/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability/LOG.md)
- **Data files**: 0

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/concepts-satisfiability/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 6a pp.27-77 define eight solvers forming one design line: A (eager occurrence lists, pure literals), B (watched literals, nothing to undo), D (B plus a cyclic scan for units), L (BIMP/TIMP tables and degrees of truth) with lookahead X and double lookahead Y, Cook's 1972 Method I, and C (MiniSAT-style CDCL with purging and flushing). | [`inventory/concepts/algorithm-7-2-2-2{a`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2{a),b,d,l,x,y,i,c}.toml — Assumes: pages are the 2015 alpha-test draft's |
| [2](#finding-2) | observation | The draft's measurements make the trade-offs concrete: on waerden(3,10;97) A/B/D take 150.9/6.2/1430.4 gigamems, L with full lookahead 772 megamems, C about 272 megamems; on fsnark(99) C wins by 24 orders of magnitude over A, B, D and L. | pf6a pp.35, 39, 69 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-128/sources/#src-fasc6a-ps-gz)) — Assumes: figures are Knuth's own runs as printed |
| [3](#finding-3) | observation | Five proved results are condensed with statements and proof ideas: Theorem C (2SAT threshold 1, snares and snakes, first and second moment), Theorem R (2^(m-1)-1 lower bound for refutation trees of the no-maximal-element clauses, against Stalmarck's O(m^3) dag), Lemma B (Ben-Sasson-Wigderson size-width), Theorem B (restricted pigeonhole width m/6000), Theorem G (learned clauses are a RUP certificate). | [`inventory/concepts/theorem-7-2-2-2{c`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2{c),r,b,g}.toml, lemma-7-2-2-2b.toml — Assumes: formulas read from page images where the text layer lost relation signs |
| [4](#finding-4) | operation | Reading Knuth's PostScript drafts for formulas: the Poppler text layer of the glyph-repaired file keeps letters and digits but drops relation, arrow and overbar glyphs; render the page with pdftoppm -r 140 and read the formula from the image before recording any inequality or direction. | [`research/inventory/concepts-satisfiability/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability/LOG.md) attempt 1 — Assumes: applies to the dvips bitmap-font drafts pinned in sources/registry.tsv |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/accuracy_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability/tools/accuracy_check.py)
- [`tools/sat_data.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability/tools/sat_data.py)
- [`tools/write_sat.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability/tools/write_sat.py)
