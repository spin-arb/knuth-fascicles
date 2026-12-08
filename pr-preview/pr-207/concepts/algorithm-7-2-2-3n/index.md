# Algorithm 7.2.2.3N (near unanimity CSP solver)

> An online, polynomial-time 'thought experiment' that solves any CSP whose constraints all have a given k-ary NU polymorphism by maintaining a compact stub of the set of all solutions so far, adding constraints one at a time.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/algorithm-7-2-2-3n/

Concept `algorithm-7-2-2-3n`, type algorithm.

# Algorithm 7.2.2.3N (near unanimity CSP solver)

An online, polynomial-time 'thought experiment' that solves any CSP whose constraints all have a given k-ary NU polymorphism by maintaining a compact stub of the set of all solutions so far, adding constraints one at a time.

- **Record**: `algorithm-7-2-2-3n` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-3n.toml))
- **Type**: algorithm
- **Aliases**: Algorithm N (Section 7.2.2.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 102 (draft pagination); observed): Input: a k-ary NU operation f on D = {0..d-1}, n \> k \>= 3 variables, and a stream of constraints each of arity r \< k preserved by f (larger ones decompose by Lemma N). Output: a solution, or unsuccessful termination when the constraints so far are unsatisfiable.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.102

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 102 (draft pagination); observed): N1 starts from a compact stub of D^n (all tuples with arbitrary values on k-1 chosen coordinates and 0 elsewhere). For each new constraint R on coordinates beta, it rebuilds the stub S from the old stub S_0: for every (k-1)-subset alpha, it closes the projection of S_0 onto alpha joined with beta under f (a dictionary of l-tuples, l \<= 2k-2), and for each tuple whose beta-part satisfies R contributes a witnessing tuple of \<S_0\> (steps N3-N5); S empty means unsatisfiable (N4).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.102; step N5 detail p.103
- **invariant** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 102 (draft pagination); observed): S is a compact stub of T = \<S_0\> ∩ R(j_1..j_r), the set of tuples meeting all constraints so far; contributing a tuple adds it only if it brings a new (k-1)-wise projection.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.102

### Cost and measurements

- **cost** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 103 (draft pagination); observed): Polynomial for fixed k: step N5 takes time bounded independently of n and runs O(n^(k-1)) times per constraint; the closure applies (144) m^k times where m \<= d^l.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.103

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/), p. 99 (draft pagination); observed): Knuth presents it as a thought experiment showing why exponential time is avoidable, not for practical use.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz) p.99

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:alg-N` (no unit record yet) |
| defined | `v4f7:7.2.2.3:alg-N` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Constraint satisfaction problem (CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/constraint-satisfaction-problem/) | (observed) | pf7a p.102: f-invariant CSPs ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |
| → requires | [Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7-2-2-3n/) | (observed) | pf7a pp.99-102 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |
| → requires | [Near-unanimity (NU) operation and its weakenings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/near-unanimity-operation/) | (observed) | pf7a p.102 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |
| ← approached by | [Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/lemma-7-2-2-3n/) | (observed) | pf7a pp.101-102 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | broader external class | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.99-103: a polynomial-time algorithm for NU-closed CSPs; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Analysis of algorithms and problem complexity' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.99, 102-103: Algorithm N solves any CSP preserved by a k-ary NU polymorphism and, for fixed k, runs in polynomial time (p.99; step N5 performed O(n^(k-1)) times per constraint, p.103): an algorithm with its complexity analysis; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz)) p.102: a CSP solver; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.102: an online solver taking f-invariant constraints one at a time and maintaining a compact stub of all solutions: a constraint-solving method; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1128326`](https://www.wikidata.org/wiki/Q1128326) | related | (provisional) | Wikidata item 'constraint satisfaction problem' (mathematical problems defined as a set of objects whose state must satisfy a number of constraints or limitations), enwiki sitelink en:Constraint_satisfaction_problem, fetched from Special:EntityData rev 2552335332 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the algorithm solves NU-closed CSPs; the item is the problem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Constraint_satisfaction_problem`](https://en.wikipedia.org/wiki/Constraint_satisfaction_problem) | related | (provisional) | enwiki sitelink of Wikidata Q1128326 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the algorithm solves NU-closed CSPs; the item is the problem |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
