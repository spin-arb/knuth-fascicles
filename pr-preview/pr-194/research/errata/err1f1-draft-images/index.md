# err1f1-draft-images: log

> Investigation research/errata/err1f1-draft-images/ of the knuth-fascicles inventory: 4 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/errata/err1f1-draft-images/

Investigation `research/errata/err1f1-draft-images/`.

# err1f1-draft-images: log

- **Record**: [`research/errata/err1f1-draft-images/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err1f1-draft-images/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err1f1-draft-images/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1-draft-images/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err1f1-draft-images/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1-draft-images/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Eight of the 11 err1f1 rows that errata-resolution--err1f1 left provisional find their replaced reading, named item or exact anchor on the same-numbered folio of the free 2004 MMIX draft read from page images; err1f1 now has 107 of 110 rows observed. | [`research/errata/err1f1-draft-images/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1-draft-images/data/verdicts.tsv); [fasc1.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1-ps-gz) — Assumes: printed v1f1 page = draft folio (research/inventory/v1f1-mmix-draft) |
| [2](#finding-2) | observation | The page-line correspondence between the 2005 printing and the 2004 draft holds at line level for the four page-line rows checked here (folios 14, 54, 82, 91), extending the earlier page-level agreement. | [`research/errata/err1f1-draft-images/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1-draft-images/data/verdicts.tsv) — Assumes: line counts by eye on page images |
| [3](#finding-3) | observation | err1f1 row :106 corrects Knuth's own replacement answer 34 (err1f1 entry 1f1.111, 11.06.04), not the printed or draft text: its replaced reading 'delay' occurs only in the vendored errata file. | sources/knuth/errata/err1f1.textxt (entries 1f1.111 and 1f1.113) |
| [4](#finding-4) | obstruction | Three err1f1 rows cannot be observed from any free source: a line added to the 2005 copyright page (the draft has its own 1999-dated copyright page) and two layout faults of the 2017 printing. | [`research/errata/err1f1-draft-images/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1-draft-images/data/verdicts.tsv) (:5, :11, :73) — Assumes: no free copy of the printed fascicle is known |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1-draft-images/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err1f1-draft-images/tools/check.py)
