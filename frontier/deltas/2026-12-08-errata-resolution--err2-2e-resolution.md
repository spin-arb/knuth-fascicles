claim: errata-resolution--err2-2e-resolution
by: claude-code
outcome: done
evidence: research/errata/err2-2e-resolution/{README.md,LOG.md,findings.tsv,data/annotations.psv,data/overrides.tsv,tools/build_rows.py,tools/check.py}; inventory/errata/err2-2e.ps.gz/*.tsv; frontier/surface.tsv row v2

**What was asked:** take one, preferring the archival errata rows handed off by #170: err2-2e by the 2nd-edition contents spans (swarm run 20261208T071519Z-68abff).
**What I found:** all 725 entries of Knuth's Volume 2 2nd-edition list (1976-1997) resolve: 215 bugs, 492 amendments, 18 plans, located in v2e2 units by the printed contents, 720 observed and 5 provisional on shared start pages; answers sit in v2e2:answers except two that name their section. The list corrects its own edition's contents: Section 4.4 starts on p.302, not the printed 300, and the p.301 entries are 4.3.3 exercises. Much of the list is the 3rd edition in draft (about 60 new exercises with their answers, history, plans).
**What changed:** 725 rows in inventory/errata/err2-2e.ps.gz/ (5 files by page zone); surface row v2 updated.
**What's next:** pair the 250 v2e2:answers rows with their exercises by number and topic; check incorporation against the 3rd edition; err3-1e and err1-2e by named anchors; the four current-edition lists all2-prepre, all2-pre, all3-prepre, all3-pre remain.
**Caveats:** author check only (20-row re-read 20/20); incorporated is unknown throughout; summaries of heavily garbled formula corrections say only what changed in kind, not the exact formula.
**Incidents:** none
**Utility:** 2 | the largest unresolved archival errata list is resolved row by row, and the 2nd edition gains a located change history.
