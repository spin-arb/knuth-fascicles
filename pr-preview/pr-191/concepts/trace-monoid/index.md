# Trace (partially commutative word) and its empilement

> An equivalence class of strings under swapping adjacent letters that commute, the commutation being given by a graph of clashing letters; visualised by Viennot as a heap of pieces.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/trace-monoid/

Concept `trace-monoid`, type mathematical-object.

# Trace (partially commutative word) and its empilement

An equivalence class of strings under swapping adjacent letters that commute, the commutation being given by a graph of clashing letters; visualised by Viennot as a heap of pieces.

- **Record**: `trace-monoid` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/trace-monoid.toml))
- **Type**: mathematical-object
- **Aliases**: trace, partially commutative word, heap of pieces, empilement, Cartier-Foata monoid

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 84 (draft pagination); observed): Each pair of letters commutes (ab = ba) or clashes; a trace is a class of strings interconvertible by swapping adjacent nonclashing letters, represented by any member. A graph on the letters defines the traces: letters clash iff adjacent. K_n gives ordinary strings, the empty graph gives monomials.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.84
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 84 (draft pagination); observed): Viennot's pieces: letter a occupies a nonempty territory T(a), and a clashes with b iff T(a) ∩ T(b) is nonempty. Stacking the pieces left to right, each falling onto the ground or onto the latest piece it clashes with, gives the empilement (heap); territories need not be connected. Example: T(a) = {1,2}, T(b) = {2,3}, ..., T(f) = {6,7} realises the path a--...--f (diagram (136)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.84
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 85 (draft pagination); observed): Length |alpha| = number of letters; height h(alpha) = number of levels of the empilement; e.g. |bcebafdc| = 8, h(bcebafdc) = 4.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.85
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 87 (draft pagination); observed): The sources (minimal pieces) of a trace are the letters that can come first, its bottom level; the sinks (maximal pieces) can come last. A cone has one source; a pyramid has one sink.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.87

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 85 (draft pagination); observed): Two traces are equal iff they have the same empilement; the empilement is a partial order and the number of strings representing the trace is its number of topological sorts (exercise 324).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.85
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 85 (draft pagination); observed): Multiplication is concatenation: |alpha beta| = |alpha| + |beta|, h(alpha beta) \<= h(alpha) + h(beta), h(alpha alpha^R) = 2h(alpha) (diagram (137); exercise 327). Division is unique: alpha = (alpha beta)/beta and beta = alpha \\ (alpha beta) by removing pieces from the top (exercises 328, 329).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.85
- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 85 (draft pagination); observed): Formal sums of traces form a partially commutative polynomial and power-series algebra; for the path a--b--c the sum of all traces is 1/(1 - a - b - c + ac) (eqs. (138), (139)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.85

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 84 (draft pagination); observed): With a commuting with c and b clashing with both, acbbaca = cabbaac and has six variants; baccaab has ten. For the path a--b--c the traces listed by size then lexicographically begin empty, a, b, c, aa, ab, ac, ba, bb, bc, cb, cc, aaa, aab, ... (ca is absent) (eq. (135)). For the path a--b--c--d--e--f, bcebafdc = efbcdbca.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.84

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/), p. 83 (draft pagination); observed): Formulated by P. Cartier and D. Foata (Lecture Notes in Math. 85 (1969)); developed independently by R. M. Keller (JACM 20 (1973), 514-537, 696-710) and A. Mazurkiewicz (DAIMI Report PB 78, Aarhus, July 1977); G. X. Viennot (Lecture Notes in Math. 1234 (1985), 321-350) introduced heaps of pieces.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz) p.83

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Graph (simple undirected graph)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/graph/) | (observed) | pf6a p.84 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Algorithm 7.2.2.2M (Local resampling)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-2-2-2m/) | (observed) | pf6a p.83, 88 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Mobius series (Mobius polynomial) of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/mobius-polynomial-of-graph/) | (observed) | pf6a p.86 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2F (Cartier-Foata: the sum of all traces is 1/M_G)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/theorem-7-2-2-2f/) | (observed) | pf6a p.86 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [concepts-satisfiability-monte-carlo](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/concepts-satisfiability-monte-carlo/) | `research/inventory/concepts-satisfiability-monte-carlo/` | 4 observation | 3 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`20M05`](https://zbmath.org/classification/?q=cc%3A20M05) Free semigroups, generators and relations, word problems | broader external class | (provisional) | code and label 'Free semigroups, generators and relations, word problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68Q70`](https://zbmath.org/classification/?q=cc%3A68Q70) Algebraic theory of languages and automata | related | (provisional) | code and label 'Algebraic theory of languages and automata' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | related | (provisional) | code and label 'Exact enumeration problems, generating functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003631` | broader external class | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatorics on words' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/acm-ccs-2012/) | `10003752.10003766.10003767.10003768` | related | (provisional) | concept 'Theory of computation → Formal languages and automata theory → Formalisms → Algebraic language theory' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-08); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q3321292`](https://www.wikidata.org/wiki/Q3321292) | close match | (provisional) | Wikidata Query Service 2026-12-08: enwiki article 'Trace monoid' is about Q3321292 ('trace monoid') ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); match strength is a classification judgement: Knuth's traces are the elements of the trace monoid; the record also carries Viennot's heaps |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | `en:Trace monoid` | close match | (provisional) | enwiki sitelink of Q3321292 in the same response ([`research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json)); Knuth's traces are the elements of the trace monoid; the record also carries Viennot's heaps |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
