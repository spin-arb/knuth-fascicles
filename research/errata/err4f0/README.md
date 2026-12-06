# errata-resolution--err4f0: every entry of Knuth's Volume 4 Fascicle 0 errata, resolved

**Question.** Resolve every entry of `sources/knuth/errata/err4f0.textxt` (errata to Volume 4
Fascicle 0, the 2008 introduction to Chapter 7 with Sections 7.1.1 and 7.1.2; file closed when
Volume 4A appeared in January 2011) into `inventory/errata/err4f0.textxt/` rows: located in the
printed fascicle's units and items, classified, linked to existing concept records and summarised
in our own words.

**Frozen rule and budget (set before reading the entries).** Source: the vendored file, SHA-256
`0a4f8915...c4b` (= `sources/registry.tsv:err4f0.textxt`), all pages. Every entry gets exactly one
row except Knuth's page-0.666 worked examples; each row is located (unit and item, or a page
locator), classified (kind from the macro, nature from the schema vocabulary), linked (existing
concept ids or `none`) and summarised without transcribing. Allowed evidence: the vendored file
itself (including the index lines it carries) and the already-integrated pf0b/pf0c unit records and
exercise sidecars (inventory/units/pf0b, pf0c) for page alignment. Check before integration: an
independent re-parse of every head with the site's own head regex agrees on kind, page and date;
a read of 20 random rows against the TeX agrees on location and kind. Budget: one session.

## Result

99 entry heads: ordinals 1-4 are the worked examples on page 0.666, so **95 rows**: 30 bugs,
44 amendments, 21 improvements, no plans. Natures: math 27, wording 18, algorithm 8, notation 6,
typo 6, bibliography 6, exercise 6, history 6, answer 4, figure 3, table 2, cross-ref 1, index 1,
new-text 1. 30 rows link at least one existing concept record; the others link none, and column 8
of `data/annotations.psv` names the unrecorded subject where there is one (cycle graph, bent
function, Havel-Hakimi realisation, vacuum-tube cost model, crossing number ...).

## Page map (printed v4f0 pages; the new result of this investigation)

The fascicle's page structure is reconstructed from the errata heads, the file's own index lines
and the pre-fascicle page offsets:

| printed pages | content | evidence |
|---|---|---|
| iii-iv, ix-x | preface; front matter (section of ix-x not identified) | heads |
| 1-46 | Chapter 7 introduction, text (1-35) and exercises (36-46) | no pre-fascicle; inferred by exclusion |
| 47-96 | 7.1.1 Boolean basics (text 47-79, exercises 79-96) | index "Boolean functions, 33, 47-96"; pf0b draft page + 46 reproduces printed pages of Table 1 (draft 3 = p49), exercise 83's rating (draft 45 = p91; ex 79-80 draft 44 = p90) and McCulloch (p75 = draft 29) |
| 97-134 | 7.1.2 Boolean evaluation (text 97-125, exercises about 125-134) | pf0c draft page + 97 for text; exercises sit one page earlier (draft + 96: ex 37 = p127, 43 = p128, 67 = p130, 76 = p131) |
| 135-153 | answers to the introduction's exercises | inferred: 7.1.1's first answer is draft 51 + 103 = p154 |
| 154-180 | answers to 7.1.1 | pf0b sidecar answer_page + 103 reproduces p166 (ans 68), 168 (81), 169 (83), 173 (109), 174 (111), 177 (121), 179 (132) |
| 181-200 | answers to 7.1.2 | pf0c sidecar answer_page + 143 reproduces p181 (ans 4), 182 (12), 184 (21), 185 (36), 189 (43/44), 190 (52), 191 (54/55/57), 192 (59/61), 193 (66), 194 (67/68), 195 (76), 197 (80) |
| 201- | index | head of ordinal 99 |

Units used: v4f0:7 (26 rows), v4f0:7.1.1 (26), v4f0:7.1.2 (34), preface (4), front-matter (3),
cover (1), index (1). v4f0 has no unit records yet, so these ids follow the schema's convention
and are what the future v4f0 units must be named.

**Standing.** 65 rows `observed`, 30 `provisional`: the 26 rows in the introduction (no draft
exists, so pages are inferred by exclusion), the three front-matter rows (the section holding
pages ix-x is not identified) and the page-102 row (zone from the +97 offset only).

**Incorporation.** The file says its changes include nearly every difference between the paperback
fascicle and the first printing of Volume 4A (January 2011); content rows carry
`v4a 1st printing (file note)`, a provisional basis, row 90 `(stated)` (the file itself says the
change reaches only the hardcover); cover, preface and index rows `not applicable (fascicle-only)`.

**Checks.** The vendored file matches its pin (`tools/build_rows.py` asserts it). Independent
re-parse of all 99 heads with the site's own head regex (`site/kfsite/load.py`): 0 mismatches in
kind, page or date. Read of 20 rows drawn with seed 20261206 (7, 12, 13, 36, 39, 44, 45, 46, 49, 54,
63, 64, 68, 74, 81, 85, 86, 87, 88, 99) against the TeX: 20/20 agree on location and kind. Both
are the author's checks, not a second reader's. `software/validate/validate.py` passes.

## Not done

No new concept records (30 rows link existing ones; the unrecorded subjects are the next lever).
Not confirmed against the Volume 4A text or err4a. The introduction's page span and the section
holding pages ix-x need the printed fascicle or a 4A table of contents.
