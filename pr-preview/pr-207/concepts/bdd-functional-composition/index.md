# Functional composition of BDDs (COMPOSE)

> Computing f(g1, ..., gn) from BDDs for f and the gj by recursing on f's top variable and combining the two results with MUX(gv, rl, rh); the general substitution operation, potentially expensive because intermediate results range over all variables.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bdd-functional-composition/

Concept `bdd-functional-composition`, type technique.

# Functional composition of BDDs (COMPOSE)

Computing f(g1, ..., gn) from BDDs for f and the gj by recursing on f's top variable and combining the two results with MUX(gv, rl, rh); the general substitution operation, potentially expensive because intermediate results range over all variables.

- **Record**: `bdd-functional-composition` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bdd-functional-composition.toml))
- **Type**: technique
- **Aliases**: COMPOSE, substitution, vector composition

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/), p. 30 (draft pagination); observed): If f is constant return it; else f = (xv ? fl : fh); if v \> m (all gj = xj for j \> m) return f; else consult the cache, compute rl = COMPOSE(fl, g...), rh = COMPOSE(fh, g...), set r = MUX(gv, rl, rh) via (62), store and return (eq. (72)).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz) p.30
- **construction** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/), p. 31 (draft pagination); observed): Memo keys store f\[G\] = r, where G is an identification number for the argument sequence (g1..gn), renewed when the sequence changes (exercise 102 gives an alternative).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz) p.31

### Cost and measurements

- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/), p. 44 (draft pagination); observed): With the improved state ordering (110), B(COLOR) = 22,037 instead of 25,579; sifting reduces it to 16,098.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz) p.44

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/), p. 31 (draft pagination); observed): 4-colouring the USA graph with two bits (a, b) per state: COLOR = IND(a AND b) AND IND(a AND NOT b) AND IND(NOT a AND b) AND IND(NOT a AND NOT b), each IND applied by composition (854 nodes, about 70 kilomems each) (eq. (73), complements read on the page image); B(COLOR) = 25,579 on 98 variables; Algorithm C gives 25,623,183,458,304 colourings (about 1.1 trillion up to the 4! colour permutations), total under 3.5 megamems in 2.2 MB.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz) p.31

### Limitations

- **limitation** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/), p. 30 (draft pagination); observed): Unlike the binary recursions, rl and rh can involve every variable, so the running time can be huge; many practical cases (such as a(x XOR y) in (69)) are cheap.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz) p.30

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Ternary BDD operations (MUX, ANDAND)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/bdd-ternary-operations/) | (observed) | pf1b p.30 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz)) |
| → requires | [Memo cache (computed table) for BDD operations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/memo-cache/) | (observed) | pf1b p.31 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10010147.10010148.10010149.10010160` | related | (observed) | concept 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q244761`](https://www.wikidata.org/wiki/Q244761) | broader external class | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Function composition' is about Q244761 ('function composition') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'function composition' (operation which takes two mathematical functions and makes one function of these), enwiki sitelink Function composition, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Function_composition`](https://en.wikipedia.org/wiki/Function_composition) | broader external class | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Function composition' is an article, not a redirect, with wikibase_item=Q244761 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
