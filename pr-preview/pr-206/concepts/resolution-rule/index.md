# Resolution (inference rule on clauses)

> From (x OR A') and (~x OR A'') infer the resolvent (A' OR A''); the single rule behind refutation proofs, variable elimination and clause learning.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/resolution-rule/

Concept `resolution-rule`, type technique.

# Resolution (inference rule on clauses)

From (x OR A') and (~x OR A'') infer the resolvent (A' OR A''); the single rule behind refutation proofs, variable elimination and clause learning.

- **Record**: `resolution-rule` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/resolution-rule.toml))
- **Type**: technique
- **Aliases**: resolvent, variable elimination by resolution, hyperresolution

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 54 (draft pagination); observed): Given clauses x OR A' and ~x OR A'' (axioms or already derived), the resolvent is A = A' OR A'', written (x OR A') \<\> (~x OR A'').
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.54
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 61 (draft pagination); observed): Subsumption: clause C subsumes C' if every literal of C is in C'; then C' may be discarded. Resolvents that are tautologies or subsumed vanish, and new resolvents may subsume old clauses, so repeated elimination need not explode, though in the worst case it is very inefficient.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.61

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 60 (draft pagination); observed): Variable elimination: to remove x from F, resolve every clause x OR A' with every clause ~x OR A'', then discard all clauses containing x or ~x (tautologies vanish); the result F' on the other n - 1 variables is satisfiable iff F is.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.60

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 56 (draft pagination); observed): Hyperresolution, by induction on r: (...((C0 OR x1 OR ... OR xr) \<\> (C1 OR ~x1)) \<\> ...) \<\> (Cr OR ~xr) = C0 OR C1 OR ... OR Cr (eq. (103)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.56
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 60 (draft pagination); observed): F satisfiable implies F' satisfiable because a resolvent is true whenever both parents are. Conversely, a setting satisfying F' satisfies A' for every clause x OR A' or else A'' for every clause ~x OR A'' (otherwise some A' OR A'' in F' would be false), so x = 0 or x = 1 extends it. Equivalently, elimination of an existential quantifier (exercise 248).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.60

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 60 (draft pagination); observed): With p clauses containing x and q containing ~x, elimination creates at most pq clauses, so the clause count does not grow when pq \<= p + q, i.e. (p-1)(q-1) \<= 1: when p = 0 or q = 0 (pure literal), p = 1 or q = 1, or p = q = 2.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.60

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 60 (draft pagination); observed): The six clauses 1234, 1~2, ~1~2~3, ~13, 2~3, 3~4 on four variables (eq. (112)): eliminating x4, x3, x2, x1 in turn leaves the empty clause, so they are unsatisfiable.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.60

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/), p. 59 (draft pagination); observed): Introduced for first-order logic by J. A. Robinson, JACM 12 (1965), 23-41; equivalent to Gentzen's cut rule for sequents (Math. Zeitschrift 39 (1935)). Variable elimination by resolution was proposed for hand calculation by E. W. Samson and R. K. Mueller in 1955 (p.60).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz) p.59

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/satisfiability-problem/) | (observed) | pf6a p.60 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| → generalises | [Pure literal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/pure-literal/) | (provisional) | judgement: pure-literal elimination is the case q = 0 of variable elimination (pf6a p.60) |
| ← implemented by | [Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-2-2-2i/) | (observed) | pf6a p.61 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Clause learning (conflict analysis)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/clause-learning/) | (observed) | pf6a p.63 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/resolution-refutation/) | (observed) | pf6a p.54 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Theorem 7.2.2.2R (refutation trees for 'no maximal element' need 2^(m-1) - 1 steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/theorem-7-2-2-2r/) | (observed) | pf6a p.56 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:43`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/errata/#err4f6-textxt-43) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f6/) | p. 57, line 10 | math | Swaps the order of two clauses in a list on page 57 (1-bar 2-bar 3-bar and 1-bar 2 4-bar); Knuth's head misprints the work code as '46' for '4f6'. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`03B35`](https://zbmath.org/classification/?q=cc%3A03B35) Mechanization of proofs and logical operations | related | (observed) | code and label 'Mechanization of proofs and logical operations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p54, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`68V15`](https://zbmath.org/classification/?q=cc%3A68V15) Theorem proving (automated and interactive theorem provers, deduction, resolution, etc.) | broader external class | (observed) | code and label 'Theorem proving (automated and interactive theorem provers, deduction, resolution, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p54, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p54, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10003752.10003790.10003794` | broader external class | (observed) | concept 'Theory of computation → Logic → Automated reasoning' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p54, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/acm-ccs-2012/) | `10010147.10010148.10010149.10010159` | related | (observed) | concept 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Theorem proving algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p54, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikidata/) | [`Q1051925`](https://www.wikidata.org/wiki/Q1051925) | exact match | (observed) | Wikidata item 'resolution' (in logic, rule of inference), enwiki sitelink en:Resolution_(logic), fetched from Special:EntityData rev 2463938210 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the item is resolution as a rule of inference, the record's concept; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'resolution' (in logic, rule of inference), enwiki sitelink Resolution (logic), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/wikipedia/) | [`en:Resolution_(logic)`](https://en.wikipedia.org/wiki/Resolution_(logic)) | exact match | (observed) | enwiki sitelink of Wikidata Q1051925 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the item is resolution as a rule of inference, the record's concept; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Resolution (logic)' is an article, not a redirect, with wikibase_item=Q1051925 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
