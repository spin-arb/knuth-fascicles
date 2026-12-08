claim: errata-resolution--err1-2e-resolution
by: claude-code
outcome: done
evidence: research/errata/err1-2e-resolution/{README.md,LOG.md,findings.tsv,data/annotations.psv,data/anchors.tsv,tools/build_rows.py,tools/check.py}; inventory/errata/err1-2e.ps.gz/*.tsv; frontier/surface.tsv row v1

**What was asked:** take one, preferring the archival errata err3-1e and err1-2e by named anchors, handed off by #170 and #182 (swarm run 20261208T075708Z-9dcd00); err3-1e merged as #185, this is the second.
**What I found:** all 507 entries of Knuth's Volume 1 2nd-edition list (1975-1997) resolve: 111 bugs, 379 amendments, 17 plans, all observed. Only 7 entries name their own section, 2 of them in the text, so placement is coarse: 8 rows in a named section, 7 in v1e2:2.3, 280 at work level (section unknown), 211 answers in v1e2:answers, 1 in the index. The list is much of the 3rd edition in draft (Concrete Mathematics notations, MMIX announced, distributed fit, stackless traversals, friezes, many history notes).
**What changed:** 507 rows in inventory/errata/err1-2e.ps.gz/ (4 files by zone); surface row v1 and the idea claim's note updated.
**What's next:** the four current-edition lists (all2-prepre, all2-pre, all3-prepre, all3-pre); pair err1-2e answers with exercises as err2-2e-answer-pairing did; a free contents of Volume 1's 2nd edition would place 262 work-level text rows.
**Caveats:** author check only (20-row re-read 20/20); incorporated is the list's implied 3rd-edition incorporation, not checked row by row; plans unknown.
**Incidents:** PR #185 conflicted with #184 on surface.tsv and the claim note; merged master into the branch and resolved by keeping both changes.
**Utility:** 2 | the last unresolved archival errata list is resolved row by row, with every location claim limited to what the list itself names.
