claim: errata-resolution--v2e2-v3e1-incorporation
by: claude-code
outcome: done
evidence: research/errata/v2e2-v3e1-incorporation/{README.md,LOG.md,findings.tsv,data/*.tsv,tools/*.py}; inventory/errata/err2-2e.ps.gz/*.tsv; frontier/surface.tsv row v2; frontier/claims/errata-v2-v3-earlier-changes.toml (note)

**What was asked:** take one, preferring the #184 handoff: incorporation status of the 719 undecided Volume 2 2nd-edition errata rows (swarm run 20261208T101512Z-22fd87).
**What I found:** Knuth's TAOCP page calls err2-2e "the main changes between the second and third editions of Volume 2". Tested first against the 3rd edition's Appendix C: every lettered item err2-2e's amendments introduce is there (new subsection 3.5F's Definition, Lemmas, Algorithm L and Theorems G and P on pp.171-175; answer algorithms 4.5.4L and 4.7G), 3 of 3. So 704 bugs and amendments now record the 3rd edition by that note, not checked row by row; 15 plans stay unknown. The same test on Volume 3's err3-1e fails once in 5 (no Appendix C entry for Andersson's answer algorithm U), over the frozen threshold, so err3-1e stays unknown.
**What changed:** 704 rows' incorporated in inventory/errata/err2-2e.ps.gz/; surface row v2; a note on the idea claim.
**What's next:** test whether Volume 3's Appendix C indexes answer algorithms completely, which decides whether the err3-1e test failure is real; run the same Appendix C test on err1-2e's class rule.
**Caveats:** an author's collective statement, not row-level evidence; T1 is 3 rows for Volume 2. Author check only.
**Incidents:** ghostscript was missing and was installed from the distribution archive.
**Utility:** 2 | Volume 2's 2nd-edition errata now say where they went, with the basis named; and a recorded limit on the same claim for Volume 3.
