claim: classification-crosswalk--pf0b-pf9b-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/pf0b-pf9b-facets-second-reader/{README.md,LOG.md,findings.tsv,data/check-a.tsv,data/facet-verdicts.tsv,data/relation-verdicts.tsv,data/probe.txt,tools/}; inventory/concepts/{algorithm-7-1-1e,corollary-7-1-1f,corollary-7-1-1q,lemma-7-1-1m,multilinear-representation,prime-implicant,subcube,theorem-7-1-1g,theorem-7-1-1q,algorithm-7-2-2-8p,delta-tree,fullswap,rookwise-connectivity,union-find}.toml

**What was asked:** take one, preferring to second-read provisional classification facets in pre-fascicles not yet second-read. pf1a, pf5c, pf12a and pf14a were held or blocked by live holds; I took the part of pf0b (7.1.1) and pf9b (7.2.2.8) that no live hold owns: 14 records, 37 provisional facets, 3 provisional relations.
**What I found:** all 37 codes are in the pinned MSC2020 and CCS files or the first readers' saved Wikidata answers. On reading the drafts (pf0b pp.6-56, pf9b pp.1-21, pf12a p.1), 33 placements agree; 4 do not: the prime-implicant record's Wikidata/Wikipedia 'Implicant' facets are broader, not close; Algorithm 7.2.2.8P is an instance of CCS Backtracking (broadMatch, not relatedMatch); the delta tree is a tree characterising valid Enigma offset sequences, not a data structure (68P05 relatedMatch replaced by 05C05 broadMatch).
**What changed:** 33 facets and 3 relations raised to observed, with evidence naming the checked file and page; 4 facets corrected and kept provisional with the reason in their evidence.
**What's next:** the 22 other pf0b records once reproduce-and-verify--pf0b-content-second-reader (PR 117) releases them, and the pf9b/pf9c records once the 7.2.2 Wikidata/OEIS investigation (PR 116) merges; the tools take them by editing two lists. pf9c (7.2.2.9) has no second reading at all yet. pf0b's records have no ACM CCS facets.
**Caveats:** the pf0b rendering drops ligatures and the letter c, so the scripted probes compare with those removed. No fresh Wikidata call. ghostscript had to be installed in the container.
**Incidents:** none
**Utility:** 2 | the unheld remainder of two pre-fascicles' classification layers confirmed against their drafts, with one reversed-strength and one misplaced-code error corrected.
Accuracy: 24/24 scripted page probes after writing; 37/37 codes mechanically verified. Inventory: 0 problems, 12 baseline accepted. Frontier: 0 errors/warnings.
