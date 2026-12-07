# errata-resolution--err4f0-draft-align: err4f0 aligned with the pre-fascicle 0a, 0b and 0c drafts

**Question.** Align every entry of `sources/knuth/errata/err4f0.textxt` (errata to the printed
Volume 4 Fascicle 0, 2008) with the 2008 drafts it was printed from, pre-fascicles 0a (Section 7),
0b (7.1.1) and 0c (7.1.2), in the format of the 4f2 and 4f3 alignments
(`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`,
`research/inventory/prefascicles-3a-3b/data/errata-align-4f3.tsv`), and bring the pf0b and pf0c
surface rows up from "err4f0 not yet aligned with this draft". Campaign lead 3 of
docs/campaigns/2026-12-07.md.

**Frozen rule and budget (set before computing).** Sources: the three drafts re-fetched and
checked against their pins (`SHA256SUMS`) and the err4f0 heads as already parsed in
`research/inventory/initial-research-surface/data/errata-heads.tsv`; only heads (locators) are
read, never errata bodies. Zones and offsets are those of
`research/inventory/v4f0-published-unit-records/data/page-zones.tsv`, one constant offset per zone
(the lower value where that table gives a range), fixed before classifying. A head naming an
exercise, answer, step or algorithm is `exact` when the draft has that item's head at printed page
minus the zone offset, `off-by-k` otherwise, `no-draft-item` when the draft has no such item.
Every other head gets its zone and computed draft page (`page-only`), and is item-checked only
when it names a displayed equation or a table; heads on the cover, front matter and index are
`outside-zones`. Accuracy checks: (a) the item extractor must reproduce the exercise and answer
pages of the committed pf0b and pf0c sidecars (independent, observed records); (b) at least 10
assertions on rendered pf0a page images, which has no records to compare. Budget: one session.

## Attempts

1. `research/inventory/prefascicles-2a-2b/tools/structure_pages.py` on the repaired page text
   (`v1f1-mmix-draft/tools/pagetext.py`) finds pf0b's and pf0c's exercises but no pf0a exercises
   or answers: its section-head rule wants `7.x`, and Section 7 has none. Not used.
2. `tools/draft_items.py`: a simpler extractor (exercise heads in strict sequence after the
   EXERCISES line, answer heads ascending in the answer region, step and algorithm heads). On pf0a
   every item at first came out on "page 7": `pagetext.py` takes the section number at the left
   of an odd page's running head as the folio. Rescue: `--index-offset 9` numbers pf0a's pages
   from their PDF index, after asserting that every running-head folio (first token on even
   pages, last on odd) agrees; it does on all 74 numbered pages.
3. `errata_align.py` (2a-2b) on all three drafts, then `tools/extra_rows.py` for two locator forms
   its regexes miss (ordinal 92, "new solution to exercise 61", is an answer; ordinal 19 names
   Algorithm H without a step), then `align_zones.py` (3a-3b) with the frozen zones.
4. `tools/page_rows.py` for the remaining heads.

## Result

95 rows (the 4 page-0.666 worked examples excluded), in two files:

- `data/errata-align-4f0.tsv` (the 4f2/4f3 format): **59 item locators, 57 exact, 2 off by one,
  none missing.** By zone: Section 7 text 1/1 (Algorithm H, pf0a p.30), Section 7 exercises 9/9
  (pf0a +0), 7.1.1 exercises 3/3 (pf0b +46), 7.1.2 exercises 5/5 (pf0c +96), Section 7 answers
  8/8 (pf0a +87), 7.1.1 answers 8/9 (pf0b +103), 7.1.2 answers 23/24 (pf0c +143; step U6 and the
  new answer 61 included). Both off-by-one rows name the end of an answer that starts on the page
  before ("final paragraph of answer 132" p.180; "lines -6 and -5 of answer 36" p.186, where
  ordinal 78 puts answer 36 itself on p.185 exactly), so neither is a divergence.
