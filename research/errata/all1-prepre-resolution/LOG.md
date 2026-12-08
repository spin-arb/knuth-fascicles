# errata-resolution--all1-prepre-resolution: log

## 2026-12-08 05:15Z, frozen before any entry body is read or any row built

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
