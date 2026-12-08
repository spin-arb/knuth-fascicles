# Investigation log: fascicle-inventory--printed-v4f4-concept-locators

Append-only. Acquired 2026-12-08T05:15Z (session 64cb14d826da), mechanisms
`concept-locators:pf4a-pf4b-printed` and `msc2020-codes-extract`, across classification-crosswalk;
paths this directory, the 54 named concept files and `inventory/vocabularies/msc2020/codes.tsv`.
Peer in swarm run 20261208T050323Z-bbf78c (preference: concept records, for example regenerating
the MSC2020 code list or occurs_in links to the printed v4f4 and v4a sections). Budget: one session,
custody deadline 07:03Z.

Draws on `research/inventory/v4f4-printed-units` (item-alignment.tsv, page-zones.tsv),
`research/inventory/v4a-printed-units` (items.tsv, segments.tsv), and the handoffs of
`fascicle-inventory--pf4b-history-concepts` and `--pf7a-tractable-csp`.

## Why this range

Ranking concept records by printed sections missing beside a draft locator: every record drafted in
pf4a:7.2.1.6 (40) or pf4b:7.2.1.7 (14) named no printed v4f4 or v4a locator, although both printed
units exist with aligned items. 7.1.x (v4f0/v4f1/v4a, about 110 records) and 7.2.1.1-5 have the same
gap and are left as the next range (below).

## Frozen before editing records

**Range.** The 54 concept records whose defined_in/occurs_in names pf4a:7.2.1.6 or pf4b:7.2.1.7 and
no v4f4 or v4a 7.2.1.6/7.2.1.7 locator (list: `data/locators.tsv`, column `concept`).

**Rule** (`tools/locate.py`, deterministic):
- item rule: an algorithm or theorem record whose draft item is aligned in v4f4 item-alignment.tsv
  or v4a items.tsv gets the printed item locator (`v4f4:7.2.1.6:alg-B`), inheriting the
  alignment's standing;
- page rule: otherwise the record's own content `at` pages in the draft are carried through an
  observed v4f4 page zone or an observed v4a segment; the first carried page gives the section
  locator, standing provisional (a position inferred from the draft, printed text not read);
- no carry: when no content page lies inside an observed v4a segment (the gaps pf4a pp.10-15,
  17-23 and pf4b pp.15-27, where the offset changes), v4a is recorded `unknown` and no locator is
  added;
- the printed locator joins the same list (defined_in or occurs_in) as the draft locator it mirrors,
  as the v4f2/v4f3 records already do.
Each changed record carries a comment naming `data/locators.tsv` for the per-locator standing,
since `defined_in`/`occurs_in` entries hold no standing of their own.

**MSC2020.** Regenerate `codes.tsv` with `research/inventory/pf1a-bitwise/tools/msc_codes.py`
against the pinned MSC_2020.csv, fetched fresh and digest-checked; a code missing from the file is
an error.

**Check before integration.** (a) every item locator's label compared with the concept label and
with both printed units' item labels, and the concept's own draft pages compared with the aligned
item's draft page; (b) independent printed pages: the index amendments in
`sources/knuth/errata/err4f4.textxt` print v4f4 page numbers; for each index head word found in a
located record, compare the record's carried pages with the index pages (`tools/index_check.py`).
At least 10 assertions.

## Attempt 1 (2026-12-08)

MSC_2020.csv fetched to scratch: 797211 bytes, sha256 f7c889354c20...d3c78c (matches the pin).
`msc_codes.py`: 167 codes, all present; codes.tsv gains 8 rows (00A65, 01A25, 01A27, 01A32, 01A35,
01A45, 01A50, 05-03) and 8 rows whose concept lists grew (the pf4b history concepts,
algorithm-7-2-1-7n).

`locate.py --apply`: 108 locator decisions on 54 records.
- v4f4: 54 added; 19 item locators (3 observed via errata: alg-P, alg-F, thm-S; 16 provisional),
  35 section locators by the page rule (provisional).
- v4a: 50 added (19 items, 2 observed: alg-L, alg-S; 31 section locators), 4 unknown:
  decorated-binary-tree (draft p.16 only), random-binary-tree (pp.12, 15), worm-walk (pp.13-14),
  hindenburg-combinatorial-school (pp.21-22): their pages fall in segment gaps.
`software/validate/validate.py`: 0 problems.

Check (a): all 19 item locators agree (labels identical up to the section prefix in both units;
every concept's draft pages include or neighbour the aligned item's draft page, answer algorithms
by their answer page). 19/19.

Check (b) (`data/index-check.tsv`, 20 rows): rows whose head is a proper name or specific term are
the informative ones. Carried page equals an index page for spanning-tree (Feussner, p.24),
morse-code-sequence (Fibonacci numbers, pp.50 and 106), genji-ko (Japanese mathematics, pp.65-66),
seki-permutation-rule (Japanese mathematics, p.54), tot-tibi-problem (Permutations of a Latin verse,
pp.63-65), oriented-forest (Scoins, p.23), algorithm-7-2-1-6b (Skarbek, p.6), tree-rotation (Tamari,
p.82), wallis-factorization-algorithm (Combinations of a multiset, p.111): 9 agreements across both
text zones and both answer zones. The "disagree" rows are mentions of the head word at pages the
record does not locate (for example Tamari's name in tamari-lattice, whose content pages are the
text pp.34-35 and answer p.55, while the index cites the answer page 82 that tree-rotation locates),
or generic heads (Combinations, Permutations, Recursive, Composition); none contradicts an offset.
Together 28 assertions re-checked, 28 consistent.

Standing kept as recorded: the index confirms the offsets at those pages, not each concept's
presence, so no section locator is raised to observed.

## Not done (next steps)

- The same rule for 7.1.1-7.1.4 (pf0b/pf0c/pf1a/pf1b -> v4f0/v4f1/v4a, about 110 records) and
  7.2.1.1-7.2.1.5 (v4a, about 60 records), using the v4f0/v4f1 printed-unit alignments where they
  exist.
- `defines` lists of inventory/units/v4f4/7.2.1.6.toml, 7.2.1.7.toml and the v4a units could name
  these concepts (unit files were outside this investigation's paths).
- `inventory/vocabularies/msc2020/README.md` still describes the 2026-12-04 regeneration (81 codes);
  outside this investigation's paths.

## Integration (2026-12-08)

PR #160 opened at 1b7fe45a56. Its first `frontier` check failed because the PR body did not begin
with the `Claim:` line (class A, the change's own body); the body was corrected, and this entry is
the commit that gives the check a fresh event.

Merging master (#156-#159) conflicted only in codes.tsv: #159 (contested-placements) had already
regenerated it. Regenerated again from the merged concept records with the same tool and pinned
file: 165 codes, byte-identical to master's, so this investigation no longer changes the extract.
