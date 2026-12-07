# fascicle-inventory--v4f6-v4f7-printed-units

**Question.** Align the printed sections of Volume 4 Fascicle 6 (*Satisfiability*, 2015; Section
7.2.2.2) and Fascicle 7 (*Constraint Satisfaction*, February 2025; Section 7.2.2.3) to the
inventoried alpha-draft units pf6a and pf7a, and write printed unit records with provenance,
standing and evidence, so the printed rows are covered rather than left at 0% (campaign lead 2,
docs/campaigns/2026-12-07.md).

**Frozen rule and budget (set before reading, 2026-12-07).** Range: every unit the two printed
fascicles contain, including the units the resolved err4f6/err4f7 rows already name
(`inventory/errata/err4f6.textxt/`, `err4f7.textxt/`). Sources: the vendored `err4f6.textxt` and
`err4f7.textxt`; the pinned drafts `fasc6a.ps.gz` and `fasc7a.ps.gz` (digests re-checked, glyph names
repaired with `research/inventory/pf1a-bitwise/tools/repair_glyphs.py`, rendered with Ghostscript
`pdfwrite` and `pdftotext -layout`; renderings stay out of the repository); `taocp.html` (pinned
catalogue page, for page counts and incorporation); the integrated pf6a/pf7a unit records and
sidecars. The printed fascicles are not freely available and were not read. Completeness rule: a
printed unit for every section and back-matter part the errata and drafts jointly show; an item is
`observed` only when one of Knuth's printed-page errata keys names it on the claimed page,
otherwise `provisional` under the page identity; any page, count or wording not established is
`unknown`. Check: every errata row naming a numbered item of a draft unit is tested against the
draft (data/anchors-*.tsv); a seeded sample of at least 10 record assertions is re-read in the
rendered draft. Budget: one session.

## Result

**Page identity, tested item by item.** `tools/build.py` takes every err4f6/err4f7 row whose item is
a numbered item of a draft unit (exercise, answer, equation, algorithm step, theorem, lemma,
figure, table) and compares Knuth's printed page with the page on which the draft prints it.

| work | draft | item anchors | same page | continuation | adjacent text | differs | not in draft |
|---|---|---|---|---|---|---|---|
| v4f6 | pf6a (23 Sep 2015) | 149 | 141 | 8 | 0 | 0 | 0 |
| v4f7 | pf7a (5 Dec 2024) | 243 | 213 | 26 | 1 | 0 | 3 |

*Continuation*: the key cites a later line of an answer or algorithm that began on the previous
page. *Adjacent text*: err4f7.textxt:156 keys "near the top" of p.175, the paragraph after
Algorithm P's step list on p.174 that modifies steps P3 and P5 (read by hand). *Not in draft*:
exercises 487-488 and answer 487, added in 2026. Equations were tested by finding "(n)" on the
draft page. No anchor contradicts the identity. Independently, `taocp.html` gives the printed
fascicles xiii+310 and xiv+281 pages: the drafts' last index pages are 310 and 281, and pf7a's
roman pages run to xiv. (pf6a's run only to viii, so five printed roman pages are unaccounted.)

**Records written.** `inventory/units/v4f6/`: work record, front matter (i-xiii), preface
(iii-vii), 7.2.2.2 (text 1-132, exercises 133-184, answers 185-291; 22 algorithms, 1 program, 16
theorems, 23 figures, 7 tables, 51 subsections; 526 exercises in a sidecar), index to algorithms
(292), index (293-310). `inventory/units/v4f7/`: work record, front matter (i-xiv), preface
(iii-xi), the two preface foretastes 7.4.1.2 (vi-ix) and 7.5.1 (ix-xi), 7.2.2.3 (1-112, 113-157,
158-261; 35 subsections, 20 algorithms, 14 theorems/lemmas/corollaries, 19 figures, 3 tables; 486 exercises in a
sidecar), index to algorithms (262), answers to puzzles (263), index (264-281), and Breaking News
(283-289, master-copy additions after the first printing, from the errata keys only). Every unit
the resolved errata rows name now has a record.

Item standing: v4f6 7.2.2.2 has 3 algorithms, 1 theorem, 2 figures and 1 table `observed` (named by
an err4f6 key on that page) and the rest `provisional`; 95 of 526 exercise rows have an observed
exercise or answer page. v4f7: 8 algorithms of 7.2.2.3 and Algorithm H of 7.5.1, 2 theorems, and
160 of 486 exercise rows observed. Each item keeps `draft_item`; each unit keeps `aligned_from`.

**Incorporation.** v4f6:7.2.2.2 into v4b:7.2.2.2, provisional: taocp.html states that the final
fascicle errata make the fascicles preceding Volume 4B essentially consistent with its first
printing, and pf7a's contents page (p.xii) places 7.2.2.2 at 4B.185. Fascicle 7's units: `unknown`
(Volume 4C does not exist; taocp.html says Fascicle 7 currently represents it).

**Draft-record defects found (not fixed here; pf7a/pf6a are not this investigation's paths).**
`data/draft-sidecar-repairs-*.tsv`: the pf7a sidecar gives `pdf172` (a PDF page index) as the
answer page of exercises 1-7, which the rendered draft prints on p.158, and `none found` for
exercise 180, whose answer is on p.197; pf6a's exercise 193 ([HM48]) has no answer in the draft,
correctly. The printed sidecars carry the located pages with `answer_basis` saying so.

**Not established (left provisional or unknown).** Printed wording, labels and step lists (the
drafts'); exercise ratings in the first printing (the drafts'; seven err4f6 rating changes match
the draft's old ratings, per the err4f6 resolution); the content of v4f6's roman pages ix-xiii;
printed `defines`/`uses` beyond the draft's algorithm-letter concepts.

**Check.** `tools/sample_check.py` (seed 20261207) drew 12 algorithm/theorem/figure/table
assertions and found each label or first step on the claimed draft page: 12/12 agree
(`data/sample-check.txt`); for the two observed items drawn (v4f7 Algorithms B and F) the cited
heads `4f7.228 last line of step B1` and `4f7.235 in step F3` were confirmed in the vendored TeX.
`software/validate/validate.py`: 0 new problems.

## Reproduce

Fetch `fasc6a.ps.gz` and `fasc7a.ps.gz` into `sources/cache/` (digest-check against
`sources/registry.tsv`), `zcat`, repair glyphs, `gs -sDEVICE=pdfwrite`, `pdftotext -layout` to
`f6.txt`/`f7.txt` outside the repository. Then `python3 -I tools/heads.py f6.txt` (offset 7) and
`f7.txt` (offset 13); `python3 -I tools/build.py f6.txt f7.txt`; `python3 -I tools/write_units.py`;
`python3 -I tools/sample_check.py f6.txt f7.txt`.
