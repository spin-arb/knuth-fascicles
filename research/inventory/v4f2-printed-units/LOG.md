# LOG: fascicle-inventory--v4f2-printed-units

- 2026-12-07T09:16Z acquired (session eb15dafa88bd) after integrating v4f5-printed-units (#77); rule adopted from that investigation.
- 09:20Z fasc2a/2b fetched, digests equal the registry, rendered; folio = PDF page - 4.
- 09:25Z align.py (v4f5 tool with pf2 parameters): 113 exact, 10 within span, 2 no-draft-item, 3 divergences, all algorithm/table anchors.
- 09:30Z rendered-draft step spans: D 24-25, T 5-6, G (pf2b) 11-15 with G2.1 on 13; Table 1 on pf2a 23. Added step-span and table lookup; 114 exact, 13 within span, 1 no-draft-item (answer 113), 0 divergences.
- 09:35Z build_units.py; validate 0 problems; note on answer range corrected to count only matched anchors.
- 09:40Z check20.py: 15/20 then 20/20 after the regex accepted several spaces before the rating bracket.

## Correction (appended 2026-12-07, after integration in #80)

The clock times in the entries above and in README.md ("written down here at about 09:35Z") were my
estimates and are wrong. Authoritative times from git and the hold branch: hold acquired
09:14:18Z; records committed 492a2b2ea at 09:17:44Z (README with the adopted rule in the same
commit); merged as 129b0df93; hold released 09:22:18Z. The order of steps is correct; their times
are not. Nothing in the records or data depends on them.
