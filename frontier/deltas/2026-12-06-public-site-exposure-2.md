claim: public-site
by: claude-code
outcome: done
evidence: #55 (merged); this PR; site/kfsite/{load,pages,machine}.py; site/tests/exposure.test.py

**What was asked:** the next step named in 2026-12-06-public-site-exposure.md: make the investigations' public computational evidence discoverable, kept distinct from the records it supports.
**What I found:** 33 investigation directories under research/ hold 219 findings (114 observations, 32 executed operations, 16 counterexamples, 15 obstructions, 11 conjectures, one theorem and others) and 68 tool files; 21 are cited by path from concept records' evidence, but the site only linked individual files on GitHub, and no page, search record or export listed the findings.
**What changed:** new research/ index and one page per investigation (research/<root>/<slug>/: programme, log, findings with #finding-N permalinks, tools, citing concepts and sections), labelled as independent research that no record adopts without its own standing; concept pages gain a Research section from their records' evidence paths; findings are locator-index records (type "research finding") and inventory.json carries investigations. exposure.test.py now also checks every investigation page, finding anchor and statement, tool link and concept back-link (33 investigations, 219 findings, 0 problems). public-site closed: the extension's stated gaps are exposed and checked.
**What's next:** on the live site, re-run exposure.test against the deployed copy if wanted (the workflow runs it on each build). Item-anchor errata overlays need v4f2 section records; ACM CCS labels need a pinned vocabulary; findings could be typeset once a notation convention exists. Later improvements reopen this claim.
**Caveats:** findings carry no standing column in their schema, so none is shown or invented; the page says they are working records. Deltas are not shown (internal provenance).
**Incidents:** none.
**Utility:** 2 | the swarm's executable checks, counterexamples and conjectures become browsable and searchable from the concepts they support.
