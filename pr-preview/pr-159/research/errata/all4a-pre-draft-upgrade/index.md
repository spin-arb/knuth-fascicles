# all4a-pre-draft-upgrade

> Investigation research/errata/all4a-pre-draft-upgrade/ of the knuth-fascicles inventory: 5 recorded findings, 6 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/research/errata/all4a-pre-draft-upgrade/

Investigation `research/errata/all4a-pre-draft-upgrade/`.

# all4a-pre-draft-upgrade

- **Record**: [`research/errata/all4a-pre-draft-upgrade/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/errata/all4a-pre-draft-upgrade/)
- **Programme**: `errata-resolution`
- **Log**: [`research/errata/all4a-pre-draft-upgrade/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/errata/all4a-pre-draft-upgrade/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | 197 of all4a-pre.ps.gz's 203 provisional rows are settled: 159 by reading the row's answer or page in the free pre-fascicle drafts (106 by the replaced text in the same-numbered answer, 16 by the answer's anchor, 14 by a page reading unique to the section's draft, 23 by subject), 2 by the publisher's free front-matter sample, 36 by section bracketing. all4a-pre is now 455 of 461 rows observed. | [`research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv); [`research/errata/all4a-pre-draft-upgrade/data/bracket.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/data/bracket.tsv); sources/registry.tsv all4a-pre.ps.gz, fasc0a-fasc4b — Assumes: Volume 4A keeps the drafts' answer numbering wherever the reading matches; subject rows rest on topic, not text; bracketing assumes each section's answers are one contiguous run in section order |
| [2](#finding-2) | observation | all4a-pre.ps.gz:81 (p.96 line 6) belongs to 7.1.1, not 7.1.2: its replaced text ends the hint of exercise 132(a), the last exercise of the 7.1.1 draft, just before 7.1.2 begins. | [`research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv) (:81); sources/registry.tsv fasc0b.ps.gz — Assumes: pf0b's last exercise is still 4A's last 7.1.1 exercise on p.96 |
| [3](#finding-3) | observation | Volume 4A's Section 7 answers 47 and 54 do have draft counterparts: pf0a answer 47 carries '[The fact that K3,3 is nonplanar', which all4a-pre:236 (2020) replaced by the Blaschke-Bol 'Geometrie der Gewebe' sentence; pf0a answer 54 is the state-postal-code digraph to which all4a-pre:238 (2012) appended the Word Ways paragraph. So err4a:54 and :55, left provisional by err4a-draft-upgrade because the drafts never cite those works, revise text that entered after the draft, in the same answers. | [`research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv) (:236), data/bracket.tsv (:238); [`research/errata/err4a-draft-upgrade/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4a-draft-upgrade/LOG.md) attempt 1 — Assumes: err4a and all4a-pre heads for the same page and answer refer to the same printed answer |
| [4](#finding-4) | observation | Likewise err4a:76 (7.2.1.1 answer 10, De Viribus Quantitatis) revises the Pacioli paragraph that all4a-pre:374 (2021) put into the Chinese-ring history of pf2a's answer 10; the draft lacks the citation because it predates that entry. | [`research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/data/verdicts.tsv) (:374) — Assumes: as above |
| [5](#finding-5) | observation | Six rows have no free counterpart: :308 (p.583 line 8), :344 (p.621 boundary page, continuing an answer the drafts lack), :412 (7.2.1.2 answer 111, Hurlbert note), :419 (7.2.1.4 answer 27, an equation reference), :422 (7.2.1.4 answer 73, beyond pf3b's 72), :449 (p.817 quotations page). | [`research/errata/all4a-pre-draft-upgrade/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/README.md) — Assumes: the printed Volume 4A would settle them |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/apply.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/tools/apply.py)
- [`tools/bracket.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/tools/bracket.py)
- [`tools/check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/tools/check.py)
- [`tools/draftans.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/tools/draftans.py)
- [`tools/entries.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/tools/entries.py)
- [`tools/match.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/all4a-pre-draft-upgrade/tools/match.py)
