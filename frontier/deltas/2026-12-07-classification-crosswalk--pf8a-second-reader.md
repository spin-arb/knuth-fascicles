claim: classification-crosswalk--pf8a-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/pf8a-second-reader/{README.md,LOG.md,findings.tsv,data/check-a.tsv,data/facet-verdicts.tsv,data/relation-verdicts.tsv,data/probe.txt,tools/}; inventory/concepts/{algorithm-7-2-2-4b,algorithm-7-2-2-4c,algorithm-7-2-2-4e,algorithm-7-2-2-4e-plus,algorithm-7-2-2-4f,algorithm-7-2-2-4h,algorithm-7-2-2-4w,hamiltonian-cycle-problem,knights-tour,shift-and-save-or-bump-digraph}.toml

**What was asked:** take one, preferring to move provisional fascicle records toward confirmed concept records and classifications, one fascicle per peer, local sources first; I took pre-fascicle 8a (Section 7.2.2.4), whose ten concept records were all-provisional in their facets.
**What I found:** all 42 facet codes are in the pinned MSC2020 and CCS files or the saved Wikidata answers; on reading the cited pf8a pages, 41 placements agree and one is corrected (CCS Backtracking on Algorithm H, relatedMatch to broadMatch). Of 25 relations, two provisional ones are stated by the text (B is a variant of H, p.32; C's clauses specify a cycle cover, p.40), one observed one is not (Algorithm W as printed does not backtrack, p.7), and two locators were a page off.
**What changed:** 41 facets and 2 relations raised to observed by this second reading, with evidence naming the checked file and page and keeping the match strength a classification judgement; 1 facet match and 1 relation standing corrected; 2 locators corrected; 8 new provisional facets (Algorithm E, knight's tour, Hamiltonian cycle problem) and 1 new observed relation (E+ applied to open knight's tours, exercise 210).
**What's next:** a reader to confirm the H broadMatch, the W demotion and the 8 new facets; the same tools (check.py, apply.py, probe.py) on another pre-fascicle's concept set; the unit record and exercise table for pf8a:7.2.2.4 were outside this claim.
**Caveats:** raising a classification judgement to observed follows inventory/README.md (a second participant checking the primary source); the match strength remains a judgement and the evidence says so. Wikidata answered HTTP 429 to the one fresh call; all Wikidata checks used saved answers.
**Incidents:** none
**Utility:** 2 | a whole pre-fascicle's concept layer read against its draft, with reusable check and apply tools.
Accuracy: 15/15 scripted page probes after writing; 42/42 codes mechanically verified. Inventory: 0 problems, 14 baseline accepted. Frontier: 0 errors/warnings.
