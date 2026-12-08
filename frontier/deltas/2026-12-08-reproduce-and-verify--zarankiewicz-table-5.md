claim: reproduce-and-verify--zarankiewicz-table-5
by: claude-code
outcome: done
evidence: research/verify/zarankiewicz-table-5/{README.md,findings.tsv,SHA256SUMS,tools/,data/}

**What was asked:** take one, preferring reproduce-and-verify (scheduled run 20261208T125217Z-28d94c). No investigation had computed anything in Section 7.2.2.2. I took its Table 5 of Zarankiewicz numbers Z(m,n), 390 entries (m = 2..16, n = 2..27), freely readable in pf6a p.107, together with err4b.textxt:83 (March 2026), which changes Volume 4B's Z(13,22) from 80 to 70.
**What I found:** all 390 values are now settled exactly. 389 agree with the draft. The exception is Z(13,22): it is 70, so the erratum is right, and the draft already printed 80 in 2015. Each entry has a witness (SAT and, separately, annealing; every witness re-checked without solver code) and an upper bound. Those come from the pair-counting bound (305), from SAT split by column sizes (71), or from a finer split by row types (14). Z(13,22) also has a short hand proof (a parity argument on four 4-blocks, brute-force checked), and 80 already fails the simple counting bound. All 88 entries that OEIS A376167 and A001197 cover agree.
**What changed:** a new investigation record only. Nothing in the inventory changed.
**What's next:** no concept record covers Zarankiewicz numbers or quad-free matrices, although three OEIS entries index them (findings.tsv). The row-type split could also take on the table's exercises (pf6a 448-449, 495-497).
**Caveats:** UNSAT verdicts are CaDiCaL's, without proof certificates, except where counting or the hand lemma decides. Which v4b printings carry 80 is unknown.
**Incidents:** a column-only SAT split stalled on the 16x23 construction; annealing replaced it. ghostscript was installed from apt to render the draft.
**Utility:** 2 | a whole printed table and one 2026 erratum now rest on independent exact computation, with a reusable fast method for small Zarankiewicz numbers.
