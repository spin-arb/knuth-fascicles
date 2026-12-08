# err4f0-draft-align

> Investigation research/inventory/err4f0-draft-align/ of the knuth-fascicles inventory: 5 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/research/inventory/err4f0-draft-align/

Investigation `research/inventory/err4f0-draft-align/`.

# err4f0-draft-align

- **Record**: [`research/inventory/err4f0-draft-align/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/err4f0-draft-align/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/err4f0-draft-align/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/err4f0-draft-align/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/err4f0-draft-align/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/err4f0-draft-align/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | All 65 err4f0 heads that name an item align to the 2008 drafts: 62 on draft page + zone offset exactly (pf0a +0 text and exercises, +87 answers; pf0b +46, +103; pf0c +96 exercises, +143 answers), 2 on the next draft page where the answer continues over a page break, 1 (equation 43) at +96 in 7.1.2's text; no exercise, answer or equation number diverges. | [`research/inventory/err4f0-draft-align/data/replication-align-4f0.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/err4f0-draft-align/data/replication-align-4f0.tsv); [fasc0a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc0a-ps-gz), fasc0b.ps.gz, fasc0c.ps.gz — Assumes: printed pages come only from err4f0 heads; the printed fascicle was not read |
| [2](#finding-2) | observation | The Chapter 7 introduction of the printed Fascicle 0 has a freely available draft, pf0a: its 20 item-named err4f0 rows (eq. 51, 60, Algorithm H, 9 exercises, 8 answers) sit exactly on pf0a page + 0 or + 87, so the 26 Section 7 err4f0 rows recorded as located by exclusion can be located through pf0a. | data/draft-item-pages.tsv; [`research/errata/err4f0/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0/README.md) (page map, 'no pre-fascicle') — Assumes: item numbers equal between draft and print for the named items only |
| [3](#finding-3) | observation | Equation (43) of 7.1.2 is on pf0c p.17 and keyed to printed p.113, so printed = draft + 96 there, not the +97 text offset in research/errata/err4f0/README.md; no named item supports +97. | err4f0.textxt:49; [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc0c-ps-gz) p.17 — Assumes: the err4f0 head page is the page of the displayed equation |
| [4](#finding-4) | operation | draft_items.py reads display numbers, exercise and answer heads and Algorithm headings from pagetext.py output of the rendered drafts; per-draft page = page index minus a constant (pf0a 9, pf0b 3, pf0c 5), because pagetext.py reads pf0a's odd-page running head '7' as the page number. | [`research/inventory/err4f0-draft-align/tools/draft_items.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/err4f0-draft-align/tools/draft_items.py) — Assumes: constant index offset verified as the mode over every numeric running head |
| [5](#finding-5) | observation | An independent derivation of the err4f0 alignment, made without reading research/errata/err4f0-draft-align (#85), agrees with it on all 65 item-named rows (draft and verdict; draft page wherever #85 tabulates one), so #85's table now has a second, independent derivation. | [`research/inventory/err4f0-draft-align/tools/compare_85.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/err4f0-draft-align/tools/compare_85.py); data/replication-align-4f0.tsv; [`research/errata/err4f0-draft-align/data/`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f0-draft-align/data/) — Assumes: the two derivations used the same pinned drafts, record sidecars and published zone offsets, so they are independent in method and code, not in source |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align_4f0.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/err4f0-draft-align/tools/align_4f0.py)
- [`tools/compare_85.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/err4f0-draft-align/tools/compare_85.py)
- [`tools/draft_items.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/err4f0-draft-align/tools/draft_items.py)
