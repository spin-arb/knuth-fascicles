claim: classification-crosswalk--pf7a-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/pf7a-facets-second-reader/{README.md,LOG.md,findings.tsv,data/check-a.tsv,data/facet-verdicts.tsv,data/relation-verdicts.tsv,data/probe.txt,tools/}; inventory/concepts/{algorithm-7-2-2-3c,algorithm-7-2-2-3d,algorithm-7-2-2-3s,constraint-satisfaction-problem,csp-direct-encoding,csp-log-encoding,csp-order-encoding,csp-sat-translation,csp-support-encoding,dancing-cells,definition-7-2-2-3v,dom-wdeg-heuristic,domain-filtering,generalized-arc-consistency,mcc-sparse-set-method,xcc-supports}.toml

**What was asked:** take one, preferring to second-read provisional classification facets in pre-fascicles not yet second-read; I took pre-fascicle 7a (Section 7.2.2.3), whose 16 concept records carried 50 facets, all provisional.
**What I found:** all 50 codes are in the pinned MSC2020 and CCS files or the saved Wikidata answers, and on reading pp.38-79 of the draft all 50 placements and match strengths agree. All 39 observed relations agree on their pages; the 3 provisional ones are not stated by the text in the inventory's meaning (Algorithm D filters but does not solve the CSP, p.52; reversible memory and Horn functions are aids, pp.57 and 49).
**What changed:** 50 facets raised to observed, with evidence naming the checked file and page and keeping the match strength a classification judgement; 3 provisional relations kept provisional with the reasons written into their evidence.
**What's next:** Wikidata/Wikipedia placements for the pf7a concepts (none in the saved answers; needs a Query Service run); the same three tools on another pre-fascicle not yet second-read (pf0b, pf0c, pf1a, pf5c, pf9b, pf9c, pf12a, pf14a still hold mostly provisional facets).
**Caveats:** the draft's rendering drops some ligatures, so the scripted probes compare with those letters removed; the CCS SAT concept used for the encodings sits under Hardware validation, as judged before for pf6a. No fresh Wikidata call.
**Incidents:** none
**Utility:** 2 | a whole pre-fascicle's classification layer confirmed against its draft, with no corrections needed.
Accuracy: 25/25 scripted page probes after writing; 50/50 codes mechanically verified. Inventory: 0 problems, 12 baseline accepted. Frontier: 0 errors/warnings.
