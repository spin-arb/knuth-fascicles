# errata-resolution--err2-2e-resolution: log

Append-only. Times UTC, 8 December 2026. Run 20261208T071519Z-68abff.

## 07:30Z frozen rule (before reading entry bodies beyond pdf page 5, ords 4-25)

**Source.** `err2-2e.ps.gz` (registry row err2-2e.ps.gz, SHA-256 9796122b...8f11), fetched into
`sources/cache/` and digest-checked (match), rendered `gs -sDEVICE=pdfwrite` and dumped
`pdftotext -layout`. Heads: the all1-prepre extractor
(`research/errata/all1-prepre-resolution/tools/heads.py`, unchanged) gives 728 heads
(identical to `research/errata/archival-edition-changes/data/err2-2e.heads.tsv`, used as is); the first three ordinals are the worked examples on p.666; 725 entries
(ords 4-728). Independent head count already recorded by the archival decision
(research/errata/archival-edition-changes/LOG.md 06:40Z): layout lines ending in a date, 727, plus
the p.258 head whose date stands on its own line.

**Range and order.** All 725 entries if the budget allows, in file order: front matter
(pp.v-xii), Chapter 3 text (pp.1-177), Chapter 4 text (pp.178-515), Answers (pp.516-658),
appendices and index (pp.659-). A range left unresolved is handed off with its exact next ordinal.

**Location rule** (the contents-span rules R1-R3 of research/errata/v1-v3-contents-units, with the
2nd-edition contents `research/errata/archival-edition-changes/data/contents-v2e2.tsv`, registry
`v2e2-contents-scan`). Work `v2e2`; units `v2e2:<section>`. A section owns its start page to the
start of the next entry not inside it; section starts are shared pages (the earlier section ends
on them) except chapters, Answers, appendices and index, which begin a page. Text page in one span,
not shared: unit observed. Shared page: provisional, unless the head or body names an item
(exercise, equation, algorithm step, a section's opening lines) that decides the side, then
observed. Front matter (roman pages): work-level unit `v2e2`, page item, observed. Answers: unit
`v2e2:answers` with the page item, observed; where the head or body names the exercise's section
explicitly (e.g. "answer 3.6-7", "replacement for answer 4.2.1-1") the summary records it;
the item is `v2e2:answers:ans-<n>` only where the head names the answer number, else the page.
The contents give the Answers as one block, so no section placement is made from numbering. Items: `ex-N`, `eq-N`, `alg-X`, `prog-X`, `table-N`, `fig-N`,
`ans-N`, else the page (and line where the head is a bare `line N`).

**Other fields.** kind from the list's typography (extractor: x-mark bug, dotted leader plan,
otherwise amendment). nature from the schema vocabulary, by reading the body. concepts: existing
concept ids only, else `none`. incorporated: `unknown` for every row (err2-2e does not say whether
its entries went into the 3rd edition; the archival decision left this to a row-by-row check
against the next edition, which no free source supports here). summary in our own words, no
transcription. standing as above.

**Checks, frozen.** (1) every entry in the resolved range has exactly one row and the rows' ords
equal the heads' ords in range; (2) every unit lies in the contents candidates for its page
(builder assertion) and an independent checker re-derives units from the contents; (3) 20 rows
chosen by a fixed seed re-read against the rendered list agree on location and kind in at least
18; (4) the validator passes.

**Budget.** This session (about five hours of the lease); no search for further pagination
sources.

## 07:40Z amendment to the answer rule (before any answer-page entry body was read)

An answer entry whose head or body names its exercise's section explicitly (a section-numbered
answer such as "answer 3.6-7", or a heading of the section's answers printed in the entry) is
placed in that section's unit, item `ans-N`, observed. Answer entries between two such anchors of
the same section, in file order, are placed in that section provisionally (rule S of
all1-prepre-resolution). All other answer entries: unit `v2e2:answers`, item `ans-N` where the
head names the number, else the page; observed for the Answers block only.

## 08:05Z contents override, from the list itself (before Chapter 4 rows were built)

Entry ord 8 (`xPage xii line 6`, bug of 12 Apr 1981: 300 becomes 302) corrects the printed
contents. Reading the pinned scan's text layer (`v2e2-contents-scan`, digest re-checked
010fbf6d...72c0): counting up from the foot of p.xii, line 6 is "4.4. Radix Conversion 300", the
only 300 on the page. So Section 4.4 begins on p.302, not p.300. Corroborated independently: the
entries on p.301 (ords 266-269) are exercises 12, 15, 16, 17 on multiplication, i.e. Section
4.3.3's exercises. Recorded in `data/overrides.tsv`; the builder uses the corrected start. The
contents file of the archival record is left as read (it is a faithful reading of the scan).

## 09:10Z rows built and checked

All 725 entries annotated in file order (`data/annotations.psv`: ord|spec|nature|concepts|summary,
read from the layout dump of the digest-checked rendering). Rows built by `tools/build_rows.py`
into `inventory/errata/err2-2e.ps.gz/` (pv-xii 5, p1-177 175, p178-515 279, p516-658 252,
p659-693 14). Kinds from the extractor: 215 bug, 492 amendment, 18 plan (as the archival
decision's table). Standing: 720 observed, 5 provisional (shared start pages p.9, p.75, p.136,
p.250 twice, with no deciding item).

Fix during building, before any check: the inherited page-item rule turned heads like
`lines 3--5 after (11)` into a line item `l3`; it now makes a line item only for a head that is
exactly `line N`.

Segmentation note: the reading dump assigned the body of ord 507 (p.540 line 3) to ord 508 because
both heads carry the date 02 Feb 1981 and 507's date stands on its own line; both were read from
the layout text directly (lines 4220-4226) before annotation.

Check 1-2 (`tools/check.py`, independent code): 725 rows, ids exactly 4..728, page, location,
date, printed key and kind equal to the heads; every unit among the deepest contents spans holding
its page (or the chapter on pp.1/178, work level for roman pages and the endpapers, the Answers or
a named section on answer pages); no provisional row on an unshared page. 0 problems. Validator:
0 problems.

Check 3, re-read of 20 rows drawn by `random.Random(20261208)` (printed by check.py) against the
layout text of the rendered list: ords 41, 129, 180, 248, 279, 333, 382, 467, 532, 539, 549, 557,
622, 624, 640, 643, 669, 679, 698, 700. Kind (x-mark / dotted leader / plain) agrees 20 of 20;
location agrees 20 of 20 (page in the stated span; answer numbers equal the body's leading
number for the six `new answer` rows; ord 382's head reads `line 5` in the layout, its minus sign
lost by poppler, while the extractor's `line -5` comes from the PDF glyphs). Pass (>= 18).

Contents finding: ord 8 shows the printed contents give Section 4.4 the wrong start page (300 for
302); recorded as an override (08:05Z) and in findings.tsv.
