# Investigation log: errata-resolution--err4a-draft-upgrade

Append-only. Acquired 2026-12-08 ~01:31Z (session 56a87cc1663c), paths
`research/errata/err4a-draft-upgrade/` and `inventory/errata/err4a.textxt/`, mechanism
`errata:err4a.textxt:draft-upgrade`. Peer in preference swarm run 20261208T002616Z-793c27
(preference: resolve the remaining errata against freely available drafts). Draws on
research/errata/err4a and research/inventory/draft-errata-align-4f0-4a at 3e60d9d9c.

## Why this range

err4a (errata-resolution--err4a) left 36 of 98 rows `provisional`, all in the Answers region
(printed pp.514-817), because the Volume 4A contents give only where the Answers begin: each row's
section was bracketed between anchor answers by numbering and topic. The err4f0-pf0a-upgrade and
err4f7-pf7a-upgrade deltas named this block as the next free-draft block. Every section the 36 rows
fall in (7, 7.1.2, 7.1.3, 7.1.4, 7.2.1.1-7.2.1.7) has a pinned free pre-fascicle draft.

## Rule (frozen before any draft page is read)

Range: the 36 err4a rows with `standing = provisional` on origin/master 3e60d9d9c. Sources: the
vendored `sources/knuth/errata/err4a.textxt` (digest checked against the registry), and the pinned
drafts fasc0a, fasc0c, fasc1a, fasc1b, fasc2a, fasc2b, fasc3a, fasc3b, fasc4a, fasc4b fetched into
the gitignored `sources/cache/`, each SHA-256 equal to its registry pin, rendered with Ghostscript
pdfwrite and pdftotext (page images where symbols matter). Volume 4A itself is not freely available
and is not read. Nothing derived from a draft is committed beyond verdicts, locators and our own
short notes.

What is provisional in these rows is the section (unit) and therefore the item id; the printed
page and answer number come from the erratum head and are not in question. For each row, find in
the draft of the row's recorded section the answer with the same number. Raise to `observed` only if
(a) that draft answer carries a reading the entry replaces or deletes (rule `reading`), or
(b) the entry adds material and the draft answer carries the exact anchor it attaches to, e.g. the
named part (c) of the answer or the cited formula (rule `anchor`), or (c) the draft answer's
subject is unmistakably the erratum's (same bibliography item, same named object) when the replaced
text is not quotable (rule `subject`), recorded as the weaker rule. If the reading is instead found
in a different section's draft, the unit is corrected and the row is recorded as a change. A draft
whose answer numbering differs from 4A (same reading under another number) leaves the row
`provisional` with the number noted. Otherwise the row stays `provisional` with a reason.
Accuracy: every verdict re-checked by a script against the vendored TeX head (page, answer number,
section) and, for rule `reading`, a second automatic search of the normalised reading in the draft
text. Budget: this session, lease to 09:31Z, no paid services.

## Correction (01:40Z)

The acquisition time above was first written as ~07:31Z; the claim was acquired at ~01:31Z (lease to
09:31Z). Corrected in place before any result was recorded.

## Attempt 1 (01:32-01:40Z): reading the 36 answers

Drafts fetched and digest-checked (all ten equal to their registry pins); Ghostscript was installed
for pdfwrite; `pdftotext -layout`. The text layer drops the letter c and the fi/ff/fl ligatures, so
readings were compared by eye and, in tools/check.py, with those letters removed. `tools/draftans.py`
prints the start of a numbered answer (for pf3b, 7.2.1.4's answers come before 7.2.1.5's).

Result (`data/verdicts.tsv`, column `draft_pdf_page` is the PDF page of the rendered draft, not a folio):
- 32 rows raised to `observed`: 19 by rule `reading` (the entry's old reading is in the same-numbered
  answer of the section's draft), 6 by rule `anchor` (the replaced illustration, display, first lines,
  final reference or part (e) is there), 7 by the weaker rule `subject` (the draft answer is the same
  answer on the same object, but the replaced text is not quoted or differs: :53, :58, :60, :63, :90,
  :94, and :49 below).
- :49 is moved, not just raised. Its head says "the first answer 3": p.514 carries two answers
  numbered 3. pf0a's Section 7 answer 3 is an unrelated cycle answer, and the publisher's free sample
  of Volume 4A (research/errata/err4a/data/sources.tsv:v4A_pages_i-16.pdf, re-fetched, digest equal
  to the pin) prints exercise 3 of the Notes on the Exercises as the 3-sphere statement that the
  Poincare-Bing-Perelman references answer; all4a-pre.ps.gz:228 already places those references in
  `v4a:notes-on-exercises:ans-3`. Unit and item are corrected to that answer and its summary says so.
  **This used a source the frozen rule did not list** (the rule said 4A was not read; the free sample
  was overlooked): recorded here as a rule extension after seeing the draft, not as a frozen-rule
  verdict. Without it the row would stay provisional and its unit would be known to be wrong.
- 4 stay `provisional`: :54 and :55 (pf0a's answers 47 and 54 are on other subjects and the draft
  never cites Geometrie der Gewebe or the Word Ways list, so 4A renumbered Section 7's later
  exercises); :76 (pf2a answer 10 is the Chinese-ring history but has no De Viribus Quantitatis
  citation); :80 (pf3a answer 55 has no part (b)).
- Changed after first writing: :61 was first marked `reading`; its entry is a replacement with no
  quoted old text, so it is `anchor` (tools/check.py flagged it).
- Observations along the way: the 4A text of answer 30(d)/31(d) in 7.2.1.6 indexes footprints to n-1
  where pf4a has n; 7.1.2 answer 55's cost of formula (37) is 30 in pf0c, 29 in 4A before the
  entry, 28 after; the entry's elided "minimum-first method" (:59) is "minterm-first method" in pf0c.

Checks: `tools/check.py` re-reads all 36 verdicts (head unique and page equal to the row; answer
number equal to the item where the head names an answer; standing applied; for the 19 `reading`
rows, the normalised old reading found automatically in the draft answer's first 120 lines; short
probes such as 'yes' or '250' are weak, the hand reading is primary): 0 problems. The diff touches
only p514-817.tsv: 32 standing cells, and :49's unit, item, standing and summary.
`software/validate/validate.py`: 0 problems; `frontier.py check`: 0 errors; vendored digest unchanged.

Not changed (outside this investigation's paths): inventory/units/v4a/7.toml says "89 errata rows
locate here" and notes-on-exercises.toml "5 errata rows"; after :49 moves those counts are 88 and 6
if they count err4a and all4a-pre rows together. Left for the next unit-record pass.
