# Edition rewrites: what Knuth's earlier-edition change lists show about Volumes 1-3 (8 December 2026)

Claim `synthesise` (recurring), swarm run 20261208T125217Z-28d94c, hold session 0901e57f0b46.
Base: origin/master 27f536c981. Previous synthesis: `coverage-feda89` (#165, at d63a096d5f).

## Range read

Deltas integrated since #165 (38 files; the list is `git diff --name-only d63a096d5f 27f536c981 --
frontier/deltas`). The material change since #165 is in the errata layer: the seven Volume 1-3 lists
that #165 found without rows now have them (err1-2e #186/#192, err2-2e #182/#184, err3-1e #185/#198,
all2-prepre #195, all2-pre #188, all3-prepre #196, all3-pre #194), and free contents scans of all six
editions involved are pinned (v1e2, v2e2, v3e1 and v1, v2, v3). No delta relates the earlier-edition
lists to the current-edition lists. That is the relation this synthesis measures.

The claim's question names "errata clusters that reveal a section Knuth substantially rewrote". With
the old-edition lists located by section, and both editions' contents pinned, that can be measured two
independent ways (Knuth's amendments, and the page growth the contents show) and then set against what
the new edition drew afterwards: the Volume 1-3 analogue of `inventory-relations-723c43`'s R1, which
found that fascicle material drew fewer hardcover bugs the longer it had been public.

## Frozen before measuring (12:58Z)

- **Material:** row sets under `inventory/errata/` for err1-2e, err2-2e, err3-1e (old edition: v1e2,
  v2e2, v3e1), all1-prepre, all2-prepre, all3-prepre (new edition, 1997/98 to January 2011: "early"),
  all1-pre, all2-pre, all3-pre, err1, err2, err3 (new edition, 2011 to 2026: "late"); contents tables
  `research/errata/err1-2e-answer-pairing/data/contents-v1e2.tsv`,
  `research/errata/archival-edition-changes/data/contents-v2e2.tsv`,
  `research/errata/v3e1-contents-units/data/contents-v3e1.tsv` and
  `research/errata/v1-v3-contents-units/data/contents-v{1,2,3}.tsv`, all at 27f536c981.
- **Units of comparison:** every contents entry with the same number in both editions of a volume
  (chapters and sections; an entry's span runs from its start page to the next entry's start, so a
  parent owns only its introductory pages). Entries with a span of 0 pages in either edition are dropped.
- **Text rows only:** a row counts for entry S when its `unit` is S and its `page` is a number below
  that edition's answers start page. Answer rows (in `answers` or placed into a section) are counted
  separately and do not enter the tests. Rows of every standing count; the share provisional is
  reported.
- **Measures per entry S:** `amend_old` = old-list amendments / old span; `bug_old` = old-list bugs /
  old span; `growth` = new span / old span; `bug_early`, `bug_late` = new-edition bugs in the early and
  late lists / new span; `rework_early` = amendments plus improvements in the early lists / new span.
- **Tests** (Spearman rank correlation, ties by average rank, pooled over the three volumes; p from
  10,000 permutations within volume, seed 28; "holds" means rho > 0 and one-sided p < 0.05):
  - H1 (amendments mark rewrites): `amend_old` against `growth`.
  - H2 (rewriting draws new bugs): `amend_old` against `bug_early`; and the partial rank correlation
    controlling for `bug_old` (residuals of ranks), with the same permutation scheme.
  - H3 (rewrite hotspots persist): `amend_old` against `rework_early`.
  - H4 (rewritten material converges): `amend_old` against `bug_late` partialled on `bug_early`.
    Holding means rewritten sections keep drawing bugs after the early period; failing in the
    negative direction (rho < 0, p < 0.05 for the reverse) means they converge faster.
  Each verdict is frozen as computed; no measure, cut or test is changed after the first run. A
  sensitivity rerun on observed rows only is reported beside it and does not replace it.
- **Standing:** counts `observed` (computed from records); the interpretations `conjecture`.
- **Cold check:** for the three entries with most old-list text rows, recount the change heads from
  Knuth's PostScript (fetched to /tmp, sha256 compared with sources/registry.tsv, not committed),
  independently of the rows; and confirm the largest `growth` values against the two contents scans'
  start pages in the TSVs' own sources by re-reading those TSV rows (structural only).
- **Budget:** one session, within the hold (15:56Z). No inventory record is edited; implied work goes
  to idea claims with their own stop tests.

## Method and attempts

1. `tools/rewrite.py REPO data` (12:59Z, first and frozen run) wrote `data/sections.tsv` (115 entries:
   46 Volume 1, 34 Volume 2, 35 Volume 3) and `data/tests.txt`. Verdicts as frozen:
   - H1 **holds**: rho 0.539, p < 0.001 (v1 0.52, v2 0.75, v3 0.30).
   - H2 **fails**: rho -0.023, p 0.47; partial on `bug_old` -0.033, p 0.50 (v1 -0.19, v2 0.04, v3 0.19).
   - H3 **holds**: rho 0.242, p 0.004 (v1 0.41, v2 0.20, v3 0.14).
   - H4 **holds** (weakly): partial rho 0.176, p 0.025 (v1 0.31, v2 -0.09, v3 0.31).
   - Auxiliary, not frozen as hypotheses: `bug_old` against `bug_early` rho 0.155, p 0.004
     (v1 0.33, v2 0.27, v3 0.11); `growth` against `bug_early` -0.05, p 0.57.
   Standing of counted text rows: 94-100% observed per list (`tests.txt`).
2. Sensitivity, observed rows only (`--observed-only`, `data/tests-observed.txt`): same signs and
   verdicts; H1 0.434, H2 0.050 (p 0.10), H3 0.223, H4 0.175 (p 0.018). Does not replace step 1.
3. Cold check (13:00Z). err2-2e.ps.gz and err3-1e.ps.gz fetched to /tmp; sha256 9796122b... and
   769f36bf... equal the registry. Rendered with Ghostscript txtwrite (installed for this; not used by
   any record), heads counted by a 20-line regex (`Page N`, `x` prefix = bug, dot leader = plan),
   independent of the rows:
   - v3e1 6.4 (pp.506-549): heads 46 amendments, 10 bugs, 1 plan; rows 46, 10, 1. Exact.
   - v2e2 4.5.4 (pp.364-398): heads 45, 11, 0; rows 43, 11, 0. The two are err2-2e.ps.gz:311-312 on
     the shared start page 364, placed (observed) in 4.5.3's last lines. Explained.
   - v2e2 3.3.4 (pp.89-113): heads 20, 10, 2; rows 20, 10, 2. Exact.
   - Whole of err2-2e: heads 212/490/17 against rows 215/492/18 (the regex misses heads whose date or
     glyphs split the line, as archival-edition-changes' LOG already reports for this file).
   `growth` is read from the two contents tables, which are themselves the pinned scans' readings; it
   was not re-read from the scans here.

## Second test, frozen after step 1 and before running it (13:01Z)

H2's failure has a reading that ties it to `inventory-relations-723c43`'s R1: Knuth published his
amendments in these lists years before the new edition, so most rewritten text was public, like a
fascicle, before it was printed. If exposure is what matters, the amendments drafted shortly before
the new edition should draw early bugs and the older ones should not.

- **H5:** per entry, split old-list text amendments by date into *recent* (within 3 years before the
  list's last dated entry: v1 after 1994-04-20, v2 after 1994-07-31, v3 after the last dated err3-1e
  entry minus 3 years) and *older*. Densities per new-edition page. Partial Spearman (on `bug_old`) of
  `bug_early` against each, same permutation scheme and seed. H5 **holds** if the recent density's
  partial rho > 0 with one-sided p < 0.05 and exceeds the older density's. Frozen as computed.

4. `tools/h5.py REPO data` (13:02Z, frozen run): cutoffs v1 1994-04-20, v2 1994-07-31, v3 1995-02-24;
   581 recent and 255 older text amendments. Recent: partial rho 0.007, p 0.29 (v1 -0.17, v2 0.04,
   v3 0.32). Older: -0.019, p 0.72. H5 **fails**. Neither the age nor the amount of drafted
   rewriting predicts the bugs a section drew in the new edition's first 13 years.
5. Coverage progress since #165 (13:04Z): `research/synthesis/coverage-feda89/tools/coverage.py`
   rerun unchanged on 27f536c981 (`data/coverage-rerun-summary.txt` against that investigation's
   `data/summary.txt`). Concepts 543 -> 598; unlocated in print 369 -> 48; units with empty
   defines/uses that concepts name 18 -> 0; errata rows 3,045 -> 6,697; registered errata sources
   without rows 7 -> 0; rows with no concept 2,382 -> 5,862 (88%); incorporated unknown 1,103 ->
   1,640; erratum.unit naming no unit record 19 -> 1,963 (`data/coverage-rerun-dangling.tsv`):
   1,937 rows keyed to v1e2, v2e2 and v3e1 units, which exist only as research contents tables; 26
   front-matter rows of all2-pre, all2-prepre, all3-pre, all3-prepre keyed to bare `v2`/`v3`, since
   only Volume 1 has a front-matter unit (the defect errata-locator-repairs fixed for Volume 1 and
   v1f1, recurring with new lists).
6. Plans and page growth, read from `data/sections.tsv` and the 54 plan rows (13:05Z, descriptive):
   err3-1e.ps.gz:223 planned to shorten tape sorting (5.4.2-5.4.8) substantially; those sections went
   from 95 to 89 pages (-6%). err2-2e.ps.gz:250 planned to shorten 4.3.3's Toom-Cook discussion;
   4.3.3 grew from 22 to 25 pages (its other plans add material). err2-2e.ps.gz:216 planned to
   eliminate 4.2.3; it survives at 7 pages (already recorded, #191). Section 5.4.9 grew most of
   any full section (18 -> 24 pages, +33%) with one amendment and no plan in the list: a rewrite the
   change list does not show. Page counts do not decide a plan's outcome; 48 of 54 plans remain
   `incorporated = unknown`.
