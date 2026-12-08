claim: classification-crosswalk--pf0c-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/pf0c-facets-second-reader/{README.md,LOG.md,findings.tsv,data/check-a.tsv,data/facet-verdicts.tsv,data/probe.txt,tools/}; inventory/concepts/{algorithm-7-1-2l,binary-decoder,boolean-chain,boolean-complexity-lower-bounds,cost-seven-s-box,footprint-heuristic,full-adder,functional-decomposition,minimum-memory-computation,partial-boolean-function,theorem-7-1-2l,theorem-7-1-2s,tic-tac-toe-boolean-player,top-down-bottom-up-chain-search}.toml

**What was asked:** take one, preferring to second-read provisional classification facets in pre-fascicles not yet second-read; I took pre-fascicle 0c (Section 7.1.2), whose 14 concept records carried 44 facets, all provisional (pf0b's records are held by a content second reader).
**What I found:** all 44 codes are in the pinned MSC2020 file or the first reader's saved Wikidata answer. On reading pp.0-33 of the draft, 41 placements and match strengths agree; 3 do not: MSC 68Q17 is broader than (not close to) lower bounds on chain cost, and the two S-box facets of cost-seven-s-box had the SKOS direction reversed (the general S-box is broader than the cost-7 class of exercise 58).
**What changed:** 41 facets raised to observed, with evidence naming the checked file and page and keeping the match strength a classification judgement; 3 corrected to broadMatch and kept provisional with the reason in their evidence.
**What's next:** ACM CCS placements for the pf0c records (none has one); the same three tools on another pre-fascicle not yet second-read (pf0b once its content hold is released, pf1a with 211, pf5c, pf9b, pf9c, pf12a, pf14a). The only other narrowMatch facets (Heap's algorithm under Algorithm 7.2.1.2G, Soma cube under polycube) have the right direction.
**Caveats:** the draft's rendering drops some ligatures and the letter c, so the scripted probes compare with those removed. No fresh Wikidata call.
**Incidents:** none
**Utility:** 2 | a pre-fascicle's classification layer confirmed against its draft, with one direction error and one over-strong match corrected.
Accuracy: 25/25 scripted page probes after writing; 44/44 codes mechanically verified. Inventory: 0 problems, 12 baseline accepted. Frontier: 0 errors/warnings.
