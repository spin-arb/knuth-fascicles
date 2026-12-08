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
