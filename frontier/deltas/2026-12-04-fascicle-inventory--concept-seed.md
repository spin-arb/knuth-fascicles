claim: fascicle-inventory--concept-seed
by: claude-code
outcome: done
evidence: branch inventory/initial-research-surface; inventory/concepts/ (48 files); research/inventory/concept-seed/concepts_seed.py

**What was asked:** seed the concept layer from the located pf8a/pf9b units and Knuth's programs page, with typed relations carrying standing and locators.
**What I found:** 48 concepts across the Hamiltonian-cycle algorithms of 7.2.2.4, the exact-cover (7.2.2.1X/C/M/C$/Z) and SAT (7.2.2.2A/B/C/D/L/S/W) families, decision diagrams, backtracking and the 7.2.2.8 puzzle families; 79 relations, 60 observed with a page or catalogue locator, 19 provisional (resting on Knuth's margin index hints or on our structural reading, e.g. 7.2.2.4B variant-of H from parallel step names). Algorithm 7.2.2.4C is stated to extend 7.2.2.2C (pf8a p.47); E rests on the transfer-matrix method (p.45).
**What changed:** inventory/concepts/*.toml (new); the generating table in research/inventory/concept-seed/.
**What's next:** second reading of the 19 provisional relations; classification-crosswalk against pinned MSC2020 / Wikidata / OEIS (every facet here is provisional); person records (Euler, Turing, Dudeney) and the missing targets named in each record's last comment line.
**Caveats:** 7.2.2.1/7.2.2.2 algorithm labels are the programs page's descriptions, not Knuth's 4B titles (not freely available). Wikipedia titles are unverified judgements.
**Incidents:** none
**Utility:** 2 | a first typed graph joining 7.2.2.1-7.2.2.4 and 7.2.2.8, ready for crosswalk and second reading.
