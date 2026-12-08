# pf0b-boolean-basics

> Investigation research/inventory/pf0b-boolean-basics/ of the knuth-fascicles inventory: 12 recorded findings, 12 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/research/inventory/pf0b-boolean-basics/

Investigation `research/inventory/pf0b-boolean-basics/`.

# pf0b-boolean-basics

- **Record**: [`research/inventory/pf0b-boolean-basics/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/inventory/pf0b-boolean-basics/)
- **Programme**: `fascicle-inventory`
- **Log**: [`research/inventory/pf0b-boolean-basics/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/LOG.md)
- **Data files**: 14

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm C (Core computation for definite Horn clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/algorithm-7-1-1c/), [Algorithm H (Median labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/algorithm-7-1-1h/), [Corollary C (convex hulls from labels)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/corollary-7-1-1c/), [Counting Boolean functions by class (Tables 3-5)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/boolean-function-classification/), [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/boolean-normal-forms/), [Horn clauses and Horn functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/horn-function/), [Krom clauses and Krom functions (2CNF)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/krom-function/), [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/median-algebra/), [Median graphs](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/median-graph/), [Monotone Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/monotone-boolean-function/), [Self-dual Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/self-dual-boolean-function/), [Symmetric Boolean functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/symmetric-boolean-function/), [Theorem C (convex hulls in a median graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/theorem-7-1-1c/), [Theorem F (median labels are retracts by comparator-inverter networks)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/theorem-7-1-1f/), [Theorem H (Horn functions are the AND-closed functions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/theorem-7-1-1h/), [Theorem K (2SAT via strong components)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/theorem-7-1-1k/), [Theorem P (Post: monotone self-dual functions are median compositions)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/theorem-7-1-1p/), [Theorem S (Schaefer: 2CNF functions are median-closed)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/theorem-7-1-1s/), [Theorem T (Chow: threshold functions are determined by N and Sigma)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/theorem-7-1-1t/), [Threshold functions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/concepts/threshold-function/).

Sections: pf0b [§7.1.1 Boolean basics](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/works/pf0b/7.1.1/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/inventory/pf0b-boolean-basics/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | observation | Pre-fascicle 0b (revision 14, 30 Jan 2008) prints the opening of Section 7.1 and Section 7.1.1 on pp.1-33, 13 run-in subsections, exercises 1-133 on pp.33-50, answers pp.51-77, index pp.78-84; printed page = PDF page - 4; Figs. 6-8 and Tables 1-5. | [`inventory/units/pf0b/7.1.1.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0b/7.1.1.toml); [fasc0b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-122/sources/#src-fasc0b-ps-gz) |
| [2](#finding-2) | observation | Seven algorithms: C (Horn core) and H (median labels, with recursive Subroutine I) in the text; X (exercise 27) and E (exercise 31) in exercise statements; B, P, K untitled in answers 29, 30, 104. | [`inventory/units/pf0b/7.1.1.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0b/7.1.1.toml) — Assumes: owner = last head before the step block |
| [3](#finding-3) | operation | Every printed value of Tables 3-5 for n <= 5 and the class sizes of (95) are recomputed exactly from the class definitions (all 2^32 functions at n = 5); at n = 6 the arbitrary, self-dual and canalizing rows of all three tables, Table 3's monotone and both, and Table 5's both. No disagreement. | [`research/inventory/pf0b-boolean-basics/data/{tables_small`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/{tables_small),boolcount-n5,burnside,table5_both}-output.txt — Assumes: threshold decided by LP with margin 1, cross-checked by integer weights |
| [4](#finding-4) | observation | The row 'both' counts monotone self-dual functions in Tables 3 and 4 but self-dual threshold functions in Table 5; the readings coincide for n <= 5 and split at n = 6 (30 versus 21 classes; 1684 of 2646 monotone self-dual functions are threshold). Answer 123 and OEIS A001532/A008840 agree. | data/table5_both-output.txt; data/oeis_match-output.txt — Assumes: reading: 'both' refers to the two rows above it |
| [5](#finding-5) | operation | 65 constructions and claims of the main text execute as printed: Algorithm C on the 640 grammar clauses (88 pairs, answer 46), Theorem K on the comedians, Post's construction (2046 medians), median laws, Fig. 7, labels (63), Corollary C, Algorithm H as printed on 64 median graphs, Table 2, network (69)-(70), Theorem F's construction on Table 2 (a retraction onto the 12 labels), (81)-(89), Theorem T, (91), Sasaki (92) for m <= 4. | [`research/inventory/pf0b-boolean-basics/data/readback-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/data/readback-output.txt) — Assumes: (74) compared by behaviour and first four clusters only |
| [6](#finding-6) | observation | Minimal integer weights: the least B with every threshold function of n variables realisable by \|wj\| <= B is 1, 1, 2, 3, 5 for n = 1..5 (32000 functions need 5 at n = 5, e.g. [5x1+3x2+2x3+2x4+x5 >= 9]). | data/min_weights-output.txt — Assumes: independent extension, not in pf0b |
| [7](#finding-7) | observation | Exercise 123 [46] (self-dual threshold functions of 10 variables) reduces to counting threshold functions of 9 variables: f -> f(x,1) is a bijection with explicit inverse weights (w, W-2t+1), threshold W-t+1; checked for n <= 5. OEIS A000609 gives 144130531453121108 for n = 9. | data/selfdual_threshold-output.txt; data/oeis/A000609.json — Assumes: derivation ours; the n = 9 count is a literature value, not recomputed |
| [8](#finding-8) | observation | Horn(n) = 2 x number of Moore families (AND-closed families containing 1..1); Table 3's Horn row halved equals OEIS A102896 for n = 0..6. | data/oeis_match-output.txt — Assumes: derivation ours |
| [9](#finding-9) | next | Concept records for the answer algorithms X (exercise 27, monotone CNF/DNF duality), B, P (prime implicants by buddy scans, Morreale) and K (prime implicants of a positive threshold function), and an operative readback of them on the draft's examples. | [`inventory/units/pf0b/7.1.1.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/units/pf0b/7.1.1.toml) |
| [10](#finding-10) | next | Recompute the n = 6 Horn, Krom and threshold entries (Tables 3-5) and Table 4's monotone n = 6 (16353), e.g. NextClosure for Horn/Krom and LP over the 7.8M monotone 6-variable functions for threshold. | data/burnside-output.txt — Assumes: needs a compiled LP or weight-bounded enumeration |
| [11](#finding-11) | next | Regenerate inventory/vocabularies/msc2020/codes.tsv with the ten MSC codes first used here (research/inventory/pf1a-bitwise/tools/msc_codes.py). | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) — Assumes: needs that path declared |
| [12](#finding-12) | next | Resolve err4f0.textxt entries for 7.1.1 against this draft by equation, exercise and step number. | sources/knuth/errata — Assumes: err4f0 pinned? |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/boolcount.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/boolcount.c)
- [`tools/build_unit.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/build_unit.py)
- [`tools/burnside.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/burnside.py)
- [`tools/concept_data.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/concept_data.py)
- [`tools/min_weights.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/min_weights.py)
- [`tools/oeis_match.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/oeis_match.py)
- [`tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/readback.py)
- [`tools/selfdual_threshold.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/selfdual_threshold.py)
- [`tools/table5_both.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/table5_both.py)
- [`tools/tables_small.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/tables_small.py)
- [`tools/threshold5.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/threshold5.py)
- [`tools/write_concepts.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0b-boolean-basics/tools/write_concepts.py)
