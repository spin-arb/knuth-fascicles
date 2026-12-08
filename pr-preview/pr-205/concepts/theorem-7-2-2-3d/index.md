# Theorem 7.2.2.3D (the CSP dichotomy theorem)

> For a finite set of relations Gamma on a finite domain, CSPs over Gamma are solvable by a known polynomial-time algorithm if Gamma has a lax weak near-unanimity (LWNU) polymorphism, and NP-complete otherwise.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-2-3d/

Concept `theorem-7-2-2-3d`, type theorem.

# Theorem 7.2.2.3D (the CSP dichotomy theorem)

For a finite set of relations Gamma on a finite domain, CSPs over Gamma are solvable by a known polynomial-time algorithm if Gamma has a lax weak near-unanimity (LWNU) polymorphism, and NP-complete otherwise.

- **Record**: `theorem-7-2-2-3d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-3d.toml))
- **Type**: theorem
- **Aliases**: Theorem D (Section 7.2.2.3), CSP dichotomy theorem, Bulatov-Zhuk dichotomy theorem, Feder-Vardi dichotomy conjecture

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 98 (draft pagination); observed): Per-variable domains are reconciled with the single-domain theory by adding the unary relations D minus {a}; this can only remove polymorphisms (exercise 441), makes every polymorphism idempotent, and turns lax WNU and lax Taylor terms into WNU and Taylor terms.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.98

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 97 (draft pagination); observed): If Gamma (finite, on a finite domain) has an LWNU polymorphism, every CSP over Gamma is decidable by a known polynomial-time algorithm; otherwise the family is NP-complete. The proof is beyond the book: hardness from universal algebra, tractability from the 2017 algorithms of Andrei A. Bulatov and of Dmitriy N. Zhuk.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.97
- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 98 (draft pagination); observed): Equivalent conditions: an LWNU polymorphism exists iff a lax Taylor term exists, iff there are ternary polymorphisms p, q with p(x,y,x) = q(x,y,x) and p(x,y,y) = q(x,x,y) = q(y,x,x) (a lax Maroti pair); tractability therefore depends only on the ternary polymorphisms (exercises 442, 447).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.98

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 98 (draft pagination); observed): G = {12,21,13,23,30} on {0..3} has 126760 ternary polymorphisms, four of them LWNU, among them f = (0 present? 0 : 3 present? 3 : median); so CSP(G) is tractable. f is near-unanimous for (x,y) = (0,1), (0,2), (0,3), (1,2), (2,1), (3,1), (3,2) only.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.98; recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)
- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 98 (draft pagination); observed): Z = {12,23,31,20,30} has k 4^(4^(k-1) - 3^(k-1)) k-ary polymorphisms but no LWNU, so CSP(Z) can be NP-complete; a gadget for the NP-complete {002,020,200} is built from Z (exercises 400, 452, 453).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.98; counts for k <= 3 and the absence of binary and ternary LWNUs recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 97 (draft pagination); observed): Ladner (1975) showed NP-intermediate problems exist if P != NP, so a dichotomy is not automatic; Schaefer (1978) proved it for {0,1} and Bulatov (JACM 2006) for {0,1,2}, where the tractable clones are known.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.97

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:thm-D` (no unit record yet) |
| defined | `v4f7:7.2.2.3:thm-D` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Near-unanimity (NU) operation and its weakenings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/near-unanimity-operation/) | (observed) | pf7a p.97 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → requires | [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/csp-polymorphism/) | (observed) | pf7a p.97 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → generalises | [Potent set of relations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/potent-relation-set/) | (provisional) | judgement: potency (no non-projection polymorphism, p.90) is an extreme case of having no LWNU polymorphism |
| → attributed-to | `person:andrei-a-bulatov` (no concept record yet) | (observed) | pf7a p.97 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → attributed-to | `person:dmitriy-n-zhuk` (no concept record yet) | (observed) | pf7a p.97 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → attributed-to | `person:thomas-j-schaefer` (no concept record yet) | (observed) | pf7a p.97: the Boolean case ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Algorithm 7.2.2.3V (visiting every solution to a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/algorithm-7-2-2-3v/) | (observed) | pf7a p.106 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | broader external class | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.96-98: P versus NP-complete dichotomy for constraint languages; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.96-97: CSPs over Gamma are solvable by a known polynomial-time algorithm if Gamma has an LWNU polymorphism, otherwise NP-complete (p.97), after Ladner's NP-intermediate problems and Schaefer's dichotomy (p.97); match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`08A70`](https://zbmath.org/classification/?q=cc%3A08A70) Applications of universal algebra in computer science | related | (observed) | code and label 'Applications of universal algebra in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.97: universal-algebraic characterisation of tractability; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Applications of universal algebra in computer science' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.97: the NP-complete half 'follows from advanced theories of universal algebra'; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | related | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) p.97: complexity classification of constraint languages; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.97: a complexity classification of constraint languages; relatedMatch, since the theorem's subject is complexity rather than constraint programming as such; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q5156628`](https://www.wikidata.org/wiki/Q5156628) | related | (provisional) | Wikidata item 'complexity of constraint satisfaction' (the computational complexity class of a given constraint satisfaction), enwiki sitelink en:Complexity_of_constraint_satisfaction, fetched from Special:EntityData rev 2343531835 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the item's article (complexity of constraint satisfaction) treats the dichotomy theorem; the item is the topic, not the theorem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Complexity_of_constraint_satisfaction`](https://en.wikipedia.org/wiki/Complexity_of_constraint_satisfaction) | related | (provisional) | enwiki sitelink of Wikidata Q5156628 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the item's article (complexity of constraint satisfaction) treats the dichotomy theorem; the item is the topic, not the theorem |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q7430892`](https://www.wikidata.org/wiki/Q7430892) | related | (provisional) | Wikidata item 'Schaefer's dichotomy theorem' (theorem about the theory of NP-completeness by Thomas J. Schaefer), enwiki sitelink en:Schaefer's_dichotomy_theorem, fetched from Special:EntityData rev 2217366491 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: Schaefer's dichotomy theorem is the record's {0,1} case (Schaefer 1978), a special case (narrowMatch is not admitted for new placements by the frozen rule) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:Schaefer's_dichotomy_theorem`](https://en.wikipedia.org/wiki/Schaefer's_dichotomy_theorem) | related | (provisional) | enwiki sitelink of Wikidata Q7430892 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: Schaefer's dichotomy theorem is the record's {0,1} case (Schaefer 1978), a special case (narrowMatch is not admitted for new placements by the frozen rule) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
