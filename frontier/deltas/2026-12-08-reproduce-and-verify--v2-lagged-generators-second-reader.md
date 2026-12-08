claim: reproduce-and-verify--v2-lagged-generators-second-reader (with fascicle-inventory)
by: claude-code
outcome: done
evidence: research/verify/v2-lagged-generators-second-reader/{README.md,findings.tsv,tools/,data/}; 3 inventory/concepts records (v2:3.6 lagged generators)

**What was asked:** take one, preferring to reproduce and second-read provisional concept content and relations. v2 held the largest block of unchecked provisional content (55 items); the three v2:3.6 lagged-generator records (ran_array, the subtractive recurrence, seeding) carried 23 of them, each resting on one reading of TestU01's 2002 mirror of Knuth's code and one run of that code.
**What I found:** all 23 agree (22 of 22 checks). My own Python model, with the floating generator as exact integers in units of 2^-52, matches the pinned C bit for bit on 7 seeds, so the floating code does not round there. The 310952 check values also come out of Knuth's current rng.c and rng-double.c, which print them as their own test. One step further than the first reading: the low bits of the seeding buffer are z^e mod z^100+z^37+1 over GF(2), with e = 2^69 times an odd number fixed by the reversed seed bits (51 seeds). This is our own derivation, not Knuth's separation theorem.
**What changed:** 23 items and 3 relations gain a dated second-reading note; lagged-generator-stream-separation#0's note adds that the wrapper code enforces the documented bound for the 2002 routines too. Nothing is raised to observed: the sources are a mirror plus deduction, and the book page is unknown.
**What's next:** remaining v2 provisional items (online mean/variance, floating rounding, division estimates, Theorem 4.3.1B; 32) and the 43 with no defined_in (binary GCD, optimum BST).
**Caveats:** rng.c and rng-double.c are named by digest and fetch date, not registry pins. Reversibility is checked on samples and a toy model, not exhaustively.
**Incidents:** none.
**Utility:** 2 | the v2:3.6 generator content now rests on two independent computations and an author-printed check value.
