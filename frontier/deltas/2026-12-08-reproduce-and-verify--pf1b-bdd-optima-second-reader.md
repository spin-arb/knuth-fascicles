claim: reproduce-and-verify--pf1b-bdd-optima-second-reader (with fascicle-inventory--pf1b-bdd-optima-notes)
by: claude-code
outcome: done
evidence: research/verify/pf1b-bdd-optima-second-reader/{README.md,findings.tsv,tools/,data/}; inventory/concepts/theorem-7-1-4x.toml, inventory/concepts/master-profile-chart.toml (8 items, evidence notes only)

**What was asked:** take one, preferring second readings of provisional computed content in pf1b and v4f2. pf1b's BDD multiplication data (p.46 Tables 1-2, p.38 h25, p.47's Bmin(Z_n) row) and the first reading's two Table 2 counterexamples rested on one programme's runs.
**What I found:** Every claim reproduces under code that shares no method with the first reading: an apply-built ROBDD package, a truth-table subfunction count, and a numpy subset programme checked against every ordering's BDD for n <= 4.
- Table 1's 756, 6791, 21931, 866283 and h25's 2090, 35441 are attained; only the rank reading of the notation (rank 1 at the root, operands most significant bit first) attains anything, of six readings tried.
- Table 2's 8x8 best ordering gives 9944, not 9700, and its 12x12 worst gives 4209095, not 4224195, under both evaluators. Both repairs (second operand row reversed; x11 x23 exchanged) attain the printed sizes, and the transposition searches match exactly (none of 120; one of 276).
- 9700 and 28678 are the exact extremes of the 8x8 base, so only the printed best ordering is at fault.
- Bmin(Z_n) is exact for n = 1..9, and Bmax and optimal-ordering counts agree; the 2^(6n/5) row is rounding.
**What changed:** new research/verify/pf1b-bdd-optima-second-reader; eight items in two pf1b concept records gain a dated second-reading note. No standing changes: the computed items stay provisional (now reproduced), and printed ones were already observed.
**What's next:** exact Bmin(Z_10..12) and h25 optima by a second programme (a C port of tools/fs_dp.py would bring n = 10 within a session). The Table 2 slips concern the 2008 draft only: err4f1 and err4a have no entry and no free printed copy exists, so no report is proposed. v4f2's provisional computed content is the remaining preference.
**Caveats:** orderings typed from renders by me; n >= 10 optima and 12x12/16x8 base optima not re-run.
**Incidents:** none.
**Utility:** 2 | pf1b's two printed-table counterexamples and the Bmin row now rest on two independent exact computations.
