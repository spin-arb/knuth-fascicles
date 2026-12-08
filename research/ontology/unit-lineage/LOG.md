# unit-lineage: how a draft, a printed fascicle and a hardcover section are linked

Investigation `ontology-design--unit-lineage` (with fascicle-inventory), swarm run
20261208T125217Z-28d94c, 8 December 2026. Base: origin/master at the claim.

## Question

The inventory records the same section at up to three stages: a pre-fascicle draft (`pf*`), a
printed fascicle (`v4f*`, `v1f1`) and a hardcover volume (`v1`-`v3`, `v4a`, `v4b`). The schema
(inventory/README.md) defines one field for this, `incorporated_into`, as "fascicle section to
hardcover section". Do the 285 unit records apply one rule, and if not, what single documented
rule holds all of them?

## Census of the records as found (tools/check.py --census; data/census-before.tsv, data/problems-before.tsv)

- `incorporated_into` is a string on all 285 records, with four meanings mixed:
  1. **a locator, but to different stages.** pf5a/pf5b/pf5c/pf6a/pf7a and pf0a point to the
     printed fascicle (`pf5c:7.2.2.1 -> v4f5:7.2.2.1`); pf0b, pf0c, pf1a, pf1b, pf4a and pf4b skip
     it and point to the hardcover (`pf0b:7.1.1 -> v4a:7.1.1`) although the printed fascicle unit
     exists and its own page map was derived from that very draft.
  2. **`""`** on all 148 v1/v2/v3 records (hardcovers: nothing later).
  3. **`"unknown"`** for three different situations: hardcover units of v4a and v4b (nothing
     later, the same situation as 2.), sections whose next stage Knuth has announced but not
     published (v4f7, pf8a-pf14a, v1f1), and genuinely undetermined parts (fascicle prefaces,
     indexes, covers).
  4. **wrong.** pf2a (7.2, 7.2.1, 7.2.1.1), pf2b, pf3a and pf3b (7.2.1.4, 7.2.1.5) say
     `"unknown"  # a pre-fascicle precedes its hardcover volume; not yet incorporated`. These are
     the 2004-2005 drafts of Fascicles 2 and 3 (2005) and Volume 4A (2011): the printed units
     v4f2:7.2.1.1 ... v4f3:7.2.1.5 already record them as `draft_predecessor`, and the v4a units
     record them as `aligned_from`. Likewise pf7a:7.4.1.2 and pf7a:7.5.1 say `unknown` while
     v4f7:7.4.1.2 and v4f7:7.5.1 record them as `aligned_from`; and v4f2:7.2, v4f2:7.2.1 say
     `unknown` while v4a:7.2 and v4a:7.2.1 name them as `fascicle_predecessor`.
- Three undocumented backward fields carry the same lineage in the other direction:
  `draft_predecessor` (10, on v4f2-v4f5: the draft this printed unit publishes),
  `fascicle_predecessor` (18, on v4a/v4b: the printed fascicle unit this hardcover reprints),
  `aligned_from` (22, on v4a, v4b, v4f6, v4f7: the draft whose pages the record's locators were
  derived from; on v4a/v4b it skips the fascicle stage, so it is method provenance, not lineage).
- Consumers: the site (site/kfsite/pages.py) draws "incorporated into" / "Drafted in" links and
  lineage edges from every value other than `""` and `"unknown"`; the validator accepts `""`,
  `"unknown"` or a unit locator. The coverage synthesis reads the backward fields.

So the lost distinctions are: next stage versus eventual stage; terminal versus pending versus
undetermined; and forward versus backward fields that can disagree. Against the rule below,
the records as found had 200 problems: 185 value-set (R2: `""` and hardcover `"unknown"`), 6
drafts skipping their printed fascicle (R1) and 9 backward fields not named back (R3).

## Frozen rule (before migrating; not changed afterwards)

R1. `incorporated_into` names the same section's **immediate next published stage**: a pre-fascicle
    draft points to the printed fascicle unit that published it; a printed fascicle unit points
    to the hardcover unit. A draft points straight to a hardcover only if no printed fascicle
    carried the section.
R2. Its value is one of: a unit locator (work locator on `_work.toml`); `"none"` on hardcover
    volumes (v1, v2, v3, v4a, v4b), the last stage the inventory models; `"pending"` when Knuth
    has announced the later stage but not published it (cited in the trailing comment from a
    pinned source); `"unknown"` when not established. `""` is retired (migrated to `"none"`).
R3. `draft_predecessor` (printed fascicle unit -> its draft) and `fascicle_predecessor`
    (hardcover unit -> its printed fascicle unit) are optional inverses of R1. Where present, the
    named unit's `incorporated_into` must be this unit.
R4. `aligned_from` names the draft unit whose pagination the record's locators were derived
    from: method provenance, which may skip a stage. It must name an existing `pf*` unit.
R5. A migrated value needs evidence already in the inventory (a backward field or `aligned_from`
    on the target pointing back) or a pinned source; otherwise the value stays as it was.
    Standing of a migrated locator stays `provisional` where the old one was provisional.

Completeness: every one of the 285 unit records satisfies R1-R4 after migration (tools/check.py),
validate.py reports 0 problems, and the site builds. Budget: this session.

## Sources

- `taocp.html`, pinned in sources/registry.tsv (sha256 bf8700b1...6fae, fetched 2026-12-04,
  Last-Modified 07 Nov 2026); re-fetched 2026-12-08 with the same sha256. It says "The future
  Volume 4C is currently represented by Volume 4 Fascicle 7", lists 7.2.2.3-7.2.2.9, 7.4,
  7.4.1, 7.4.1.1, 7.4.1.2, 7.5, 7.5.1 among "the remaining subvolumes, currently in preparation",
  offers Pre-Fascicles 8a and 9b "for alpha-testing", and says "MMIX will also take the place of
  MIX in all subsequent editions of Volumes 1, 2, and 3".

