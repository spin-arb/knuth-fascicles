# Near-unanimity (NU) operation and its weakenings

> A k-ary operation (k > 2) returning x whenever all but one argument equal x; weak versions (WNU, lax WNU) only require the k one-off values to agree. NU polymorphisms give decomposable relations with small stubs (Lemma 7.2.2.3N, Algorithm 7.2.2.3N); LWNU polymorphisms are the tractability criterion 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/near-unanimity-operation/

Concept `near-unanimity-operation`, type mathematical-object.

# Near-unanimity (NU) operation and its weakenings

A k-ary operation (k > 2) returning x whenever all but one argument equal x; weak versions (WNU, lax WNU) only require the k one-off values to agree. NU polymorphisms give decomposable relations with small stubs (Lemma 7.2.2.3N, Algorithm 7.2.2.3N); LWNU polymorphisms are the tractability criterion of Theorem 7.2.2.3D.

- **Record**: `near-unanimity-operation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/near-unanimity-operation.toml))
- **Type**: mathematical-object
- **Aliases**: NU operation, near unanimity polymorphism, majority operation, weak near-unanimity (WNU), lax weak near-unanimity (LWNU), Taylor term, Maroti pair, idempotent operation, core

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 97 (draft pagination); observed): f is idempotent if f(x,...,x) = x; near unanimity (NU) if k \> 2 and f(y,x,..,x) = f(x,y,x,..,x) = ... = f(x,..,x,y) = x; weak NU (WNU) if idempotent and those k values merely agree; lax WNU (LWNU) if they agree without idempotence. For k = 2, WNU and LWNU reduce to commutativity. Ternary NU operations are the majority operations.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.97
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 98 (draft pagination); observed): A lax Taylor term is a k-ary polymorphism satisfying k identities f(u_i1..u_ik) = f(v_i1..v_ik) over {x,y} with u_ii != v_ii; Taylor's classic notion adds idempotence. A lax Maroti pair is p, q ternary with p(x,y,x) = q(x,y,x), p(x,y,y) = q(x,x,y) = q(y,x,x).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.98
- **definition** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 106 (draft pagination); observed): Gamma is a core if every unary polymorphism is a permutation; a tractable core has a WNU polymorphism (exercise 443), which survives fixing a variable. Y = {001,010,100,222} is tractable but not a core (the constant 2 is a polymorphism).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.106

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 100 (draft pagination); observed): A relation with a k-ary NU polymorphism is decomposable: it is the intersection of its (k-1)-wise projections; conversely a decomposable relational clone of that kind has a k-ary NU polymorphism (Baker and Pixley 1975; Jeavons, Cohen and Cooper 1998).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.100

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/), p. 103 (draft pagination); observed): 412922 of the 2^27 ternary relations on {0,1,2} have a ternary NU polymorphism, but only 2756 have a Maltsev one (exercise 464).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz) p.103; read only

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf7a/7.2.2.3/) |
| defined | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [Polymorphism of a relation (or of a CSP)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/csp-polymorphism/) | (observed) | pf7a p.97 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| → generalises | [Median algebras and the median operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/median-algebra/) | (provisional) | judgement: the median <xyz> is a ternary NU (majority) operation; pf7a p.103 contrasts NU's 'majority' with Maltsev's 'minority' |
| ← required by | [Algorithm 7.2.2.3N (near unanimity CSP solver)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-2-3n/) | (observed) | pf7a p.102 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/lemma-7-2-2-3n/) | (observed) | pf7a p.99 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |
| ← required by | [Theorem 7.2.2.3D (the CSP dichotomy theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/theorem-7-2-2-3d/) | (observed) | pf7a p.97 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`08B05`](https://zbmath.org/classification/?q=cc%3A08B05) Equational logic, Mal'tsev conditions | broader external class | (observed) | code and label 'Equational logic, Mal'tsev conditions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.97-98: near-unanimity, Taylor and Maroti identities as Mal'tsev-type conditions; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Equational logic, Mal'tsev conditions' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.97-98: NU, WNU and lax WNU operators are defined by identities (182), (183), alongside lax Taylor terms and lax Maroti pairs (p.98): Mal'tsev-type conditions; match judged agree (match strength remains a classification judgement) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`08A70`](https://zbmath.org/classification/?q=cc%3A08A70) Applications of universal algebra in computer science | related | (observed) | code and label 'Applications of universal algebra in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.97: polymorphism conditions for CSP tractability; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Applications of universal algebra in computer science' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) p.97: LWNU polymorphisms are the tractability criterion of Theorem D; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q1053304`](https://www.wikidata.org/wiki/Q1053304) | related | (provisional) | Wikidata item 'majority function' (boolean function), enwiki sitelink en:Majority_function, fetched from Special:EntityData rev 2574347421 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the record's alias; the ternary NU operation generalises the Boolean majority function |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Majority_function`](https://en.wikipedia.org/wiki/Majority_function) | related | (provisional) | enwiki sitelink of Wikidata Q1053304 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the record's alias; the ternary NU operation generalises the Boolean majority function |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q6806108`](https://www.wikidata.org/wiki/Q6806108) | related | (provisional) | Wikidata item 'median algebra' (algebraic triple product generalising the algebraic properties of the majority function), enwiki sitelink en:Median_algebra, fetched from Special:EntityData rev 2573647136 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the median is the ternary NU (majority) operation of a median algebra |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | [`en:Median_algebra`](https://en.wikipedia.org/wiki/Median_algebra) | related | (provisional) | enwiki sitelink of Wikidata Q6806108 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the median is the ternary NU (majority) operation of a median algebra |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
