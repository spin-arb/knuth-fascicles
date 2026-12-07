claim: reproduce-and-verify--err4b-second-reader (with errata-resolution--err4b-locator-repair)
by: claude-code
outcome: done
evidence: research/verify/err4b-second-reader/{README.md,findings.tsv,tools/,data/parta.tsv}; research/errata/err4b-locator-repair/README.md; inventory/errata/err4b.textxt/p30-184.tsv; sources/knuth/errata/err4b.textxt (pin matches)

**What was asked:** take one, preferring second readings of the records merged on 7 December; the err4b rows (Volume 4B errata, 240 rows, merged that day) asked for a second reader.
**What I found:** an independent re-parse agrees with all 240 rows on key, kind, date, page and unit, and reproduces the answer-section spans from the heads' own answer numbers; the re-retrieved publisher contents has the same digest. A seeded read of 40 rows agrees 40/40. A scan outside the sample found three rows (21, 24, 28) whose item turned "line 2 after Table 2" and the like into a page line; repaired to page-only items.
**What changed:** research/verify/err4b-second-reader/; research/errata/err4b-locator-repair/; three item cells in inventory/errata/err4b.textxt/p30-184.tsv.
**What's next:** inventory/README.md could fix one convention for equation-relative locators (err1 uses the page, err2/err4a/all4a-pre the equation; err4b rows 33, 35, 41, 82 use the equation); the same :l<n> scan on the other errata files finds 7 more equation-relative locators turned into page lines (err3:31, err4a:19, err4f1:45, err4f3:39, 40, 41, 51), each a one-cell repair for whoever holds that file; rows 7, 8, 104 stay provisional until a copy of 4B or a later draft places them.
**Caveats:** the read sample is 17%; the incorporated column was not tested; no hardcover line was seen.
**Incidents:** none
**Utility:** 2 | full mechanical confirmation of the newest errata file plus three locator repairs, and a reusable scan.
