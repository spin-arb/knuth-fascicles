# errata-resolution--all2-prepre-resolution: log

## 2026-12-08 11:20Z, frozen before any entry body is read for annotation or any row built

**Question.** Resolve every entry of Knuth's archival list `all2-prepre.ps.gz` ("Earliest errata
to Volume 2 (3rd edition)": the notes he kept in his copy of the third edition from its first
printing in 1997 until the list was closed in January 2011) into
`inventory/errata/all2-prepre.ps.gz/` rows, as `all2-pre.ps.gz` was resolved
(research/errata/all2-pre-resolution/), and use this list's exercise/answer pairs as further
Volume 2 answer-section anchors.

**Source.** `sources/registry.tsv` row `all2-prepre.ps.gz` (229,396 bytes, SHA-256
`19e5566f...87fecf23`), fetched 2026-12-08 into the gitignored `sources/cache/`, digest match.
Rendered with `gs -q -sDEVICE=pdfwrite` (50 pages). Heads by `tools/heads.py` (the all2-pre
extractor with the file name changed): 545 heads = 4 page-0.666 worked examples + 541 entries
(8 front-matter, 326 text-page 1-537, 200 answer-page 538-725, 7 appendix/index-page), dated
1997-08-22 to 2011-01-07. Only the introduction (pdf pages 1-2) and the head table were seen
while checking the extractor's output; no entry body was read and no annotation existed then.

**Rows.** One row per entry except the four worked examples. Kind from the list's typography (bug
mark, dotted leader, smaller slanted head, else amendment), by the extractor.
Text pages (1-537): the Volume 2 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v2.tsv`; a page inside one span is `observed`;
a start page shared with the previous section's last page is `observed` only if the entry names
an item that decides the side (exercises and the pre-exercise quotation close a section; a named
display, algorithm step or subsection heading of the new section opens it), otherwise
`provisional`. The contents spans are those of the printing the contents file pins; page shifts
in early printings are not assumed.
Front matter (roman pages): work-level unit `v2` with a page item.
Appendices (726-736) and index (737-) by the contents spans, `observed`.
Answer pages (538-725): an anchor is (page, section) with independent evidence that the page
carries that section's answers:
- B1: every anchor of `research/errata/all2-pre-resolution/data/answer-anchors.tsv` at the base
  commit (Appendix C, all2-pre's 7 pairs, err2's observed rows), used as recorded there;
- B2: a pair in this list: an answer entry tied to a text-page entry for the same exercise number
  of a section, changed in a matching way (same date, or new exercise with new answer, or
  rerating with an answer that cites the solution, on dates at most 7 days apart); listed in
  `data/pairs.tsv`;
T1: anchors must be monotone in contents order as the page grows; a violation stops the run and
its anchors are examined and the offending ones dropped with a reason. Rule S: a row on answer
page p is `observed` in section S when S has anchors at pages a < p < b. Item identity: a row
naming the very item an anchor names on the same page (same answer number of the same section)
is `observed` in that section. Otherwise the row keeps its section by numbering and topic and is
`provisional`; or `v2:answers` (zone only, observed) when no section can be argued.
p.537 (the answers' opening page, if text) by its contents span, `provisional`.
Nature from the schema vocabulary; concepts linked only to existing records, else `none`;
summaries in our own words, never transcription. Incorporated: the list's own blanket statement
(Knuth's site: all of these corrections have been made in subsequent printings).

**Checks before integration.** Second extraction of every head with `pdftotext -layout`
(independent of pdfminer) agrees on page, date and bug mark; the head count is re-derived by that
second extraction; a seeded sample of 20 entries (seed 20261208) re-read on page images agrees on
kind and location in at least 18; validator 0 problems.

**Upgrades elsewhere.** If the new pairs, through rule S, decide `provisional` answer rows of
`all2-pre.ps.gz` or `err2.textxt`, those upgrades are a separate step under another hold; this
investigation records the candidates only.

**Budget.** One session (about five hours), no paid sources; stop with an exact handoff if not done.

## 2026-12-08 12:40Z, after reading all 541 bodies, before building any row

Heads re-derived by the poppler checker: 545 of 545 agree on page, date and bug mark once the
checker accepts three poppler renderings of the head that this list produces and all2-pre did not
(several spaces after `Page` on p.483; `Page 620Xnear`, an arabic page run into the next word;
`Pagep 641`, a stray glyph of the previous formula). The pdfminer head P is 7.2pt wide on most
answer-page heads (the answers' smaller upright type); page images (pdf page 36) show these heads
upright, so they are bugs or amendments by the bug mark, as the extractor says, and slanted 6.24pt
heads remain the only improvements.

14 pair rows (`data/pairs.tsv`, 13 exercises; 3.1, 3.3.2 twice, 3.3.3, 3.3.4 twice, 3.4.2, 4.2.1,
4.3.1, 4.3.2, 4.4, 4.5.2, 4.6.1, 4.6.3), all on the same day except 3.3.2's p.565 row (two days).
Not paired: new exercise 3.4.2-18 (2010-05-26) and its new answer 18 on p.592 (2003-11-22) agree in
content but are seven years apart; the rewritten exercise 3.2.1.3-8 and the p.551 line-2 change (both
2004-02-27) agree in topic but the answer head names no number.

Two amendments, each recorded before any row was built:
- B3 (an anchor the list itself states): the head `Page 638 answer 4.5.1-1` names the section
  of the answer it changes. That is direct evidence that p.638 carries 4.5.1's answers, stronger
  than a pair, so it is an anchor and its row is `observed` by item identity.
- The p.735 index entry (`Page 735 and following`, 22 Aug 1997) belongs to the index: in the
  printings this list covers the index began on p.735, and the list's own p.735 entry of
  6 Jan 2011 says Appendix C was added in the 26th printing and the main index now begins on
  p.737. That row is placed in `v2:index` with this reason; no other row's page is affected.
Item identity also places new answer 34 of 4.5.2 on p.645, whose number and section are those of
all2-pre's p.645 pair anchor (exercise 34).
