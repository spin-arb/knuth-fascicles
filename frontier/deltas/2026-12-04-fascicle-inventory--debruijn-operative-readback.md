claim: fascicle-inventory--debruijn-operative-readback
by: claude-code
outcome: done
evidence: branch inventory/debruijn-operative; research/inventory/debruijn-operative-readback/{LOG.md,findings.tsv,readback-output.txt,tools/readback.py}; inventory/concepts/{prime-string,de-bruijn-cycle,algorithm-7-2-1-1f,algorithm-7-2-1-1r,algorithm-7-2-1-1d}.toml (enriched), algorithm-7-2-1-1s.toml and algorithm-7-2-1-1a.toml (new)

**What was asked:** operative readback (operative-extraction preference, pref swarm 2) of the de Bruijn / prime-string neighbourhood of 7.2.1.1: can a reader enumerate primes and build de Bruijn cycles from the inventory alone? Recover the missing bridges from pre-fascicle 2a.
**What I found:** the five existing records were existential only (no `content`). pf2a pp.22-28 and answers 93-108 supply complete machinery: Theorems P and Q, counts (59)-(60), unique factorization and Duval's scan, Algorithm F and its reverse, the rule that primes of length dividing n concatenate to the lexicographically least de Bruijn cycle, Algorithms R and D with their applicability conditions, and the almost-linear shift register (55)/Algorithm A. 41 located content entries now carry it; an execution written from those entries reproduces all 31 printed values checked, and independently confirms err4f2.textxt:27 (the draft's n = 22 pair (1,7) is not primitive: period 262141).
**What changed:** 5 records enriched, 2 new (Algorithms S, A); investigation log with the before/after readback table, findings and the check script.
**What's next:** residual gaps named in LOG.md: condense answers 97-99 (R&D random access) with err4f2:106-109 applied; 108's full proof; add algorithm-7-2-1-1s/a to the pf2a unit's `defines`; answer 92.
**Caveats:** content cites the 2004 draft; corrections known from err4f2 are flagged in the entries. Facets on the two new records are provisional judgements.
**Incidents:** none. Lost the Beneš slug to a sibling by a minute and chose this distinct neighbourhood.
**Utility:** 3 | the de Bruijn constructions of 7.2.1.1 become executable from the inventory, with a reusable readback-table pattern for the preference.
