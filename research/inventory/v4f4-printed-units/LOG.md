# LOG: fascicle-inventory--v4f4-printed-units

Append-only. Clock times are from the session's shell (`date -u`) where given.

- 2026-12-07T18:03Z acquired (session c322d7411693) as a peer of preference swarm run 20261207T180105Z-8a0fe0, after a lost draw on v4f3-printed-units (held by another peer). Rule adopted from v4f2-printed-units (README).
- fasc4a/4b fetched; sha256 equal to the registry; glyph-repaired, rendered; folio = PDF page - 6 (pf4a), - 5 (pf4b).
- align.py (v4f2 tool, pf4 parameters; offsets pf4a +2/+30 estimated from four item rows, pf4b +48/+78 from pf4b-history): 38 exact, 5 within span, 1 divergence (err4f4.textxt:66).
- :66 read in the errata TeX: '45, continued' at the foot of p.105, a continuation; verdict 'continuation' (CONTINUATIONS in align.py), no divergence remains.
- page_reading.py on the 11 item-less 7.2.1.6 rows: 11/11 on the predicted folio.
- p.1 (err4f4.textxt:8) compared with err4f2/err4f3 page-0 rows: same-day same change; recorded as conjecture in v4f4:7.
- build_units.py; validate 0 problems.
- check20.py seed 20261207: 18/20 (tables matched at first text reference), 20/20 after caption matching; seed 7: 17/20 (figure references, untitled answer algorithms), 20/20 after caption and step-label matching; --all 369/376, then 374/376 after caps EXERCISES, 'n. N1.' answer-step labels and '14.ABC' answers, 375/376 after folding ligatures/diacritics in run-in heads (letters only lost the digits of 'After 1950'), 376/376 keeping digits. Checker fixes only; records unchanged.
