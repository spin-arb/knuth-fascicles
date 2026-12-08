claim: errata-resolution--all1-pre-resolution
by: claude-code
outcome: done
evidence: research/errata/all1-pre-resolution/{README.md,LOG.md,findings.tsv,data/,tools/}; inventory/errata/all1-pre.ps.gz/; inventory/errata/err1.textxt/p465-616.tsv; frontier/surface.tsv row v1

**What was asked:** take one, preferring provisional errata rows, especially Volume 1-3 answer pages and the archival lists. The archival PostScript lists for Volumes 1-3 had no rows at all, and Volume 1's answer rows rested on numbering and topic because the contents give the Answers as one block.
**What I found:** Knuth's list of Volume 1 changes made between the 2011 and 2022 printings (all1-pre.ps.gz) has 183 entries, now all resolved: 139 observed, 44 provisional. Its largest run is the 2021 switch to B_1 = +1/2 for Bernoulli numbers, which touches Euler's summation formula, its answers, Table 3 and the notation index on one day. For the answers, Appendix C labels, answers changed together with the same-numbered exercise, and err1's observed rows give 108 page-to-section anchors in 29 sections, and they never contradict the contents order. Any page strictly between two anchors of one section is that section's.
**What changed:** 183 new rows in inventory/errata/all1-pre.ps.gz/ (22 answer rows observed in their section, 38 provisional). 5 err1 answer rows provisional to observed (err1 now 128/58). The anchor table and pair list are reusable for every Volume 1 answer locator.
**What's next:** all1-prepre.ps.gz (before 2011) by the same tools; its exercise/answer pairs would add anchors for the 11 answer sections that have none. The same anchor method applies to Volumes 2 and 3 (2-appc, 3-appc and the err2/err3 pairs). No second reader yet.
**Caveats:** the frozen rule's second clause (rows on an anchor page itself) proved untestable and was not used; an item-identity amendment, recorded before building, decided 2 rows. Front-matter rows use the work-level unit v1 because Volume 1 has no front-matter unit records.
**Incidents:** none
**Utility:** 3 | the first archival Volume 1-3 list resolved, and the first section-level evidence for Volume 1's answer pages.
