# v2e2-v3e1-incorporation: log

> Investigation research/errata/v2e2-v3e1-incorporation/ of the knuth-fascicles inventory: 6 recorded findings, 4 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-197/research/errata/v2e2-v3e1-incorporation/

Investigation `research/errata/v2e2-v3e1-incorporation/`.

# v2e2-v3e1-incorporation: log

- **Record**: [`research/errata/v2e2-v3e1-incorporation/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/v2e2-v3e1-incorporation/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/v2e2-v3e1-incorporation/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v2e2-v3e1-incorporation/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/v2e2-v3e1-incorporation/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v2e2-v3e1-incorporation/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Knuth's TAOCP page describes each archival edition list (err1-2e, err2-2e, err3-1e) as listing "the main changes between" the earlier and the next edition; err1-2e's and err3-1e's introductions add that he did not digest newer literature "in the third edition" / "in the second edition", while err2-2e's introduction (September 1997) has no such sentence. | taocp.html (registry row taocp.html, digest bf8700b1), errata sections for Volumes 1-3; err1-2e.ps.gz, err2-2e.ps.gz, err3-1e.ps.gz introductions p.1 |
| [2](#finding-2) | observation | 704 err2-2e bug and amendment rows now record incorporation into the Volume 2 3rd edition by that catalogue note, not checked row by row; 2 of them (the new subsection 3.5F and answer 4.5.4-42) carry Appendix C readings instead; the 15 undecided plans stay unknown. | [`inventory/errata/err2-2e.ps.gz/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err2-2e.ps.gz/*.tsv); [`research/errata/v2e2-v3e1-incorporation/data/{changes`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v2e2-v3e1-incorporation/data/{changes),t1}.tsv; tools/check.py 0 problems — Assumes: the catalogue note covers bugs and amendments; plans are intentions (one, row 216, was not carried out) |
| [3](#finding-3) | observation | Every lettered item that err2-2e's bugs and amendments introduce and that the 3rd edition's Appendix C could list is listed there: Definition 3.5P, Lemmas 3.5P1-P4, Algorithm 3.5L, Theorems 3.5G and 3.5P on pp.171-175 (row 164), Algorithm 4.5.4L on answer pages 667-668 (row 639), Algorithm 4.7G (row 706); 0 contradictions in 3 determinate test rows. | [`research/errata/v2e2-v3e1-incorporation/data/t1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v2e2-v3e1-incorporation/data/t1.tsv); 2-appc.ps.gz pp.735-736 — Assumes: Appendix C is complete for lettered items; a small test |
| [4](#finding-4) | observation | The same Appendix C test on err3-1e finds 4 of 5 introduced lettered items in the Volume 3 2nd edition's Appendix C (Theorems 5.1.4H, 5.2.1I; Algorithms 5.1.4G, 5.1.4H) and one absent: new answer 42's two-way-branching tree search (Andersson, steps U1-U6, row 632) has no 6.2.2U entry. Above the frozen 10% threshold, so err3-1e's incorporation stays unknown. | data/t1.tsv; 3-appc.ps.gz pp.757-758 — Assumes: sections inferred by topic for 4 of the 5 rows (err3-1e units are coarse) |
| [5](#finding-5) | conjecture | Either err3-1e's answer algorithm U was not carried into the 2nd edition as a lettered algorithm, or Appendix C omits some answer algorithms; no free source decides which. If the latter, the err1-2e class rule (already applied) and the err2-2e rule share the weakness that Appendix C is a partial test. | data/t1.tsv row err3-1e.ps.gz:632 |
| [6](#finding-6) | observation | No entry of all2-prepre or all2-pre shows 3rd-edition text (as opposed to replacement text) in err2-2e's planned notations (two-dot half-open intervals, continuants K_n, descending digit indices), so plans 153, 224, 290, 721 stay unknown; the 2018 new exercise 4.5.3-52 writes K_n "as in exercise 42 and other exercises", a lead only. | all2-prepre.ps.gz p.9 (new exercise 3.4.2-19), all2-pre.ps.gz p.379 entry; LOG.md 11:05Z — Assumes: replacement text is not evidence for the printing |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v2e2-v3e1-incorporation/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v2e2-v3e1-incorporation/tools/check.py)
- [`tools/lettered.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v2e2-v3e1-incorporation/tools/lettered.py)
- [`tools/segment.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/v2e2-v3e1-incorporation/tools/segment.py)
