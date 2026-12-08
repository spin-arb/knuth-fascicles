# Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)

> When Algorithm C reports unsatisfiability, the sequence of clauses it learned is a certificate checkable by unit propagation alone.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/theorem-7-2-2-2g/

Concept `theorem-7-2-2-2g`, type theorem.

# Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)

When Algorithm C reports unsatisfiability, the sequence of clauses it learned is a certificate checkable by unit propagation alone.

- **Record**: `theorem-7-2-2-2g` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-2g.toml))
- **Type**: theorem
- **Aliases**: Theorem G (7.2.2.2)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **assumption** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 71 (draft pagination); observed): The proof only shows that some unit-propagation path to the empty clause exists for each learned clause; it need not retrace the solver's own reasoning.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.71

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 70 (draft pagination); observed): If Algorithm C terminates unsuccessfully, the sequence (C1, C2, ..., Ct) of clauses it learned is a certificate of unsatisfiability in the sense of (119).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.70
- **proof** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 70 (draft pagination); observed): Each learned clause C' = ~l' OR ~b1 OR ... OR ~br arises by repeated resolution C' = (...((C \<\> R_l1) \<\> R_l2) ...) \<\> R_ls (120) of the conflict clause C = A0 with reasons R_li = li OR Ai, where all literals of A0 ... As are false, each ~li lies in A0 u ... u A(i-1), and A0 u ... u As = {~l', ~l1, ..., ~ls, ~b1, ..., ~br} (121). Adding the units l', b1, ..., br to the known clauses forces ls through R_ls, then l(s-1), and so on back to a falsified C: unit propagation reaches a contradiction.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.70

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/), p. 70 (draft pagination); observed): E. Goldberg and Y. Novikov, Proc. DATE 6,1 (2003), 886-891, observed that CDCL solvers produce such certificates as a byproduct.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz) p.70

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf6a/7.2.2.2/) |
| defined | `v4f6:7.2.2.2:thm-G` (no unit record yet) |
| defined | `v4b:7.2.2.2:thm-G` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/7.2.2.2/) |
| defines (unit record) | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.2.2.2C (Satisfiability by CDCL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-2c/) | (observed) | pf6a p.70 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → proves | [Certificate of unsatisfiability (reverse unit propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/rup-certificate/) | (observed) | pf6a p.70 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |
| → requires | [Unit propagation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/unit-propagation/) | (observed) | pf6a p.70 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | related | (observed) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p70, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`03F20`](https://zbmath.org/classification/?q=cc%3A03F20) Complexity of proofs | related | (observed) | code and label 'Complexity of proofs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p70, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/acm-ccs-2012/) | `10003752.10003777.10003785` | related | (observed) | concept 'Theory of computation → Computational complexity and cryptography → Proof complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p70, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q1307834`](https://www.wikidata.org/wiki/Q1307834) | related | (observed) | Wikidata item 'Unit propagation' (procedure of automated theorem proving), enwiki sitelink en:Unit_propagation, fetched from Special:EntityData rev 1752527097 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the certificate is checkable by unit propagation; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Unit propagation' (procedure of automated theorem proving), enwiki sitelink Unit propagation, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Unit_propagation`](https://en.wikipedia.org/wiki/Unit_propagation) | related | (observed) | enwiki sitelink of Wikidata Q1307834 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the certificate is checkable by unit propagation; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Unit propagation' is an article, not a redirect, with wikibase_item=Q1307834 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
