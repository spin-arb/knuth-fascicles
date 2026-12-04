claim: fascicle-inventory--prefascicles-2a-2b
by: claude-code
outcome: done
evidence: branch inventory/prefascicles-2a-2b; research/inventory/prefascicles-2a-2b/{LOG.md,findings.tsv,data/errata-align-4f2.tsv,tools/}; inventory/units/{pf2a,pf2b}/

**What was asked:** inventory pre-fascicles 2a and 2b, Knuth's free 2004 drafts of Fascicle 2 material (7.2.1.1, 7.2.1.2), and test their pages against the printed fascicle's errata.
**What I found:** pf2a holds 7.2, 7.2.1 and 7.2.1.1 (pp.1-39: Algorithms M, G, L, H, K, S, A, R, D, F; Theorems D, P, Q, Corollary B, Definitions P, Q; Table 1; Figs. 10-17; 112 exercises, 35 recommended); pf2b holds 7.2.1.2 (pp.1-37: Algorithms L, P, T, G, X, H, C, E, V; Lemma S, Theorem R; Figs. 18-25; 112 exercises, 32 recommended). Every exercise has an answer head except pf2a 47, 55, 62 (research level). Knuth's preface research-problem lists equal the ratings of 46 or more (8/8). The drafts map onto the printed Fascicle 2 by one offset per zone (+0, +38, +36, +63): 93 of 102 err4f2 locators land exactly, 7 within two pages, and 2 name an algorithm (steps W1-W2, printed p.11) that the draft lacks. Accuracy 14/14 on rendered page images.
**What changed:** inventory/units/pf2a (3 records, 1 sidecar), inventory/units/pf2b (1 record, 1 sidecar); research/inventory/prefascicles-2a-2b/ (3 tools, alignment table, 6 findings); surface rows pf2a, pf2b.
**What's next:** the same method on pre-fascicles 0a-0c, 1a-1b, 3a-3b, 4a-4b against err4f0, err4f1, err4f3, err4f4 (pins already in the registry); errata-resolution for v4f2 can now place page-and-line rows in draft pages; concept-seed for Gray codes, de Bruijn cycles, plain changes, topological sorting.
**Caveats:** pages are the drafts'; the printed fascicle's own pages are inferred only through the tested offsets. Unanswered-exercise findings are from the text reader.
**Incidents:** none
**Utility:** 3 | Fascicle 2 material is now located item by item, with a tested page map to the printed fascicle its errata address.
