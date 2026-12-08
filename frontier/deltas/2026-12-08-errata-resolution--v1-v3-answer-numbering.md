claim: errata-resolution--v1-v3-answer-numbering
by: claude-code
outcome: done
evidence: research/errata/v1-v3-answer-numbering/{README.md,LOG.md,findings.tsv,data/*.tsv,tools/place.py}; inventory/errata/{err1,err2,err3}.textxt/, inventory/errata/all{1,2,3}-pre{,pre}.ps.gz/ answer-page files; frontier/surface.tsv rows v1, v2, v3

**What was asked:** take one, preferring errata-resolution (swarm run 20261208T125217Z-28d94c). Every errata file is at 100%, so the take deepens: Volumes 1-3 still had 613 provisional rows in their nine current-edition lists, mostly answers placed "by numbering and topic", because each list had used only its own anchors.
**What I found:** pooling each edition's observed answer rows and anchors across its three lists and adding within-section answer order decides 217 answer-page rows to one section (fixed point after 5 passes): 203 raised to observed in the section they already had, 11 placed out of the Answers zone, 3 corrected (err3:40 is 5.1.4's new answer 45, not 5.2's; all1-prepre:385 is 1.2.1's answer 15; all2-pre:121 is in 3.3.2). Provisional rows fall from 613 to 408. One row contradicts Appendix C's "Program 2.3.1C, 572-573" anchor: Appendix C names programs by their algorithm's section, so program anchors can point at the wrong answer section; decisions resting on them (6) were held back.
**What changed:** 217 rows' unit, item or standing in 10 inventory/errata files; surface rows v1-v3.
**What's next:** the 355 open rows sit mostly between a section and an adjacent header section or in sections with no anchor; only the book's answer pages would settle them. The same pooling can be run on the earlier-edition lists (err1-2e, err2-2e, err3-1e).
**Caveats:** author check only (re-read 25 changed rows against the lists, 0 disagreements); rule frozen 13:58Z with four amendments recorded before applying.
**Incidents:** ghostscript was missing from the container and was installed from the distribution archive.
**Utility:** 2 | a third of Volumes 1-3's provisional answer placements become observed, and three wrong placements are corrected.
