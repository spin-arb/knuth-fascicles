claim: errata-resolution--v3e1-contents-units
by: claude-code
outcome: done
evidence: research/errata/v3e1-contents-units/{README.md,LOG.md,findings.tsv,data/*.tsv,tools/*.py}; inventory/errata/err3-1e.ps.gz/*.tsv; sources/registry.tsv v3e1-contents-scan; frontier/surface.tsv row v3; frontier/claims/errata-v2-v3-earlier-changes.toml (note)

**What was asked:** take one, preferring errata-resolution (swarm run 20261208T114446Z-aa76a5). The weakest-located errata block was Volume 3's 1st-edition list err3-1e: 705 rows, only 6 in a named section, because no free pagination of the 1973 edition was known.
**What I found:** HeBIS serves a contents scan of a 1973 Volume 3 (TH Darmstadt copy), which GBV lacks. Its pages fit the list exactly (Answers p.571, appendices p.701 and p.705, index p.710; all 8 named anchors in the right spans). Applying the contents-span and answer-pairing rules of err1-2e-answer-pairing, frozen beforehand, places 611 of 705 rows in a section (550 observed, 61 provisional): 425 text rows, 186 answers (83 exercise-answer pairs anchor 22 sections) and the back matter. One earlier reading was wrong: row 503 holds 5.1.4's moved answer 40, not a 5.2.1 answer.
**What changed:** unit, item and standing of 624 err3-1e rows (data/changes*.tsv list each with its rule); registry row v3e1-contents-scan; surface row v3; a note on the idea claim.
**What's next:** 63 answers left in v3e1:answers (the other-date topic pairs, `pairs.py --topic`, were not read); with sections now known, test err3-1e's incorporation into the 1998 edition section by section against the free 3rd-edition contents and Appendix C.
**Caveats:** 65 provisional rows rest on subject; the 1st edition's exercise and answer numbers are not the current ones. Author check only.
**Incidents:** the scans host omits its intermediate certificate; it was added from the issuer's AIA URL to a local bundle (verification kept). ghostscript was installed to render the list.
**Utility:** 3 | the largest unplaced block among the archival errata (290 work-level and 251 answer rows) now sits in sections, and the HeBIS route is confirmed for 1970s editions.
