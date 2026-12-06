# errata-resolution--err4f6-resolution: every entry of Knuth's Volume 4 Fascicle 6 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f6.textxt` (errata to Volume 4
Fascicle 6, *Satisfiability*, 2015; Section 7.2.2.2) into `inventory/errata/err4f6.textxt/` rows:
located, classified, linked to existing concept records, summarised in our own words. A first pass
on an errata file at 0% (owner coverage-balance direction, 6 December 2026; launch preference for
the 0% files of Fascicles 5, 6, 7 and Volume 4B).

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
`150809ff...8bfa` (= `sources/registry.tsv:err4f6.textxt`), all pages. Every entry gets exactly one
row except Knuth's four worked examples on page 0.666. Each row is located (unit and item),
classified (kind from the macro; nature from the schema vocabulary), linked (existing concept ids,
or `none`) and summarised without transcribing the change. Allowed evidence: the vendored file;
the free alpha-test draft pf6a (`fasc6a.ps.gz`, digest-checked against the registry, glyph names
repaired with `research/inventory/pf1a-bitwise/tools/repair_glyphs.py`, rendered with Ghostscript
and `pdftotext -layout`); the pf6a unit record and exercise sidecar. Check before integration: an
independent re-parse of every head agrees on kind, page and date; a re-read of 20 rows against the
TeX agrees on location and kind. Budget: one session.

## Result

211 entry heads: ordinals 1-4 are the page-0.666 worked examples, so **207 rows**: 98 bugs (one of
them Knuth's `\bugoverall`, the figure renumbering "throughout", keyed to page 0), 80 amendments,
29 improvements, no plans.

| zone (printed v4f6 pages) | file | rows |
|---|---|---|
| page 0, front matter i-viii, 7.2.2.2 text 1-132 | `pi-132.tsv` | 63 |
| 133-184 (exercises) | `p133-184.tsv` | 36 |
| 185-240 (answers 1-298) | `p185-240.tsv` | 54 |
| 241-293 (answers 299-526, index) | `p241-293.tsv` | 54 |

Units: 197 rows in 7.2.2.2, 7 preface, 2 front matter (title page, contents), 1 index. Natures:
math 46, wording 25, notation 20, exercise/cross-ref/answer/algorithm 17 each, typo 14,
bibliography 11, history 7, new-text 5, table 4, figure 4, new-exercise 2, index 1. 54 rows link a
concept record (Algorithms 7.2.2.2C, D, S, W, X, Y; lookahead, CDCL, exact cover, dancing links,
sudoku, random k-SAT and the threshold, resolution, unit propagation, sparse sets, Theorem
7.2.2.1S ...). Targets with no concept record are named in `data/annotations.tsv`
(`van-der-waerden-numbers`, `peaceable-armies-of-queens`).

**Pagination: the printed fascicle and the draft agree.** Unlike pf4a (offset +3/+30), pf6a's
pages coincide with the printed v4f6's wherever this file can test it: all 125 heads that name an
exercise or answer cite the page on which the draft prints that exercise or answer (or the next
page, for lines in a continuation), and every named text anchor (equations 32, 57, 60, 67, 70, 71,
82, 84, 124, 193; steps X2, X3, X7, Y3, Y7, Y8; Theorem F; Table 3; Figs. 39 and 48; problem D5)
is on the cited draft page. Exercise ratings that entries change (24, 150, 215, 305, 372, 376,
386) match the old ratings in the pf6a sidecar. Draft page p is form-feed page p + 7 of the
rendering (`tools/draftpage.py`), checked against every running head.

**Standing.** 200 rows `observed`: the head names a numbered item (exercise, answer, equation,
step, theorem, table, figure) found on the cited draft page, or the pre-correction wording was
found on the cited draft page (`old-on-draft` check), or (row 5) the file's own statement covers
the whole fascicle. 7 rows `provisional`: the title page (draft page i is a different note),
three preface lines whose draft text differs from the printed preface (rows 9-11), and three text
lines whose old symbols the text layer could not show (25, 43, 180).

**Incorporation.** The file gives no incorporation note (its Volume 4A note is a commented-out
template line), so content rows carry `unknown (the file gives no incorporation note)`; front
matter, preface and index rows `not applicable (fascicle-only)`. The schema's statement that
fascicles 5-6 were folded into Volume 4B is a lead for checking against err4b, not evidence used.

**Head anomalies, reported as printed.** Two heads print the work code `46` for `4f6` (ordinals 43
and 124); two print the date `(16.4.04)` with a one-digit month (187, 188), which merges two
entries under err4f4's parser (`tools/entries.py` here accepts it); the index head (211) is dated
`06.03.19`, nine years before the fascicle, evidently a template date.

**Checks.** The vendored file matches its pin (`tools/build_rows.py` asserts it). Independent
re-parse: the 211 heads agree with `research/inventory/initial-research-surface/data/errata-heads.tsv`
on ordinal, kind, page and date for all 207 errata and the `\bugoverall`; the only differences are
that index's dates for worked examples 1-2 (2076, 2089 for 76.07.04, 89.07.14), a century slip in
that index, not here. `software/validate/validate.py`: 0 new problems. Re-read of 20 rows drawn
with seed 20261207 (11, 25, 26, 31, 41, 42, 44, 81, 84, 86, 89, 142, 156, 160, 167, 169, 170, 184,
206, 211) against the TeX: 20/20 agree on location and kind; one summary (156) was found truncated
by the compact-entry tool at an absolute-value bar, which also truncated 152 and 155; all three were
rewritten and the tool now refuses a `|` inside a summary. This is the author's check, not a
second reader's.

## Reproduce

Fetch `fasc6a.ps.gz` into `sources/cache/` and check its registry digest; `zcat`, repair glyph
names, `gs -sDEVICE=pdfwrite`, `pdftotext -layout` (rendering stays out of the repository). Then
`python3 research/errata/err4f6-resolution/tools/build_rows.py`. `tools/expand.py` is how the
annotation rows were entered (compact form documented in it).
