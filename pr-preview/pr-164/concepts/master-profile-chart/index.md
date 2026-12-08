# Master profile chart

> The n-cube on subsets of the variables, each edge X -> X+{x} weighted by the number of subfunctions (over all settings of X) that depend on x; every root-to-top path is a variable ordering and its weight plus 2 is that ordering's BDD size, so a least-weight path gives Bmin(f).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/master-profile-chart/

Concept `master-profile-chart`, type mathematical-object.

# Master profile chart

The n-cube on subsets of the variables, each edge X -> X+{x} weighted by the number of subfunctions (over all settings of X) that depend on x; every root-to-top path is a variable ordering and its weight plus 2 is that ordering's BDD size, so a least-weight path gives Bmin(f).

- **Record**: `master-profile-chart` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/master-profile-chart.toml))
- **Type**: mathematical-object
- **Aliases**: Bmin, Bmax, optimal variable ordering

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 37 (draft pagination); observed): Bmin(f) and Bmax(f) are the least and greatest B(f^pi) over orderings pi. The chart has 2^n vertices (subsets of variables) and n 2^(n-1) edges; the weight from X to X + {x} counts distinct subfunctions, with X set to constants in all 2^|X| ways, that depend on x.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz) p.37

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 37 (draft pagination); observed): The path emptyset -\> {a1} -\> {a1, a2} -\> ... corresponds to the ordering with a1 first; its weight plus 2 (sinks) is B(f^pi). For (92) the single minimal path emptyset -\> {4} -\> {2,4} -\> {1,2,4} -\> all gives B = 6.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz) p.37; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'B(f^pi), pi = (3,2,4,1)')

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 38 (draft pagination); observed): The chart, though exponential, is far smaller than n!; for n up to about 25 it is computable and yields an optimum ordering (exercise 138, via the QDD and Algorithm E in its answer); partial exploration can find a least path (exercise 140); windows of 16 consecutive levels can be optimised (exercise 139). Finding the best ordering is NP-complete (exercise 137).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz) p.38
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 38 (draft pagination); observed): Hidden weighted bit, n = 25: Bmin = 2090 with ordering (3,5,...,17,25,24,...,18,16,...,2,1) and Bmax = 35,441.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz) p.38; second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, [`research/verify/pf1b-bdd-optima-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader)): orderings re-read on a 200 dpi render; 2090 and 35441 attained by them under apply-built BDDs (data/eval-printed.tsv); their optimality not re-checked
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 43 (draft pagination); observed): USA independent sets: window optimisation of width 16 (34 windows, about 9.6 gigamems, exercise 139) improves sifting's 354 to 339 with ordering (110), unimprovable by sifting or by width-25 windows, so perhaps optimum; but ordering (111) is likewise locally unimprovable and has 606 nodes (p.44).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz) p.43
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 38 (draft pagination); provisional): Ordering notation: in (pi_1..pi_n) data and in the operand subscripts of Tables 1-2, pi_j is the rank of variable x_j (x_j tested at level pi_j, rank 1 at the root). Under this reading every exact printed pair checked here is attained (h25: 2090 and 35441); read as a root-first list of variables, the h25 orderings give 6957 and 13865 instead.
  Evidence: established by execution: [`research/inventory/bdd-middle-bit-bmin/tools/eval_printed.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/eval_printed.py), data/eval-printed.txt; the draft does not state the convention at this point; second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, [`research/verify/pf1b-bdd-optima-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader)): reproduced: of six readings of Tables 1-2 and four of h25 evaluated with apply-built BDDs, only this one attains any printed size, and it attains all but the two rows of the limitation item (data/eval-printed.tsv)
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 46 (draft pagination); observed): Table 2 prints best and worst orderings for the whole product BDD base {z1..z(m+n)}: 8x8 Bmin 9700, Bmax 28678; 12x12 Bmin 648957, Bmax 4224195; 16x8 Bmin 157061, Bmax 1236251; p.47 remarks that these Bmax/Bmin ratios are surprisingly small, so all orderings might be roughly equivalent.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz) p.46 (Table 2, read on a 400 dpi render) and p.47; second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, [`research/verify/pf1b-bdd-optima-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader)): sizes and orderings re-read on a 220 dpi render
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 47 (draft pagination); provisional): Computed here, not printed: exact Bmin and Bmax of the n x n product base over all (2n)! orderings, n = 1..9: Bmin 4, 15, 46, 143, 414, 1189, 3416, 9700, 27674; Bmax 4, 17, 59, 212, 718, 2432, 8260, 28678, 98398 (8x8 agreeing with Table 2). Bmax/Bmin = 1.00, 1.13, 1.28, 1.48, 1.73, 2.05, 2.42, 2.96, 3.56, rising by about 1.2 per step (Table 2's 12x12 pair gives 6.51), so the ratio is small for tabulated sizes but grows geometrically on this range; Bmin/2^(3n/2) = 2.32, 2.36, 2.37, 2.39 for n = 6..9 (2.48 from the printed n = 12 value). For n = 4..8 the 4 optimal orderings are: one operand complete, most significant bit first, then the other in a fixed order with its last two variables free, and the operand-exchanged pair.
  Evidence: [`research/inventory/bdd-middle-bit-bmin/tools/bmin.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/bmin.c) (exact subset dynamic programme; exhaustive cross-check for 3x3 and 4x4 in data/brute-check.txt); data/bmin-results.tsv; second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, [`research/verify/pf1b-bdd-optima-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader)): n = 1..8 reproduced exactly (Bmin, Bmax and number of optimal orderings) by an independent subset programme (tools/fs_dp.py --base, data/dp-base.txt); n = 9 not re-run

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 37 (draft pagination); observed): Order sensitivity: the subset function (x1-bar OR x2) AND (x3-bar OR x4) AND ... (n even) has B = Bmin = n + 2, but organ-pipe order (pairing x1 with xn, x2 with x(n-1), ...) gives Bmax = 2^(n/2+1) (eqs. (100)-(101)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz) p.37; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'B in organ-pipe order, n=8')

