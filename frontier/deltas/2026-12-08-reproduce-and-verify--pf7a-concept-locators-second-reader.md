claim: reproduce-and-verify--pf7a-concept-locators-second-reader
by: claude-code
outcome: done
evidence: research/verify/pf7a-concept-locators-second-reader/{README.md,findings.tsv,tools/,data/}

**What was asked:** take one, preferring the second reading of the 20 sampled locators that fascicle-inventory--printed-pf7a-concept-locators handed off (mechanism `verify:second-reader:fascicle-inventory--printed-pf7a-concept-locators`), the last open part of that mechanism's stop test.
**What I found:** all 20 agree, so the stop test (>= 18 of 20) is met for `concept-locators:pf7-printed`. Read from the pinned draft itself (digest re-checked), not from the author's scripts or anchor table: the 7 item headings (Algorithm N; Theorems D, F, I; Lemmas N, R; Definition V) stand on the printed items' draft pages; the 13 section subjects occur on at least one listed page, and the three listed pages without the frozen terms carry the subject in other words (p.42 "Log", p.74 "DC", p.57 the CSP domain discussion). err4f7 alone re-derives the page identity at the sampled spans: of 32 keys within one page, 24 find their old text on the same-numbered draft page, none on a neighbour, 8 are uninformative. All 20 records hold the printed locator in the same list as their pf7a locator.
**What changed:** research record only; no concept record or standing changes (the printed text is still unread).
**What's next:** the idea claim's other two mechanisms (pf0-pf1, pf5-pf6) are held; each will need its own 20-locator second reading. The pf7a rendering notes (lowercase c and fi/fl/ff ligatures become spaces; 52 wrapped head lines without folio) are a reusable method finding for any fasc7a probe.
**Caveats:** the first run gave 16/20 from rendering faults; the fix (README amendment 1) changed parsing only, not tests, terms or verdict rule. Terms for xcc-supports and constraint-satisfaction-problem are loose (21% and 50% of unlisted pages), so those two rows were confirmed by eye. theorem-7-2-2-3d and sparse-set have no nearby err4f7 key; their identity rests on the section-wide identity.
**Incidents:** none.
**Utility:** 2 | closes the pf7 mechanism's stop test with an independent reading of the draft pages.