## Attempts

### Attempt 1 (adopted): migrate the forward field, keep the backward fields

- tools/migrate.py edits only the `incorporated_into` line of each record, from explicit tables
  whose every entry cites the evidence already in the inventory (R5): the printed unit's
  `draft_predecessor`, `aligned_from`, per-subsection `draft` keys or notes, and the hardcover
  unit's `fascicle_predecessor`; for `"pending"`, the pinned taocp.html sentences.
  225 records changed (data/migration.tsv: old and new line for each): 185 to `"none"`, 17 to a
  locator (15 drafts, 2 v4f2 units), 23 to `"pending"`. Locator standings stay `provisional`;
  `"pending"` lines are `observed` against the pinned page.
- Left as `"unknown"`: fascicle front matter, prefaces, indexes, covers, v4f2:7 / v4f3:7 / v4f4:7
  (page-0 Chapter 7 notes), v4f7's answers to puzzles and Breaking News, v1f1's front matter
  and index. No inventory evidence says where (or whether) these reappear in a hardcover.
- Backward fields were not added where missing (v4f0, v4f1, v4f6, v4f7 have no
  `draft_predecessor`): they are optional, and those works were outside this investigation's
  declared paths.
- tools/check.py after migration: 285 unit records, 0 problems (data/problems-after.tsv).
- software/validate: new rule `lineage` (value set; `"none"` exactly on hardcover units;
  `incorporated_into` names a recorded unit when its work is inventoried; inverses; `aligned_from`
  a recorded pre-fascicle unit), 3 fixtures. On origin/master's records the new validator reports
  340 `lineage` problems (148 v1-v3 sections twice, as retired `""` and as not `"none"`; 35 v4a/v4b
  sections; the 9 inverse disagreements; no other kind); after migration 0, with an empty baseline. It does not detect a draft skipping its
  fascicle when the fascicle unit has no backward field; check.py does.
- site/kfsite/pages.py treated every value other than `""` and `"unknown"` as a locator; it now
  shares the three words (`LINEAGE_SENTINELS`) and prints "none (a hardcover volume)" and
  "pending (announced, not yet published)". `python3 site/build.py` generates 1172 pages;
  find.test.mjs 30/30 and statements.test.py 0 problems.

## Verdict

Adopted: one rule (R1-R4) now holds every unit record; the lost distinctions (next vs eventual
stage; terminal vs pending vs undetermined) are recorded and mechanically checked. Eight drafts
(pf2a x3, pf2b, pf3a, pf3b x2, plus pf7a's two excerpts) that said, wrongly, that they were not
yet incorporated now name the printed unit their own successors already named.

## Next

- Where a printed fascicle unit lacks `draft_predecessor` (v4f0, v4f1, v4f6, v4f7), adding it
  would let the validator detect a draft that skips its fascicle; a fascicle-inventory take that
  touches those works can add it mechanically from this table.
- The site labels the fascicle -> hardcover link "Drafted in" on hardcover pages; "Earlier
  stage" would be truer now that drafts link to fascicles (public-site).
- `"unknown"` remains for fascicle prefaces, indexes and page-0 notes; reading Volume 4A/4B's
  prefaces against the fascicles' could settle whether any is reprinted.

## Independent review (RULES C4), 8 December 2026

Reviewed by an agent other than the author (swarm run 20261208T134215Z-5a5770; the investigation
was re-acquired for integration after the author released it), at PR #203 head 9b7a4d76. The review
did not change the frozen rule R1-R5 or any record.

- **Locators (17).** An independent script re-derived each one from the records. Every target exists.
  pf2b, pf3a, pf3b (2), pf4a and pf4b are named back by `draft_predecessor`; pf7a's two
  excerpts by `aligned_from`; v4f2:7.2 and v4f2:7.2.1 by `fascicle_predecessor`. pf1a and pf1b
  match v4f1's per-subsection `draft` keys. pf0b, pf0c, pf2a:7.2 and pf2a:7.2.1 rest on the
  v4f0/v4f2 notes and v4a's `fascicle_predecessor`/`aligned_from` chain, as R5 allows. No draft
  skips an existing printed-fascicle unit of its section. pf12a:7.4.1.2 and pf14a:7.5.1 stay
  `"pending"` correctly: v4f7's units of those sections are only preface excerpts.
- **"pending".** taocp.html was re-fetched with the pinned sha256 (bf8700b1...6fae) and contains
  the cited sentences. For v1f1, the announcement is conditional and undated: the same page puts
  the revision of Volumes 1-3 "after Volume 5 has been completed". It is still an announced,
  unpublished stage under R2.
- **Rule effect.** The new validator gives 340 `lineage` problems on origin/master c90ab1ab (after
  #204-#207), as the PR states. On the merged tree (head + c90ab1ab) check.py reports 0 problems
  in 285 records, validate.py 0, test_validate passes, `frontier.py check` reports 0 errors, and
  the site builds 1191 pages. Master's later changes touch only pf6a/v4f6 `defines`/`uses`, so no
  re-migration was needed.
- **Finding, fixed after integration.** tools/migrate.py truncated data/migration.tsv even without
  `--write`, so the re-run that this log's "What's next" suggests would have emptied the 225-row
  evidence table. The review's own dry run did that and the table was restored from the PR head.
  The dry run now writes nothing. `--write` never replaces an existing table: with no rows it
  leaves the table as it is, and with rows it writes a dated table beside the original.

Verdict: accepted for integration.
