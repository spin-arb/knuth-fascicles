claim: errata-resolution--all1-prepre-resolution
by: claude-code
outcome: partial
evidence: research/errata/all1-prepre-resolution/{README.md,LOG.md,findings.tsv,data/,tools/}; inventory/errata/all1-prepre.ps.gz/p465-618.tsv; inventory/errata/all1-pre.ps.gz/p465-618.tsv; inventory/errata/err1.textxt/p465-616.tsv; frontier/surface.tsv row v1

**What was asked:** take one, preferring errata answers: the provisional answer rows of all1-pre and err1, or answer-section anchors from the earliest Volume 1 list (all1-prepre.ps.gz, the only 0% archival Volume 1 list besides err1-2e).
**What I found:** all1-prepre has 607 entries (1997 to January 2011). Its 225 answer-page entries are now resolved: 57 observed, 168 provisional. Eleven exercise/answer changes made together on one day give new anchors, including the first for Sections 1.2.9 and 2.3, and widen 1.2.6 and 1.3.3; T1 still holds (126 anchors, 0 violations). The answer numbering also exposed a flaw in one anchor source: Appendix C labels Program C (pp.572-573) with 2.3.1, the section of the algorithm it implements, yet p.572 already holds a later section's answers. Those two anchors are excluded; no earlier row depended on them.
**What changed:** 225 rows in inventory/errata/all1-prepre.ps.gz/p465-618.tsv. 7 answer rows provisional to observed by rule S: 1 in all1-pre (now 140/43) and 6 in err1 (now 134/52, 41 provisional answers).
**What's next:** the 382 other all1-prepre entries, from all1-prepre.ps.gz:5 (p.iv), with the same tools and the all1-pre text-page rules; check every program-labelled Appendix C anchor against the answer numbering around it; anchors for the 10 answer sections still without one. No second reader yet.
**Caveats:** a count in the frozen scope (386) included the worked examples and is corrected in the log to 382; the Program C exclusion is an amendment made after reading, before building rows.
**Incidents:** none
**Utility:** 3 | the first rows from the earliest Volume 1 list, two sections anchored for the first time, and a flaw in the anchor method found and contained.
