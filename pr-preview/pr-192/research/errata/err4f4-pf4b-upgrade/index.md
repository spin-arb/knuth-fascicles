# err4f4-pf4b-upgrade

> Investigation research/errata/err4f4-pf4b-upgrade/ of the knuth-fascicles inventory: 7 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/research/errata/err4f4-pf4b-upgrade/

Investigation `research/errata/err4f4-pf4b-upgrade/`.

# err4f4-pf4b-upgrade

- **Record**: [`research/errata/err4f4-pf4b-upgrade/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f4-pf4b-upgrade/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f4-pf4b-upgrade/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-pf4b-upgrade/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f4-pf4b-upgrade/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-pf4b-upgrade/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All 22 err4f4 rows in 7.2.1.7 that name an item or a replaced reading find it on the pf4b page predicted by the observed offsets (+48 text and exercises, +78 answers); the remaining row (:75, new quotations on p.111) can only be page-mapped. | [`research/errata/err4f4-pf4b-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-pf4b-upgrade/data/verdicts.tsv); [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4b-ps-gz) pp.2-33 — Assumes: offsets from research/inventory/v4f4-printed-units/data/page-zones.tsv |
| [2](#finding-2) | observation | The printed v4f4 index (p.112) corresponds to the pf4b index (p.34) under the answers offset +78, and an index entry's page moves by the text offset: Burkhardt 22 in the draft is Burckhardt 70 in err4f4's replacement index lines. | [`research/errata/err4f4-pf4b-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-pf4b-upgrade/data/verdicts.tsv) err4f4.textxt:76; [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4b-ps-gz) p.34 |
| [3](#finding-3) | observation | The 'pun resisted' that err4f4 flags on p.32 is already indexed in the pf4a draft ('Pun resisted, 30'), on the prepostorder page. | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) pp.30, 79; err4f4.textxt:23 — Assumes: the pun is on 'prepostorder' (Knuth names only 'preposterous') |
| [4](#finding-4) | observation | err4f4.textxt:37 does not expand an abbreviated citation: the draft already gives the journal in full; the change is 'fur' to 'der' and the last page 194 to 195. | [fasc4b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4b-ps-gz) p.22; err4f4.textxt:37 |
| [5](#finding-5) | observation | Two item-less 7.2.1.6 rows sit in continued answers: :52 (p.90 near the top) in answer 53, :60 (p.103 line 4) in answer 108. | [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-192/sources/#src-fasc4a-ps-gz) pp.60, 72-73 — Assumes: answer zone offset +30 |
| [6](#finding-6) | lead | err4f4.textxt:8's location (v4f4:7) would become observed with any reading of printed Fascicle 4 p.1; the v4f4:7 unit note still says 0 err4f4 rows locate there. | [`inventory/units/v4f4/7.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/v4f4/7.toml); [`inventory/errata/err4f4.textxt/piv-48.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f4.textxt/piv-48.tsv) — Assumes: no free copy of printed Fascicle 4 is known |
| [7](#finding-7) | lead | The pf4a and pf4b drafts can serve the same way for err4a's 7.2.1.6 and 7.2.1.7 rows (4A = draft + 440 / + 735 for pf4a per draft-errata-align-4f0-4a); pf4b's err4a alignment is not done. | [`frontier/surface.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/frontier/surface.tsv) rows pf4a, pf4b — Assumes: 4A offsets for 7.2.1.7 not measured |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-pf4b-upgrade/tools/apply.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f4-pf4b-upgrade/tools/check.py)
