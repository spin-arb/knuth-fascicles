# errata-resolution--err3-1e-resolution: log

Append-only. Times UTC, 8 December 2026. Run 20261208T075708Z-9dcd00.

## 08:01Z frozen rule (before reading any entry body; only the heads table has been read)

**Source.** `err3-1e.ps.gz` (registry row err3-1e.ps.gz, SHA-256 769f36bf...a021e0), fetched into
`sources/cache/` and digest-checked (match), rendered `gs -sDEVICE=pdfwrite` and dumped
`pdftotext -layout` (4858 lines). Heads: the all1-prepre extractor
(`research/errata/all1-prepre-resolution/tools/heads.py`, unchanged) re-run on this rendering gives
a table identical to `research/errata/archival-edition-changes/data/err3-1e.heads.tsv` (708
heads; the first three ordinals are the worked examples on p.666; 705 entries, ords 4-708). The
independent head count is the archival decision's (layout lines ending in a date, 707, plus the
p.243 head whose date is followed by a word).

**Why named anchors.** No free pagination source for Volume 3, 1st edition, was found
(archival-edition-changes: GVK enrichment; an archive.org metadata search this session found
only a 1973 catalogue stub, `B-001-002-138-NLA`, with no page images or contents). So a row can be
placed in a section only by what the list itself says. The 2nd-edition contents (v3-contents-scan)
are a different edition's pagination and are not used to place 1st-edition pages.

**Anchors.** An anchor is an entry whose head or body names the section that contains the changed
text, by any of:
- A1 a section heading, section title or running head of section S is itself changed or quoted as
  the location (e.g. a change to the heading of 5.2.4, or a running head reading 5.2.4);
- A2 the entry changes an algorithm, program, theorem, table, figure, equation or exercise and
  names it with its own section number (`Algorithm 5.2.2Q`, `exercise 5.3.1-22`) as the thing being
  changed, not as a cross-reference made from new text;
- A3 on answer pages: the head or body names the section of the exercise answered
  (`answer 5.2.1-5`, a section heading of the answers).
A cross-reference to another section from inside changed text is never an anchor. Each anchor is
recorded in `data/anchors.tsv` (ord, section, type, our description of the basis). Chapter starts
are anchors of the chapter (A1) only where the entry names the chapter or its opening text.

**Location rule (LCA).** Knuth's list is in page and line order (checked: the heads' pages are
non-decreasing within the text and within the answers). Sections are contiguous and nested. For an
entry at ordinal k in a zone (text pp.1-, answers, appendices/index; front matter separately),
take the nearest anchor at or before k and the nearest anchor at or after k in the same zone, of
sections S1 and S2: the changed text lies between them, so it lies in the lowest common ancestor
of S1 and S2 (a section, a chapter, or the whole work `v3e1`). Standing observed: the inference uses
only the list's own order and anchors. An anchor entry itself is in its named section, observed.
Entries with an anchor on one side only (before the first or after the last anchor of a zone): the
chapter if the page range is fixed by chapter anchors, else the work, observed. Answers zone:
same-section anchors on both sides give `v3e1:<S>` with item `ans-N` where the number is printed;
otherwise unit `v3e1:answers` (or the named section for an A3 anchor), observed. Front matter
(roman pages): work unit `v3e1`, page item, observed. Appendices and index pages: unit
`v3e1:app-<x>`/`v3e1:index` only where the entry names it, else `v3e1`.
Items: `ex-N`, `eq-N`, `alg-X`, `prog-X`, `table-N`, `fig-N`, `ans-N` where printed in head or
body as the changed item, in the located unit only when that unit is the deepest section named
by an anchor, else the page item `v3e1:p<page>[:l<line>]` (line only for a head that is exactly
`line N`).

**Consistency check on anchors (before building).** In file order, the anchors of each zone must
be non-decreasing in section-number order (5 < 5.1 < 5.1.1 < 5.1.2 < ... < 6). A violation means
a misread anchor (most likely a cross-reference): the anchor is removed and the reason logged.

**Other fields.** kind from the extractor (x-mark bug, dotted leader plan, otherwise amendment).
nature from the schema vocabulary, by reading the body. concepts: existing concept ids only, else
`none`. incorporated: `unknown` for every row (err3-1e does not say which entries reached the 2nd
edition), except plans a free source settles: the p.x plan for new Sections 6.2.5 and 6.6 is
`not incorporated` (archival-edition-changes, from v3-contents-scan). summary in our own words, no
transcription.

**Checks, frozen.** (1) every entry has exactly one row; ids exactly 4..708; page, location, date,
key and kind equal the heads'; (2) an independent checker re-derives each unit from
`data/anchors.tsv` by the LCA rule; (3) 20 rows drawn by `random.Random(20261208)` re-read against
the rendered list agree on location and kind in at least 18; (4) the validator passes; (5) the
anchor order check above.

