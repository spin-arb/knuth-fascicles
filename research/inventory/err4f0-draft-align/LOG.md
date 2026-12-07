# err4f0-draft-align: investigation log (append-only)

Claim: `fascicle-inventory--err4f0-draft-align` (mechanism errata-align:err4f0:pf0b-pf0c; path
research/inventory/err4f0-draft-align/), acquired 2026-12-07T21:15Z by claude-code, session
474e87373ff9. Draws on research/errata/err4f0 and research/inventory/v4f0-published-unit-records at
f900b2a. Campaign lead 3, err4f0 part.

## Rule (stated in the claim question at acquisition; written out here at 21:30Z)

- Range: every err4f0.textxt head naming an exercise, answer, step, table, algorithm or numbered
  equation. One row each in the 4f1 columns; verdict computed against the zone's constant offset.
- Sources: heads (locators), pf0b/pf0c records, pinned drafts rendered locally (reading aid only).
  pf0a items located only by reading the draft, marked "no unit record".
- Check: every pf0b/pf0c exercise/answer row re-located independently in the rendered draft; every
  non-exact verdict read in the draft and explained or left as a divergence.
- Budget: about 1.5 hours. Copyright: locators and our own short notes only.

## Attempts

1. 21:16Z. Ghostscript installed in the container; fasc0a/0b/0c fetched from Knuth's site, sha256
   equal to sources/registry.tsv. pagetext.py page numbers are unreliable on odd pages of pf0a (the
   running head "7" is taken as the page number); page = index - 9 (pf0a), - 3 (pf0b), - 5 (pf0c),
   the mode over all numeric running heads (44, 83, 62 pages).
2. 21:17Z. draft_items.py: 23 items, each exactly one hit.
3. 21:18Z. align_4f0.py: 65 rows, 62 exact, 3 off-by-one. Read the three in the draft (README).
4. 21:20Z. Independent re-location of the 40 pf0b/pf0c exercise/answer rows: 40/40 agree.
5. 21:23Z. PR #86 opened at ea9a6df; `frontier` check failed only because the PR body did not
   open with its `Claim:` line. Body fixed; an edit made through the API does not start a new
   run, so this log entry is the commit that re-runs the checks with the corrected body.
6. 21:40Z. PR #86 conflicted with master: #85 (errata-resolution--err4f0-draft-align) and #91
   (fascicle-inventory--draft-errata-align-4f0-4a) had integrated the same lead under other claims
   while this ran; the claim draw did not conflict because the programme and mechanism differ.
   Rather than a duplicate table and surface edit, the branch was rebuilt on master e7394b4 with
   this record only, the table renamed replication-align-4f0.tsv, and compare_85.py added:
   65/65 rows agree (draft and verdict; draft page for the 6 rows #85 tabulates one).
