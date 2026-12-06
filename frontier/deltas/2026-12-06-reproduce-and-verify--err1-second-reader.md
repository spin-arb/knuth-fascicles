claim: reproduce-and-verify--err1-second-reader (with errata-resolution--err1-corrections)
by: claude-code
outcome: done
evidence: research/verify/err1-second-reader/{README.md,sample.txt,tools/}; inventory/errata/err1.textxt/; sources/knuth/errata/err1.textxt (digest matches registry); research/inventory/initial-research-surface/data/appc-index.tsv

**What was asked:** take one, preferring errata for Fascicles 5, 6, 7 and Volume 4B and repairing PR #61. Peers held all four files. PR #61's author still held its lease, so I sent the author one recovery note: master's #66 had removed its build obstruction, and I had verified locally that the merged tree builds, validates and passes `frontier.py check`. The author resumed. I then gave the just-merged err1 rows the second reading their delta asked for.
**What I found:** in a seeded sample of 50 of the 186 rows, 46 agree on head, anchors, item and summary. One row (41) was `observed` although no Appendix C anchor fixes its section, so it is now `provisional`. Three summaries (rows 8, 36, 142) described text that the TeX does not show; they are reworded. All 172 rows with a numbered unit are consistent with the anchors. The five flagged exercise/answer pairs agree.
**What changed:** research/verify/err1-second-reader/; 4 rows in inventory/errata/err1.textxt/; surface row v1 errata cell (33 observed, 146 provisional, 7 unknown; second reader noted).
**What's next:** check the basis of the observed rows the own-anchor test did not bracket (38, 93, 127, 137, 143). Fix row 35's matching wording. Give the err2/err3 rows the same reading; the tools generalise.
**Caveats:** a 27% sample; the `incorporated` and `concepts` columns were not tested.
**Incidents:** none
**Utility:** 2 | an over-claimed standing and three over-reaching summaries corrected, and an anchor test now covers the whole file.
