# errata-resolution--err4f7-resolution: every entry of Knuth's Volume 4 Fascicle 7 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f7.textxt` (errata to Volume 4
Fascicle 7, *Constraint satisfaction*, Section 7.2.2.3, 2025) into `inventory/errata/err4f7.textxt/`
rows: located, classified, linked to existing concept records, summarised in our own words. A first
pass on an errata file at 0% (owner direction on coverage balance, 6 December 2026; launch
preference for Fascicles 5, 6, 7 and Volume 4B).

**Frozen rule and budget (set before reading the entries, 2026-12-06).** Source: the vendored file,
SHA-256 `8f29e4e9...2dc285` (= `sources/registry.tsv:err4f7.textxt`), all pages. Every entry gets
exactly one row except Knuth's worked examples on page 0.666. Each row is located (unit and item, or
`unknown` with the reason), classified (kind from the macro; nature from the schema vocabulary),
linked (existing concept ids, or `none`) and summarised without transcribing the change. Allowed
evidence: the vendored file; the free alpha-test draft pf7a (`fasc7a.ps.gz`, 5 Dec 2024,
digest-checked against the registry, rendered with Ghostscript `txtwrite`) and its integrated unit
records `inventory/units/pf7a/`. Standing: `observed` when the head names a numbered item
(exercise, answer, equation, algorithm step, figure, table) or the pre-correction text is found in
pf7a at the page the alignment predicts; `provisional` when the location rests on the page zone
alone. Check before integration: an independent re-parse of every head agrees on kind, page and
date; a re-read of 20 rows (fixed seed) against the TeX agrees on location and kind. Budget: one
session; a part-resolved file is handed off with its exact next ordinal.

## Result

341 entry heads: ordinals 1-4 are the page-0.666 worked examples, so **337 rows**: 203 bugs,
112 amendments, 22 improvements, no plans. One more entry is commented out in the file
(`%\bugonpage 4f7.208 line 4 of answer 227`) and is not an entry.

| zone (printed v4f7 pages) | file | rows |
|---|---|---|
| v-xiii (preface, foretastes of 7.4.1.2 and 7.5.1, contents) | `pv-xiii.tsv` | 12 |
| 1-112 (7.2.2.3 text) | `p1-112.tsv` | 52 |
| 113-157 (exercises) | `p113-157.tsv` | 50 |
| 158-209 (answers) | `p158-209.tsv` | 114 |
| 210-261 (answers) | `p210-261.tsv` | 87 |
| 262-289 (index to algorithms, answers to puzzles, index, new Breaking News section) | `p262-289.tsv` | 22 |

Units: 303 rows in 7.2.2.3, 5 in the preface foretaste of 7.4.1.2 (Tarjan's Algorithm T),
5 in that of 7.5.1 (Hopcroft-Karp Algorithm H), 16 in the new `breaking-news` back-matter section
(pages 283-289, supplementary answers keyed to exercises 81-488), 4 answers to puzzles, 2 index,
2 preface/contents. Natures: answer 118, math 84, exercise 38, algorithm 23, wording 11,
notation 11, cross-ref 10, typo 10, new-exercise 6, new-text 7 and smaller counts. 32 rows link a
concept record; candidate concepts with no record yet are named in `data/annotations.tsv`
(`fillomino` 13 rows, `graceful-labeling` 4, `compact-maltsev-stub` 3, `whitty-number` 1).

**Page alignment (the main finding).** The printed v4f7 pagination equals the pf7a alpha draft's:
215 of 216 heads that name an exercise or answer land on exactly the pf7a page of that exercise or
answer (the exception, ordinal 322, is on the answers-to-puzzles page and names an answer only as a
reference), and all nine heads that name an equation, Theorem R, Lemma M and Algorithm M land on
the pf7a page of that item. The 2025 fascicle was therefore typeset from essentially the December
2024 draft, and every pf7a unit/item record maps to v4f7 one-to-one at the page level.

**Standing.** 290 rows `observed`: the head names a numbered item of 7.2.2.3 (exercise, answer,
equation, theorem, lemma, algorithm, figure) present on that pf7a page, or the pre-correction text
was found on that pf7a page (`data/workbench.tsv`, `old_found = yes`), or a hand check of the pf7a
text (rows 8, 10, 12, 13, 24, 27, 62, 95, 226 and others marked `obs` in `data/notes.tsv`).
47 rows `provisional`: page-line locators whose old text the probe could not match (TeX math), the
four answers-to-puzzles rows, the index rows and the 16 Breaking News rows (new pages 283-289 that
pf7a does not have).

**Incorporation.** `unknown` for every row: the file is Knuth's transcript of notes since the
first printing (2025); no later printing of v4f7, nor Volume 4C, is known to us.

**Head anomaly.** Ordinal 234 (`4f7.210 in answer 241`) prints its date as `(226.09.13)`, and its
`\endchange` is followed on the same line by the next head (ordinal 235). The err4f4 parser merged
the two; `tools/entries.py` here closes a head at the first `(digits.dd.dd)` group, starts a new
entry after `\endchange` on the same line, and reads the year from its last two digits
(2026-09-13, noted in the row's summary).

**Checks.** The vendored file matches its pin (`tools/build_rows.py` asserts it). Independent
re-parse of all 341 heads by a different method (`tools/reparse_check.py`, string scanning, no
head regex): 0 mismatches in kind, page or date. `software/validate/validate.py`: 0 new problems.
Re-read of 20 rows drawn with seed 20261207 (10, 17, 46, 47, 57, 78, 79, 80, 84, 121, 158, 164,
168, 173, 279, 308, 315, 330, 333, 335) against the TeX: 20/20 agree on location and kind; one
summary tightened (333: "linear refutation", Knuth's word). This is the author's check, not a
second reader's. Rows 24 and 25 cite the independent recomputation in
`research/verify/graceful-digraphs-err4f7/`.

**Budget.** One session, as frozen.

## Reproduce

Render pf7a: `zcat sources/cache/fasc7a.ps.gz` (digest-checked), apply the glyph-name repair of
`research/inventory/prefascicles-5-7/LOG.md` (failure 1) with
`tools/fix_glyph_names.py IN.ps OUT.ps` (a local copy, never committed), `gs -sDEVICE=pdfwrite`, `pdftotext -layout`. Then
`python3 research/errata/err4f7-resolution/tools/workbench.py sources/knuth/errata/err4f7.textxt PF7A.txt | cut -f1-6 > research/errata/err4f7-resolution/data/workbench.tsv`,
`python3 research/errata/err4f7-resolution/tools/build_rows.py`, and
`python3 research/errata/err4f7-resolution/tools/reparse_check.py`.
