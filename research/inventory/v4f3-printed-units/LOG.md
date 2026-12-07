# LOG: fascicle-inventory--v4f3-printed-units

Times are from `date -u` or the hold branch, not estimates.

- 2026-12-07T18:02:41Z acquired (session e0dabb3ee23d; hold branch), as a peer of swarm run
  20261207T180105Z-8a0fe0 with the shared preference for Fascicles 3-4 / Volumes 4A-4B. Chose v4f3:
  0% inventoried, both drafts already inventoried, offsets measured by prefascicles-3a-3b.
- 18:03Z README with the adopted rule (v4f5's, with per-section zones for pf3b) written before
  reading any range.
- fasc3a/3b fetched; sha256 equal the registry pins. Ghostscript installed from apt; rendered with
  pdfwrite and `pdftotext -layout`. Folio = PDF page - 4 (pf3a), - 5 (pf3b).
- Attempt 1: align.py (v4f2 tool restructured per section) with single offsets +0/+51/+36/+59:
  106 exact, 6 within span, 6 divergences, 8 no-draft-item. Kept as data/errata-anchors.attempt1.tsv.
- Re-reading the eight no-draft-items: equations (47) and (9) render as a bare "(n)" line, which
  the line-length filter dropped (relaxed to accept a bare "(n)"); the three fig-56 rows are a
  second "Fig. 35" in exercise 28 on folios 44-45 that the pf3b record lacks; answer 73 "(formerly
  72)" compared with draft answer 72 by its head. Re-reading the six divergences: 70 and 77 sit at
  +52, answers before and after at +51 -> attempt 2 splits the 7.2.1.3 answer zone by draft folio
  (fitted stretch provisional); exercise 34 is the draft's 104, answer 9's step V4 is the draft's
  answer 12, exercise 19 on p.54 stays unexplained.
- Attempt 2: 113 exact, 8 within span, 3 divergences, 2 no-draft-item (exercise/answer 111).
- build_units.py; validator first flagged sidecar standing "divergence" (not in the vocabulary):
  sidecar rows keep the offset page as provisional and point to the anchors file. Validator: 0.
- check20.py: 16/20, all four misses in the check's regexes; 20/20 after fixing them (README).
- 18:08:36Z records complete; validator 0 problems.
