claim: reproduce-and-verify--v2-stable-statistics-second-reader (with fascicle-inventory)
by: claude-code
outcome: done
evidence: research/verify/v2-stable-statistics-second-reader/{README.md,findings.tsv,tools/,data/}; 2 inventory/concepts records (online-mean-and-variance, floating-point-rounding)

**What was asked:** take one, preferring to reproduce and second-read provisional concept content and relations. The largest unchecked block left was the 18 items and 1 relation of the two Volume 2 stable-statistics records, all from one first reading of err2 entries 2.232 (Welford recurrence, (15)-(16)) and 2.234 (corrected rounding bound after (37)).
**What I found:** all 19 agree (23 of 23 checks). Exact-rational checks reproduce the prefix invariant, the increment identity, the residual-shift proof, the block-merge identity and its proof, and the shifted-moment identity; enumerated iid distributions confirm S_n/(n-1) is unbiased and S_n/n is not. Eleven small normalized rounding models (b in 2, 3, 10; p up to 4) satisfy the corrected bound at 458556 points with either tie choice, with equality at a binade-bottom midpoint. The binary64 example gives 5.0 against 0.0 for raw moments; a far shift on the same data gives -2147483648.0; a subnormal has relative error 1/3, outside the bound.
**What changed:** 19 items gain a dated second-reading note. Nothing is raised to observed: all are derivations, executions or conventions.
**What's next:** remaining unchecked provisional content: v2 division estimates (14), binary GCD condensation (12), pf0b (8), bdd middle-bit (5), pf0c (4); relations without a first-reading research path (31) and prefascicles 2a-2b (9). The printed p.232/p.234 text stays unread (no admitted free copy).
**Caveats:** finite domains only; the source is the errata replacement text, not the printed page.
**Incidents:** none.
**Utility:** 2 | the two Volume 2 floating-point records now rest on two independent computations and a fresh source read.
