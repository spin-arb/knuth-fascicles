# errata-resolution--all1-pre-resolution: log

## 2026-12-08 04:20Z, frozen before any entry body is read or any row changed

**Question.** (a) Resolve every entry of Knuth's archival list `all1-pre.ps.gz` (Volume 1, third
edition: the changes he noted from the 27th printing in 2011 until the 49th printing in 2022)
into `inventory/errata/all1-pre.ps.gz/` rows. (b) Build a Volume 1 answer-page-to-section table
from anchors that name a section, and use it to settle the section of answer-page rows in this list
and in `err1.textxt` where a frozen rule decides them.

**Source.** `sources/registry.tsv` row `all1-pre.ps.gz` (143,181 bytes, SHA-256 `af523305...e6183`),
fetched 2026-12-08 into the gitignored `sources/cache/`, digest match. Rendered with
`gs -q -sDEVICE=pdfwrite` (20 pages). Heads by `tools/heads.py` (the all4a-pre extractor with the
file name changed): 187 heads = 4 page-0.666 worked examples + 183 entries.

**Rows (a).** One row per entry except the four worked examples. Kind from the list's own
typography (bug mark, dotted leader, smaller slanted head, else amendment), as in all4a-pre.
Location on text pages (1-464): the Volume 1 contents spans pinned by
`research/errata/v1-v3-contents-units/data/contents-v1.tsv`, with that investigation's rule: a page
inside one span is `observed`; a start page shared with the previous section's last page is
`observed` only if the entry names an item (exercise, equation, algorithm, figure, table) that
decides the side (exercises close a section), otherwise `provisional`. Front matter (roman pages)
`observed` as `v1:front`/`v1:preface`/`v1:notes-on-exercises` by page. Appendices and index by the
contents spans. Nature from the schema vocabulary; concepts linked only to existing records, else
`none`; summaries in our own words, never transcription. Incorporated: the list's own statement
(made by the 49th printing, 2022).

**Answer-section table (b).** An anchor is a (page, section) pair with independent evidence that
the page carries part of that section's answers:
- A1: an Appendix C entry (`research/inventory/initial-research-surface/data/appc-index.tsv`,
  from Knuth's free `1-appc.ps.gz`) whose page lies in the Answers (466-618) and whose label names
  the section (Knuth labels an algorithm stated in an answer by the exercise's section);
- A2: an entry of all1-pre or err1 whose answer is tied to a text-page entry of the same list for
  the same exercise number of a section, changed in a matching way (new exercise / new answer,
  rating change / answer referring to the solution);
- A3: an err1 row already `observed` in a section on an answer page, with its own evidence.
Validation before use (T1): anchors must be monotone (section order of the contents never
decreases as the page increases). Any violation is recorded and the conflicting anchors are dropped.
Rule S (sandwich): a row on answer page p is placed `observed` in section S when anchors of S
exist at pages a and b with a < p < b (a section's answers are contiguous, so every page strictly
between two pages carrying S's answers carries only S's answers), or when p equals an anchor page
and the anchors of the sections immediately before and after S in contents order both lie strictly
outside [a, b] on the far side such that no other section can reach p (i.e. the nearest anchor of
any other section is on another page and S is anchored on both sides of p or at p with no other
section anchored at p and the row's answer number is consistent). Rows not decided by S keep their
section by numbering and topic and stay `provisional`.
Second rule check: an err1 row already `observed` that S would contradict is a falsifier: stop and
explain before applying S anywhere.

**Checks before integration.** A second extraction of every head with `pdftotext -layout`
(independent of pdfminer) agrees on page, date and bug mark; a seeded random sample of 20 entries
(seed 20261208) re-read on the rendering agrees on kind and location; validator 0 problems;
`err1` changes listed in `data/err1-changes.tsv` and matching the diff exactly.

**Budget.** One session (about six hours), no paid sources; stop with an exact handoff if not done.

## 2026-12-08 05:05Z, after reading the entries, before building rows

Reading: all 183 entry bodies read once from a pdfminer dump of the rendering (scratch, not
committed). Anchors: `tools/answer_sections.py fe398aa2b7` gives 108 anchors for 29 sections, and
T1 holds (0 monotonicity violations), so Appendix C labels, the matched pairs and err1's observed
rows agree on the order of the answer sections.

Rule S, as frozen, has a first clause (strictly between two anchor pages) and a second clause for
a row on an anchor page itself. The second clause as written does not give a usable test (it
cannot exclude another section starting or ending on that page), so it is **not used**; only the
strict first clause decides.

Amendment, stated before any row is built and recorded here because it was formed after the
entries were read: **item identity**. A row that names the very item an anchor names on the same
page (the same answer number of the same section, or the same algorithm) is in that anchor's
section. Two rows qualify: all1-pre p.486 last line of answer 30 (err1:137 observes 1.2.6's answer
30 on p.486) and all1-pre p.607 lines 1-9 (the primed step names of Algorithm 2.4C', which
Appendix C places on pp.606-607). No err1 row is upgraded by this amendment alone.

Note, 05:40Z: the p.503 answer-1 pair (all1-pre:150 with the p.113 text rows that send the reader to exercise 1) was added to data/pairs.tsv just after the 05:05Z entry, so the final table has 109 anchors (87 Appendix C, 16 pairs, 6 err1 rows); T1 still holds with 0 violations and no rule-S decision changed.
