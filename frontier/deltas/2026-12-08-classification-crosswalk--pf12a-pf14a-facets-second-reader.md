claim: classification-crosswalk--pf12a-pf14a-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/pf12a-pf14a-facets-second-reader/{README.md,LOG.md,findings.tsv,data/check-a.tsv,data/facet-verdicts.tsv,data/relation-verdicts.tsv,data/probe.txt,tools/}; inventory/concepts/{algorithm-7-4-1-2d,algorithm-7-4-1-2q,algorithm-7-4-1-2t,algorithm-7-4-1-2w,algorithm-7-5-1h,augmenting-path,bipartite-matching,connected-component,corollary-7-4-1-2s,corollary-7-5-1k,depth-first-search,graph-search,lemma-7-4-1-2s,lemma-7-4-1-2w,strong-component,theorem-7-4-1-2d,theorem-7-4-1-2t,theorem-7-5-1h,weak-component}.toml

**What was asked:** take one, preferring to second-read provisional classification facets in pre-fascicles not yet second-read. Pre-fascicle 2b was dropped because PR #112 (merged during this run) covers its records through Fascicle 2; I took pre-fascicles 12a and 14a (Sections 7.4-7.4.1.2 and 7.5-7.5.1), whose 19 concept records held 37 provisional facets.
**What I found:** 36 of the 37 codes are in the pinned MSC2020 file or the saved Wikidata answer, and on reading the drafts (pf12a pp.1-16 and 34, pf14a pp.0-7) all their match strengths agree. Algorithm 7.4.1.2T's ACM CCS code was Wikidata's bare leaf id 10010917, which is not an identifier in the CCS SKOS file; the file's identifier is 10002950.10003624.10003633.10010917 (Graph algorithms). All 39 observed relations agree; Theorem T's proof (answer 60, p.34) rests on Lemma S.
**What changed:** 36 facets raised to observed; the CCS code corrected and left provisional; Theorem T requires Lemma S raised to observed; strong component generalises connected component kept provisional with its reason (implied by pp.3 and 6, never stated).
**What's next:** another reader for the corrected CCS facet; Wikidata and CCS placements for the 7.4.1.2 and 7.5.1 lemmas, theorems and corollaries; the same tools on pf0c, pf9c or pf5c, which still hold mostly provisional facets (pf2a, pf2b, pf3a and pf3b were covered by PR #112).
**Caveats:** the drafts are "ridiculously preliminary" and change; readings are pinned to the 23 and 18 September 2026 files. No fresh Wikidata call.
**Incidents:** none
**Utility:** 2 | two more pre-fascicles' classification layers confirmed against their drafts, and a code-form defect inherited from Wikidata found and fixed.
Accuracy: 37/37 facets re-checked after writing; 24/24 page probes. Inventory: 0 problems, 12 baseline accepted. Frontier: 0 errors/warnings.
