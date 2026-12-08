# Edition rewrites: what Knuth's earlier-edition change lists show about Volumes 1-3 (8 December 2026)

> Investigation research/synthesis/edition-rewrites-28d94c/ of the knuth-fascicles inventory: 6 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/synthesis/edition-rewrites-28d94c/

Investigation `research/synthesis/edition-rewrites-28d94c/`.

# Edition rewrites: what Knuth's earlier-edition change lists show about Volumes 1-3 (8 December 2026)

- **Record**: [`research/synthesis/edition-rewrites-28d94c/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/synthesis/edition-rewrites-28d94c/)
- **Programme**: unknown
- **Log**: [`research/synthesis/edition-rewrites-28d94c/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/edition-rewrites-28d94c/LOG.md)
- **Data files**: 9

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/synthesis/edition-rewrites-28d94c/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/edition-rewrites-28d94c/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | E1: Knuth's old-edition change lists map the sections he rewrote. Across 115 sections present in both editions of Volumes 1-3, text amendments per old page (err1-2e, err2-2e, err3-1e) rank with page growth to the next edition: Spearman 0.54, permutation p < 0.001 within volume (v1 0.52, v2 0.75, v3 0.30); observed rows only 0.43. Densest: v3 5.3.3 (20 amendments on 11 pages), v1 1.2.5, v2 3.2.2, v2 4.7 (16 on 10 pages; grew to 13), v1 1.2.9 and 1.2.10; most amended in total, v3 6.4 (46) and v2 4.5.4 (43, from 35 to 39 pages). | [`research/synthesis/edition-rewrites-28d94c/data/sections.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/edition-rewrites-28d94c/data/sections.tsv); data/tests.txt (H1); cold head counts LOG step 3 (6.4, 4.5.4, 3.3.4 match the rows exactly or by two shared-page rows) — Assumes: section spans from start pages in the pinned contents scans; a section's introductory pages are its own entry |
| [2](#finding-2) | observation | E2: Rewriting does not predict the new edition's bugs. Amendment density against the bugs per page a section drew in the new edition's first period (all1/2/3-prepre, 1997-2011): Spearman -0.02 (p 0.47), and -0.03 controlling for the old edition's bug rate; page growth likewise -0.05. Splitting the amendments by date (drafted within three years of the new edition, 581, or earlier, 255) changes nothing (0.007 and -0.02). The frozen H2 and H5 fail. | data/tests.txt (H2, H2-partial, aux-growth), data/h5.txt — Assumes: amendments count entries, not the amount of new text; the early lists span 13 years, so a short-lived excess would be diluted |
| [3](#finding-3) | conjecture | E3: Bug-proneness belongs to the section more than to its rewriting. The old edition's bug rate ranks with the new edition's early bug rate (Spearman 0.155, p 0.004; v1 0.33, v2 0.27, v3 0.11), although the text was reset and partly rewritten between them. Not a frozen hypothesis: an auxiliary of the frozen run, reported as found. It qualifies inventory-relations-723c43 R1 (fascicle material converges with exposure): in Volumes 1-3 the drafted amendments were public for years before printing, yet neither their amount nor their age moves the next bug rate. | data/tests.txt (aux-bug_old-bug_early); data/h5.txt — Assumes: pooled ranks with within-volume permutation; no control for content kind (mathematics, MIX programs, tables) |
| [4](#finding-4) | observation | E4: Rewrite hotspots persist. Old-list amendment density ranks with the amendments and improvements the same section drew in 1997-2011 (Spearman 0.24, p 0.004; v1 0.41) and, controlling for early bugs, with late (2011-2026) bugs (0.18, p 0.025; v1 0.31, v2 -0.09, v3 0.31). Knuth kept reworking what he had reworked. | data/tests.txt (H3, H4-partial) — Assumes: H4 is weak and fails in Volume 2 |
| [5](#finding-5) | observation | E5: Two rewrites the lists understate or contradict. Section 5.4.9 (disks and drums) grew most of any section longer than two pages between Volume 3's editions, 18 to 24 pages (+33%), with one amendment and no plan in err3-1e. Tape sorting (5.4.2-5.4.8), which err3-1e.ps.gz:223 planned to shorten substantially, went from 95 to 89 pages (-6%); 4.3.3, whose Toom-Cook discussion err2-2e.ps.gz:250 planned to shorten, grew from 22 to 25 pages. | data/sections.tsv; [`inventory/errata/err3-1e.ps.gz/p5-570.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err3-1e.ps.gz/p5-570.tsv) (rows 223, 247-251); [`inventory/errata/err2-2e.ps.gz`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err2-2e.ps.gz) — Assumes: page counts do not decide whether a plan was carried out; 48 of 54 old-list plans keep incorporated = unknown |
| [6](#finding-6) | observation | E6: The errata layer is now complete in rows but mostly unlinked. Since #165: errata rows 3,045 -> 6,697, sources without rows 7 -> 0; but 1,963 rows (29%) name a unit with no record: 1,937 keyed to v1e2, v2e2 and v3e1 units, which exist only as contents tables in research/, and 26 front-matter rows of all2-pre/all2-prepre/all3-pre/all3-prepre keyed to bare v2 or v3 because only Volume 1 has a front-matter unit. 5,862 rows (88%) link no concept; 1,640 have incorporation unknown. Concepts unlocated in print fell 369 -> 48. | data/coverage-rerun-summary.txt, data/coverage-rerun-dangling.tsv (coverage-feda89/tools/coverage.py rerun unchanged at 27f536c981) |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/h5.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/edition-rewrites-28d94c/tools/h5.py)
- [`tools/rewrite.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/synthesis/edition-rewrites-28d94c/tools/rewrite.py)
