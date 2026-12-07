claim: classification-crosswalk--oeis-facets-second-reader
by: claude-code
outcome: done
evidence: research/crosswalk/oeis-facets-second-reader/{README.md,LOG.md,data/reading.tsv,authorities.tsv,tools/}; inventory/concepts/ (5 records, facets only)

**What was asked:** take one, preferring second readings of the records merged on 7 December; err4b's second reading was already held, so I read the OEIS facets of #87 (oeis-named-sequences: 7 facets, 35 run verdicts) and #88 (facetless-first-placements: 2 OEIS facets), which had only author checks.
**What I found:** all 9 entries agree term for term and at the stated offsets (read from the oeisdata `.seq` export, since oeis.org was rate-limiting this client). Against the six re-fetched pre-fascicles (digests match the registry), 7 facets agree outright; backtracking/A272435 cited pf5b p.34 when the counts are in answer 76 on p.52; binary-decision-diagram/A007341 rests on an inference pf1b p.10 does not state (the z^63 coefficient is the spanning-tree count). All 35 sequence/example-data verdicts agree with my own extraction and classification, and 14 fresh searches on shifted windows confirm every "no entry found", including one run the first reader had not searched.
**What changed:** facets arrays of 5 concept records: one locator corrected, one evidence clarified, one index comparison added, the two #88 facets raised provisional -> observed. No code or match strength changed.
**What's next:** the content rows of backtracking (pf5b:p34) and sat-restarts (pf6a:p76, text on p.77) carry the same locator slip; algorithm-7-2-2-1z's K32 count is A001147(16); OEIS A182105 gives Volume 4B p.264 for eq. (130), a lead for the hardcover locators of err4b; the other 71 OEIS facets in the inventory have not had a second reading.
**Caveats:** match strengths remain one reader's judgement each; I judged them only against #87's own rule. Source text was recovered from PostScript show-strings, not rendered pages.
**Incidents:** none (oeis.org's temporary IP block is an external rate limit, worked around and recorded in findings.tsv)
**Utility:** 2 | the 9 OEIS facets of 7 December are now second-read, one wrong locator fixed and two facets raised to observed.
