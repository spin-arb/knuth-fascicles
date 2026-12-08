# errata-locator-repairs: bare-work rows, Volume 2 answer items, fascicle 5-6 incorporation

Claim `errata-locator-repairs` (from the 8 December coverage synthesis, `research/synthesis/coverage-feda89`, findings C6 and C7). Master at start: 44dc47e.

## Frozen rule and budget (set before editing)

Stop test as written on the claim: zero errata rows keyed to a bare work id; every err2 row whose head names an answer or exercise carries an item locator or a stated reason; err4f5 and err4f6 incorporation follow one written rule with its standing. Budget: one session. Every change goes through `data/changes.tsv` (row id, column, required old value, new value, basis) and `tools/apply.py`, which refuses a row whose current value is not the stated old value; no other cell is touched.

**Rule A (units).** A row keyed to a bare work id moves to the work's front-matter or index unit when its page key is a roman page, Knuth's jacket page 0, the contents page, or an index page. A missing unit is created with the existing front-matter template (`v4f5:front-matter`), span `unknown` where no free source gives it.

**Rule B (Volume 2 answers).** Answers are printed section by section in section order, each section's answers numbered upwards. An answer row takes the item `<unit>:ans-<n>` when its unit is already a section. A row on `v2:answers` gets a section only when order forces it: the page lies between two answer-zone anchors (Appendix C index sheet, `research/inventory/initial-research-surface/data/appc-index.tsv`, or a row whose section and answer are already located) and the answer numbers leave exactly one candidate section. Topic alone does not suffice here (err2's resolution already used topic where it settled a section). Otherwise the row keeps its page item and `data/err2-ex-ans.tsv` states the bracket and why it is not settled.

**Rule C (incorporation, fascicles 5-6).** A content row of err4f5 or err4f6 whose unit is aligned to a Volume 4B unit (`incorporated_into` on the fascicle unit) records `v4b 1st printing (catalogue note: ...)`; front matter, preface and index rows keep `not applicable (fascicle-only)`. Basis: Knuth's catalogue page `taocp.html` (registry pin bf8700b1..., re-fetched 8 December 2026 with the same SHA-256) says, above the err4f5 and err4f6 links, that these corrections to the paperback fascicles that preceded Volume 4B will make them essentially consistent with the first hardcover printing of that volume, and that the files reached their final form on 26 July 2022. It says the same of fascicles 0-4 and Volume 4A, whose files carry the matching note in their own banner (err4f0.textxt lines 203-206, recorded as `v4a 1st printing (file note)`); err4f5 and err4f6 carry it only commented out (err4f5.textxt lines 219-222, a 4A template). Standing: stated by the author for the list as a whole ("essentially"), not per row; a row repeated in err4b would refute it for that row, and err4b-resolution found the fascicle errata not restated there (`research/errata/err4b-resolution/README.md`, Incorporation). The latest err4f5/err4f6 row is dated 2022-07-25, inside the final-form date.

## Result

**Bare work ids: 29 rows, now 0** (`software/validate` and a full scan of `inventory/errata/*/`: 0 rows whose unit is a work id, 0 dangling units). The synthesis counted 19; 10 more (all1-prepre.ps.gz:5-14, roman pages iv-xix) arrived with #164 after it and have the same defect.

| rows | from | to |
|---|---|---|
| all1-pre.ps.gz:5-13 (pages 0, v-xvi) | v1 | v1:front-matter (new) |
| all1-prepre.ps.gz:5-14 (pages iv-xix) | v1 | v1:front-matter |
| err1f1.textxt:5-10 (ii-v), :11 (p.1 and all following pages, 2017 printing) | v1f1 | v1f1:front-matter (new; i-v and the contents page 1, from `_work.toml`) |
| err1f1.textxt:114 (127 and following) | v1f1 | v1f1:index (new; 127-134 from `_work.toml`) |
| err4f6.textxt:6 (i), :14 (viii) | v4f6 | v4f6:front-matter (existing; its notes already named both rows) |

**err2 answers and exercises: 41 heads, 41 rows; items 15 -> 30, stated reasons 11** (`data/err2-ex-ans.tsv`). 14 rows already in a section take `:ans-n` (3.3.1 answers 6, 13, 16; 4.1 answers 30, 32; 4.5.3 answers 14, 16; 4.6.3 answers 15, 39, 41, 42; 4.6.4 answers 12, 62, 64), keeping their standing. err2.textxt:101 (p.679, answer 2) moves from `v2:answers` to `v2:4.6.2:ans-2`: answer 22 of 4.6.1 is on p.677 (err2.textxt:100), so a section began between, and 4.6.2, anchored on p.681, is the only section in that interval. The 11 reasons: row 36 names the exercise list, not an exercise; row 76 is the answer to the Notes on the Exercises, which belongs to no section; rows 77-81, 86, 90, 92 and 102 lie between anchors with two or more candidate sections. The order constraints narrow rows 77-81 (a section starts between p.539 and p.543, another between p.545 and p.552), but they do not settle them. Knuth's head key `7.715` (rows 109, 110) is already recorded on p.715 of Volume 2 by err2's resolution; nothing changed there.

**Incorporation: 404 rows** (err4f5 207, err4f6 197) now read the one Rule C value. Before: err4f5 `v4b 1st printing (inferred: fascicle 5 folded into 4B; file does not say)`, err4f6 `unknown (the file gives no incorporation note)`. The 16 fascicle-only rows are unchanged.

## Checks

`tools/apply.py --check`: every change present. `software/validate/validate.py`: 0 problems. Word diff of `inventory/errata/`: only the unit, item and incorporated cells listed in `data/changes.tsv`. The coverage synthesis's `tools/cold.py` recount gives err2 41 heads naming an exercise or answer against 30 rows with such an item.

## Not done, and why

- The 11 err2 rows stay page-located. Settling them needs Volume 2's answer pages, or its per-section exercise counts, from a free source. Neither is available: the contents scan gives no answer-page breakdown.
- `research/errata/*/tools/build_rows.py` for err2, err4f5 and err4f6 would regenerate the old values if rerun on their annotations. The rows had already diverged from err2's annotations before this work (#140). This record and `data/changes.tsv` are the reference for the repaired cells.
- No per-row comparison of err4f5/err4f6 with err4b. Rule C's standing is the catalogue's list-level statement.
