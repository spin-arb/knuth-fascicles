# pf14a-ex16-tchoukaillon-graphs

> Investigation research/open-questions/pf14a-ex16-tchoukaillon-graphs/ of the knuth-fascicles inventory: 8 recorded findings, 6 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/open-questions/pf14a-ex16-tchoukaillon-graphs/

Investigation `research/open-questions/pf14a-ex16-tchoukaillon-graphs/`.

# pf14a-ex16-tchoukaillon-graphs

- **Record**: [`research/open-questions/pf14a-ex16-tchoukaillon-graphs/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/)
- **Programme**: `open-questions`
- **Log**: [`research/open-questions/pf14a-ex16-tchoukaillon-graphs/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/LOG.md)
- **Data files**: 81

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/open-questions/pf14a-ex16-tchoukaillon-graphs/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | pf14a exercise 16 [46] (p.10) asks whether a Tchoukaillon graph exists for every s: a graph with a perfect matching of size s that might drive Hopcroft-Karp Algorithm H through floor(s/2) free girls after H1 and then rounds L = 2, 3, ... each removing only ceil(f/(L+1)) shortest augmenting paths (exercise 15(c)); answer 15(d) (pp.13-14) gives one with s = 16 | fasc14a.ps.gz pp.9-10, 13-14 (sources/registry.tsv, sha256 02a85abb...); LOG.md — Assumes: question restated in our words |
| [2](#finding-2) | observation | Knuth's s = 16 Tchoukaillon graph does not satisfy the literal hypothesis of exercise 15(a) (every augmenting path of the current matching has the same length): with the first matching b_{2j-1} = g_{2j}, the path g7 - b7 = g8 - b5 = g6 - b4 has 3 boys while L = 2, and longer paths exist in rounds L = 2..5. It does satisfy (a'): the paths of M xor M* all have the shortest length, which is all answer 15(a)'s argument uses | tools/longpath.py; tools/tch.py check_sequence; LOG.md setup observations 2-3 — Assumes: edges are the printed 16 perfect plus 19 listed ones (equal to the union of the five printed matrices' matchings, checked) |
| [3](#finding-3) | observation | In Knuth's matrix model no sequence satisfying the literal 15(a) hypothesis exists for s = 6, 7, 10, 11 (exhaustive), while (a')-sequences exist for every s = 2..29; so 15(c)'s definition must mean (a') | data/phase-c/; data/phase-a/; tools/search.py with LITERAL_A=1 — Assumes: model-relative: pairs outside the matrix matched perfectly; first matrix rows (1,2),(3,4),... fixed up to relabelling |
| [4](#finding-4) | result | Phase-level Tchoukaillon graphs exist for every s = 2..29: explicit matrix sequences, each re-verified by a model-free checker (maximal first matching with floor(s/2) free girls; per round, shortest augmenting length L, M xor M* = f paths of L boys, exactly ceil(f/(L+1)) SAPs forming a maximal disjoint set; perfect at the end). The s = 16 search result is Knuth's printed solution | data/phase-a/sS.txt; data/summary.tsv (sha256 b0527566...); tools/tch.py, tools/search.py, tools/summarise.py — Assumes: a construction for each listed s is a proof of existence for that s at phase level; computational evidence only for exercise 16's all-s question |
| [5](#finding-5) | result | Literal Algorithm H (H1-H17 as printed, answer 6 edge nodes, answer 7 greedy H1) is driven through the exact Tchoukaillon trajectory by explicit edge input lists for every s = 2..17, including Knuth's own s = 16 graph (35 edges; 8 free after H1, then 3, 2, 1, 1, 1 SAPs in rounds L = 2..6) | data/phase-b/sS.txt (edge lists); tools/realise.py; tools/summarise.py re-runs each list; tools/selftest.py (20,000 random graphs) — Assumes: girls renumbered so that those free in M_1 come lowest (answer 7's H1 visits girls from M down) |
| [6](#finding-6) | obstruction | Literal realisation was not found for s = 18..23 (120 s each; six alternative s = 18 graphs 40 s each), the trajectory breaking at round L = 3 or 4; phase-level search did not finish s = 30..33 in 900 s each. Both are search-budget limits, not evidence of non-existence | data/phase-b/, data/phase-b-alt/, data/phase-a-long/; LOG.md phases A-B — Assumes: hill climbing over girl numbering and per-girl edge order only; graph fixed per attempt |
| [7](#finding-7) | observation | Free literature: Knuth's Rutgers seminar abstract (27 Jan 2022) presents Tchoukaillon as a possible route to Hopcroft-Karp inputs with nonlinear running time and says nothing was known; Hegerfeld and Kratsch (arXiv:1904.11244, 2019) show that the phase framework with adversarial choices allows Omega(sqrt n) phases on paths, trivially perfect graphs and bipartite chain graphs. Neither states a Tchoukaillon graph other than s = 16 or answers exercise 16 | LOG.md phase D (sha256 pins) — Assumes: whether Hegerfeld-Kratsch's choices are reachable by Algorithm H's literal depth-first order, and their per-phase cost in Algorithm H, not established |
| [8](#finding-8) | conjecture | Tchoukaillon graphs exist for every s (supported at phase level for s <= 29 and literally for s <= 17); their sqrt(pi s) rounds would exceed the about sqrt(2s) phases of Hegerfeld-Kratsch's chain-graph family (arithmetic from their Theorem 5.6 sizes, ours) | data/summary.tsv; LOG.md phase D — Assumes: computational pattern, not a theorem |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/longpath.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/tools/longpath.py)
- [`tools/realise.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/tools/realise.py)
- [`tools/search.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/tools/search.py)
- [`tools/selftest.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/tools/selftest.py)
- [`tools/summarise.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/tools/summarise.py)
- [`tools/tch.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/open-questions/pf14a-ex16-tchoukaillon-graphs/tools/tch.py)
