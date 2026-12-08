# Tseytin encoding of a Boolean chain

> Turn each step t <- u op v of a Boolean chain into a few clauses that force t to equal u op v, so any circuit becomes an equisatisfiable CNF of linear size without multiplying out.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/tseytin-encoding/

Concept `tseytin-encoding`, type technique.

# Tseytin encoding of a Boolean chain

Turn each step t <- u op v of a Boolean chain into a few clauses that force t to equal u op v, so any circuit becomes an equisatisfiable CNF of linear size without multiplying out.

- **Record**: `tseytin-encoding` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/tseytin-encoding.toml))
- **Type**: technique
- **Aliases**: Tseytin transformation, Tseitin encoding

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 17 (draft pagination); observed): Bounded model checking uses Tseytin-style auxiliary variables y1..yq to write a transition relation T(X, X') as clauses.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.17

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 9 (draft pagination); observed): Rules (24): t \<- u AND v becomes (u v ~t)(v v ~t)(~u v ~v v t); t \<- u OR v becomes (~u v t)(~v v t)(u v v v ~t); t \<- u XOR v becomes the four clauses excluding the four wrong values of (u, v, t).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.9

### Cost and measurements

- **cost** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 9 (draft pagination); observed): m-bit by n-bit factorization this way needs fewer than 6mn variables and fewer than 20mn clauses, each of length at most 3.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.9

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 9 (draft pagination); observed): The 15-step chain (23) for 2-bit by 3-bit multiplication (ten ANDs, four XORs, one OR) expands to 49 clauses; five unit clauses fix z.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.9

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 9 (draft pagination); observed): Named after Gregory Tseytin (1966); M. Davis and H. Putnam (1958) already observed that systems of formulas can be put into conjunctive normal form piece by piece.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-chain/) | (observed) | pf6a p.9 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → applied-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/satisfiability-problem/) | (observed) | pf6a p.9 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → requires | [Disjunctive and conjunctive normal forms](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/boolean-normal-forms/) | (provisional) | judgement: the output is a conjunctive normal form (pf6a p.9 epigraph and text) |
| ← required by | [Bounded model checking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bounded-model-checking/) | (observed) | pf6a p.17 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Factoring as SAT (factor_fifo, factor_lifo, factor_rand)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/factoring-clauses/) | (observed) | pf6a p.9 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| ← required by | [Single-stuck-at fault testing by SAT (ATPG)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/stuck-at-fault-testing/) | (observed) | pf6a p.13: F is the 49 clauses of (23) ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (provisional) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`94C11`](https://zbmath.org/classification/?q=cc%3A94C11) Switching theory, applications of Boolean algebras to circuits and networks | related | (provisional) | code and label 'Switching theory, applications of Boolean algebras to circuits and networks' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q2315059`](https://www.wikidata.org/wiki/Q2315059) | exact match | (provisional) | Wikidata item 'Tseytin transformation' (enwiki sitelink by title) read through the Wikidata Query Service 2026-12-08 ([`research/inventory/pf6a-sat-applications/data/wqs-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf6a-sat-applications/data/wqs-20261208.json)); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
