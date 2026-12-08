claim: classification-crosswalk--mcr-msc-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/mcr-msc-second-reader/{README.md,LOG.md,findings.tsv,data/,tools/}; inventory/concepts/ (55 files)

**What was asked:** take one, preferring a second reading of the provisional MSC placements from missing-concept-records (#176), swarm run 20261208T071519Z-68abff. Range: the 87 MSC2020 facets on its 55 new records (the only facets they carry).
**What I found:** all 87 codes verify in the pinned MSC_2020.csv. Reading the cited pages of pf1a, pf2b, pf3a, pf3b, pf5c, pf7a and pf9b (all digests matched), 79 placements agree. Two records had primary and secondary classes inverted: binary-tree-traversal (a visiting order, so 68P05 broad and 05C05 related) and bonferroni-inequalities (answer 37 bounds counts, so 05A20 broad and 60E15 related). Four placements rest on facts the pages do not state (set cover's optimisation, 90C27; Twelvefold Way closed forms, 05A10; theta series, 11F27; compositions under 05A17, whose authority text names only partitions). One the first reader asserted without a page is supported by one: Dedekind's eta on pf3b p.8 backs jacobi-cube-identity's 11F20.
**What changed:** 79 facets provisional to observed; 4 matches corrected (provisional); 4 held with notes; the first reader's evidence kept in front of each. No code added or removed, so codes.tsv is unchanged.
**What's next:** a further reader for the eight provisional facets; Wikidata/Wikipedia facets for these 55 records; hardy-ramanujan-rademacher-formula could take 11F20 (Dedekind sums, pf3b p.8); pf3b answer 14's "odd permutation" (p.52) is an errata lead against the printed Volume 4A.
**Caveats:** match strength remains a classification judgement; Table 1 of pf3b was read from a rendered page image because its cells do not survive text extraction.
**Incidents:** none
**Utility:** 2 | a second-read classification layer for the partition-theory records of 7.2.1.4 and two inverted placements fixed.
Accuracy: 87/87 codes before and after writing; 60/60 scripted page probes. Inventory: 0 problems. Frontier: see check.