**Budget.** This session (lease to 13:59Z). If the range cannot be finished, rows are built for
the completed prefix and the exact next ordinal is handed off.

## 08:25Z amendment to the anchor types (after reading the bodies of ords 4-90, pp.viii-95)

Two kinds of naming not covered by A1-A3 occur, and are admitted, decided before any further body is
read:
- A4 an entry (typically a plan) whose body names the section it concerns as its subject, not as a
  cross-reference from new text (ord 76, p.72: a note on tableaux "since Section 5.1.4 was first
  written"). Anchor of that section at the entry's own position.
- A5 a page anchor: an entry anywhere names an item with its section and its page in the 1st
  edition (ord 75: the former exercise 5.2.1-39 on page 105). This fixes that page P contains text
  of section S, but not where on P. A page anchor bounds entries on pages strictly before or after
  P; entries on P itself skip it and use the next anchors outward.
The LCA rule is unchanged otherwise; the anchor order check covers A4/A5 anchors too.

Timing correction: the amendment above is headed 08:25Z in error; it was committed at 08:03:43Z
(commit 36acdc5425), after reading the bodies of ords 4-90.

## 08:10Z zones and two settled plans (all 705 bodies read; before rows were built)

**Zones, from the list's own order.** Front matter: ords 4-7 (pp.viii-x). Text: ords 8-446
(pp.5-570; the last is the plan for a Section 6.6 after the final section's exercises). Answers:
ords 447-699, beginning with the first entry whose body is an answer (ord 447, p.571 lines 9-12,
answer 3 of the Notes on the Exercises, whose exercise ord 5 rerated); every later entry up to
ord 699 changes a numbered answer or the text of one. Appendices and index: ords 700-708 (a table of
constants, the notations index, the general index from p.710, and the endpapers). Ord 706 names
the index of Volume 3 as its subject: unit `v3e1:index`; the other back-matter rows are
work-level, since the appendices are not named.

**Out-of-order pages.** Ords 389 and 390 print pages 585 and 586 but stand, in file order and by
subject (Tables 3 and 4 of hashing statistics), between p.534 and p.537. The printed page is kept
as printed; the LCA rule uses file order, which is what it relies on.

**Settled plans.** Besides ord 7 (p.x, Sections 6.2.5 and 6.6), ord 343 (p.469: a new Section
6.2.5 on randomized structures) and ord 446 (p.570: a new Section 6.6 on persistent structures)
are plans the free 2nd-edition contents settle the same way: neither section exists there
(Chapter 6 ends at 6.5). `incorporated` records that, for these three plans only.

**Anchors found** (data/anchors.tsv): 8 in all: ord 75 (page anchor p.105, 5.2.1), 76 (5.1.4),
100 (5.2.1), 223 (5.4), 351 (6.2.4), 503 (page anchor p.605, answers of 5.2.1), 518 (answer 39 of
5.2.1), 611 (answer 5.5-3). Many entries name other sections, but as cross-references from changed
text; by the frozen rule those are not anchors. Anchor order check (rule check 5): in file order
the text anchors are 5.1.4 (p.72), 5.2.1 (p.105), 5.2.1 (ord 100, p.105), 5.4 (p.267), 6.2.4
(p.471): non-decreasing; the answer anchors 5.2.1 (p.605), 5.2.1 (ord 518, p.605), 5.5 (p.665):
non-decreasing. Pass; no anchor removed.

## 08:11Z rows built and checked

Rows built by `tools/build_rows.py` into `inventory/errata/err3-1e.ps.gz/` (pviii-x 4, p5-570 439,
p571-700 253, p702-727 9): 171 bug, 515 amendment, 19 plan, as the archival decision's table. Units:
work level `v3e1` 302 (text rows with an anchor on one side only, 290; back matter 8, the
endpapers included; front matter 4), `v3e1:5` 145 (text rows between anchors of different
Chapter 5 sections), named sections 6 (the entry anchors themselves; ord 75 and 503 are page
anchors only), `v3e1:answers` 251,
`v3e1:index` 1. All observed, by the frozen rule.

Check 1, 2, 5 (`tools/check.py`, independent code): 705 rows, ids exactly 4..708, page, location,
date, printed key and kind equal to the heads; every unit re-derived from the anchors by a
differently stated rule; anchor order non-decreasing in both zones. 0 problems. Check 4: validator
0 problems.

Check 3, re-read of 20 rows drawn by `random.Random(20261208)` against the layout text of the
rendered list: ords 36, 124, 175, 243, 274, 328, 377, 462, 527, 534, 544, 552, 617, 619, 635, 638,
664, 674, 693, 695. Kind (x-mark / dotted leader / plain head) agrees 20 of 20; page and location
agree 20 of 20, and each unit is what the anchors give for its position (ord 693's head reads
`lineP1` in the layout, a poppler artefact; the extractor's `line 1` comes from the PDF glyphs).
Pass (>= 18).
