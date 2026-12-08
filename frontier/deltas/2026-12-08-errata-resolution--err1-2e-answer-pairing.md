claim: errata-resolution--err1-2e-answer-pairing
by: claude-code
outcome: done
evidence: research/errata/err1-2e-answer-pairing/{README.md,LOG.md,findings.tsv,data/*.tsv,tools/*.py}; inventory/errata/err1-2e.ps.gz/*.tsv; sources/registry.tsv row v1e2-contents-scan; frontier/surface.tsv row v1

**What was asked:** take one, preferring to pair errata answer rows with their exercises (err1-2e and err3-1e from #185/#186, or the 79 v2e2:answers rows from #184) (swarm run 20261208T101512Z-22fd87).
**What I found:** err1-2e's answers could not be paired while its text rows had no sections, so I first looked for a free pagination of Volume 1's 2nd edition. The HeBIS union catalogue serves contents scans of four 1973 copies with every section's start page; they agree with each other and with the list's own fixed points (Answers at p.465, the 2.3.4.2 heading on p.371). Contents spans then place 264 text rows (243 observed, 21 provisional on shared pages) and 11 back-matter rows. Sixty-five answer rows pair with their exercise's change (same number, same date or topic), monotone across 25 sections; strict sandwiching adds 22 and subject 53 provisional. 141 of 217 answer-page rows are now in sections (was 6).
**What changed:** unit, item and standing of 410 err1-2e rows (336 observed, 74 provisional); registry row v1e2-contents-scan; surface row v1; the idea claim's note.
**What's next:** err3-1e (Volume 3, 1st edition: 302 work-level rows, 251 answers) by the same route if a 1973-1978 contents scan can be found (HeBIS, BVB, OBV untried); a frozen numbering rule for the 76 remaining err1-2e answers (mostly MIX answers pp.502-529) and the 79 of err2-2e.
**Caveats:** author check only (independent checker 0 problems; 10/10 pairs and 10/10 shared-page decisions re-read); 74 rows are provisional by subject; err1-2e-resolution's own anchors-only checker now reports 473 differences, all explained by the finer placement (LOG 12:05Z).
**Incidents:** ghostscript was installed from the distribution archive; the HeBIS scan host omits its intermediate certificate, which was fetched from the issuer's AIA URL into a local CA bundle (verification kept on).
**Utility:** 3 | the second Volume 1 edition's errata go from 15 placed rows to 407, and the catalogue route generalises to Volume 3's 1st edition.
