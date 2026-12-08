# Ternary BDD operations (MUX, ANDAND)

> Three-operand recursions on a BDD base, splitting all operands on v = min(fv, gv, hv): the multiplexer (f ? g : h) and the three-way AND, with three-pointer memos; cost O(B(f)B(g)B(h)).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/bdd-ternary-operations/

Concept `bdd-ternary-operations`, type technique.

# Ternary BDD operations (MUX, ANDAND)

Three-operand recursions on a BDD base, splitting all operands on v = min(fv, gv, hv): the multiplexer (f ? g : h) and the three-way AND, with three-pointer memos; cost O(B(f)B(g)B(h)).

- **Record**: `bdd-ternary-operations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bdd-ternary-operations.toml))
- **Type**: technique
- **Aliases**: MUX(f, g, h), ITE, if-then-else, ANDAND(f, g, h)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/7.1.4/), p. 27 (draft pagination); observed): ANDAND(f, g, h): sort pointers so f \<= g \<= h; return 0 if f = 0; AND(g, h) if f = 1 or f = g; AND(f, g) if g = h; otherwise split all three.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1b-ps-gz) p.27

### Results

- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/7.1.4/), p. 27 (draft pagination); observed): With v = min(fv, gv, hv): \<fgh\> = (xv ? \<fl gl hl\> : \<fh gh hh\>) (eq. (60)) and (f ? g : h) = (xv ? (fl ? gl : hl) : (fh ? gh : hh)) (eq. (61)); MUX is the recursion (62) with memo cache and Algorithm U.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1b-ps-gz) p.27

### Cost and measurements

- **cost** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/7.1.4/), p. 27 (draft pagination); observed): O(B(f)B(g)B(h)) time; memo keys include an operation code and three pointers.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1b-ps-gz) p.27
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/7.1.4/), p. 28 (draft pagination); observed): For f = mu5 on odd variables, g = mu5 on even variables, h = G64: AND(f, AND(g, h)) costs 7.0 megamems, AND(g, AND(h, f)) 7.1, AND(h, AND(f, g)) 30.0, ANDAND 7.5; the order of binary operations matters, and sometimes the ternary routine wins (exercise 88).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1b-ps-gz) p.28

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Top-down BDD synthesis with memoization (AND(f, g) and its kin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/bdd-synthesis-recursion/) | (observed) | pf1b p.27 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1b-ps-gz)) |
| → requires | [Memo cache (computed table) for BDD operations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/memo-cache/) | (observed) | pf1b p.27 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Functional composition of BDDs (COMPOSE)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/concepts/bdd-functional-composition/) | (observed) | pf1b p.30 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (observed) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/acm-ccs-2012/) | `10010147.10010148.10010149.10010160` | related | (observed) | concept 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikidata/) | [`Q2277040`](https://www.wikidata.org/wiki/Q2277040) | related | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Boole's expansion theorem' is about Q2277040 ('Shannon's expansion') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Shannon's expansion' (theorem in Boolean algebra), enwiki sitelink Boole's expansion theorem, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-182/classifications/wikipedia/) | [`en:Boole's_expansion_theorem`](https://en.wikipedia.org/wiki/Boole's_expansion_theorem) | related | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Boole's expansion theorem' is an article, not a redirect, with wikibase_item=Q2277040 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
