# Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)

> There is a constant multiplier a for which every BDD of the middle product bit Z_{n,a}(x) (the middle bit of x times a) has Bmin(Z_{n,a}) > (5/288) 2^(floor(n/2)) - 2; Theorem Y shows this is tight up to a constant factor.

Source page: https://spin-arb.github.io/knuth-fascicles/concepts/theorem-7-1-4x/

Concept `theorem-7-1-4x`, type theorem.

# Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)

There is a constant multiplier a for which every BDD of the middle product bit Z_{n,a}(x) (the middle bit of x times a) has Bmin(Z_{n,a}) > (5/288) 2^(floor(n/2)) - 2; Theorem Y shows this is tight up to a constant factor.

- **Record**: `theorem-7-1-4x` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4x.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 45 (draft pagination); observed): For (x_m..x1)_2 x (y_n..y1)_2 = (z_(m+n)..z1)_2, Z_k(x1..xk, y1..yk) is the middle bit of the k x k product; Z_{n,a}(x) = Z_n(x, a) fixes the second operand.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.45

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 45 (draft pagination); observed): There is a constant a = (an..a1)_2 such that Bmin(Z_{n,a}) \> (5/288) 2^(floor(n/2)) - 2 (constant read on the page image).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.45
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 45 (draft pagination); observed): Assume n = 2t. After t branches of a BDD with ordering pi, split x into known bits q = x & mask and unknown p; the subfunctions are f_q(p) = ((pa + qa) \>\> (n-1)) & 1 for the 2^t values of q (eq. (119)), with P and Q the sets of possible p and q (eq. (118)); Z_{2t+1, 2a} = Z_{2t, a} reduces odd n to even; one shows a large set of q whose subfunctions pairwise differ (eq. (120), exercise 176). P. Woelfel, J. Computer and System Sci. 71 (2005), 520-534.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.45

### Cost and measurements

- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 47 (draft pagination); observed): Bmin(Z_n) for n = 1..12: 4, 8, 14, 31, 63, 136, 315, 756, 1717, 4026, 9654, 21931, close to 2^(6n/5) (2, 5, 12, 28, 64, 147, 338, 776, 1783, 4096, 9410, 21619); exercise 179 \[M47\] asks whether Bmin(Z_n) = Theta(2^(6n/5)). Tables 1-2 give best and worst orderings for Z8, Z12 and all bits.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.47; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'Bmin(Z_4)'); n = 1..11 recomputed exactly over all orderings by [`research/inventory/bdd-middle-bit-bmin/tools/bmin.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/bmin.c) (data/bmin-results.tsv), all agreeing; second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, [`research/verify/pf1b-bdd-optima-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader)): n = 1..9 recomputed exactly over all orderings by an independent subset programme (tools/fs_dp.py, itself checked against apply-built BDDs of every ordering for n <= 4), agreeing; n = 12's 21931 attained by Table 1's ordering under apply-built BDDs; the 2^(6n/5) row equals round(2^(6n/5)) for n = 1..12
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 46 (draft pagination); observed): Table 1 prints a best and a worst ordering for Z_8 (Bmin 756, Bmax 6791) and for Z_12 (Bmin 21931, Bmax 866283), each operand written most significant bit first with the subscript of each bit giving its rank in the ordering (rank 1 tested first).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz) p.46 (Table 1, read on a 400 dpi render); the reading convention is the one under which all four printed sizes are attained ([`research/inventory/bdd-middle-bit-bmin/data/eval-printed.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/data/eval-printed.txt)); second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, [`research/verify/pf1b-bdd-optima-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader)): orderings re-read on a 220 dpi render; all four sizes attained by apply-built BDDs (tools/robdd.c) and by a truth-table count (tools/profile_eval.py), and only under this convention among the six readings tried (data/eval-printed.tsv)
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 47 (draft pagination); provisional): Computed here, not printed: each of Table 1's four orderings attains exactly its printed size, and 756 and 6791 are the exact minimum and maximum over all 16! orderings of Z_8. Bmax(Z_n) for n = 1..11: 4, 9, 24, 71, 207, 649, 2019, 6791, 22185, 71999, 245055; number of optimal orderings: 2, 8, 20, 112, 240, 96, 96, 2880, 2880, 20160, 20160 (the bottom variable of an optimal ordering is x1, xn, y1 or yn, each in a quarter of them, n = 6..9).
  Evidence: [`research/inventory/bdd-middle-bit-bmin/tools/bmin.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/bmin.c) (exact subset dynamic programme, cross-checked against exhaustive enumeration for n <= 4 in data/brute-check.txt) and tools/verify_tables.py; data/bmin-results.tsv; second reading 2026-12-08 (reproduce-and-verify--pf1b-bdd-optima-second-reader, [`research/verify/pf1b-bdd-optima-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1b-bdd-optima-second-reader)): Bmin, Bmax and the number of optimal orderings reproduced exactly for n = 1..9 by an independent programme (data/dp-mid.txt), so 756 and 6791 are the extremes of Z_8 under two exact programmes; Table 1's attainment reproduced; n = 10, 11 and the bottom-variable remark not re-run
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/), p. 46 (draft pagination); provisional): Computed here: for the Theorem A ordering x1 y1 x2 y2 ... (least significant first), B \<= Q \< (19/7) 2^ceil(6n/5) holds for n = 1..10 (B = 4, 9, 16, 36, 73, 169, 381, 928, 2188, 5248), about 1.30 Bmin at n = 10.
  Evidence: [`research/inventory/bdd-middle-bit-bmin/tools/theorem_a.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/bdd-middle-bit-bmin/tools/theorem_a.py); data/theorem-a.txt

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/pf1b/7.1.4/) |
| defined | `v4f1:7.1.4:thm-X` (no unit record yet) |
| defined | `v4a:7.1.4:thm-X` (no unit record yet) |
| defines (unit record) | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/v4a/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/concepts/binary-decision-diagram/) | (observed) | pf1b p.45 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [bdd-middle-bit-bmin](https://spin-arb.github.io/knuth-fascicles/research/inventory/bdd-middle-bit-bmin/) | `research/inventory/bdd-middle-bit-bmin/` | 3 observation, 2 counterexample, 1 operation, 1 next | 7 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/classifications/oeis/) | [`A324585`](https://oeis.org/A324585) | related | (observed) | entry name 'Minimum BDD size of the middle bit Boolean function of multiplication of two n-bit numbers for optimum orderings of variables.' and terms 4..21931 (identical to pf1b p.47) read in an oeis.org search JSON response, 2026-12-06; a pinned copy was refused by OEIS rate limiting; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): entry name 'Minimum BDD size of the middle bit Boolean function of multiplication of two n-bit numbers for optimum orderings of variables.' re-read in the OEIS JSON fetched 2026-12-08 (digest in [`research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/classifications/wikidata/) | [`Q864155`](https://www.wikidata.org/wiki/Q864155) | related | (observed) | Wikidata item 'binary decision diagram' (data structure), enwiki sitelink en:Binary_decision_diagram, fetched from Special:EntityData rev 2575499174 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q864155 label 'binary decision diagram' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.45 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/classifications/wikipedia/) | [`en:Binary_decision_diagram`](https://en.wikipedia.org/wiki/Binary_decision_diagram) | related | (observed) | enwiki sitelink of Wikidata Q864155 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a BDD-size bound; the item is the data structure; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Binary_decision_diagram re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf1b p.45 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
