claim: reproduce-and-verify--pf2a-debruijn-computed (with fascicle-inventory)
by: claude-code
outcome: done
evidence: research/verify/pf2a-debruijn-computed/{README.md,findings.tsv,tools/,data/}; 7 inventory/concepts records (7.2.1.1 de Bruijn and prime-string items)

**What was asked:** take one, preferring to reproduce and verify computed content such as Volume 4 Fascicle 2's computed claims, which no one had yet computed. Fascicle 2's Section 7.2.1.1 (pre-fascicle 2a pp.22-28 and answers 93-107, at the same pages in print) holds Table 1, exercise 104's word counts, the de Bruijn count and the R&D coroutine analysis; 15 record items assert them, 8 never executed by anyone.
**What I found:** all 15 agree under code written from the pinned draft's text, sharing nothing with the first reading. All thirty Table 1 entries were run through Algorithm A to 2^n distinct visits and checked by the order of x over GF(2). Each printed entry is the smallest; n = 22's draft pair fails (262141 visits) exactly as err4f2.textxt:27 says, and n = 32 has exactly the "eight different choices" p.23 claims, each also run to 2^32. Exercise 104: 1274 primes and 4483 nonprimes among the 5757 SGB words, abaca and rutty. The R&D family's worst case equals err4f2.textxt:105's 2 floor(lg n) + 2 nu(n) - 3 in all 40 (m, n) tried, and the draft bound it replaced fails at m = 2, n = 7.
**What changed:** 15 items' evidence gains a dated reproduction note; standing stays observed; four findings (Table 1's "smallest" is lexicographic; the draft activation bound is exceeded; Algorithm S never reads f's last value, so the literal f count is m times the printed cycle count).
**What's next:** 7.2.1.2's computed content (pf2b: Algorithm P/L/T counts, Sims tables, alphametics) is the remaining v4f2 computed block; answer 96(b)'s "usually" per-digit counts.
**Caveats:** asymptotic agreement is numerical up to n = 256, not a proof; Definition Q's preprime test searches extensions up to three letters.
**Incidents:** none.
**Utility:** 2 | Fascicle 2's 7.2.1.1 computed claims now rest on an independent computation, and one erratum is independently confirmed.
