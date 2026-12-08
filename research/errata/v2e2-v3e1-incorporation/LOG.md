# errata-resolution--v2e2-v3e1-incorporation: log

Run 20261208T101512Z-22fd87. Takes the #184 handoff: 719 of 725 err2-2e rows have
`incorporated = unknown`; err3-1e has 702 of 705 unknown. err1-2e (resolved 8 December) already
records bugs and amendments as `v1 3rd ed. (implied by the list's introduction; not checked row by
row)` and plans `unknown`; err2-2e and err3-1e had no such rule.

## 10:35Z sources (digests match sources/registry.tsv)

err2-2e.ps.gz 9796122b..., err3-1e.ps.gz 769f36bf..., err1-2e.ps.gz (comparison only),
2-appc.ps.gz 09977f54..., 3-appc.ps.gz c61b47da..., all2-prepre.ps.gz 19e5566f...,
all2-pre.ps.gz 8da7b170..., taocp.html bf8700b1... (registry row taocp.html, same digest as pinned
4 December). Rendered with `gs -sDEVICE=pdfwrite` and `pdftotext -layout`.

Evidence read before freezing (introductions and the catalogue only, no row bodies):
- taocp.html, errata sections for Volumes 1, 2 and 3: Knuth describes err1-2e, err2-2e and
  err3-1e each as listing "the main changes between" the earlier edition and the next (v1 2nd to
  3rd, v2 2nd to 3rd, v3 1st to 2nd), archival and not kept up to date.
- err1-2e (April 1997) and err3-1e (February 1998) introductions say Knuth did not digest the
  newer research literature "in the third edition" / "in the second edition"; i.e. the list is what
  he did do for that edition. err2-2e's (September 1997) says "I'm not doing that now" and has no
  such sentence, so for Volume 2 the catalogue note is the only collective statement.
- Plans are, by each list's own definition, intentions not yet fleshed out; one err2-2e plan
  (row 216, eliminate Section 4.2.3) was demonstrably not carried out, and three err3-1e plans
  (6.2.5, 6.6) were not.

## 10:40Z frozen rule (before reading any row against Appendix C or contents)

R1 (class rule). For err2-2e and err3-1e rows with `incorporated = unknown` and kind `bug` or
`amendment`, set
- err2-2e: `v2 3rd ed. (Knuth's catalogue note: taocp.html lists this file as the main changes
  between the 2nd and 3rd editions; not checked row by row)`
- err3-1e: `v3 2nd ed. (implied by the list's introduction and taocp.html's catalogue note; not
  checked row by row)`
Plans stay `unknown` unless T2 decides them. Rows already decided keep their values. No other
field of any row changes.

T1 (falsification test of R1, applied before R1). Every bug/amendment row whose head or summary
introduces or renames a lettered Algorithm, Program, Theorem, Lemma or Corollary of a section (a
named item that the next edition's Appendix C would list) is a test row. For each, look the item
up in the next edition's Appendix C (2-appc for v2, 3-appc for v3), allowing for a renaming the
same list states. Outcomes: listed (corroborates), absent (contradicts), indeterminate (item not
identifiable). Decision: if contradictions exceed 10% of determinate test rows, R1 is not applied
to that file and the result is recorded as a dead end; otherwise R1 is applied, and every
contradicted row stays `unknown` with the contradiction recorded in data/. Corroborated rows get
the Appendix C reading (`... (Appendix C lists Algorithm 4.3.3T ...)`) instead of the class value.

T2 (plans). Each plan row whose subject is a section, subsection, named algorithm or theorem is
decided against the next edition's contents scan (v2-contents-scan / v3-contents-scan) or
Appendix C when that settles it either way; otherwise `unknown`.

Checks before integration: an independent checker re-derives every changed value from base rows
(git show) and the data tables and confirms no other field changed; re-read of 20 random R1 rows
(seed 20261208) confirms kind; T1 table re-read in full. Budget: this session.

## 11:05Z T3 added before reading the 3rd-edition lists for it

T3 (notation plans). A plan to adopt a notation (two-dot half-open intervals, rows 153 and 721;
continuants K_n, row 290; digit indices n-1 down to 0 in 4.3.1, row 224) is decided carried out
when an entry of all2-prepre or all2-pre shows the 3rd edition's own text at the planned locus
(the section, or for "throughout" any locus) using the planned notation, in the text the entry
replaces. Absence decides nothing; the replacement text of a 3rd-edition entry is not evidence
for the 3rd edition's printing.

## 11:20Z T1, T2, T3 and application

Bodies segmented by `tools/segment.py` (728 and 708 head lines, paired one to one with the heads
tables; one garbled err3-1e head, ord 124, paired by position). `tools/lettered.py` lists lettered
items in bug/amendment bodies against Appendix C: err2-2e 72 references listed, 1 absent (a Volume 1
theorem, 2.3.4.2G, out of volume); err3-1e only 7 resolvable to a section (its units are coarse).
Step-letter scan (`X1. [`) found the introductions; tested rows in data/t1.tsv.

- **err2-2e:** 3 determinate (164, 639, 706), all listed; 288 indeterminate. R1 applies.
- **err3-1e:** 5 test rows, sections by topic for 4 of them; 4 listed, 1 absent (632, Andersson's
  algorithm U in answer 42; Appendix C has no 6.2.2U). 1 of 5 exceeds 10%: R1 not applied. A strict
  reading (section only from recorded unit or an explicit section number) leaves at most 1
  determinate row and no test; either way no change to err3-1e. all3-prepre and all3-pre (digests
  match) do not mention Andersson or steps U1-U6.
- **T2:** none of the 15 err2-2e plans names a section, algorithm or theorem the contents or
  Appendix C settles (203 and 373 plan revisions of 4.2.1 and 4.6.1 whose titles stand either way).
- **T3:** no 3rd-edition list shows old text in a planned notation; [0..1) and K_n appear only in
  replacement text (all2-prepre new exercise 3.4.2-19; all2-pre new exercise 4.5.3-52, which
  says K_n is used "as in exercise 42 and other exercises": a lead, not a decision).

`tools/apply.py --apply`: 704 rows (702 R1, 2 T1). Exactly 704 lines changed in five files.

## 11:30Z checks

- `tools/check.py origin/master` (separate code; compares every cell of both row sets with the
  base by `git show`): 704 changed cells, all `incorporated`, all formerly `unknown` bug/amendment
  err2-2e rows, values as the rule, err3-1e unchanged; 0 problems (a first run flagged row 288 as a
  checker error: indeterminate T1 rows take R1; the checker was corrected, not the data).
- Re-read 20 random changed rows (seed 20261208) against the rendered list: kind 20/20 (bug flag
  x on all 4 bugs, no plan leaders on the 16 amendments).
- T1 table re-read in full against 2-appc and 3-appc renderings: 9/9.
- `software/validate/validate.py` 0 problems.
