# Investigation log: errata-resolution--err4f0-pf0a-upgrade

Append-only. Acquired 2026-12-08 01:10Z (session 3027652f0564), paths
`research/errata/err4f0-pf0a-upgrade/` and `inventory/errata/err4f0.textxt/`, mechanism
`errata:err4f0.textxt:provisional`. Peer in preference swarm run 20261208T002616Z-793c27
(preference: resolve the remaining errata against freely available drafts). Draws on
research/errata/err4f0-draft-align and research/errata/err4f5-pf5-upgrade at 2e90db284.

## Why this range

errata-resolution--err4f0 (6 Dec) left 30 of its 95 rows `provisional`: the 26 rows in the
Chapter 7 introduction (printed pp.3-44 and answers 135-150), because no draft of Section 7 was
then aligned, the three front-matter rows (ix, x) and the page-102 row. Since then
errata-resolution--err4f0-draft-align (7 Dec) aligned the free 2008 pre-fascicle 0a (Section 7)
with constant zone offsets (`1-46:pf0a:0`, `135-155:pf0a:87`, `97-134:pf0c:96`) and found every
item head of the introduction at its predicted draft page, but did not change the inventory's
standing column or look for the replaced readings. err4f7-pf7a-upgrade and err4f5-pf5-upgrade
settled the same kind of rows by reading the mapped draft page.

## Frozen before reading (2026-12-08 01:11Z)

**Range.** The 30 err4f0 rows with `standing = provisional` on origin/master 2e90db284. The 65
observed rows are out of range.

**Sources.** The vendored `sources/knuth/errata/err4f0.textxt` (digest checked against the
registry); `fasc0a.ps.gz`, `fasc0b.ps.gz`, `fasc0c.ps.gz` fetched from Knuth's site and checked
against `sources/registry.tsv` (all three equal). Conversion outside the repository: glyph names
repaired with `research/errata/err4f7-resolution/tools/fix_glyph_names.py` (the drafts lose c, ff,
fi without it), Ghostscript pdfwrite, `pdftotext -layout`; page images (pdftoppm) where the text
layer drops symbols. pf0a folio = PDF page - 10 for arabic folios. Nothing derived from the drafts
is committed. No other network.

**Rule (err4f5-pf5-upgrade's, unchanged).** For each row: read the TeX entry (matched by printed
key), map its printed page to a draft folio through the err4f0-draft-align zone offset, read that
draft page (and one page either side for drift). Raise to `observed` only if (a) the head names a
numbered item (exercise, answer, algorithm, equation) and the draft prints it on the mapped page
(within 1 folio), or (b) a reading that the entry replaces or amends (a phrase, a formula fragment,
a number, a rating) is found on the mapped draft page (within 1 folio). New material with nothing
replaced stays `provisional` unless the draft shows the exact anchor it attaches to. Front matter
(ix, x) has a counterpart only if the draft prints it: check, do not assume; there the row rises
only by (b), with the replaced reading found in the corresponding front-matter page of the draft.
Where (a) holds but the replaced reading is absent (the draft precedes a printed change), the row
still rises by (a), and the absence is recorded in the verdict. Summary, nature, unit and item are
re-read and corrected where wrong; concepts gain an id only for an existing concept record plainly
about the material.

**Accuracy check.** A separate script re-reads every verdict against the vendored TeX (printed
page) and the zone table (draft folio within 1 of the mapped folio for rules a and b);
`software/validate/validate.py` 0 new problems; vendored digest unchanged.

**Budget.** This session, lease to 05:10Z; no paid services.

## Attempt 1 (01:11-01:13Z, then checks): independent reading of the 30 rows

Pins: fasc0a.ps.gz 3fc8eac4..., fasc0b.ps.gz f704c4ba..., fasc0c.ps.gz 413e1f3b..., err4f0.textxt
0a4f8915... (all equal to sources/registry.tsv). Without the glyph-name repair the text layer drops
every c, ff and fi; with it, pdftotext -layout reads cleanly. pf0a folio = PDF page - 10 (arabic),
PDF page 4-9 = folios iv-ix; pf0c folio = PDF page - 6. Each TeX entry was read by printed key and
its mapped draft page read line by line; page images (gs png16m, 100 dpi, from the unrepaired
PostScript) for the display numbers (51) and (60), which the text layer prints as "()".

Result (`data/verdicts.tsv`, one row per erratum with the rule applied and what was read):
- 28 raised to `observed`: 16 by the replaced reading on the mapped page (rule b), 11 by the named
  item printed there (rule a: displays (51) and (60), Algorithm H, exercises 2, 18, 23, 43, 78,
  105, 119 with their old ratings where the entry changes one, answers 105 and 108), and 1 by the
  anchor (rule anchor: :13, the new note on Ozanam's unaccented title attaches to line -13 of
  folio 3, which is the line naming that title). Every row lies on the mapped folio itself, and
  every line-numbered head except :18-:21's display heads lands on the stated line of the draft
  page: printed and draft pages agree line for line in the introduction, the front matter page
  ix, the introduction's answers and pf0c folio 6.
- The two front-matter rows on page ix rise because draft folio ix (the end of the draft's
  "Preface to Volume 4") carries both replaced readings on lines 9 and 17, the lines the heads name.
- 2 stay `provisional`: :12 (printed x line 4, Harary's Graph Theory dated 1968: the draft has no
  folio x, and its only such citation is the epigraph closing the fascicle preface on folio iv, not
  a corresponding page), and :14 (printed 8 line 20, "Annals of Math.": not on draft folios 7-9;
  the reference entered after the draft).
- One summary corrected: :47's pointer to 7.1.3-(83) is inserted where the text introduces the
  bitwise formulas for u and v from t, not "after a displayed quantity".
- No unit, item, nature or concept needed correction on re-reading.

Agreement with earlier automated readings (read only after the verdicts were written):
research/inventory/draft-errata-align-4f0-4a/data/errata-align-4f0-readings.tsv found the
replaced reading on the mapped page for 10 of these rows and recorded :14 as reading-not-found;
all 11 agree with the verdicts here. Its other 17 rows in range were `page-only` (no distinctive
reading it could match); they are settled here by eye.

Checks: `tools/check.py`: 30 verdicts, 28 observed, inventory 93 of 95 observed, 0 problems;
`tools/apply.py` re-run is idempotent (no further diff); vendored digest unchanged;
`software/validate/validate.py` 0 problems.
