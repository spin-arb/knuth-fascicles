# err4f3: every entry of Knuth's Volume 4 Fascicle 3 errata, resolved

> Investigation research/errata/err4f3/ of the knuth-fascicles inventory: 5 recorded findings, 2 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-201/research/errata/err4f3/

Investigation `research/errata/err4f3/`.

# err4f3: every entry of Knuth's Volume 4 Fascicle 3 errata, resolved

- **Record**: [`research/errata/err4f3/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f3/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f3/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f3/README.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f3/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f3/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err4f3.textxt has 185 entry heads: 4 worked examples on page 0.666 and 181 errata (67 bugs, 75 amendments, 39 improvements, 0 plans); all 181 resolved in inventory/errata/err4f3.textxt/ (173 observed, 8 provisional). | sources/knuth/errata/err4f3.textxt; [`inventory/errata/err4f3.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f3.textxt/) |
| [2](#finding-2) | observation | 99 of 100 exercise/answer rows with a sidecar page agree within one page with the pf3a/pf3b sidecar shifted by the zone offset (+0, +36, +51, +59); the exception is exercise 34 of 7.2.1.3 (draft p.29, printed p.35). | [`research/errata/err4f3/data/annotations.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f3/data/annotations.txt); [`inventory/units/pf3a/7.2.1.3.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3a/7.2.1.3.exercises.tsv) — Assumes: assumes the draft's exercise numbers equal the printed ones outside the renumberings noted |
| [3](#finding-3) | counterexample | A resolver keyed on 'skip the first entry' or on 'work.page' alone would misfile err4f3: four page-0.666 entries come first, and 'Fig. 35' appears as two different figures (text and exercise illustration) both renumbered, to 55 and 56. | err4f3.textxt:1-4, :99-101, :178 |
| [4](#finding-4) | unknown | Where each err4f3 change landed is known only from the file's note that it covers nearly every fascicle-to-4A difference; per-row confirmation needs Volume 4A pages or err4a.textxt entries. | [`inventory/errata/err4f3.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f3.textxt/) incorporated column |
| [5](#finding-5) | observation | Most frequent subjects of err4f3 rows with no concept record: Bulgarian solitaire, Franklin-type partition bijections, asymptotic partition estimates via Poisson summation, Bell-number saddle-point estimates and the Erdos-Ko-Rado theorem (subjects named from the rows' heads; counts not tallied). | [`inventory/errata/err4f3.textxt/`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f3.textxt/) rows with concepts = none |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f3/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f3/tools/entries.py)
