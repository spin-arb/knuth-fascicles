# all4a-pre: the provisional answer rows settled from the free pre-fascicle drafts

Investigation `errata-resolution--all4a-pre-draft-upgrade` (8 December 2026). The all4a-pre
inventory (errata-resolution--all4a-pre-resolution) left 203 of its 461 rows `provisional`: answers
whose section had been inferred from the list's numbering restarts, two answers to the Notes on the
Exercises, and p.96 line 6 on the 7.1.1/7.1.2 boundary. Reading the rows against the free
pre-fascicle drafts raised 197 to `observed`; one row's unit was corrected; 6 stay provisional,
each with a reason. all4a-pre is now 455 of 461 observed (was 258).

| product | content |
|---|---|
| `inventory/errata/all4a-pre.ps.gz/` | standing of 197 rows; :81's unit (p514-817.tsv, pv-280.tsv) |
| `data/verdicts.tsv` | 161 rows read directly: rule, draft and PDF page, what was read there (our words), standing, change |
| `data/bracket.tsv` | 36 rows settled by section bracketing (a logged rule extension, LOG.md) |
| `tools/entries.py` | pairs each inventory row with its entry in the rendered list (reading aid; output not committed) |
| `tools/draftans.py` | the numbered answers of each section's draft (shared helper) |
| `tools/match.py` | candidate locations of each replaced text in the drafts (reading aid) |
| `tools/apply.py` | applies verdict files to the TSVs (standing; unit where named), nothing else |
| `tools/bracket.py` | derives `data/bracket.tsv` after `apply.py` has applied the direct verdicts |
| `tools/check.py` | re-checks every verdict against the inventory, the rendered list and the drafts |

Result by rule (161 direct): 106 `reading` (the replaced text is in the same-numbered answer of the
section's draft), 16 `anchor` (the replaced or extended answer, step or paragraph is there), 14
`page-reading` (head names no answer; the replaced text is in the section's draft and no other),
25 `subject` (the same answer on the same object; 2 of them use the publisher's free sample for the
Notes on the Exercises), plus 36 `bracket`. No row needed `renumbered`.

Still provisional (need the printed volume): :308 (p.583 line 8, first page of 7.1.3's answers, no
reading found), :344 (p.621, the 7.1.3/7.1.4 boundary page; continues an answer the drafts lack),
:412 (7.2.1.2 answer 111's Hurlbert note, absent from pf2b), :419 (7.2.1.4 answer 27, an equation
reference only), :422 (7.2.1.4 answer 73, beyond pf3b's 72 answers for 7.2.1.4), :449 (p.817, the
quotations page).

Method, frozen rule and the logged extensions: [`LOG.md`](LOG.md). Statements: [`findings.tsv`](findings.tsv).

Rebuild: fetch all4a-pre and fasc0a, 0b, 0c, 1a, 1b, 2a, 2b, 3a, 3b, 4a, 4b (`.ps.gz`) into
`sources/cache/`, check digests against `sources/registry.tsv`, `zcat`, `gs -sDEVICE=pdfwrite` and
`pdftotext -layout` to `sources/cache/*.txt` (the sample as in research/errata/err4a/data/sources.tsv).
From the master before this investigation: `python3 -I research/errata/all4a-pre-draft-upgrade/tools/apply.py inventory/errata/all4a-pre.ps.gz research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv`,
then `tools/bracket.py research/errata/all4a-pre-draft-upgrade/data/bracket.tsv`, then `apply.py` with both
files (idempotent). `python3 -I research/errata/all4a-pre-draft-upgrade/tools/check.py` from the
repository root: 0 problems.
