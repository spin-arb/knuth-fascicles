# errata-resolution--all3-pre-resolution: log

## 2026-12-08 10:55Z, frozen before any entry body past the first list page is read for annotation or any row built

**Question.** Resolve every entry of Knuth's archival list `all3-pre.ps.gz` ("Errata to Volume 3
(after 2010)": the notes he kept in his copy of the second edition from the 27th printing of 2011
until the 45th printing of 2022) into `inventory/errata/all3-pre.ps.gz/` rows, as
`all2-pre.ps.gz` was resolved (research/errata/all2-pre-resolution/), and settle answer-page
sections where a frozen anchor rule decides them.

**Source.** `sources/registry.tsv` row `all3-pre.ps.gz` (117,358 bytes, SHA-256 `a36ea694...6bffdbf3`),
fetched 2026-12-08 into the gitignored `sources/cache/`, digest match. Rendered with
`gs -sDEVICE=pdfwrite` (15 pages). Heads by `tools/heads.py` (the all2-pre extractor with the
file name changed and the date pattern widened to one-digit days, needed by ord 93, `5 Oct 2015`):
140 heads = 4 page-666 worked examples + 136 entries. Only the introduction and the first page of
entries (through p.42) were seen while checking the extractor; no annotation existed then.

**Rows.** One row per entry except the four worked examples. Kind from the list's typography (bug
mark, dotted leader, smaller slanted head, else amendment), by the extractor.
Text pages (1-583): the Volume 3 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v3.tsv`; a page inside one span is `observed`;
a start page shared with the previous section's last page is `observed` only if the entry names
an item that decides the side (exercises and the pre-exercise quotation close a section; a
section heading or the first lines of a section open it), otherwise `provisional`.
Front matter (roman pages, the dust jacket's page 0): work-level unit `v3` with a page item.
Appendices (748-758) and index (759-) by the contents spans, `observed`.
Answer pages (584-747): an anchor is (page, section) with independent evidence that the page
carries that section's answers:
- A1: an Appendix C entry for v3 (`research/inventory/initial-research-surface/data/appc-index.tsv`,
  from Knuth's free `3-appc.ps.gz`) whose page lies in the answers, plus Appendix C entries this
  list itself adds or corrects;
- A2: a pair in this list: an answer entry tied to a text-page entry for the same exercise number
  of a section, changed in a matching way (same date, or new exercise with new answer, or
  rerating with an answer that cites the solution); listed in `data/pairs.tsv`;
- A3: an `err3.textxt` row already `observed` in a section on an answer page at the base commit.
T1: anchors must be monotone in contents order as the page grows; a violation stops the run and
its anchors are dropped. Rule S: a row on answer page p is `observed` in section S when S has
anchors at pages a < p < b. Item identity: a row naming the very item an anchor names on the same
page (same answer number of the same section, or the same algorithm) is in that section.
Otherwise the row keeps its section by numbering and topic and is `provisional`; or `v3:answers`
(zone only, observed) when no section can be argued.
Nature from the schema vocabulary; concepts linked only to existing records, else `none`;
summaries in our own words, never transcription. Incorporated: the list's own statement ("all of
these corrections have been made in subsequent printings"; the list covers the 27th printing of
2011 to the 45th of 2022).

**Checks before integration.** Second extraction of every head with `pdftotext -layout`
(independent of pdfminer) agrees on page, date and bug mark; the head count is re-derived by that
second extraction; a seeded sample of 20 entries (seed 20261208) re-read on page images agrees on
kind and location in at least 18; validator 0 problems.

**Budget.** One session (about six hours), no paid sources; stop with an exact handoff if not done.

## 2026-12-08 11:00Z, after reading the entries and building rows

All 136 entry bodies read once from a `pdftotext -layout` dump (scratch), with Ghostscript page
images for bodies the dump garbled. Anchors: 47 for 17 sections, T1 holds (0 violations). Pairs
formed under A2: 4 (data/pairs.tsv); the 5.3.4 pair ties answer 4 to the p.229 text that cites it
on the same day rather than to exercise 4 itself, which the README names. The build script's skip
of the four worked examples was changed from "page 666" to "ordinals 1-4", because p.666 is also a
real answer page here (ord 118); no rule changed. 136 rows, 104 observed, 32 provisional. Checks:
140/140 heads agree with the poppler extraction; 20/20 seeded entries agree on page images (kind,
page, location); four summaries were corrected from the images before integration; validator 0
problems.
