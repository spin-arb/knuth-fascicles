# errata-resolution--all1-prepre-chapter1: log

## 2026-12-08 05:53Z, frozen before any entry body in scope is read or any row built

**Question.** Resolve the front-matter (roman-page) and Chapter 1 text-page entries (pp.1-231) of
Knuth's archival list `all1-prepre.ps.gz` ("earliest errata" to Volume 1, third edition, 1997 to
January 2011) into `inventory/errata/all1-prepre.ps.gz/p0-xix.tsv` and `.../p1-231.tsv`. This is the
first part of the 382-entry handoff of `research/errata/all1-prepre-resolution` (README, Handoff).

**Scope and budget.** Heads `all1-prepre.ps.gz:5` to `:221` (217 entries: 10 roman-page, 207 text
pages 1-231), taken from that investigation's committed `data/heads.tsv`, re-extracted here from the
digest-checked source with its `tools/heads.py` (identical on the first eight columns). Bounded by
the swarm run's custody deadline 07:47Z, no paid sources. Stop test: if the annotations are not
complete by 07:15Z, cut at the last completed section boundary, build rows only for completed
entries, and hand off the rest by ordinal. Entries 222-379 (Chapter 2 text pages) and 605-611
(appendices, index) remain handed off.

**Source.** `sources/registry.tsv` row `all1-prepre.ps.gz` (261,910 bytes, SHA-256 `adff516d...`),
fetched 2026-12-08 into the gitignored `sources/cache/`, digest match; rendered with
`gs -q -sDEVICE=pdfwrite` and read in a `pdftotext -layout` dump (scratch, not committed).

**Rows.** The all1-pre text-page rules (research/errata/all1-pre-resolution/LOG.md 04:20Z and
amendments), as implemented in `research/errata/all1-prepre-resolution/tools/build_rows.py`, with
only the zone filter widened to pp.0-231 and roman pages:
- kind from the list's typography as extracted by `heads.py` (unchanged);
- unit on a text page from the printed Volume 1 contents spans
  (`research/errata/v1-v3-contents-units/data/contents-v1.tsv`): a page inside one span is
  `observed`; a start page shared with the previous section's last page is `observed` only if the
  entry names an item that decides the side (exercises close a section; a named algorithm,
  equation, figure or table whose section is evident), else `provisional`;
- front matter (roman pages): work-level unit `v1`, page item, `observed` (as all1-pre `p0-xix`);
- item: a named exercise/equation/algorithm/program/figure/table when the head names one, else the
  page (with line when the head is just one line);
- nature from the schema vocabulary; concepts only existing records in `inventory/concepts/`, else
  `none`; summaries in our own words, never transcription;
- incorporated: the list's own note (all corrections made in later printings).

**Checks before integration.** `heads.py` re-extraction identical to the committed heads (done:
identical); the earlier `check_heads.py` two-extractor agreement covers these ordinals; a seeded
sample of 20 in-scope entries (seed 20261208) re-read on page images agrees on kind, page and
location; validator 0 problems. Author check only; no second reader in this take.
