# pf5b exercises 46 and 48: maximum commafree codes

> Investigation research/open-questions/pf5b-ex48-commafree-max/ of the knuth-fascicles inventory: 7 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/research/open-questions/pf5b-ex48-commafree-max/

Investigation `research/open-questions/pf5b-ex48-commafree-max/`.

# pf5b exercises 46 and 48: maximum commafree codes

- **Record**: [`research/open-questions/pf5b-ex48-commafree-max/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/open-questions/pf5b-ex48-commafree-max/)
- **Programme**: `open-questions`
- **Log**: [`research/open-questions/pf5b-ex48-commafree-max/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf5b-ex48-commafree-max/LOG.md)
- **Data files**: 15

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/open-questions/pf5b-ex48-commafree-max/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf5b-ex48-commafree-max/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | pf5b (2019 draft) exercises 46 and 48 and answer 48 leave three commafree maxima open: binary n = 12, m = 5 with n = 4, and m = 3 with n = 6. All three are settled in Knuth's own errata: err4f5 amendments to answers 46 and 48 (21.02.08) credit A. Windsor (SAT, 2021) with 334 (every class but one), 139 with 140 impossible, and 113; err4b's amendment to answer 48 (23.02.18) cites J. Automated Reasoning 67 (2023), 12:1-12:10. The draft's unknown markers on ex-46 and ex-48 are superseded | LOG.md (literature table); sources/knuth/errata/err4f5.textxt, err4b.textxt; Crossref/Unpaywall metadata for DOI 10.1007/s10817-023-09662-6 — Assumes: the JAR article is closed access and was not read; its abstract values are known from search snippets only (provisional) |
| [2](#finding-2) | observation | err4f5.textxt still carries Knuth's note asking whether Windsor will publish (asked Dec 2021); the answer, JAR 67 (2023), is already in err4b.textxt. A stale to-do in the vendored file, not an erratum | LOG.md literature table |
| [3](#finding-3) | computation | An independent checker and two CNF encodings reproduce answer 47's counts exactly: 28 binary codes of size 3, 144 ternary of size 18, 2304 quaternary of size 57 (n = 4), and refute size 58 for m = 4 | LOG.md validation table; tools/cf.py, tools/solve.py; data/m4n4-57-all.txt — Assumes: solver correctness for the 58 refutation (no proof checked) |
| [4](#finding-4) | computation | Independently constructed commafree codes reach the reported maxima: 139 words for m = 5, n = 4 (3 s); 113 for m = 3, n = 6 (0.2 s); 334 for m = 2, n = 12 (20 s); each re-verified by the direct-definition checker. These are proofs of the lower bounds | data/m5n4-139.txt (sha256 b11b4fe0...), data/m3n6-113.txt (6bb516e6...), data/m2n12-334.txt (d255bf2c...) — Assumes: none: verification is by direct definition |
| [5](#finding-5) | computation | m = 3, n = 6 with 114 words is UNSAT under two solver builds (CaDiCaL 1.9.5 via python-sat, 127 s; cadical 1.7.3 on the DIMACS export, 92 s). A 340.9 MB DRAT proof was written but not checked here. Agrees with Windsor's 113 | LOG.md upper bounds; CNF sha256 3367d9e4...66ba; DRAT sha256 68a7df51...8da6 — Assumes: solver verdicts, not a checked certificate |
| [6](#finding-6) | computation | The binary n = 12 maximum-minus-one code is not unique in its omitted class: besides Windsor's [000011001011], codes omitting [001011001111] and [000011010011] exist; all three lie in the single reversal/complement orbit {000011001011, 000011010011, 001011001111, 001101001111} | data/m2n12-334.txt, data/m2n12-334-other.txt; LOG.md — Assumes: whether a class outside this orbit can be omitted is open here: requiring all four orbit classes with 334 words ran 40 minutes without a verdict |
| [7](#finding-7) | obstruction | Within a 45-minute cap per call, plain CaDiCaL on the presuf encoding did not refute 140 words for m = 5, n = 4 or 335 for binary n = 12 (both unfinished, no verdict). Windsor's 140 refutation and Knuth's 335 refutation (86 teramems) remain unreproduced here | data/run-m5n4-140.log, data/run-m2n12-335.log — Assumes: symmetry breaking (2*m! letter permutations with reflection) or cube-and-conquer splitting is the natural lever |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/cf.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf5b-ex48-commafree-max/tools/cf.py)
- [`tools/dimacs.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf5b-ex48-commafree-max/tools/dimacs.py)
- [`tools/solve.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf5b-ex48-commafree-max/tools/solve.py)
