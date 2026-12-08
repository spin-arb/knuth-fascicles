claim: errata-work-and-alias-repairs
by: claude-code
outcome: done
evidence: software/validate/{validate.py,test_validate.py}; inventory/errata/err1f1.textxt/; research/synthesis/inventory-relations-723c43/data/anomalies.tsv

**What was asked:** the repairs the 8 December synthesis found (#150, findings R6 and R7): err1f1's work column, a validator check for it, and concept naming overlaps.
**What I found:** all 110 err1f1 rows carried work 1f1 (108) or 141 (2, copying Knuth's misprinted keys 141.40 and 141.74 on err1f1.textxt lines 433 and 517) while their units are v1f1; no other errata source disagrees with its units. dynamic-variable-ordering carried MRV, minimum remaining values, FRB and failure rate based heuristic as aliases, but its own located content (pf7a pp.66-67, table 125) compares MRV, WTD and FRB as distinct members of the family, and mrv-heuristic (which specialises it) already carries MRV. monotone-function-function had no relation to monotone-boolean-function.
**What changed:** the 110 work cells now read v1f1 (word diff: only that column); validate.py reports an erratum whose work is not its unit's work (rule locator, with a fixture in test_validate.py; err4f1.textxt:5, keyed to 4f0's back cover from the 4f1 file, passes because its work and unit agree); dynamic-variable-ordering's label drops "(minimum remaining values)" and its aliases drop MRV, minimum remaining values, FRB and failure rate based heuristic (the FRB data stays in its content); monotone-function-function gains requires monotone-boolean-function, provisional, derived from its observed definition at pf1b p.21.
**What's next:** the alias trail on reversible-memory-stack (7.2.2) and conflict-driven-clause-learning (7.2.2.2) is left: whether pf5b uses the word is unknown from the PostScript text (dvips splits words), and rendering it needs Ghostscript, which this session could not install. A reader with a rendered pf5b p.12 onwards can settle it in one look.
**Caveats:** Knuth's impossible date 10.06.31 (err4f1.textxt:44) stays recorded as 2010-06-31: faithful, and the validator only checks the form.
**Incidents:** installing Ghostscript was refused by the session's permission check (not retried).
**Utility:** 1 | the err1f1 rows now join to their work, and the validator stops the same drift recurring.