### Limitations

- **limitation** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/), p. 46 (draft pagination); provisional): Executed here, two of Table 2's six printed orderings do not attain their printed sizes: the 8x8 best ordering gives 9944 (not 9700) and the 12x12 worst ordering gives 4209095 (not 4224195); the other four are exact. 9700 is reached by printing the 8x8 second operand's ranks in reverse (x1 x2 ... x8, as in the 12x12 and 16x8 rows), and 4224195 by exchanging the adjacent entries x11 x23 (ranks of y5 and y4), the only one of 276 transpositions that does. The repairs are inferences; err4f1 and err4a have no entry for this table; whether the printed fascicle repeats the rows is unknown.
  Evidence: two independent evaluators ([`research/inventory/bdd-middle-bit-bmin/tools/verify_tables.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/verify_tables.py) and bmin.c EVAL mode): data/eval-printed.txt, data/transpositions-8x8-best.txt, data/transpositions-12x12-worst.txt; sources/knuth/errata/err4f1.textxt and err4a.textxt searched; second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, [`research/verify/pf1b-bdd-optima-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader)): reproduced under two methods sharing no code with the first reading (apply-built BDDs, tools/robdd.c; truth-table count, tools/profile_eval.py): 9944 and 4209095, the other four exact; both repairs attain 9700 and 4224195 under both; the transposition search (tools/repairs.py, data/repairs.txt) gives none of 120 exchanges of two 8x8-best entries reaches 9700 (closest 9757) and exactly one of 276 for the 12x12 worst (x11 x23) reaches 4224195, as the first reading found

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/pf1b/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Profile and quasi-profile of a BDD](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/bdd-profile/) | (observed) | pf1b p.37 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz)) |
| → analyses | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/concepts/binary-decision-diagram/) | (observed) | pf1b p.37 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [bdd-middle-bit-bmin](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/inventory/bdd-middle-bit-bmin/) | `research/inventory/bdd-middle-bit-bmin/` | 3 observation, 2 counterexample, 1 operation, 1 next | 7 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (provisional) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: bounds BDD sizes over orderings; the item is the data structure |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-164/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (provisional) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: bounds BDD sizes over orderings; the item is the data structure |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
