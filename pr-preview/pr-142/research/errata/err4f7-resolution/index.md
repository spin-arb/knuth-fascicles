# err4f7-resolution: every entry of Knuth's Volume 4 Fascicle 7 errata, resolved

> Investigation research/errata/err4f7-resolution/ of the knuth-fascicles inventory: 6 recorded findings, 5 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/research/errata/err4f7-resolution/

Investigation `research/errata/err4f7-resolution/`.

# err4f7-resolution: every entry of Knuth's Volume 4 Fascicle 7 errata, resolved

- **Record**: [`research/errata/err4f7-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f7-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f7-resolution/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/README.md)
- **Data files**: 3

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/works/v4f7/7.2.2.3/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f7-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err4f7.textxt has 341 entry heads: 4 worked examples on page 0.666 and 337 errata (203 bugs, 112 amendments, 22 improvements, 0 plans); all 337 are resolved in inventory/errata/err4f7.textxt/. | sources/knuth/errata/err4f7.textxt; [`research/errata/err4f7-resolution/tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/tools/entries.py); tools/reparse_check.py (0 mismatches) |
| [2](#finding-2) | observation | Printed v4f7 (2025) has the same pagination as the pf7a alpha draft (5 Dec 2024): 215 of 216 exercise/answer heads and all equation, Theorem R, Lemma M and Algorithm M heads land on the pf7a page of the named item. | [`research/errata/err4f7-resolution/data/workbench.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/data/workbench.tsv); [`inventory/units/pf7a/7.2.2.3.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf7a/7.2.2.3.exercises.tsv); [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-142/sources/#src-fasc7a-ps-gz) — Assumes: assumes the pf7a text extraction is faithful |
| [3](#finding-3) | observation | Head 234 of err4f7.textxt prints a three-digit year '(226.09.13)' and shares a physical line with head 235; a parser that closes heads by a two-digit date pattern merges them (338 instead of 341 heads in total). | sources/knuth/errata/err4f7.textxt (the line containing '4f7.210 in answer 241'); [`research/errata/err4f7-resolution/tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/tools/entries.py) — Assumes: the intended date is read as 26.09.13 |
| [4](#finding-4) | observation | v4f7 adds a back-matter section 'Breaking News' (pages 283-289, contents entry on p.xiii) holding supplementary answers keyed to exercises 81, 106, 155, 173, 211, 227, 231, 278, 280, 296, 306, 417, 487 and 488; it is absent from pf7a. | [`inventory/errata/err4f7.textxt/p262-289.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f7.textxt/p262-289.tsv) |
| [5](#finding-5) | counterexample | The integrated err4f4 rows give work = 'v4f2' (a constant in research/errata/err4f4-resolution/tools/build_rows.py) for every row, although the file and heads are 4f4; the validator accepts any work id, so it did not catch this. Found independently and repaired on master by errata-resolution--err4f4-work-column (#73) while this PR was open. | [`inventory/errata/err4f4.textxt/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f4.textxt/*.tsv) column work; [`research/errata/err4f4-resolution/tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-resolution/tools/build_rows.py) ("work": "v4f2") |
| [6](#finding-6) | open-question | Candidate concepts with no record: fillomino (13 rows), graceful-labeling (4), compact-maltsev-stub (3), whitty-number (1); 7.2.2.3 has no concept layer yet. | [`research/errata/err4f7-resolution/data/annotations.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/data/annotations.tsv) (unrecorded_targets) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/tools/entries.py)
- [`tools/fix_glyph_names.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/tools/fix_glyph_names.py)
- [`tools/reparse_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/tools/reparse_check.py)
- [`tools/workbench.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f7-resolution/tools/workbench.py)
