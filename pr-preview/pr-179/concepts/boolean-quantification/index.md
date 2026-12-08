# Boolean quantifiers and the Boolean difference on BDDs

> Existential and universal quantification of a variable (f0 OR f1, f0 AND f1), the Boolean difference f0 XOR f1 and the yes/no quantifiers, computed on BDDs; multiple existential quantification is Rudell's binary operation f E g with g a conjunction of the quantified variables, which yields Boolean m

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/boolean-quantification/

Concept `boolean-quantification`, type technique.

# Boolean quantifiers and the Boolean difference on BDDs

Existential and universal quantification of a variable (f0 OR f1, f0 AND f1), the Boolean difference f0 XOR f1 and the yes/no quantifiers, computed on BDDs; multiple existential quantification is Rudell's binary operation f E g with g a conjunction of the quantified variables, which yields Boolean matrix products and queries on implicit graphs.

- **Record**: `boolean-quantification` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/boolean-quantification.toml))
- **Type**: technique
- **Aliases**: existential quantification, universal quantification, Boolean difference, yes/no quantifiers, EXISTS(f, g), relational product

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/7.1.4/), p. 28 (draft pagination); observed): For fc = f(x1..x(j-1), c, x(j+1)..xn): EXISTS xj f = f0 OR f1, FORALL xj f = f0 AND f1 (eq. (63)); several quantifiers OR or AND all 2^m restrictions.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz) p.28
- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/7.1.4/), p. 29 (draft pagination); observed): Boolean difference: f0 XOR f1, true exactly where f depends on xj; yes/no quantifiers: (NOT f0) AND f1 and f0 AND (NOT f1) (eq. (66), operators read on the page image). If f = (xj g + h) mod 2 with g, h multilinear in the other variables, the difference is g mod 2, a derivative over GF(2). f is monotone iff the OR over j of f0 AND NOT f1 is 0 (exercise 105 is faster).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz) p.29

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/7.1.4/), p. 28 (draft pagination); observed): Rudell: for g = x(j1) AND ... AND x(jm), compute f E g recursively: if v != fv recurse on (f, gh); otherwise use the memo cache, recurse on (fl, gh) and (fh, gh), then make UNIQUE(v, rl, rh) when v != gv, or OR(rl, rh) when xv is quantified (eq. (65)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz) p.28
- **construction** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/7.1.4/), p. 28 (draft pagination); observed): Boolean matrix product: if f(i, j) and g(j, k) are the entries of 2^l x 2^m and 2^m x 2^n Boolean matrices, h(i, k) = EXISTS j1..jm (f(i, j) AND g(j, k)) is the product matrix (eq. (64)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz) p.28

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/7.1.4/), p. 28 (draft pagination); observed): Highly variable: up to order B(f)^(2^m) when the quantified variables are near the root (only O(B(f)^2) for m = 1), but O(B(f)) when they are near the sinks (exercise 97).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz) p.28
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/7.1.4/), p. 30 (draft pagination); observed): For the USA graph: B(a) = 286, B(ADJ) = 7260 on 98 variables, B(EXISTS y ADJ) = 842, B(ISO) = 77, exactly three isolated kernels, about 4 megamems and 1.6 MB in all.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz) p.30

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/7.1.4/), p. 29 (draft pagination); observed): Kernel graph: IND(x) = NOT OR over edges (xu AND xv), KER(x) = IND(x) AND AND over v (xv OR OR over neighbours u of xu) (eq. (67)); a(x) = \[nu(x) = 2\] AND NOT IND(x); ADJ(x, y) = a(x XOR y) AND KER(x) AND KER(y) (eqs. (68)-(69)); isolated kernels ISO(x) = KER(x) AND NOT EXISTS y ADJ(x, y) (eq. (70)). Interleaving x and y keeps B(a(x XOR y)) \<= 3B(a). Knuth's errata for the printed Fascicle 1 drop a(x): ADJ(x, y) = \[nu(x XOR y) = 2\] AND KER(x) AND KER(y), with f(x XOR y) at most 3 times B(f) in zipper order.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz) p.29; sources/knuth/errata/err4f1.textxt line 390 (page 4f1.99)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Top-down BDD synthesis with memoization (AND(f, g) and its kin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/bdd-synthesis-recursion/) | (observed) | pf1b p.28 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz)) |
| → requires | [Memo cache (computed table) for BDD operations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/memo-cache/) | (observed) | pf1b p.28 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:36`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/errata/#err4f1-textxt-36) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4f1/) | p. 99, beginning at line 21 | new-text | Supplants the old text from (67) to the top of page 100 by simpler copy: defines IND and KER, the adjacency of kernels through a count of changed entries, isolated kernels via quantification, and sizes for the 49-state map example. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`03B05`](https://zbmath.org/classification/?q=cc%3A03B05) Classical propositional logic | related | (observed) | code and label 'Classical propositional logic' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/acm-ccs-2012/) | `10010147.10010148.10010149.10010160` | related | (observed) | concept 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikidata/) | [`Q893021`](https://www.wikidata.org/wiki/Q893021) | related | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Boolean differential calculus' is about Q893021 ('Boolean differential calculus') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Boolean differential calculus' (subject field of Boolean algebra discussing changes of Boolean variables and functions), enwiki sitelink Boolean differential calculus, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/wikipedia/) | [`en:Boolean_differential_calculus`](https://en.wikipedia.org/wiki/Boolean_differential_calculus) | related | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Boolean differential calculus' is an article, not a redirect, with wikibase_item=Q893021 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
