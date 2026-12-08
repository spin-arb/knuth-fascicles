# errata-resolution--all3-prepre-resolution: log

## 2026-12-08 10:58Z, frozen before any entry body is read for annotation or any row built

**Question.** Resolve every entry of Knuth's archival list `all3-prepre.ps.gz` (the earliest
errata to Volume 3, second edition: the notes kept in his copy from the first printing of 1998
until January 2011) into `inventory/errata/all3-prepre.ps.gz/` rows, as `all2-pre.ps.gz` was
(research/errata/all2-pre-resolution/), and settle answer-page sections where a frozen anchor
rule decides them. Taken under the idea claim errata-v2-v3-earlier-changes (swarm run
20261208T104953Z-fb9654); siblings hold all2-prepre and all3-pre.

**Source.** `sources/registry.tsv` row `all3-prepre.ps.gz` (225,744 bytes, SHA-256
`1285cf18...30eb30`), fetched 2026-12-08 from Knuth's site into the gitignored `sources/cache/`,
digest match. Rendered with `gs -q -sDEVICE=pdfwrite` (43 pages). Heads by `tools/heads.py` (the
all2-pre extractor with the file name changed): 495 heads = 4 page-0.666 worked examples (pdf
page 1) + 491 entries (6 roman-page, 301 text-page 1-583, 180 answer-page 584-747, 8 on pages
748-). One entry is a genuine p.666 answer entry (ord 423, pdf page 34); only ords 1-4 on pdf
page 1 are the worked examples. Only head lines were seen while checking the extractor; no entry
body has been read and no annotation exists.

**Head count re-derived independently.** `tools/check_heads.py` (the all1-prepre aligning
checker, path changed) extracts heads with `pdftotext -layout`: 492 positions align on (page,
date); poppler splits 3 heads (ords 75, 76 on p.92; ord 189 on p.349) and reports 10 bug-mark
disagreements (ords 334, 342, 358, 388, 406, 415, 458, 460, 461 and the like), where its layout
puts the mark on a line other than the one before the head. Each unaligned or disagreeing head is
decided on a Ghostscript page image before rows are built and recorded below; a head whose image
contradicts pdfminer's kind is corrected in the head table with the reason.

**Rows.** One row per entry except the four worked examples. Kind from the list's typography (bug
mark, dotted leader, smaller slanted head, else amendment), by the extractor.
Text pages (1-583): the Volume 3 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v3.tsv`; a page inside one span is `observed`;
a start page shared with the previous unit's last page is `observed` only if the entry names an
item that decides the side (exercises and the pre-exercise quotation close a section; a named
algorithm, equation, figure or table decides by where it is stated in the section's own
numbering), otherwise `provisional`. An entry of this list that itself moves a section's start
page is applied only to rows whose page it affects, with the reason in the row's basis.
Front matter (roman pages): work-level unit `v3` with a page item.
Appendices (748-758) and index (759-) by the contents spans, `observed`.
Answer pages (584-747): an anchor is (page, section) with independent evidence that the page
carries that section's answers:
- A1: an Appendix C entry for v3 (`research/inventory/initial-research-surface/data/appc-index.tsv`,
  from Knuth's free `3-appc.ps.gz`) whose page lies in the answers (a malformed range is not used),
  plus Appendix C entries this list itself adds or corrects, if any;
- A2: a pair in this list: an answer entry tied to a text-page entry for the same exercise number
  of a section, changed in a matching way (same date, or new exercise with new answer, or a
  rerating with an answer that cites the solution); listed in `data/pairs.tsv`;
- A3: an `err3.textxt` row already `observed` in a section on an answer page at the base commit.
T1: anchors must be monotone in contents order as the page grows; a violation stops the run and
its anchors are dropped. Rule S: a row on answer page p is `observed` in section S when S has
anchors at pages a < p < b. Item identity: a row naming the very item an anchor names on the same
page (same answer number of the same section, or the same algorithm) is in that section.
Otherwise the row keeps its section by numbering and topic and is `provisional`; or `v3:answers`
(zone only, observed) when no section can be argued.
Nature from the schema vocabulary; concepts linked only to existing records, else `none`;
summaries in our own words, never transcription. Incorporated: the list's own statement.

**Checks before integration.** The head count is re-derived by the poppler extraction (above);
every disagreement decided on a page image; a seeded sample of 20 entries (seed 20261208) re-read
on page images agrees on kind and location in at least 18; validator 0 problems.

**Budget.** One session (about six hours), no paid sources; stop with an exact handoff if not done.
