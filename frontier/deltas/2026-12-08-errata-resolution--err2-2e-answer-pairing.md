claim: errata-resolution--err2-2e-answer-pairing
by: claude-code
outcome: done
evidence: research/errata/err2-2e-answer-pairing/{README.md,LOG.md,findings.tsv,data/*.tsv,tools/*.py}; inventory/errata/err2-2e.ps.gz/*.tsv; frontier/surface.tsv row v2

**What was asked:** take one, preferring the err2-2e handoff from #182: pair the 250 v2e2:answers rows with their exercises and check which changes reached the 3rd edition (swarm run 20261208T075708Z-9dcd00).
**What I found:** 85 answer rows pair with their exercise's change (same number, same date or topic); with the two section-named rows these 87 anchors in 26 sections are monotone, and strict sandwiching adds 44 more, all observed; 42 more are provisional by subject. 171 of 250 placed, 79 stay in v2e2:answers. Incorporation is decidable for 6 rows from free sources: the 4.3.3 Algorithm C to T and Theorem C to B renamings, answer 4.7-8's Algorithm G, new exercises 3.1-21 and 4.5.4-43 reached the 3rd edition; the plan to drop Section 4.2.3 did not. Exercise numbers did not always survive between editions (4.5.4-41, 4.6.4-68).
**What changed:** 171 rows' unit/item/standing and 6 rows' incorporated in inventory/errata/err2-2e.ps.gz/; surface row v2.
**What's next:** a frozen numbering rule could place most of the 79 remaining answer rows; all2-prepre and all2-pre (3rd-edition lists) still have no rows; err3-1e and err1-2e by named anchors.
**Caveats:** author check only (10/10 pairs, 6/6 incorporation re-read); err2-2e-resolution's own checker flags 34 placed page-item rows by its narrower rule (explained in LOG 10:05Z); 719 rows' incorporation stays unknown.
**Incidents:** ghostscript was missing from the container and was installed from the distribution archive.
**Utility:** 2 | the 2nd-edition answer errata now join their sections, and the first located evidence of which err2-2e changes reached the 3rd edition.
