# concepts-satisfiability-monte-carlo

> Investigation research/inventory/concepts-satisfiability-monte-carlo/ of the knuth-fascicles inventory: 4 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/research/inventory/concepts-satisfiability-monte-carlo/

Investigation `research/inventory/concepts-satisfiability-monte-carlo/`.

# concepts-satisfiability-monte-carlo

- **Record**: [`research/inventory/concepts-satisfiability-monte-carlo/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/concepts-satisfiability-monte-carlo/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/concepts-satisfiability-monte-carlo/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/LOG.md)
- **Data files**: 2

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/algorithm-7-2-2-2m/), [Lemma 7.2.2.2L (the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/lemma-7-2-2-2l/), [Probabilistic method](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/probabilistic-method/), [Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/reluctant-doubling/), [Survey propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/survey-propagation/), [Theorem 7.2.2.2J (Shearer's degree bound for the Local Lemma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/theorem-7-2-2-2j/), [Theorem 7.2.2.2L (Lovasz's local condition)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/theorem-7-2-2-2l/), [Trace (partially commutative word) and its empilement](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/trace-monoid/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/concepts-satisfiability-monte-carlo/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 6a pp.77-95 define four randomized procedures (Algorithms P, W, M, S) and nine results (Theorems U, L, J, M, F, S, K, Lemma L, Corollary W); with the pp.27-77 set, 50 concept records now name pf6a:7.2.2.2 in defined_in. | [`inventory/concepts/algorithm-7-2-2-2{p`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2{p),w,m,s}.toml; [`inventory/units/pf6a/7.2.2.2.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf6a/7.2.2.2.toml) — Assumes: pages are the 2015 alpha-test draft's |
| [2](#finding-2) | observation | The draft's Local Lemma treatment runs through trace theory: R(G) is defined by positivity of the Mobius polynomial M_G (p.87), the slack is 1 less than the smallest real root of M_G(pz) (p.88), and Algorithm M's expected resamplings are E_j = p_j M_{G\N[j]}(p)/M_G(p) (Theorem K, p.90), so Theorem F (Cartier-Foata) is the hinge between the probabilistic statement and the algorithm's cost. | [`inventory/concepts/{lemma-7-2-2-2l`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/{lemma-7-2-2-2l),theorem-7-2-2-2f,theorem-7-2-2-2k,mobius-polynomial-of-graph}.toml |
| [3](#finding-3) | observation | OEIS A182105 (the reluctant doubling sequence) cites Pre-Fascicle 6A Section 7.2.2.2 as Eq. (97), while the pinned 23 Sep 2015 draft prints the sequence as eq. (130) on p.80; the same entry cites eq. (130) for Fascicle 6 p.80 and Volume 4B p.264. The OEIS draft citation is probably to an earlier draft version; unknown which. | [`research/inventory/concepts-satisfiability-monte-carlo/data/oeis-A182105.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/oeis-A182105.json); pf6a p.80 — Assumes: the OEIS reference text as fetched 2026-12-08 |
| [4](#finding-4) | observation | Survey propagation's measured runs (p.93-94) show it is a screening step, not a solver: on n = 10^6, m = 4.2n it removes more than 800,000 variables in 32.8 Gmu and leaves WalkSAT 8.5 Mmu, against 237 Gmu for WalkSAT alone; at m = 4.25n it succeeds only after retuning kappa, N0, epsilon, N and psi. | [`inventory/concepts/algorithm-7-2-2-2s.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-2s.toml) — Assumes: figures are Knuth's own runs as printed |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/accuracy_check.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/tools/accuracy_check.py)
- [`tools/mc_data.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/tools/mc_data.py)
- [`tools/write_mc.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/tools/write_mc.py)
