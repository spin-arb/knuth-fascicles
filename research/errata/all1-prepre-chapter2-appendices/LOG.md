# errata-resolution--all1-prepre-chapter2-appendices: log

## 2026-12-08 06:46Z, frozen before any entry body in scope is read or any row built

**Question.** Resolve the remaining entries of Knuth's archival list `all1-prepre.ps.gz` ("earliest
errata" to Volume 1, third edition, 1997 to January 2011): the Chapter 2 text-page entries
(pp.232-464) into `inventory/errata/all1-prepre.ps.gz/p232-464.tsv` and the appendix and index
entries (pp.619-630) into `.../p619-630.tsv`. This is the 165-entry handoff of
`research/errata/all1-prepre-chapter1` (README, Handoff).

**Scope and budget.** Heads `all1-prepre.ps.gz:222` to `:379` (158 entries, text pages 233-457) and
`:605` to `:611` (7 entries, pp.620-629), taken from the committed
`research/errata/all1-prepre-resolution/data/heads.tsv` and re-extracted here from the
digest-checked source with its `tools/heads.py`. Bounded by the swarm run's custody deadline
(08:33Z), no paid sources. Stop test: if annotations are not complete by 07:55Z, cut at the last
completed section boundary, build rows only for completed entries, and hand off the rest by
ordinal.

**Source.** `sources/registry.tsv` row `all1-prepre.ps.gz`, fetched into the gitignored
`sources/cache/`, digest match; rendered with Ghostscript and read in a `pdftotext -layout` dump,
with formula-bearing entries read again on page images (scratch, not committed).

**Rows.** The all1-prepre-chapter1 rules unchanged, as implemented in its `tools/build_rows.py`,
with only the zone widened to pp.232-464 and pp.619-630:
- kind from the list's typography as extracted by `heads.py` (unchanged);
- unit on a text page from the printed Volume 1 contents spans
  (`research/errata/v1-v3-contents-units/data/contents-v1.tsv`): a page inside one span is
  `observed`; a start page shared with the previous section's last page (or with several starts)
  is `observed` only if the entry names an item that decides the side, else `provisional`;
- appendix and index pages: the unit whose span holds the page (`app-a`, `app-b`, `app-c`,
  `index`); a page where one appendix ends and the next starts follows the shared-page rule;
- item: a named exercise/equation/algorithm/program/figure/table when the head names one, else
  the page (with line when the head is just one line);
- nature from the schema vocabulary; concepts only existing records in `inventory/concepts/`,
  else `none`; summaries in our own words, never transcription;
- incorporated: the list's own note (all corrections made in later printings).

**Checks before integration.** `heads.py` re-extraction identical to the committed heads on the
compared columns; a seeded sample of 20 in-scope entries (seed 20261208) re-read on page images
agrees on kind, page and location; validator 0 problems. Author check only; no second reader in
this take.
