# errata-resolution--err3-1e-resolution: Volume 3 (1st edition) archival errata, resolved row by row

**Question.** The archival decision (research/errata/archival-edition-changes) found that
`err3-1e.ps.gz`, Knuth's transcript of 22 years of notes in his copy of Volume 3's 1st edition
(copies printed since March 1975), is errata to that printed edition and in scope, but that no free
pagination source exists for that edition: its rows can be located only by named anchors. Resolve
every entry. Programme `errata-resolution`; mechanism `errata:err3-1e.ps.gz`; idea claim
`errata-v2-v3-earlier-changes`.

**Rule and budget:** [LOG.md](LOG.md), frozen at 08:01Z before any entry body was read, with one
amendment (08:03Z: two further anchor kinds, A4 a plan naming its own section, A5 a page anchor)
and the zone decisions recorded before rows were built. Work `v3e1`. An **anchor** is an entry
whose own text names the section containing the change (a section heading, an item named with its
own section number, an answer naming its exercise's section, a plan naming its section, or an
entry that fixes which section a given page holds). A cross-reference from changed text is never an
anchor. **LCA rule:** the list is in page order, sections are contiguous and nested, so a row lies
in the lowest common section of the nearest anchors on either side; with an anchor on one side
only, the work. Answers: a section only when the same section anchors both sides, otherwise
`v3e1:answers`.

## Result

**705 of 705 entries resolved** in `inventory/errata/err3-1e.ps.gz/` (pviii-x 4, p5-570 439,
p571-700 253, p702-727 9): 171 bugs, 515 amendments, 19 plans; all observed.

| unit | rows | basis |
|---|---|---|
| a named section (5.1.4, 5.2.1 twice, 5.4, 5.5, 6.2.4) | 6 | the entry is an anchor |
| `v3e1:5` | 145 | text between anchors of different Chapter 5 sections (pp.72-471) |
| `v3e1` | 290 | text with an anchor on one side only: pp.5-72 before the first, pp.471-570 after the last |
| `v3e1` | 12 | front matter (4); appendices, index and endpapers not named (8) |
| `v3e1:index` | 1 | the entry names the index |
| `v3e1:answers` | 251 | answers without same-section anchors on both sides |

(The `v3e1` rows are located by page; their section is `unknown` because nothing in the list
names it.) Natures: answer 144, math 124, exercise 61, history 60, bibliography 49, typo 48,
new-exercise 46, wording 43, new-text 41, cross-ref 16, algorithm 16, notation 15, table 15,
figure 14, program 11, index 2. 44 rows link existing concepts (heap 15,
optimum-binary-search-tree 11, multiset-permutation 6, involution 5, permutation-network 5,
random-binary-tree 2); no concept records were created. `incorporated` is `unknown` except for the
three plans for Sections 6.2.5 and 6.6, which the 2nd-edition contents show were not carried out.

**Why so coarse.** Only 8 of 705 entries name their own section (`data/anchors.tsv`). Hundreds
cite other sections (`Theorem 5.1.4H`, `Section 6.2.2`, `exercise 5.2.1-11`), but a citation from
new text says nothing about where that text stands. The frozen rule refuses to place rows by topic
(Shellsort, heaps, hashing are obvious to a reader), because that would be an invented pagination.

**What the list contains.** Much of Volume 3's 2nd edition in draft: Eulerian numbers redefined by
descents, the Shellsort increment notation and the Incerpi-Sedgewick and Sedgewick sequences with
Theorem I, oracle renamed adversary, Foata-Schutzenberger and hook-walk exercises, primitive
sorting networks and Young tableaux, universal hashing, Robin Hood hashing, associative block
designs, and history (the Book of Formation, Li Shan-Lan, Zuse's 1945 insertion sort, Lehmer's
binary search, Thue's trees and tries, Pareto and Gini). Two printed pages (ords 389-390: 585, 586)
stand between 534 and 537 and are probably misprints (findings.tsv).

## Checks

- `tools/check.py` (independent of the builder): 705 rows, ids exactly 4..708, heads' page,
  location, date, key and kind reproduced; every unit re-derived from the anchors by a differently
  stated rule; anchors in section order in both zones; 0 problems. Validator: 0 problems.
- 20-row re-read (seed 20261208) against the rendered list: kind 20/20, location 20/20.
- Author check only; no second reader.

## Handoff

- **Pagination of the 1st edition.** A free contents of Volume 3 (1st edition, 1973) would place the
  290 one-sided text rows and refine the 145 Chapter 5 rows at once: run the contents-span rules of
  research/errata/v1-v3-contents-units with units `v3e1:<section>`. Catalogues already tried:
  GVK enrichment (archival decision); archive.org metadata (`B-001-002-138-NLA` is a stub with
  no page images). Not yet tried: DNB, SWB, HEBIS, Library of Congress tables of contents.
- **Answers by section:** 251 rows in `v3e1:answers`; pairing new answers with the new exercises
  they answer (same number, same topic, often both in this list) would place them provisionally.
- **Incorporation:** `unknown` throughout; a row-by-row check against err3.textxt and the
  2nd-edition text is not supported by any free source of that text.
- Next archival file: `err1-2e.ps.gz` (Volume 1, 2nd ed.) by the same rule.

## Rebuild

From the repository root, after fetching and digest-checking `err3-1e.ps.gz` into
`sources/cache/` and rendering it as in research/errata/archival-edition-changes/README.md:
`python3 -I research/errata/err3-1e-resolution/tools/build_rows.py`, then
`python3 -I research/errata/err3-1e-resolution/tools/check.py`.
