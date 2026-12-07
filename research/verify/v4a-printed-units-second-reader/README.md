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

**Amendments after the freeze (2026-12-07T23:00Z, before the final comparison).** OEIS refused
result offsets of 120 and beyond (HTTP 403) and then rate-limited this client (HTTP 429), so
`tools/fetch.py` also queries `"Vol. 4A"` together with each section number and with `"Table"`,
at most 12 result pages each, and the union is deduplicated by A-number. The `"Table"` query was
stopped after 6 of its pages to stay inside the budget; every other query ran to its last page or
the 12-page cap (`"Vol. 4A"` and `"Vol. 4A" "7"` hit the cap). `data/oeis-responses.tsv` lists the
63 saved responses with their SHA-256 (computed over the saved files after the run). Item tests
were extended to plural forms ("Problems 4 and 5" tests the first number only). The rule's tests
and the correction criterion are unchanged.

## Result (2026-12-07)

**The records hold.** 128 OEIS citation lines from 123 sequence entries cite a Volume 4A page
(`data/citations.tsv`), giving 145 page tests (`data/results.tsv`; 61 distinct section and page
pairs).

1. **Span.** 142 of 145 page tests agree: the cited page lies in a record's span and, where the
   line names a section, in that section's text or answer span. The 3 disagreements are citation
   errors, not record errors:
   - A014552 cites "Section 7.1.1, p. 2". Page 2 lies in Chapter 7's opening (pp.1-46, `v4a:7`),
     where the records place the sample pages page for page; 7.1.1 starts on 47 by the contents.
   - A035614 and A139764 cite "Section 7.1.3, p. 82, solution to Problem 179". Page 82 is in
     7.1.1's text; 7.1.3's answer 179 is recorded on 612-613. No reading of 4A puts a 7.1.3 answer
     on p.82, so the citation's page is wrong (not resolved further).
2. **Items.** 16 distinct placements named by a citation agree with the record:
   7.1.1 exercise 116 (p.94); 7.1.3 answer 41 (p.589); 7.1.4 Theorem U (p.234); 7.2.1.3 answer
   107 (p.745); 7.2.1.4 exercise 23 (p.410); 7.2.1.5 exercise 4 (p.432) and answer 37 (p.771);
   7.2.1.6 Algorithm P (p.443), exercises 2 (p.471), 60 (p.478), 66, 71 and 76 (p.479), answers 2
   (p.781), 60 (p.797, record 796-797) and 71 (p.799). Every one of these records is
   `provisional` (offset-carried) except answer 71, so this is independent corroboration of the
   offset method in seven sections; standing is not raised (frozen rule).
3. **Disagreements on items, with dispositions.**
   - **"Section 7.2.1.5, Problem 73(b), pp. 415, 761"** (A066633, A322762, A322763; one batch by
     one editor, so one witness). 7.2.1.5 exercise 73 is recorded on 439 with answer 779. Both
     cited pages instead fit 7.2.1.4's exercise 73, which is print-only (pf3b has 72): the record
     has its answer on 761 from all4a-pre.ps.gz:422, and its exercise page as `unknown`. The
     records alone fix that page: exercise 72 is on 415 and 7.2.1.5 begins on 415, so exercise 73
     is on 415. The sequences are partition statistics, 7.2.1.4's subject. **Corrected:**
     `v4a:7.2.1.4:ex-73` page `unknown` → `415`, `provisional`, evidence naming the order argument
     and the citation. The record's placement rule had left a page the ordering determines.
   - **7.2.1.6 answer 76, cited on p.800** (A367951; the exercise page 479 agrees). The record
     says 799: answer 76 is on draft folio 64, carried by +735, and answers 71, 72, 74 and 75 on
     the same folio are named on 799 by the errata. Answer 77 is recorded 799-800. A long answer
     76 could run onto 800, or the citation may give the page of the relevant part. **Not
     corrected** (one secondary citation against an anchored segment); recorded as an
     observation.
4. **Unresolved: "Table A-1, page 778"** (15 entries, one batch). The records place Appendix A
   (Tables of Numerical Quantities) on 818-821 by the publisher's contents, and p.778 in
   7.2.1.5's answers (answers 64-72). No record names a table at 778, and the pf3b draft records
   no table in those answers. Either an answer carries a table the records do not list or the
   citation's label or page is wrong. A copy of 4A would settle it; none is free.

**Corrections:** 1 row (`inventory/units/v4a/7.2.1.4.exercises.tsv`, exercise 73).

**Standing.** A second reader's test against 128 independent secondary citations. It covers the
section spans of 7 and 7.1.1-7.2.1.7 (7.1.2, 7.2.1.1 and 7.2.1.2 drew no page-bearing
citation) and 16 item placements. It does not test placements no citation names, subsection
headings, figures or the front and back matter. OEIS citations are secondary: two disagree with
the contents themselves.

## Reproduce

From the repository root: `python3 -I research/verify/v4a-printed-units-second-reader/tools/fetch.py /tmp/oeis4a`
(slow: OEIS rate-limits), then `tools/extract.py /tmp/oeis4a > data/citations.tsv` and
`tools/compare.py data/citations.tsv inventory/units/v4a > data/results.tsv` (paths relative to
this directory as in each tool's docstring). OEIS entries change; compare digests with
`data/oeis-responses.tsv`.
