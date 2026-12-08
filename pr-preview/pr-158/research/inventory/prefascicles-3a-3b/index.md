# prefascicles-3a-3b

> Investigation research/inventory/prefascicles-3a-3b/ of the knuth-fascicles inventory: 5 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/research/inventory/prefascicles-3a-3b/

Investigation `research/inventory/prefascicles-3a-3b/`.

# prefascicles-3a-3b

- **Record**: [`research/inventory/prefascicles-3a-3b/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/prefascicles-3a-3b/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/prefascicles-3a-3b/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/LOG.md)
- **Data files**: 1

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Sections: pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf3a/7.2.1.3/), pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf3b/7.2.1.4/), pf3b [§7.2.1.5 Generating all set partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-158/works/pf3b/7.2.1.5/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/prefascicles-3a-3b/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 3a (rev. 11, 31 Mar 2005) holds 7.2.1.3 Generating all combinations (pp.1-35; Algorithms L, T, F, R, C; Theorems L, N, P, K, M, W, Lemma S, Corollary C; Tables 1-3; Figs. 26-27; 110 exercises); 3b (rev. 15, 31 Mar 2005) holds 7.2.1.4 Generating all partitions (pp.0-25; Algorithms P, H; Theorems D, E, C, H, S; Tables 1-3; Figs. 28-32; 72 exercises) and 7.2.1.5 Generating all set partitions (pp.25-50; Algorithms H, M; Table 1; Figs. 33-35; 82 exercises) | [`inventory/units/pf3a/7.2.1.3.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3a/7.2.1.3.toml); [`inventory/units/pf3b/*.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3b/*.toml) — Assumes: pages are the drafts' |
| [2](#finding-2) | observation | The 2005 drafts' pages map onto the printed Fascicle 3 (2005) with one offset per zone (+0, +36, +51, +59): 91 of 102 err4f3 locators exact, 9 off by one, 1 renumbered answer, 1 unexplained (4f3.35 exercise 34, six pages from the draft's) | [`research/inventory/prefascicles-3a-3b/data/errata-align-4f3.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/data/errata-align-4f3.tsv) — Assumes: untested pages can differ |
| [3](#finding-3) | observation | Knuth's preface lists of research problems equal the exercises rated 46 or higher: pf3a 53, 56, 67, 83; pf3b 7.2.1.4-51, 62, 63, 71 and 7.2.1.5-18, 66, 74, 77. With pf2a/pf2b (8/8), 20 of 20 across four drafts | [`inventory/units/pf3a/7.2.1.3.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3a/7.2.1.3.exercises.tsv); [`inventory/units/pf3b/*.exercises.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3b/*.exercises.tsv) |
| [4](#finding-4) | counterexample | Tables are numbered per section within one draft: pf3b has Tables 1-3 in 7.2.1.4 and a separate Table 1 in 7.2.1.5; the unit-scoped id <unit>:table-<n> keeps them apart (as for v1f1) | [`inventory/units/pf3b/7.2.1.4.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3b/7.2.1.4.toml); [`inventory/units/pf3b/7.2.1.5.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf3b/7.2.1.5.toml) |
| [5](#finding-5) | operation | align_zones.py: classifies errata_align.py rows against per-zone offsets (printed page range -> draft, offset), giving exact / off-by-k / no-draft-item verdicts | [`research/inventory/prefascicles-3a-3b/tools/align_zones.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/tools/align_zones.py) — Assumes: zones chosen from the dominant offsets, stated in LOG.md |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/align_zones.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/tools/align_zones.py)
- [`tools/records_3.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/tools/records_3.py)
- [`tools/structure_pages.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-3a-3b/tools/structure_pages.py)
