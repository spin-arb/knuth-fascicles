# Certificate of unsatisfiability (reverse unit propagation)

> A sequence of clauses ending in the empty clause, each of which yields a contradiction by unit propagation when negated and added to the clauses before it; a compact, easily checked proof of UNSAT.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/rup-certificate/

Concept `rup-certificate`, type mathematical-object.

# Certificate of unsatisfiability (reverse unit propagation)

A sequence of clauses ending in the empty clause, each of which yields a contradiction by unit propagation when negated and added to the clauses before it; a compact, easily checked proof of UNSAT.

- **Record**: `rup-certificate` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/rup-certificate.toml))
- **Type**: mathematical-object
- **Aliases**: RUP proof, clausal proof, reverse unit propagation

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 70 (draft pagination); observed): (C1, ..., Ct) is a certificate of unsatisfiability for F if Ct is empty and F AND C1 AND ... AND C(i-1) AND ~Ci |-1 eps for 1 \<= i \<= t (eq. (119)), where G |-1 eps means unit propagation on G reaches a contradiction and ~Ci, for Ci = a1 OR ... OR ak, is the set of unit clauses ~a1, ..., ~ak.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.70
- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 70 (draft pagination); observed): Checking involves no choices, only forcing, so a simple checker can be trusted even when the solver that produced the certificate is not; this replaces the huge dag of an explicit resolution refutation.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.70

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 70 (draft pagination); observed): A certificate proves unsatisfiability: by (119) each Ci holds whenever F, C1, ..., C(i-1) hold, hence finally the empty clause would hold.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.70
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 71 (draft pagination); observed): Whenever a family of clauses has a certificate of unsatisfiability, a variant of Algorithm C finds one that is not much longer (exercise 386).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.71

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 71 (draft pagination); observed): Certificates are usually longer than needed: about 53,000 learned clauses for waerden(3,10;97) of which fewer than 50,000 were used later, and about 135,000 for fsnark(99) of which fewer than 47,000 were used; exercise 284 shortens a certificate while checking it.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.71

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 70 (draft pagination); observed): For Rivest's clauses R of (6), (12, 1, 2, eps) is a certificate; each step is checked by a short chain of forced literals.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.70

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 71 (draft pagination); observed): Naive checking can cost more than solving: the waerden(3,10;97) certificate took 272 megamems to find and 2.2 gigamems to check by straightforward unit propagation, worse on larger problems because every clause stays watched. Remedy: annotate the certificate with deletion hints when the solver purges clauses.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.71

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/), p. 71 (draft pagination); observed): The checking procedure is called reverse unit propagation (A. Van Gelder, ISAIM 2008); annotated formats extended to extended resolution and generalised autarkies are due to N. Wetzler, M. J. H. Heule and W. A. Hunt, Jr., LNCS 8561 (2014), 422-429.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz) p.71

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/unit-propagation/) | (observed) | pf6a p.70 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| → specialises | [Resolution refutation (proof of unsatisfiability by resolution)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/resolution-refutation/) | (provisional) | judgement: a RUP certificate abbreviates a resolution refutation (each step is derivable by resolution, pf6a pp.70-71) |
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/satisfiability-problem/) | (observed) | pf6a p.69 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |
| ← proved by | [Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-2-2-2g/) | (observed) | pf6a p.70 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`03F20`](https://zbmath.org/classification/?q=cc%3A03F20) Complexity of proofs | related | (observed) | code and label 'Complexity of proofs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p71, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p71, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10003752.10003777.10003785` | related | (observed) | concept 'Theory of computation → Computational complexity and cryptography → Proof complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p71, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1307834`](https://www.wikidata.org/wiki/Q1307834) | related | (observed) | Wikidata item 'Unit propagation' (procedure of automated theorem proving), enwiki sitelink en:Unit_propagation, fetched from Special:EntityData rev 1752527097 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: reverse unit propagation; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Unit propagation' (procedure of automated theorem proving), enwiki sitelink Unit propagation, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Unit_propagation`](https://en.wikipedia.org/wiki/Unit_propagation) | related | (observed) | enwiki sitelink of Wikidata Q1307834 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: reverse unit propagation; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Unit propagation' is an article, not a redirect, with wikibase_item=Q1307834 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
