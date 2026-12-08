# err4a-draft-upgrade

> Investigation research/errata/err4a-draft-upgrade/ of the knuth-fascicles inventory: 3 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-170/research/errata/err4a-draft-upgrade/

Investigation `research/errata/err4a-draft-upgrade/`.

# err4a-draft-upgrade

- **Record**: [`research/errata/err4a-draft-upgrade/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4a-draft-upgrade/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4a-draft-upgrade/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4a-draft-upgrade/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | 32 of err4a's 36 provisional answer rows find their answer, under the same number and section, in the free pre-fascicle drafts (pf0a, pf0c, pf1a, pf1b, pf2b, pf3a, pf3b, pf4a, pf4b): 19 by the replaced reading, 6 by the replaced anchor, 7 by subject only. err4a is now 94 of 98 rows observed. | [`research/errata/err4a-draft-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/data/verdicts.tsv); sources/registry.tsv fasc0a-fasc4b — Assumes: Volume 4A keeps the drafts' answer numbering where the reading or anchor matches; the 7 subject rows rest on the answer's topic, not its text |
| [2](#finding-2) | observation | err4a.textxt:49 ("the first answer 3", p.514) answers exercise 3 of Volume 4A's Notes on the Exercises (the 3-sphere statement, publisher's free sample), not Section 7's answer 3; its unit was wrong and is corrected, agreeing with all4a-pre.ps.gz:228. | [`research/errata/err4a-draft-upgrade/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/LOG.md) attempt 1; [`research/errata/err4a/data/sources.tsv:v4A_pages_i-16.pdf`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a/data/sources.tsv:v4A_pages_i-16.pdf) — Assumes: source used beyond the frozen rule (logged) |
| [3](#finding-3) | observation | Volume 4A renumbered Section 7's later exercises relative to pf0a: 4A answers 47 and 54 (Geometrie der Gewebe; a Word Ways list) have no counterpart in the draft, whose answers 47 and 54 are on other subjects, while 4A answers 9, 13, 23, 26 and 59 match the draft's numbers. | [`research/errata/err4a-draft-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/data/verdicts.tsv) rows :50-:56 — Assumes: pdftotext of fasc0a; absence searched over the whole draft |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/tools/check.py)
- [`tools/draftans.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/tools/draftans.py)
