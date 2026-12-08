claim: fascicle-inventory--pf5a-mpr-concepts
by: claude-code
outcome: done
evidence: research/inventory/pf5a-mpr-concepts/{LOG.md,tools/build_concepts.py}; inventory/concepts/ (37 new records); inventory/units/pf5a/mpr.toml; frontier/surface.tsv row pf5a; sources/registry.tsv:fasc5a.ps.gz

**What was asked:** take one, preferring fascicle sections and concepts not yet recorded. Every section had a unit record, but Mathematical Preliminaries Redux, the probability primer that opens Volume 4B, had `defines = []`, and no concept record named a single notion from it.

**What I found:** MPR defines or names 37 reusable concepts, each now a record located page by page in the free pre-fascicle 5a: probability space, random variable, k-wise independence, conditional probability and expectation; the Markov, Bienaymé-Chebyshev, Jensen, first and second moment, Ross conditional-expectation, maximal, Kolmogorov, Hoeffding-Azuma, union, Cantelli and Paley-Zygmund inequalities; martingales, fair sequences, sub/supermartingales, stopping rules and the optional stopping principle, Doob martingales and the method of bounded differences; Pólya's urn and the game Ace Now; almost surely and Knuth's quite surely; and the named exercise results (FKG inequality and four functions theorem, Wald's equation, coupling, minwise independent permutations, combinatorial nullstellensatz, relative entropy, importance sampling, nontransitive dice). 121 content items, all observed, with formulas, hypotheses, proofs in outline, worked examples and Knuth's citations.

**What changed:** 37 files in inventory/concepts/; `defines` on inventory/units/pf5a/mpr.toml; surface row pf5a. `importance-sampling` now exists, so the dangling relation from `backtrack-cost-estimation` resolves and its validator baseline row was removed.

**Accuracy:** 12 seeded content items re-read on page images (pp.1, 3, 5, 6, 7, 8, 9, 10, 12, 19, 22, 36): 12 agree. Author's check; a second reading is open.

**What's next:** facets for the 37 records (MSC2020 probability-theory classes, Wikidata, Wikipedia, each verified against its authority) in classification-crosswalk; `occurs_in` links from 7.2.2 and 7.2.2.9, which cite MPR exercises 48 and 124; the exercise-semantics sidecar for MPR's 131 exercises.

**Caveats:** pages are the 2019 draft's; the printed v4b/v4f5 MPR pages are not freely available. Aliases are limited to names the draft prints. Person targets are `person:` ids only.

**Incidents:** Ghostscript was absent from the container and was installed with apt; no other obstruction.

**Utility:** 3 | the first concept layer for the probability toolkit Volume 4B relies on throughout; 37 previously unrecorded concepts.
