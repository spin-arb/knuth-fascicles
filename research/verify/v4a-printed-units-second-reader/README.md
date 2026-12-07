# reproduce-and-verify--v4a-printed-units-second-reader: second reading of the Volume 4A printed unit records

**Question.** Do the printed Volume 4A unit records in `inventory/units/v4a/` (written by
fascicle-inventory--v4a-printed-units, merged in #90 at `89ea3491f`) hold up when a different
participant tests them against evidence the author did not use? The author placed every item by
draft-to-print offsets fitted to the err4a and all4a-pre errata anchors, and checked 20 pages by
recomputing them from the same drafts and errata. A second reading from the same two sources
would share their blind spots, so this reading uses printed-page citations of Volume 4A that are
**independent of Knuth's errata files**: OEIS entries that cite "Vol. 4A" with a page number.

**Frozen rule and budget (set 2026-12-07T22:15Z, before any citation was compared with a record).**

- Sources: OEIS entries returned by the OEIS search API (`https://oeis.org/search?fmt=json`) for
  the phrases `"Vol. 4A"`, `"Volume 4A"` and `"Vol 4A"`, every page of results, each response
  saved with its SHA-256 and retrieval date (`data/oeis-responses.tsv`). Only reference and comment
  lines that name Volume 4A and a page number (`p.`, `pp.`, `page`) are used. Lines naming a
  fascicle ("Fascicle", "Vol. 4, Fasc.") or a pre-fascicle are excluded, because their pages are
  not 4A pages. The records under test: `inventory/units/v4a/*.toml` and `*.exercises.tsv` at
  master `77ad5ddd3`.
- Extraction (`tools/extract.py`): from each qualifying line, the cited page or page range, and
  where stated the section number and the named item (exercise, answer, algorithm, theorem,
  equation, table, figure). A line whose page cannot be parsed is listed, not guessed.
- Tests, per citation:
  1. **Span.** The cited page lies inside the 4A record whose text, exercise or answer span
     contains it, and, when the citation names a section, inside that section's span (text or
     answers). Pages 1-46 belong to `v4a:7`, 514-817 to the answers. A section-named citation
     outside its section's spans disagrees.
  2. **Item.** When the citation names an exercise or answer number, the sidecar row's `page` (for
     an exercise) or `answer_page` (for an answer) must equal the cited page or contain it (for a
     two-page range). An exercise citation whose page lies in the answer region is tested as the
     answer (OEIS often writes "exercise 23" for its answer); this reading is recorded per row.
     A named algorithm, theorem or table is tested against the TOML entry's `page`.
  3. A citation that names no section or item and whose page is valid only tests the span.
- Agreement: equality or containment. A disagreement is examined once against the record's own
  evidence (its segment and anchors in `research/inventory/v4a-printed-units/data/`). A record is
  corrected only when the citation is consistent with the draft's item order and the record's
  placement rule is shown to have failed (for example, a range collapsed to the wrong page);
  otherwise the disagreement is recorded as an unresolved observation with both values.
  Secondary citations can themselves be wrong (other editions, fascicle pages), so a single
  citation never overrides an `observed` record.
- Standing: corroborated records are listed; this reading does not raise their standing (a
  secondary citation is cited evidence, not a reading of the printed page).
- Budget: this session, lease to 2026-12-08T02:08Z; at most 60 OEIS result pages per phrase; no
  paid or non-free source.
- Success: every usable citation tested, every disagreement listed here with its disposition.
