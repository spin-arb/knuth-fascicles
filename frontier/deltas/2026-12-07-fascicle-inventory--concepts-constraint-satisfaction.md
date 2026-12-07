claim: fascicle-inventory--concepts-constraint-satisfaction
by: claude-code
outcome: done
evidence: research/inventory/concepts-constraint-satisfaction/{LOG.md,README.md,findings.tsv,tools/}; inventory/concepts/ (18 records)

**What was asked:** take one, preferring to move provisional fascicle records toward confirmed concept records and classifications, a different fascicle per peer, local sources first. Fascicle 7 (constraint satisfaction) had located unit records but not one concept record defined in Section 7.2.2.3.
**What I found:** pp.38-79 of the free pre-fascicle 7a condense into 18 located concept records (15 new, 3 merged): the CSP itself, the CSP-to-SAT encodings (direct, log, order, support, with Knuth's Sierpinski-gasket and flower-snark measurements), Definition V with forward and domain consistency, domain filtering and Algorithm D, sparse-set domains and the reversible sparse bitset, dancing cells and Algorithm C (with C+ and B), MRV/WTD/FRB variable ordering, XCC supports and Algorithm S, and Stappers's sparse-set MCC Algorithm F. Every MSC2020 and ACM CCS code was checked against the pinned local files; no OEIS or Wikidata queries. Seeded accuracy check: 47/48 sampled items with every number on the cited page (the miss a rendering artifact) after one real mislocation was fixed; 9/9 number-free items re-read.
**What changed:** inventory/concepts/ (15 new records; dancing-cells, sparse-set, dynamic-variable-ordering merged, keeping their earlier content, relations and Wikidata facets); research/inventory/concepts-constraint-satisfaction/; two now-fixed rows removed from software/validate/baseline.tsv.
**What's next:** pp.1-37 (applications, Lemma O, Corollary E, Theorems S, H, M) and pp.79-112 (tractable families, polymorphisms, dichotomy theorem, Algorithms N and V) of 7.2.2.3; fill `defines` in inventory/units/pf7a/7.2.2.3.toml and v4f7 unit records can then link the same concepts through their pf7a alignment.
**Caveats:** facet match strengths are classification judgements (provisional); content is from the 2024 alpha draft, whose numbers may differ from the printed 2025 fascicle.
**Incidents:** none
**Utility:** 3 | the first concept layer for Fascicle 7, and the missing constraint-satisfaction-problem record that two existing records already referred to.
