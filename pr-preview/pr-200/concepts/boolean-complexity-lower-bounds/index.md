# Lower bounds on combinational complexity

> No explicit single-output family is known to need more than 3n + O(1) gates (Blum 1984), although almost all functions need 2^n/n; Red'kin's restriction method gives linear bounds, Stockmeyer and Meyer an astronomically large bound for a non-explicit logic function, and Razborov superpolynomial boun

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/boolean-complexity-lower-bounds/

Concept `boolean-complexity-lower-bounds`, type theorem.

# Lower bounds on combinational complexity

No explicit single-output family is known to need more than 3n + O(1) gates (Blum 1984), although almost all functions need 2^n/n; Red'kin's restriction method gives linear bounds, Stockmeyer and Meyer an astronomically large bound for a non-explicit logic function, and Razborov superpolynomial bounds for monotone chains.

- **Record**: `boolean-complexity-lower-bounds` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/boolean-complexity-lower-bounds.toml))
- **Type**: theorem
- **Aliases**: circuit lower bounds, Stockmeyer-Meyer bound, gate elimination

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/7.1.2/), p. 26 (draft pagination); observed): Red'kin (1970): fix x_n to 0 or 1 in an optimum chain; the reduced chains for the two subfunctions lose every gate fed by x_n, and a canalizing gate (operator other than XOR and its complement) becomes constant for one setting, so lower bounds on subfunctions lift (exercises 77-81).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0c-ps-gz) p.26-27

### Results

- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/7.1.2/), p. 28 (draft pagination); observed): Stockmeyer and Meyer (JACM 49 (2002)): a function deciding the true sentences of weak monadic second-order logic with one successor (WS1S), encoded in 6n bits with a 63-character alphabet, has C(f) \> 2^(r-5) whenever n \>= 460 + 0.302r + 5.08 ln r and r \> 36 (eq. (71)); for n = 621, C(f) \> 2^426 \> 10^128.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0c-ps-gz) p.28
- **theorem** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/) [§7.1.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/7.1.2/exercises/), p. 29 (draft pagination); observed): Razborov (1985): AND-OR chains deciding whether a 0-1 permanent is nonzero (bipartite matching) need n^Omega(log n) steps, although matching is solvable in O(n^2.5) with negation allowed.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0c-ps-gz) p.29

### Limitations

- **limitation** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/) [§7.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/7.1.2/), p. 26 (draft pagination); observed): No explicit family (truth table computable in 2^(cn) time) is known with combinational complexity above 3n + O(1) \[N. Blum, Theor. Comp. Sci. 28 (1984)\]; no bound as strong as n log log log n is proved.
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0c-ps-gz) p.26

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf0c/7.1.2/) |
| defined | v4f0 [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f0/7.1.2/) |
| defined | v4a [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/boolean-chain/) | (observed) | pf0c p.26 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f0.textxt:95`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4f0-textxt-95) | [v4f0](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f0/) | p. 194, line 2 of answer 68 | math | A stated cost is corrected from 2^n times a polynomial to Omega(n 2^n). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |
| [wikidata-oeis-7-1-boolean-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/) | `research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/` | 6 observation, 1 obstruction | 4 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | broader external class | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader:) code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.26, p.28, p.29: match corrected from closeMatch to broadMatch: the concept is lower bounds on the cost of Boolean chains (Blum's 3n, Red'kin, Stockmeyer-Meyer, Razborov's monotone bound); 68Q17 covers lower bounds in every model plus completeness and approximation hardness, so it is broader, not close; kept provisional (one reader for the corrected match); further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…, digest checked) pp.26-29: the 'Lower bounds' discussion (p.26 on) concerns lower bounds on combinational complexity, through Razborov's monotone bounds (p.29); 68Q17 also covers completeness and approximation hardness, so broader; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf0c ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc0c-ps-gz), sha256 413e1f3b…) p.26, p.29: the bounds are on combinational complexity, the circuit-complexity measure of chains; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf0c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf0c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1055112`](https://www.wikidata.org/wiki/Q1055112) | broader external class | (observed) | Wikidata item 'circuit complexity' (model of computational complexity), enwiki sitelink en:Circuit_complexity, fetched from Special:EntityData rev 2573652777 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: lower bounds on combinational (circuit) complexity are a topic of circuit complexity; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): item Q1055112 label 'circuit complexity' re-read in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0c p.26 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Circuit_complexity`](https://en.wikipedia.org/wiki/Circuit_complexity) | broader external class | (observed) | enwiki sitelink of Wikidata Q1055112 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: lower bounds on combinational (circuit) complexity are a topic of circuit complexity; second reading 2026-12-08 (classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader): title en:Circuit_complexity re-read as the enwiki sitelink of the paired item in this reader's Wikidata Query Service answer of 2026-12-08 ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/wikidata-items-2026-12-08.json)); pages read: pf0c p.26 (data/probe.txt); match judged agree; match strength is a classification judgement ([`research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean-second-reader/data/facet-verdicts.tsv)) |
