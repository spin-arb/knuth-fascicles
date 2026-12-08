# pf1b-msc-second-reader

> Investigation research/crosswalk/pf1b-msc-second-reader/ of the knuth-fascicles inventory: 5 recorded findings, 1 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/research/crosswalk/pf1b-msc-second-reader/

Investigation `research/crosswalk/pf1b-msc-second-reader/`.

# pf1b-msc-second-reader

- **Record**: [`research/crosswalk/pf1b-msc-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/crosswalk/pf1b-msc-second-reader/)
- **Programme**: `classification-crosswalk`
- **Log**: [`research/crosswalk/pf1b-msc-second-reader/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/crosswalk/pf1b-msc-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Of the 82 msc2020 facets on the 44 concept records first defined in pf1b:7.1.4, all 82 codes exist in the pinned MSC_2020.csv with the label each record quotes, and 80 placements pass a second reading of class scope and match strength; they are raised to observed. The 44 records use 23 codes, led by 06E30 (Boolean functions, 20 facets), 68P05 (Data structures, 16) and the 68Q complexity classes 68Q25, 68Q06 and 68Q17 (18 together). | data/mechanical.tsv; data/verdicts.tsv; MSC_2020.csv sha256 f7c88935…d3c78c |
| [2](#finding-2) | observation | Disputed and left provisional: 05A18 (Partitions of sets) does not cover Knuth's family algebra, whose objects are families of subsets combined by union, join, meet and delta (pf1b p.51, re-read; exercise 203, p.70 per the record), not partitions of a set into blocks. The file has no 05 class for algebras of set families; 06E30 (agreed) carries the placement meanwhile. | data/verdicts.tsv; pf1b p.51 re-read; MSC_2020.csv 05A18, 05D05 |
| [3](#finding-3) | observation | Disputed and left provisional: 62N05 sits under 62Nxx (Survival analysis and censored data), statistical inference on lifetimes; the draft (pp.9-10) treats the reliability polynomial as an exact probability computed on the BDD by Boole's law of development. 90B25 (agreed), which 62N05 cross-references, carries the placement. | data/verdicts.tsv; pf1b pp.9-10 re-read |
| [4](#finding-4) | observation | Placements that turn on what the draft discusses were checked on its pages: 68W40 for Algorithm J (the draft counts its swaps, about n to 2.5n, and gives a cutoff speedup, p.42); 68Q17 for the master profile chart (finding the best ordering is NP-complete, p.38); 16Y60 for the sweeping generalisation (two associative operators with both distributive laws, p.10); 68R15 for beads (the draft itself calls a bead a primitive string, p.2); 06A07 for the monotone-function function (it counts monotone Boolean functions, p.22). | [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-116/sources/#src-fasc1b-ps-gz) via the pf1b-bdd text route |
| [5](#finding-5) | next | A third reading, or the next crosswalk pass over Section 7.1.4, decides whether to drop 05A18 from family-algebra and 62N05 from reliability-polynomial; the second reading proposes no replacement code. | this findings file |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/second_read.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader/tools/second_read.py)
