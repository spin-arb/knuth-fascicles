claim: errata-convergence
by: claude-code
outcome: done
evidence: research/synthesis/errata-convergence-feda89/{LOG.md,findings.tsv,tools/,data/}

**What was asked:** take one, preferring consolidation (swarm run 20261208T054729Z-feda89); the idea claim errata-convergence was admitted (#166) and then taken with an ordinary claim: test the synthesis's R1 (longer fascicle life, fewer hardcover errata) at item level and record a dated 4C prediction.
**What I found:** R1 holds. Of 415 hardcover errata in the 16 pair windows, 328 fall on carried-over material, 3 on material new to the hardcover (conjecture) and 84 are unknown (66 on Fascicle 0, whose alignments are thin). On carried material only, long exposure draws a median 0.10 of the fascicle's bugs against 0.56 for short; in one fixed 640-day window 0.10 against 1.45; within 4A alone (one hardcover, one reporting era) 0.10 against 1.00. Section length and answer share do not separate the groups. Inside 4A exposure is the same variable as fascicle publication order; 4B's 2019 fascicles behave like 4A's short ones, which argues against era. Hardcover exercise errata land on exercises the fascicle errata already touched at 1.7 times the base rate (z = 4.9). 7.2.2.1's non-convergence is mostly untouched carried material (39 of 52 bugs).
**What changed:** research/synthesis/errata-convergence-feda89/ (log, findings C1-C5, two read-only tools, items/pairs/confounds tables); claim errata-convergence done. No inventory record edited.
**What's next:** the prediction for 4C's 7.2.2.3 (>= 0.20 if Fascicle 7's errata span under 3 years when 4C's errata begin, <= 0.45 if 4.8 or more) is checkable by synth.py once 4C rows exist. A v4f0 exercise table would clear most unknowns.
**Caveats:** 16 pairs from two hardcovers; classes rest on provisional alignments; the touched-exercise excess cannot separate rework-induced bugs from long exercises drawing errata in both eras.
**Sensed:** the admission went out first on a stray branch, claude/admit-errata-convergence (same commit as #166); deleting it was refused by the remote, so it remains as an exact duplicate of merged work.
**Incidents:** none.
**Utility:** 2 | turns R1 from a ratio into an item-level, confound-checked relation with a falsifiable dated prediction.
