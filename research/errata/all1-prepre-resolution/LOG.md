# errata-resolution--all1-prepre-resolution: log

## 2026-12-08 05:07Z, frozen before any entry body is read or any row built

**Question.** (a) Resolve the answer-page entries (pp.465-618) of Knuth's archival list
`all1-prepre.ps.gz` ("earliest errata" to Volume 1, third edition, before 2011) into
`inventory/errata/all1-prepre.ps.gz/p465-618.tsv`. (b) Add the exercise/answer pairs this list
supplies to the Volume 1 answer-anchor table of `research/errata/all1-pre-resolution`, and apply the
same frozen rule S to the provisional answer rows of `all1-pre.ps.gz` and `err1.textxt`.

**Scope and budget.** The list has 611 heads (4 page-0.666 worked examples + 607 entries: 10 roman
pages, 365 text pages 1-464, 225 answer pages 465-618, 11 appendix/index pages 619+). This take,
bounded by the 07:03Z custody deadline of its swarm run (under two hours, no paid sources), covers
the 225 answer-page entries only. The 386 other entries are a precise handoff (ordinals listed in
the README); their heads are extracted here because pairing needs them, but no row is built for
them.

**Source.** `sources/registry.tsv` row `all1-prepre.ps.gz` (261,910 bytes, SHA-256
`adff516d...4a24659`), fetched 2026-12-08 into the gitignored `sources/cache/`, digest match.
Rendered with `gs -q -sDEVICE=pdfwrite` (50 pages). Heads by `tools/heads.py` (the all1-pre
extractor, default path changed): 611 heads.

**Rows (a).** As frozen for all1-pre (research/errata/all1-pre-resolution/LOG.md 04:20Z and its
05:05Z amendments), unchanged: kind from the list's typography; nature from the schema
vocabulary; concepts only existing records, else `none`; own-words summaries, never transcription;
incorporated from the list's own note. Unit on an answer page: `observed` if only the Answers zone
is claimed, or the section is decided by a pair, by rule S (anchors of the section strictly on both
sides), or by item identity with an anchor on the same page; otherwise the section by numbering and
topic, `provisional`. p.465 is `provisional` (epigraph page).

**Anchors (b).** A2 pairs from this list: an answer-page entry and a text-page entry of the same
list naming the same exercise number of the section whose text span holds the exercise page, on
the same date, or changed in an evidently matching way (new exercise / new answer). The
same-date-and-number rule is mechanical; any other pairing is listed with its reason. T1
(monotonicity of all anchors) must hold with 0 violations, else the conflicting pairs are dropped
and recorded. Rule S is applied only from anchors at the base commit plus this list's pairs; an
`observed` answer row anywhere that the new anchors contradict is a falsifier: stop and record.

**Checks before integration.** A second extraction of every head with `pdftotext -layout` agrees
on page, date and bug mark (the all1-pre checker, quirks as named there); a seeded sample of 20
answer entries (seed 20261208) re-read on page images agrees on kind and location; validator 0
problems; all1-pre and err1 changes listed in `data/upgrades.tsv` and matching the diff exactly.

## 2026-12-08, after reading the answer-page entries, before building rows

**Count correction.** The scope paragraph's split counted the four page-0.666 worked examples among
the text pages: the 607 entries are 10 roman-page, 361 text-page (1-464), 225 answer-page
(466-618) and 11 appendix/index-page entries, so the handoff is 382 entries (ordinals 5-379 and
605-611), not 386. The heading's time was first written as 05:15Z; it is the commit time, 05:07Z.

**Pairs.** `tools/pairs.py` lists 13 same-date candidates with a shared number or new
exercise/new answer. Read against their bodies: 11 kept (`data/pairs.tsv`; 457 joins 456 as the
second line of the same change), 1 rejected (all1-prepre:556 p.579 answer 11 and :265 p.298
exercise 11, 1999-02-14: punctuation in one, a preposition in the other, and p.579 lies in
2.3.4.1's answers while exercise 11 on p.298 closes 2.2.5), and :493 (new answer 28, p.526)
is not paired with :190 (exercise 29) since the numbers differ. T1 with the new pairs: 126
anchors, 0 violations.

**A conflict outside T1 (amendment, recorded before building rows).** all1-prepre:551 changes
answer 12 on p.572, but 2.3.1's answers 30-31 are on p.570 (err1 rows observed) and its answer 37
on p.571 (all1-prepre:550), so p.572 already carries a later section's answers (2.3.2 by topic:
the TREE constructor). Appendix C's two anchors for "Program C" labelled 2.3.1 on pp.572-573
therefore name the section of the algorithm the program implements, not the section of the
exercise whose answer states it. T1 cannot see this (2.3.2 begins on p.573 anyway). Those two
anchors are excluded from rule S (`DROP` in `tools/build_rows.py`); 2.3.1's span becomes
565-571. No row at the base commit was decided by them (no all1-pre or err1 row lies on p.572).

**Doubt marks.** Rows I located by page with a `?` in the spec were left without it: rule S decides
pages strictly inside a section's anchors mechanically, and every row it does not decide is
provisional anyway.
