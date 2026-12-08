# errata-err4f1: every entry of Knuth's Volume 4 Fascicle 1 errata, resolved

> Investigation research/errata/err4f1/ of the knuth-fascicles inventory: 7 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/errata/err4f1/

Investigation `research/errata/err4f1/`.

# errata-err4f1: every entry of Knuth's Volume 4 Fascicle 1 errata, resolved

- **Record**: [`research/errata/err4f1/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/err4f1/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/err4f1/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f1/README.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/err4f1/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f1/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | err4f1.textxt has 121 entry heads: 4 worked examples on page 0.666 and 117 errata: 57 bugs, 44 amendments, 16 improvements, 0 plans; all 117 resolved in inventory/errata/err4f1.textxt/. | sources/knuth/errata/err4f1.textxt; [`inventory/errata/err4f1.textxt/*.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f1.textxt/*.tsv) |
| [2](#finding-2) | observation | Printed v4f1 page zones map onto the 2008 drafts by a constant offset: 1-69 = pf1a +0, 70-148 = pf1b +70, 149-186 = pf1a answers +78, 187-244 = pf1b answers +108; 7.1.3 and 7.1.4 share printed page 70. | [`research/errata/err4f1/data/errata-align-4f1.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f1/data/errata-align-4f1.tsv); draft text greps recorded in README.md — Assumes: drafts' pages hold the text the heads change; printed line numbers not comparable |
| [3](#finding-3) | operation | Same method as err4f2: entries.py heads, zone offsets, read the draft text around the passage, annotate unit/item/nature/concepts/summary, build rows with a checked pin. Ghostscript is installed in the sandbox with apt-get; fasc1a/b render in seconds and pagetext.py needs no change. | [`research/errata/err4f1/tools/`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f1/tools/) |
| [4](#finding-4) | observation | Draft exercise and answer numbers equal the printed fascicle's (pf1a 217 + new 218; pf1b 264 + new 265), so errata item ids ex-N/ans-N are the draft sidecar ids with the work prefix changed. | errata heads 4f1.70, 4f1.148; [`inventory/units/pf1a`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf1a),pf1b exercises sidecars — Assumes: assumes nothing else renumbered; every numbered head tested lands on the same exercise or answer number |
| [5](#finding-5) | counterexample | err4f1 file entry 5 has work code 4f0 and a page token that is a TeX font glyph; it concerns Fascicle 0's back cover, not Fascicle 1. | err4f1.textxt:5 |
| [6](#finding-6) | observation | Of 117 rows, 50 link a concept record; 67 name none, the subjects most often lacking records being Omega/inverse-butterfly routing details, parity patterns, non-adjacent signed-binary form, tatami tilings, and BDD exercise topics (answers 87, 160, 191). | data/annotations.tsv — Assumes: links chosen conservatively; a missing link means no confident record, not no concept |
| [7](#finding-7) | unknown | Whether each content row's correction is present in Volume 4A's first printing beyond the file's own statement; needs err4a or the printed volume. | sources/knuth/errata/err4a.textxt |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/annotate.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f1/tools/annotate.py)
- [`tools/build_rows.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f1/tools/build_rows.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f1/tools/entries.py)
