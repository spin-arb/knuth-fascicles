claim: reproduce-and-verify--v4b-printed-units-second-reader
by: claude-code
outcome: done
evidence: research/verify/v4b-printed-units-second-reader/{README.md,findings.tsv,data/,tools/}; fasc5a/5b/5c/6a.ps.gz (digests match registry); sources/knuth/errata/err4b.textxt

**What was asked:** take one, preferring second readings of the records merged on 7 December; I read the printed Volume 4B alignment (#84) independently.
**What I found:** all 173 err4b anchor rows reproduce from my own parser (page, section, item), and three heads #84 left unanchored (Table 2 p.43, Table 1 p.68, Theorem J p.266) agree with its offsets. A seeded 40-item sample is 40/40 on the recorded draft page in my rendering, printed page = draft + segment offset or its extent. The MPR divergences (exercises past 131, the answer 100/104 reflow) are confirmed. But 115 rows carry a single printed page under "exact page unknown": 22 are forced by page counts (each answer region is page for page), while 93 are not, because each text region of 7.2.2, 7.2.2.1 and 7.2.2.2 is one page longer in print after its last anchor and MPR grows.
**What changed:** research/verify/v4b-printed-units-second-reader/ only; no inventory row edited.
**What's next:** a fascicle-inventory repair widening those 93 v4b pages to p-(p+1) (text tails) or to the section end (MPR), and adding the three anchors.
**Caveats:** the composition check against v4f5/v4f6 agrees but shares the drafts, so it is not independent; the draft-free err4b x err4f5/6 route found no pairs.
**Incidents:** none
**Utility:** 2 | confirms the 4B alignment's core and finds a precise standing defect in its tails.