- `data/errata-align-4f0-pages.tsv`: the other 36 heads. 6 name a displayed equation or table and
  all 6 are exact (eqs. (51) and (60) on pf0a pp.28, 33; Table 1 twice and eq. (42) on pf0b pp.3,
  15; eq. (43) on pf0c p.17). 21 are `page-only` (draft page = printed - offset, no item to
  check). 9 are `outside-zones`: back cover, preface iii-iv, front matter ix-x, index p.201.

So the printed fascicle's pages are the drafts' pages shifted by a constant in each of seven zones:
65 of 65 checkable locators agree to within the page on which an item continues. Two refinements
to `page-zones.tsv` (whose rows stay that investigation's): the 7.1.2 text offset is +96 at
printed p.113 (eq. (43)), against the err4f0 README's "+97 for text" from p.102 alone; and the
7.1.1 answers' offset is +103 throughout (the "103-104" range there is the answer-132 continuation).

**Standing.** Item and equation/table rows `observed` (heads read in the pinned drafts at the
stated pages). `page-only` rows `provisional`: the draft page is computed, and the line-level
change was not looked for (the drafts precede most corrections, so the printed wording is not
expected there). The pre-fascicle unit records carry no errata column, so no unit record changed;
the alignment is the provenance link between the printed v4f0 errata rows
(`inventory/errata/err4f0.textxt/`) and the draft items.

**Checks.** (a) Extractor against the committed sidecars: pf0b 133/133 exercise pages, 132/132
answer pages (exercise 92 has no printed answer, as the sidecar says); pf0c 88/88 and 88/88.
(b) Rendered pf0a pages (gs, 110 dpi): p.30 folio and Algorithm H head; p.37 folio and the heads of
exercises 18 and 23; p.41 folio and exercises 72 and 75; p.60 folio and answers 104 and 105; p.63
folio and answer 133: 13 of 13 agree. Both are the author's checks, not a second reader's.

## Not done

pf0a (Section 7 draft, 145 exercises, 137 answer heads found) has no unit records or surface row,
so its 35 aligned rows have no draft unit to attach to yet. Line-level verification of the 21
page-only rows needs the printed fascicle. err4a against pf4a and the pf1a/pf1b surface rows
(the rest of lead 3) are untouched by this investigation.

Tools: `tools/draft_items.py`, `tools/extra_rows.py`, `tools/page_rows.py`; reused
`research/inventory/v1f1-mmix-draft/tools/pagetext.py`,
`research/inventory/prefascicles-2a-2b/tools/errata_align.py`,
`research/inventory/prefascicles-3a-3b/tools/align_zones.py`. Rendered PDFs and page text stay in
the session scratchpad, not the repository.

## Recovery and re-run (7 December 2026, evening)

The investigation's checkpoint (`claude/err4f0-draft-align` @ 7a77a813c) was pushed but never
opened as a pull request, and its hold expired at 12:58 UTC unreleased. A later session took the
investigation over through a fresh claim and re-ran the whole pipeline from scratch before
integrating: the three drafts re-fetched (digests match `SHA256SUMS`), rendered with gs pdfwrite,
`pagetext.py` → `draft_items.py` (pf0a with `--index-offset 9`) → `errata_align.py` →
`extra_rows.py` → `align_zones.py` with the seven frozen zones
(`1-35:pf0a:0`, `36-46:pf0a:0`, `47-96:pf0b:46`, `97-134:pf0c:96`, `135-155:pf0a:87`,
`156-180:pf0b:103`, `181-200:pf0c:143`) → `page_rows.py`. Both committed TSVs were reproduced
byte for byte (sorted diff empty), and the extractor again reproduced every exercise page of the
pf0b (133/133) and pf0c (88/88) sidecars and every printed answer page (pf0b 132/132 with
exercise 92's "none printed"; pf0c 88/88). This is a re-execution of the same tools, not an
independent second reading of the heads.
