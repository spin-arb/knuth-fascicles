# Resolution refutation (proof of unsatisfiability by resolution)

> A dag, tree or chain of resolution steps deriving the empty clause from the axioms; its size and width measure the inherent difficulty of unsatisfiable clause sets.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/resolution-refutation/

Concept `resolution-refutation`, type mathematical-object.

# Resolution refutation (proof of unsatisfiability by resolution)

A dag, tree or chain of resolution steps deriving the empty clause from the axioms; its size and width measure the inherent difficulty of unsatisfiable clause sets.

- **Record**: `resolution-refutation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/resolution-refutation.toml))
- **Type**: mathematical-object
- **Aliases**: refutation chain, refutation tree, resolution proof, extended resolution

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 54 (draft pagination); observed): A proof by resolution is a dag whose sources are labelled with axioms and whose other vertices have in-degree 2 and are labelled with the resolvent of their two predecessors; a sink labelled A makes it a proof of A, and a resolution refutation when A is the empty clause.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.54
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 55 (draft pagination); observed): Expanding the dag by replicating vertices of out-degree \> 1 gives a refutation tree; it is regular if no root-to-leaf path resolves on the same variable twice (Fig. 48 refutes Rivest's clauses (6)).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.55
- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 57 (draft pagination); observed): Resolution chain (104): axioms C1...Cm followed by C(m+1)...C(m+r), each Ci = Cj(i) \<\> Ck(i) with j(i), k(i) \< i; a refutation chain if C(m+r) is empty. Width w(alpha) is the length of the longest clause; w(alpha0 |- eps) is the least width and ||alpha0 |- eps|| the least length r of a refutation chain for alpha0.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.57

### How it works

- **method** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 55 (draft pagination); observed): Prover-Delayer game (Impagliazzo and Pudlak, SODA 11 (2000), 128-136): the Prover names a variable; the Delayer answers 0, 1 or '\*' (Prover's choice, Delayer scores a point); the game ends when a clause is falsified. A Delayer strategy guaranteeing m points forces at least 2^m leaves in every refutation tree (exercise 226), so at least 2^m - 1 resolutions and Omega(2^m) work for any backtrack-based solver.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.55
- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 60 (draft pagination); observed): Extended resolution (Tseytin): adjoin a fresh variable z with clauses (x OR z), (y OR z), (~x OR ~y OR ~z), i.e. z = NAND(x,y); satisfiability is unchanged. It refutes the pigeonhole clauses in O(m^4) steps (exercise 237), but seems not to help on random 3SAT.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.60

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 55 (draft pagination); observed): Backtracking = treelike resolution: the backtrack tree of Algorithm D on unsatisfiable clauses corresponds to a regular refutation tree unless D makes an unnecessary branch (trying both values of x without using their consequences); conversely each regular refutation tree is a possible run of a backtracking solver. Key fact: the empty clause is derivable from F|~x iff x is derivable from F without resolving on x (exercise 224).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.55
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 57 (draft pagination); observed): Haken (Theor. Comp. Sci. 39 (1985), 297-308): the pigeonhole clauses (106) (each pigeon 0..m in some hole 1..m) and (107) (no two pigeons share a hole) have no refutation chain of polynomial size, the first clause family shown intractable for general resolution.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.57
- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 59 (draft pagination); observed): Chvatal and Szemeredi (JACM 35 (1988), 759-768): almost all random 3SAT instances with n variables and floor(alpha n) clauses, alpha fixed, need refutation width linear in n, hence exponential length (exercise 243).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.59

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 57 (draft pagination); observed): Two refutation chains of Rivest's eight clauses (6): one read off Fig. 48, and chain (105), three steps longer but using only very short clauses after its first few resolvents; short clauses are what short chains need.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.57

### Limitations

- **limitation** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 55 (draft pagination); observed): Hence clause sets without short refutation trees force long runs of Algorithm D, and of Algorithm L despite its lookahead.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.55

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/), p. 59 (draft pagination); observed): G. Tseytin gave the first nontrivial lower bounds on resolution proof length (graph-based axioms, exercise 245) in 1966 lectures, published 1968 (English translation by A. O. Slisenko, 1970).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz) p.59

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f6/7.2.2.2/) |
| defined | v4b [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4b/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Resolution (inference rule on clauses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/resolution-rule/) | (observed) | pf6a p.54 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz)) |
| → analyses | [Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/algorithm-7-2-2-2d/) | (observed) | pf6a p.55 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz)) |
| → analyses | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/satisfiability-problem/) | (observed) | pf6a pp.55-59 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Lemma 7.2.2.2B (Ben-Sasson-Wigderson: wide refutations imply long ones)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/lemma-7-2-2-2b/) | (observed) | pf6a p.58 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz)) |
| ← specialised by | [Certificate of unsatisfiability (reverse unit propagation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/rup-certificate/) | (provisional) | judgement: a RUP certificate abbreviates a resolution refutation (each step is derivable by resolution, pf6a pp.70-71) |
| ← analysed by | [Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/theorem-7-2-2-2b/) | (observed) | pf6a p.59 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.2R (refutation trees for 'no maximal element' need 2^(m-1) - 1 steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/theorem-7-2-2-2r/) | (observed) | pf6a p.56 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f6.textxt:81`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f6-textxt-81) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f6/) | p. 154, in exercise 245 | exercise | Three fixes in exercise 245: the pictured graphs G' and G'' are swapped in part (a), part (c) adds the condition that the axioms of V' imply C, and part (d)'s bound s/n+8 becomes s/m+8. | (observed) |
| [`err4f6.textxt:142`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f6-textxt-142) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f6/) | p. 228, last line of answer 231 | math | On the last line of answer 231 the resolution step G_mm with I_mm becomes G_mm with I_m. | (observed) |
| [`err4f6.textxt:143`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f6-textxt-143) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f6/) | p. 229, replacement for first two lines of answer 233 | answer | Replaces the first two lines of answer 233 with a corrected sequence of resolution steps C9 through C18 and onward. | (observed) |
| [`err4f6.textxt:145`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f6-textxt-145) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f6/) | p. 229, in answer 237 | math | Corrects the counts in answer 237 (pigeonhole reduction): m+1 pigeons into m holes, 6m(m-1) new clauses and 2m(m-1) new variables, reducing m+1 to m. | (observed) |
| [`err4f6.textxt:146`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f6-textxt-146) | [v4f6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f6/) | p. 231, in answer 245 | answer | Fixes answer 245: conditioning on the negated edge variable deletes the edge, conditioning on the variable also complements, and a conditioned set's literals b, e change polarity. | (observed) |
| [`err4f7.textxt:333`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f7-textxt-333) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f7/) | p. 285, more for that new section | answer | Adds a supplementary answer for exercise 231 (solution by S. Li): a linear refutation using the multivalued encoding of 3-colouring. | (provisional) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`03F20`](https://zbmath.org/classification/?q=cc%3A03F20) Complexity of proofs | broader external class | (observed) | code and label 'Complexity of proofs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p54, match agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`68V15`](https://zbmath.org/classification/?q=cc%3A68V15) Theorem proving (automated and interactive theorem provers, deduction, resolution, etc.) | related | (observed) | code and label 'Theorem proving (automated and interactive theorem provers, deduction, resolution, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p54, match agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/acm-ccs-2012/) | `10003752.10003777.10003785` | broader external class | (observed) | concept 'Theory of computation → Computational complexity and cryptography → Proof complexity' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading (crosswalk pf6a-msc-ccs-second-reading): code and scope re-read in the pinned file, concept read on pf6a:p54, match agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q1051925`](https://www.wikidata.org/wiki/Q1051925) | related | (observed) | Wikidata item 'resolution' (in logic, rule of inference), enwiki sitelink en:Resolution_(logic), fetched from Special:EntityData rev 2463938210 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: a refutation built from resolution steps (the item); second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'resolution' (in logic, rule of inference), enwiki sitelink Resolution (logic), not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | [`en:Resolution_(logic)`](https://en.wikipedia.org/wiki/Resolution_(logic)) | related | (observed) | enwiki sitelink of Wikidata Q1051925 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: a refutation built from resolution steps (the item); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Resolution (logic)' is an article, not a redirect, with wikibase_item=Q1051925 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
