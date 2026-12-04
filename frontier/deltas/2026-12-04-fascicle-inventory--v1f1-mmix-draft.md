claim: fascicle-inventory--v1f1-mmix-draft
by: claude-code
outcome: done
evidence: branch inventory/v1f1-mmix-draft; research/inventory/v1f1-mmix-draft/{README.md,LOG.md,findings.tsv,data/,tools/}; inventory/units/v1f1/

**What was asked:** inventory Volume 1 Fascicle 1 (MMIX) section by section from the pinned free 2004 draft, with the err1f1 errata heads as an independent page check.
**What I found:** the draft (revision 15, 15 Feb 2004) has 8 sections: 1.3´ (p.2), 1.3.1´ (2-28), 1.3.2´ (28-51), 1.3.3´ (p.51, a placeholder absent from the contents), 1.4´ (52), 1.4.1´ (52-66), 1.4.2´ (66-73), 1.4.3´ (73-93). It has 138 exercises (58, 35 in two sets, 16, 7, 22; 48 recommended; no numbering gaps), Algorithms 1.3.2´P and E (Easter, inside exercise 32), Programs M, H, P, the coroutine example (lines 01-72) and the simplified MMIX simulator (001-309, 500-594), Figs. 13-19 and 22 (20 and 21 occur nowhere), and section-scoped Tables 1-2 (1.3.1´) and 1 (1.4.3´). The draft's pages agree with the 2005-and-later printing on all 38 err1f1 heads whose locator could be tested (exercise, answer, step or program line). Accuracy: 30/30 sampled assertions agree on rendered page images.
**What changed:** inventory/units/v1f1/ (8 unit records, _work.toml, 5 exercise sidecars); research/inventory/v1f1-mmix-draft/ (four tools: font-repairing page reader, PostScript bold-head locator, structure/errata-page builder, record writer; data; 15 findings); surface row v1f1.
**What's next:** errata-resolution for err1f1 can locate rows by page (map in findings.tsv) and 38 by item already; concept-seed for MMIX, MMIXAL, register stack, subroutine/coroutine linkage, interpreters (candidates in findings.tsv); ontology-design: an id form for unlettered program listings (<unit>:prog-p<page>?); the psfonts.py approach should also work on other dvips drafts.
**Caveats:** pages are the 2004 draft's; the 2005 printing is not free, so differences beyond the errata are unknown. Five unanswered exercises are extractor-only findings (one checked on the page). Subsection heads are Knuth's bold run-in heads, not numbered subsections.
**Incidents:** none
**Utility:** 2 | a second fascicle now has located, checked unit records and a page map the errata can attach to.
