# missing-concept-records: create the concept records other records already point to

Claim `missing-concept-records` (idea from the coverage synthesis of 8 December, C8; admitted by
this investigation through `claim --consolidate` and set `open` in the PR that does the work).
Run 20261208T063331Z-24ff31, session eeff45672665, base `origin/master` at checkout.

## Frozen before reading (copied from the claim's stop test, with the reading rules made exact)

- **Range:** the 8 dangling relation targets of `research/synthesis/coverage-feda89/data/dangling.tsv`
  (rows `concept.relation` and `unit.uses`) and the 48 `term:` targets of
  `research/synthesis/coverage-feda89/data/missing-terms.tsv`, re-measured on the checkout.
- **Completeness:** zero dangling relation targets afterwards; every `term:` in the pf3b sidecar
  either resolves to a concept record with a located definition or use, or stays `term:` with a
  stated reason in `data/decisions.tsv`.
- **Accuracy:** a record's `defined_in`/`occurs_in` and every `content` item cite a printed page of a
  pinned, digest-checked source read in this investigation (sources/registry.tsv rows; per-page
  text rendered locally with gs + research/inventory/v1f1-mmix-draft/tools/pagetext.py, gitignored);
  words are our own, numbers and formulas stated as facts. A record whose subject Knuth only
  names (an outside theorem used in an answer) says so: `occurs_in` the unit, content `at` the
  answer page, no `defined_in`. Duplicates of an existing record are not created: the reference is
  rewritten to the existing id, and the decision is logged.
- **Classification:** each new record has at least one MSC2020 facet whose code and label are read
  in the pinned MSC_2020.csv (sha256 f7c889354c20…d3c78c), standing `provisional` (classification
  judgement, one reader). Other facets only when checked; otherwise none (absence is not `none`).
- **Budget:** one session (about six hours of work); what remains is handed off exactly.

## Attempts

### Attempt 1 (2026-12-08, one session): read, record, rewrite

- **Sources.** Fetched fasc2b, fasc3a, fasc3b, fasc4a, fasc5c, fasc7a, fasc9b, fasc1a (and fasc0a, fasc5b,
  unused) from Knuth's site; every digest matched its sources/registry.tsv row. Rendered with
  ghostscript pdfwrite and `research/inventory/v1f1-mmix-draft/tools/pagetext.py` into the gitignored
  cache. `tools/grep_pages.py` searches the page text and reads the printed folio from the running
  head where pagetext reports `unknown` (the 2019+ drafts set their folios differently). MSC_2020.csv
  fetched afresh, digest f7c889354c20…d3c78c as pinned.
- **Reading.** For each target the exercise or text page named by the sidecar's `at` (or the referring
  record's evidence) was read, with the draft's own index used to find further pages; every content
  item in `tools/records.py` cites the page it was read on. What Knuth does not name is said so in
  the record (branch-and-bound, quasi-polynomial, basic hypergeometric series, 1psi1 summation).
- **Decisions** (`data/decisions.tsv`, 56 rows): 55 records created; `bitwise-operations` merged into
  the existing `bitwise-boolean-operations` (already aliased "bitwise operations"); `term:composition`
  recorded as `integer-composition` (a bare id would collide with functional composition). No term is
  left as `term:`. `ferrers-diagram` drops its alias "Durfee square", now a record.
- **Rewrites** (`tools/rewrite.py`): 65 sidecar links (pf3b 7.2.1.4) from `term:` to ids; one relation
  in algorithm-7-2-2-1n; the "targets not (yet) recorded" comments of nine records; the ten
  validator baseline rows for these targets removed as stale.
- **Check against the frozen rule.** Rerunning the synthesis' `coverage.py` on the result: dangling
  concept-relation and unit-uses targets 0 (were 8 + 2), missing sidecar terms 0 (were 48), concepts
  598 (were 543), every new record has an MSC2020 facet verified in the authority (codes.tsv
  regenerated: 182 codes, all present). `software/validate/validate.py`: 0 problems, 0 stale.
  Verdict: **met**.
- **Limits.** All placements are one reader's judgement (`provisional`); a second reader is the
  classification-crosswalk programme's ordinary work. No Wikidata, Wikipedia, OEIS or ACM CCS facets
  were added. Units' `defines`/`uses` were extended mechanically (see attempt 2), not by a
  separate reading. Several notions (heap, doubly linked list, generating function, Euler's
  summation formula, Stirling's approximation, Mellin transform) are defined in Volumes 1-3, which
  are not freely available; they carry no `defined_in`, only the draft pages that use them.

### Attempt 2 (same session): admission, then regeneration on the moved master

- `verify` refused implementation under a consolidation hold: an idea claim is admitted first. #175
  admitted it (idea -> open); the consolidation hold was released and an ordinary claim taken.
- Master had moved (unit-concept-backfill #174 merged, and the validator now enforces that units'
  `defines`/`uses` and concepts' `defined_in`/`occurs_in` are mutual). Rather than replaying the first
  commit, the records and rewrites were regenerated on the new master with the same tools
  (`records.py --write`, `rewrite.py --write`, msc_codes.py), and the unit side was made mutual with
  `research/inventory/unit-concept-backfill/tools/backfill.py --write`: 63 entries (7 defines, 56
  uses) added to 9 units, nothing mirrored into concepts (its mirrored.tsv unchanged).
- Check: coverage.py on the result gives 0 dangling concept references, 0 missing terms, 598
  concepts, units without concepts 213; validate.py 0 problems, 0 stale. Verdict unchanged: **met**.
