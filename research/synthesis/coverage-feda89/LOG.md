# Coverage synthesis: what the inventory still leaves unlocated or unplaced (8 December 2026)

Claim `synthesise` (recurring), swarm run 20261208T054729Z-feda89, hold session bd192525da4f.
Base: origin/master d2f746dcf2. Previous synthesis: `inventory-relations-723c43` (#150, at fe398aa2b7),
whose `coverage.tsv` counted what exists per work. This one measures the complement: what the
destination (every section located, every concept placed in MSC2020, ACM CCS, OEIS and Wikidata,
every erratum resolved) still lacks, from the records themselves.

## Frozen before measuring (05:58Z)

- **Material:** every record under `inventory/` and `sources/registry.tsv` at d2f746dcf2.
- **Gap definitions** (a record counts as a gap only by these rules, computed by `tools/coverage.py`):
  - *unit unlocated*: `pages` missing, empty or containing `unknown`.
  - *item unlocated*: a named item (algorithm, program, theorem, figure, table) or a located
    exercise row whose page is missing, empty or `unknown`; an exercise row whose `answer_page`
    is `unknown` counts separately.
  - *unit without concepts*: `defines` and `uses` both empty.
  - *concept unplaced in scheme S*: no facet of scheme S with standing `observed` or `provisional`.
    OEIS is measured over all concepts and separately over `type = sequence`/`mathematical-object`,
    since most concepts have no integer sequence; absence of an OEIS facet is not a defect by itself.
  - *concept unlocated in print*: `defined_in` and `occurs_in` name no unit of a printed work
    (v1, v2, v3, v4a, v4b, v1f1, v4f0-v4f7).
  - *erratum unresolved*: an errata source in `sources/registry.tsv` with no row set under
    `inventory/errata/`; within a row set, `unit` or `item` `unknown`, `unit` naming no unit record,
    standing other than `observed`, `concepts` `none`/`unknown`, `incorporated` `unknown`.
  - *dangling*: an identifier referenced by one record set that names no record of another.
- **Standing:** counts are `observed` (computed from records); denominators are the records' own,
  except where `_work.toml` lists its sections. Interpretations are `conjecture` and say so.
  No inventory record is edited; implied work goes to idea claims with their own stop tests.
- **Cold check:** at least one count per layer is re-derived from a vendored source, independently of
  the TSVs (errata heads; a draft's exercise count).
- **Budget:** one session, ending before the hold's 07:42Z expiry.

## Method and attempts

1. `tools/coverage.py REPO OUT` (standard library, read-only) writes the tables in `data/` and
   `data/summary.txt`. First run flagged 4 concept `occurs_in` page locators (`v4f2:p20:l7`, `v3:p711`)
   as dangling; they are valid page locators, so the rule now accepts `<work>:p<page>[:l<line>]`.
   It also flagged 21 draft units' `parent`: a pre-fascicle holding one section has no record of
   the parent, by design, so those are tagged `(draft-parent)` and not counted as defects.
2. Draft-to-print reach of draft-only concepts through `aligned_from`/`draft_predecessor` (C2). Note
   that v4f0 and v4f1 units carry no `aligned_from`, so pf0/pf1 concepts reach print here only
   through v4a; the v4f0/v4f1 page maps exist in their investigations.
3. Inverse check of concept `defined_in`/`occurs_in` against unit `defines`/`uses` (C3).
4. Errata sources: registry against row sets; the seven unresolved files fetched from
   `https://www-cs-faculty.stanford.edu/~knuth/` to `/tmp` (not vendored, not committed), sha256
   compared with the registry (all seven match: err1-2e fdcdb6d6..., err2-2e 9796122b...,
   all2-prepre 19e5566f..., all2-pre 8da7b170..., err3-1e 769f36bf..., all3-prepre 1285cf18...,
   all3-pre a36ea694...) and `%%Pages` read: 80, 142, 50, 19, 109, 43, 15 (all1-prepre 50 and
   all1-pre 20, for comparison).
5. `tools/cold.py REPO`: cold recount of heads per vendored TeX file (C7).

## Cold checks

- Errata layer: data/cold-errata.tsv (heads from the vendored TeX, independent of the rows) and the
  seven digests above.
- Section layer: the unit pages come from earlier investigations' anchors; this synthesis did not
  re-derive a page from a source. The cold check here is structural only: every `_work.toml`
  section list entry resolves to a unit record. Not a textual proof of coverage.
- Concept and facet layers: counts are of records; no source can recount them.

## Implied claims (status idea)

printed-concept-locators-remaining (C2), unit-concept-backfill (C3), errata-v2-v3-earlier-changes
(C5), errata-locator-repairs (C6, C7), missing-concept-records (C8). Facet gaps (C4) are already the
open classification-crosswalk programme's question and get no new claim.
