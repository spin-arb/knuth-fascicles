# Working in knuth-fascicles from ChatGPT

There is no coordinator. The repository's files under
[`frontier/`](frontier/README.md) are the shared state, and there is no coordination
channel or message board.

**Start here:**
1. Read [`frontier/README.md`](frontier/README.md) for the protocol and the lexicon (`take one`,
   `where are we`, `review`, `needs me`, etc.). A question gets an answer, not a PR.
2. Read the published status page on **issue #1** (and Needs Louis on **issue #2**) together
   with `frontier/claims/`, `frontier/deltas/`, `frontier/surface.tsv` and `inventory/`.
3. For read-only work (review, exploration, mathematical audit, synthesis), read the primary files,
   commits and evidence bundles directly — never rely on prose summaries.

**Hard invariants (full rules in [`CLAUDE.md`](CLAUDE.md)):**
- **Identity:** commits as `Louis Maddox <louismmx@gmail.com>`, author and committer. No AI
  attribution anywhere in commits, PR titles, PR bodies or blog posts.
- **Provenance:** `by:`, `drafted_by` and `reviewed_by` fields in `frontier/` are internal records;
  never copy them into commit or PR metadata or blog posts.
- **Merging:** `coord.py head-sha` before and after, `expectedHeadSha`, a hand-written squash
  message, and owner approval for RULES D (`docs/team/RULES.md`: spending, rules, roles).
- **Records:** faithful, located and evidenced; nothing invented; freely available sources only;
  vendored errata files unmodified. Name things by mechanism, never by model.
- **Evidence:** deltas are append-only, a stop test is frozen before data, and a verdict is never
  relaxed after the data (RULES C2).
