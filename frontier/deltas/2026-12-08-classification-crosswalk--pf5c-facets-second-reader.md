claim: classification-crosswalk--pf5c-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/pf5c-facets-second-reader/{README.md,LOG.md,findings.tsv,data/check-a.tsv,data/facet-verdicts.tsv,data/relation-verdicts.tsv,data/probe.txt,tools/}; inventory/concepts/ (24 pf5c records, facet and relation lines only)

**What was asked:** take one, preferring to second-read provisional classification facets in pre-fascicles not yet second-read. pf5c (7.2.2.1, dancing links) had none second-read and no live hold; I took all 26 records defined there: 70 provisional facets (36 MSC2020, 17 Wikidata, 17 Wikipedia) and 5 provisional relations.
**What I found:** all 70 codes are in the pinned MSC2020 file or the first reader's saved Special:EntityData answer. On reading the draft, 68 placements agree; 2 do not: Algorithm P's 68R05 is broadMatch like Algorithms C, M, N and Z, not relatedMatch; a polycube is the 3D counterpart of a polyomino, so MSC 05B50 'Polyominoes' is relatedMatch, not broadMatch. Three relations read on their pages (C$ implements branch-and-bound, pp.53-54; dancing links applied to dissection, pf9b p.20; MRV specialises dynamic ordering, pf5b pp.10, 26). Two were not: no page read calls Algorithm X a variant of 7.2.2B, and the exact cover to SAT encoding pf9b p.9 cites (exercise 7.2.2.2-125) is not exercise 125 of the free pf6a draft.
**What changed:** 68 facets and 3 relations raised to observed, with evidence naming the checked file and page; 2 facets corrected and kept provisional with the reason in their evidence.
**What's next:** pf5b (7.2.2) Wikidata/Wikipedia facets (25 provisional) and pf9c (7.2.2.9) MSC facets (10) have no second reading; the tools take them by editing three lists. The exact cover reduces-to SAT relation needs the 7.2.2.2 exercise that gives the encoding located in a current free draft.
**Caveats:** no fresh Wikidata call. ghostscript had to be installed in the container. An earlier hold with this id (00:48-01:09) left no branch, record or delta.
**Incidents:** none
**Utility:** 2 | a whole pre-fascicle's classification layer confirmed against its draft, with two match-strength errors corrected and two unsupported relations isolated.
Accuracy: 30/30 scripted page probes after writing; 70/70 codes mechanically verified. Inventory: 0 problems, 11 baseline accepted.
