# Investigation log: errata-resolution--err4f7-pf7a-upgrade

Append-only. Acquired 2026-12-08 02:43Z (session d05816f60086), paths
`research/errata/err4f7-pf7a-upgrade/` and `inventory/errata/err4f7.textxt/`, mechanism
`errata:err4f7.textxt:pf7a-upgrade`. Peer in preference swarm run 20261208T002616Z-793c27
(preference: resolve the remaining errata against freely available drafts). Draws on
research/errata/err4f7-resolution at 346d0f6a7.

## Why this range

errata-resolution--err4f7-resolution (6 Dec) found that printed v4f7 has exactly the pagination of
the free alpha draft pf7a, yet left 47 of 337 rows `provisional`: page/line heads whose old text its
automatic probe could not match (TeX math), front matter, answers to puzzles, index and the
Breaking News pages. The err4f5-pf5-upgrade delta named this block as the next one. With the
alignment exact, every printed page/line maps to the same pf7a folio and line, so each row can be
read by hand.

## Rule (adopted at acquisition, before reading; written down here after the reading)

The frozen rule of errata-resolution--err4f5-pf5-upgrade (its LOG.md), with the zone table
replaced by the identity map printed page = pf7a folio (err4f7-resolution). Range: the 47 err4f7
rows with `standing = provisional` on origin/master 3e8e4702e. Sources: the vendored
`sources/knuth/errata/err4f7.textxt` (digest checked), `fasc7a.ps.gz` fetched and digest-checked
(24ab2d89..., equal to the registry), glyph names repaired with
err4f7-resolution/tools/fix_glyph_names.py, Ghostscript pdfwrite, pdftotext -layout; page images
(pdftoppm) where symbols matter. PDF page = folio + 14. Nothing derived from the draft is
committed. Raise to `observed` only if (a) the named item is printed on the mapped folio, or (b) a
reading the entry replaces is found there at the stated line; new material with nothing replaced
stays `provisional` unless the draft prints the exact anchor it attaches to (rule `anchor`). Line
counts discount the draft-only footer date and text-layer lines that hold only margin index terms
or display sub/superscript fragments. Budget: this session, lease to 06:43Z, no paid services.

## Attempt 1 (02:45-03:30Z): reading the 47 rows

Result (`data/verdicts.tsv`):
- 27 raised to `observed`. 25 by rule b: all 22 page-line rows in 7.2.2.3's text and answers
  (the replaced reading is on the stated line of the same folio in every case, three confirmed on
  page images: the chart on 172, the exponent on 191, the sum on 217), the two preface pointers on
  vi line 5 and ix line 20 (fasc12a.ps.gz, fasc14a.ps.gz), and the former answer-297 grids on 263.
  One by rule a: the index, which pf7a prints on folios 264-281, the range the entry says it used
  to occupy. One by rule anchor: the contents page xiii ends with Index and Glossary 264, which the
  new Breaking News line follows.
- 20 stay `provisional`: the new acknowledgment sentence on printed p.v (the draft's
  acknowledgments are on folio iv, so the front-matter pages do not correspond there, and nothing is
  replaced); three new answers to puzzles (keyed to answer 296 and new exercises 487-488, none of
  which the draft puzzles page carries); the 16 Breaking News rows (pf7a ends at folio 281).
- No unit, item, nature, summary or concept needed changing on re-reading.

Checks: `tools/check.py` re-reads all 47 verdicts against the vendored TeX (head page equals the row
page and, for rules a/b/anchor, the folio read): 0 problems; a diff check shows only the standing
column changed (27 cells); `software/validate/validate.py` 0 problems; vendored digest unchanged.
