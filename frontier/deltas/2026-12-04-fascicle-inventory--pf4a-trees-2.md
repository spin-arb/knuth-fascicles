claim: fascicle-inventory--pf4a-trees
by: claude-code
outcome: done
evidence: branch claude/pf4a-trees-operative; inventory/concepts/algorithm-7-2-1-6s.toml; research/inventory/pf4a-trees/{LOG.md (attempt 5),findings.tsv,tools/readback.py}

**What was asked:** after #35, close the gap its readback exposed: Algorithm 7.2.1.6S (all spanning trees in revolving-door order) was not usable from the records alone.
**What I found:** the algorithm's operative content is the arc representation plus four phases (contract the smaller-degree endpoint into the other while chaining parallel arcs; visit every parallel edge at the two-vertex bottom; uncontract exactly; delete-and-stack a non-bridge or restore the level's stack at a bridge), with a depth-first start tree and a breadth-first bridge test from answers 94-95. Recorded as six role-organised statements in our own words. A readback implementation written from them visits exactly 8, 16, 125, 10, 1, 192, 100352 and 5 trees on (48), K4, K5, C10, P10, 3x3 and 4x4 grids and a doubled-edge multigraph (100352 is Table 5's count), in revolving-door order, and restores the arc structure (answer 93); on the arc table printed for (48) the order is prt, prs, qrs, qrt, qst, pqt, pqs, pst.
**What changed:** inventory/concepts/algorithm-7-2-1-6s.toml (+6 content statements, 183 in the layer); research/inventory/pf4a-trees/ LOG attempt 5, findings, readback.py (61/61 checks); surface row count.
**Checks:** validate.py 0 problems; build.py citation and authority checks pass; accuracy_check.py seed 20261204 25/25; readback 61/61.
**What's next:** Algorithms M and F (prune-and-graft and series-parallel revolving door) still lack their full control rules; answer Algorithms G, A, I uncondensed; MSC extract regeneration (15 codes).
**Caveats:** the readback was written by the same reader who wrote the statements, after re-reading the pages, so it is evidence of sufficiency, not an independent test.
**Incidents:** none.
**Utility:** 2 | turns the section's most intricate algorithm from a described mechanism into one an agent can run from the inventory.
