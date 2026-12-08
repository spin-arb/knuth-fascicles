# all3-prepre-resolution: log

> Investigation research/errata/all3-prepre-resolution/ of the knuth-fascicles inventory: 5 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/errata/all3-prepre-resolution/

Investigation `research/errata/all3-prepre-resolution/`.

# all3-prepre-resolution: log

- **Record**: [`research/errata/all3-prepre-resolution/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all3-prepre-resolution/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all3-prepre-resolution/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-prepre-resolution/LOG.md)
- **Data files**: 4

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all3-prepre-resolution/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-prepre-resolution/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | all3-prepre resolves completely: 491 of 491 entries (247 bugs, 132 amendments, 111 improvements, 1 plan), 386 observed and 105 provisional; the head count is re-derived by an independent extraction (492 aligned, 13 split or mark-misplaced heads decided on page images, 0 open). | [`inventory/errata/all3-prepre.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/all3-prepre.ps.gz/*.tsv); [`research/errata/all3-prepre-resolution/tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-prepre-resolution/tools/check_heads.py) — Assumes: the pinned contents spans describe the printings the list covers (1998-2011) |
| [2](#finding-2) | oracle | Volume 3 answer-page anchors: 52 (page, section) pairs for 16 answer sections (37 Appendix C, 11 exercise/answer pairs, 4 err3 rows), monotone in contents order with 0 violations. | [`research/errata/all3-prepre-resolution/data/answer-anchors.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-prepre-resolution/data/answer-anchors.tsv); data/pairs.tsv; tools/answer_sections.py — Assumes: an Appendix C label on an answer page names the exercise's section (corroborated by the 0-violation order test) |
| [3](#finding-3) | observation | Appendix C of Volume 3 dates from the 27th printing (January 2011): the list's p.xiii and p.757 entries insert it at p.757 and move the index from p.757 to p.759, so earlier errata on pp.757-758 concern the index. | all3-prepre.ps.gz:10, :493, :495 |
| [4](#finding-4) | conjecture | err3.textxt:39 (answer 33 on p.612, provisional in 5.1.4) lies strictly inside this list's 5.1.4 anchors (pp.610-614) and would be raised to observed by rule S. | data/answer-anchors.tsv rows for 5.1.4; [`inventory/errata/err3.textxt/p584-700.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err3.textxt/p584-700.tsv) — Assumes: rule S applies to err3 rows as to this list's |
| [5](#finding-5) | observation | Answer sections of Volume 3 with no anchor after this list: 5, 5.1.2, 5.2.5, 5.3.2, 5.3.3, 5.4.1-5.4.4, 5.4.6-5.4.9, 5.5, 6, 6.2.2, 6.2.4, 6.5; the 95 provisional answer rows lie mostly in them. | data/answer-anchors.tsv |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/answer_sections.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-prepre-resolution/tools/answer_sections.py)
- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-prepre-resolution/tools/build_rows.py)
- [`tools/check_heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-prepre-resolution/tools/check_heads.py)
- [`tools/heads.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all3-prepre-resolution/tools/heads.py)
