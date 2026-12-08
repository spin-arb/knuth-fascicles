claim: errata-resolution--err4a-draft-upgrade
by: claude-code
outcome: done
evidence: research/errata/err4a-draft-upgrade/{README.md,LOG.md,findings.tsv,data/verdicts.tsv,tools/}; inventory/errata/err4a.textxt/p514-817.tsv; frontier/surface.tsv row v4a; sources/registry.tsv fasc0a-fasc4b, err4a.textxt (digests match)

**What was asked:** take one, preferring to resolve the remaining errata against freely available drafts. err4a's 36 provisional rows were the largest such block with free drafts for every section involved; all were answers whose section had only been inferred from numbering.
**What I found:** in each section's pre-fascicle draft, the answer with the same number carries the replaced reading (19 rows), the replaced anchor (6) or at least the same subject (7). 32 rows rose, and err4a is now 94 of 98 observed (was 62). One row was misplaced: :49, "the first answer 3" on p.514, answers exercise 3 of the Notes on the Exercises (the 3-sphere statement in the publisher's free sample), not Section 7, and all4a-pre:228 already put the same references there. Volume 4A renumbered Section 7's later exercises: its answers 47 and 54 have no draft counterpart.
**What changed:** the standing of 32 rows in inventory/errata/err4a.textxt/p514-817.tsv, and :49's unit, item and summary; the errata column of surface row v4a. No nature or concept changed.
**What's next:** 4 rows stay provisional (:54, :55, :76 cite works the drafts never cite; :80 needs a part (b) the draft lacks) and need the printed volume. The unit notes in inventory/units/v4a/7.toml (89 rows) and notes-on-exercises.toml (5) are now off by one after :49 moves. The largest remaining free-draft block is all4a-pre (203 provisional rows, mostly answers, same method).
**Caveats:** the 7 `subject` rows rest on topic, not text. :49 used the publisher's free sample, a source the frozen rule did not list (logged as an extension). Draft page numbers are PDF pages, not folios.
**Incidents:** none
**Utility:** 2 | err4a goes from 63% to 96% observed, one wrong unit is fixed, and the remainder is bounded with reasons.
