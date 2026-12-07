# Investigation log: errata-resolution--err4f4-pf4b-upgrade

Append-only. Acquired 2026-12-07 23:16Z (session f1395aed7727), paths
`research/errata/err4f4-pf4b-upgrade/` and `inventory/errata/err4f4.textxt/`, mechanism
`errata:err4f4.textxt:p1-111`. Peer in preference swarm run 20261207T231328Z-94546b (preference:
provisional fascicle records toward confirmed records, distinct fascicles, errata resolution where a
free draft settles it, local sources first). Draws on research/inventory/pf4b-history and
research/inventory/v4f4-printed-units at 03c305fad.

## Why this range

errata-resolution--err4f4-resolution (6 Dec) left 29 of 72 err4f4 rows `provisional`, 23 of them
in 7.2.1.7 because "7.2.1.7 has no free draft". Pre-fascicle 4b (fasc4b.ps.gz, pinned) is that free
draft; pf4b-history attempt 2 aligned the 23 rows to it (22 exact, 1 page-only) but, by its own
frozen rule, did not edit the errata records. v4f4-printed-units found err4f4.textxt:8 belongs to
v4f4:7 (conjecture) rather than 7.2.1.6. None of these rows has had an independent reading.

## Frozen before reading (2026-12-07 23:20Z)

**Range.** The 29 err4f4 rows with `standing = provisional` on origin/master 03c305fad
(:8, :23, :28-:41, :52, :53, :60, :67-:76). The 43 observed rows are out of range.

**Sources.** The vendored `sources/knuth/errata/err4f4.textxt` (digest checked against the
registry); the pinned drafts `fasc4a.ps.gz` and `fasc4b.ps.gz`, fetched into `sources/cache/` and
digest-checked; for :8 also err4f2/err4f3 (vendored). Conversion is a reading aid only (glyph repair
from pf1a-bitwise, Ghostscript pdfwrite, pdftotext -raw/-layout, page images); nothing derived from
the drafts is committed. No network beyond Knuth's site; no OEIS or Wikidata queries.

**Rule (independent reading).** My own reading of each row's TeX entry, then of the mapped draft
page, done before comparing with pf4b-history's alignment file. A row's location is raised to
`observed` only if (a) it names a numbered item (exercise, answer, equation, figure) and the draft
prints that item on the page predicted by the zone offset, or (b) it names a page and line, and a
reading that the entry replaces is found on the mapped draft page (the replaced words read in the
TeX, sought in the draft text and confirmed in the page image when the text layer is ambiguous).
Otherwise the row stays `provisional` with the reason in this log. `concepts` gets an id only for an
existing concept record that the replaced or new material is plainly about, as read; else stays
`none`. `nature` and `summary` are re-read and corrected where wrong. A row whose unit is wrong is
re-filed only on read evidence.

**Accuracy check.** Every changed row (whole population) re-read against the TeX after editing;
`software/validate/validate.py` 0 new problems; vendored file digest unchanged.

**Budget.** This session, lease to 02:16Z; no paid services.

## Attempt 1 (23:17-23:45Z): independent reading of the 29 rows

Pins: fasc4a.ps.gz a54ccaf0..., fasc4b.ps.gz 95204027..., err4f4.textxt e8e504c6... (all equal to
sources/registry.tsv). Converted with the pf1a glyph repair, Ghostscript pdfwrite (installed for this
session) and pdftotext -raw/-layout; draft folio = form-feed page index - 5 (pf4a), - 4 (pf4b).
Zone offsets taken from research/inventory/v4f4-printed-units/data/page-zones.tsv (all four
`observed`). Each TeX entry was read (matched by printed key, not by ordinal), its replaced reading
or item sought on the mapped draft page with a small search script (scratch, not committed), and the
layout text used where the raw layer was ambiguous (exercise 28's label, eq. (11)'s tag).

Result (`data/verdicts.tsv`, one row per erratum with the rule applied and what was read):
- 27 rows raised to `observed`: 22 of the 23 7.2.1.7 rows (item on the mapped page, and for 15 of
  them also the replaced reading; Arabic letters in :31 and :71 are not in the text layer, so those
  rest on the item), the index row :76 (draft index begins p.34 = 112 - 78, and the replaced entry
  'Burkhardt, Johann Carl, 22' maps to the new 'Burckhardt ..., 70' since 22 + 48 = 70), and the
  three 7.2.1.6 rows :52, :53, :60, plus :23 (draft index p.79 already has 'Pun resisted, 30', and
  30 + 2 = 32).
- Two items sharpened: :52 is the continuation of answer 53 at the top of p.90 (answer 54 starts
  half-way down draft p.60); :60 is the continuation of answer 108 on p.103 (answer 108 starts at the
  foot of draft p.72).
- :75 stays provisional: it adds quotations at the bottom of p.111, the draft's p.33 is the last
  answers page and lacks them, but there is no item or replaced reading to test (rule).
- :8 re-filed from v4f4:7.2.1.6 to v4f4:7, still provisional: the 7.2.1.6 draft starts at printed
  p.2, and the same-day err4f2.textxt:9 shows the italic year pair '2008 and 2009' is the
  publication note for Fascicles 0 and 1. Not read in a v4f4 copy.
- One summary was wrong: :37 said an abbreviated citation was expanded, but the draft already has the
  full title; the change is 'fur' to 'der' in the title and the last page 194 to 195. Two other
  summaries now name the answer they sit in (:52, :60), one the pun (:23), one the gloss on :8.
- Concepts linked where the changed passage is plainly about a recorded concept: :23 prepostorder;
  :34 and :35 integer-partition (the Integer partitions paragraph: three-part partitions, dice);
  :39 adds multiset-combination (combinations with repetition) to combination; :74 set-partition
  (answer 26 counts indecomposable set partitions). err4f4 now links 19 of 72 rows (was 15).

Comparison, made only after the verdicts were written: pf4b-history's errata-align-4f4.tsv has the
same 22 exact / 1 page-only split for the 23 7.2.1.7 rows, with the same draft pages. No disagreement.

Accuracy check: `tools/check.py` re-reads all 29 verdict rows against the TeX (key exists once, kind
from the macro, page from the key, answer/exercise number in the key matches the item, concepts exist):
29/29. `software/validate/validate.py`: 0 problems. err4f4.textxt digest unchanged.

Standing basis: the location upgrades are a second reading by a participant other than the authors
of errata-resolution--err4f4-resolution and fascicle-inventory--pf4b-history, against the primary
drafts, as inventory/README.md allows.
