# errata-resolution--all2-pre-resolution: log

## 2026-12-08 10:20Z, frozen before any entry body is read for annotation or any row built

**Question.** Resolve every entry of Knuth's archival list `all2-pre.ps.gz` ("Errata to Volume 2
(after 2010)": the notes he kept in his copy of the third edition from the 26th printing of 2011
until the 45th printing of 2022) into `inventory/errata/all2-pre.ps.gz/` rows, as
`all1-pre.ps.gz` was resolved (research/errata/all1-pre-resolution/), and settle answer-page
sections where a frozen anchor rule decides them.

**Source.** `sources/registry.tsv` row `all2-pre.ps.gz` (132,789 bytes, SHA-256 `8da7b170...52595`),
fetched 2026-12-08 into the gitignored `sources/cache/`, digest match. Rendered with
`gs -q -sDEVICE=pdfwrite` (19 pages). Heads by `tools/heads.py` (the all1-pre extractor with the
file name changed): 169 heads = 4 page-0.666 worked examples + 165 entries. Only the first page of
entries was seen while checking the extractor's output; no annotation existed then.

**Rows.** One row per entry except the four worked examples. Kind from the list's typography (bug
mark, dotted leader, smaller slanted head, else amendment), by the extractor.
Text pages (1-537): the Volume 2 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v2.tsv`; a page inside one span is `observed`;
a start page shared with the previous section's last page is `observed` only if the entry names
an item that decides the side (exercises and the pre-exercise quotation close a section),
otherwise `provisional`. The contents spans are those of the printing the contents file pins; an
entry of this list that itself moves a section's start page (e.g. p.xiii's new page number for
4.5.4) is applied only to rows whose page it affects, with the reason stated in the row's basis.
Front matter (roman pages, the dust jacket's page 0): work-level unit `v2` with a page item.
Appendices (726-736) and index (737-) by the contents spans, `observed`.
Answer pages (538-725): an anchor is (page, section) with independent evidence that the page
carries that section's answers:
- A1: an Appendix C entry for v2 (`research/inventory/initial-research-surface/data/appc-index.tsv`,
  from Knuth's free `2-appc.ps.gz`) whose page lies in the answers, plus Appendix C entries this
  list itself adds or corrects (pp.735-736);
- A2: a pair in this list: an answer entry tied to a text-page entry for the same exercise number
  of a section, changed in a matching way (same date, or new exercise with new answer, or
  rerating with an answer that cites the solution); listed in `data/pairs.tsv`;
- A3: an `err2.textxt` row already `observed` in a section on an answer page at the base commit.
T1: anchors must be monotone in contents order as the page grows; a violation stops the run and
its anchors are dropped. Rule S: a row on answer page p is `observed` in section S when S has
anchors at pages a < p < b. Item identity (the all1-pre amendment, adopted now): a row naming the
very item an anchor names on the same page (same answer number of the same section, or the same
algorithm) is in that section. Otherwise the row keeps its section by numbering and topic and is
`provisional`; or `v2:answers` (zone only, observed) when no section can be argued. p.537 (the
answers' epigraph page, if text) by its contents span.
Nature from the schema vocabulary; concepts linked only to existing records, else `none`;
summaries in our own words, never transcription. Incorporated: the list's own statement (made in
subsequent printings; the list covers the 26th printing of 2011 to the 45th of 2022).

**Checks before integration.** Second extraction of every head with `pdftotext -layout`
(independent of pdfminer) agrees on page, date and bug mark; the head count is re-derived by that
second extraction; a seeded sample of 20 entries (seed 20261208) re-read on page images agrees on
kind and location in at least 18; validator 0 problems.

**Budget.** One session (about six hours), no paid sources; stop with an exact handoff if not done.

## 2026-12-08 10:26Z, after reading the entries and building rows

All 165 entry bodies read once from a `pdftotext -layout` dump (scratch). Anchors: 54 for 17
sections, T1 holds (0 violations). The frozen rule needed no amendment; the build script marks
the p.537 rows `provisional` through the `?` suffix as the rule says. 165 rows, 128 observed, 37
provisional. Checks: 169/169 heads agree with the poppler extraction; 20/20 seeded entries agree
on page images.
