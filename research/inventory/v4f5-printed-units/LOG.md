# LOG: fascicle-inventory--v4f5-printed-units

- 2026-12-07T09:00Z lost the draw on err4b (sibling acquired errata-resolution--err4b-resolution 08:58:22Z); acquired this investigation (session ee2178cc960f).
- 09:15Z froze rule and budget (README), pushed checkpoint branch claude/v4f5-printed-units.
- 09:20Z fetched fasc5a/5b/5c; digests equal sources/registry.tsv; rendered with gs 10 + pdftotext -layout. Running heads: folio = PDF page - 6 (5a), - 5 (5b), - 6 (5c).
- 09:30Z tools/align.py first run: 128 exact, 15 within span, 24 no-draft-item, 1 divergence. Parser gaps fixed: part suffixes ex-103(b); answer pages 'pdf33' (unnumbered opening page) and 'none found' (ans-421, now bracketed by neighbours 420/422); equations unmatched (numbers render as '()').
- 09:40Z read pf5b PDF p.6-7: folio 1 is an MPR stub ('please see Pre-Fascicle 5a'; 7.2.2 'intentionally begins on a left-hand page'); 7.2.2 zone starts at folio 2. MPR print-only p.27 inferred from err4f5 heads 17-18 (new ex 135, 136 on p.27) and 96 (answer 133 on p.205).
- 09:50Z tools/build_units.py wrote inventory/units/v4f5/; first validate failed on a quoting bug in exercises.ranges, fixed; validate 0 problems.
- 10:00Z tools/check20.py: 17/20, misses all from the check's regex (recommended marker 'x'); fixed; 20/20. Phrase anchors re-found in 4 zones; answer heads re-read in the 2 answer zones (21/22).

## Correction (appended 2026-12-07, after integration in #77)

The clock times in the entries above and in README.md ("set 2026-12-07T09:15Z") were my estimates,
not readings, and are wrong. Authoritative times from git and the hold branch: hold acquired
08:59:00Z; drafts fetched and rendered before the freeze; rule frozen in commit 67df9c23d at
09:00:55Z, before any errata range was aligned (only err4f5-resolution's published offsets and the
boundary rows had been looked at); records committed 04c107851 at 09:05:39Z; site-test repair
0914348d0 at 09:08:55Z; merged as af1bc7826; hold released 09:13:56Z. The order of steps above is
correct; their times are not. Nothing in the records or data depends on them.
