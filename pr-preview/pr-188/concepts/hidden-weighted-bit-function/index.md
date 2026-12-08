# Hidden weighted bit function h_n

> Bryant's 'navel-gazing' multiplexer h_n(x) = x_{nu x} (with x0 = 0), whose BDD is exponential under every variable ordering (Theorem B) yet only about 2^(0.2029n) under the best known one; in the standard order B(h_n) grows like the plastic constant to the n.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/hidden-weighted-bit-function/

Concept `hidden-weighted-bit-function`, type mathematical-object.

# Hidden weighted bit function h_n

Bryant's 'navel-gazing' multiplexer h_n(x) = x_{nu x} (with x0 = 0), whose BDD is exponential under every variable ordering (Theorem B) yet only about 2^(0.2029n) under the best known one; in the standard order B(h_n) grows like the plastic constant to the n.

- **Record**: `hidden-weighted-bit-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/hidden-weighted-bit-function.toml))
- **Type**: mathematical-object
- **Aliases**: HWB, h_n, hidden weighted bit

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/7.1.4/), p. 33 (draft pagination); observed): h_n(x1..xn) = x_{x1+...+xn} = x_{nu x}, with x0 = 0 (eq. (88)); h4 has truth table 0000 0111 1001 1011.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz) p.33; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'truth table of h4')
- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/7.1.4/), p. 35 (draft pagination); observed): Slates: after x1..xk are fixed with s = c1 + ... + ck, a subfunction of h_n^pi is described by \[r0, ..., r(n-k)\], rj its value when x(k+1) + ... + xn = j (a constant cj' or a remaining variable), first and last entries constant; two subfunctions are equal iff their slates are equal, so qk counts slates (exercises 123-124; Algorithm H in answer 124).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz) p.35

### Results

- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/7.1.4/), p. 34 (draft pagination); observed): B(h_n) = c chi^n + O(n^2) where chi = 1.32471 79572... is the plastic constant (positive root of chi^3 = chi + 1, eq. (90)) and c = 7 chi - 1 + 14/(3 + 2 chi), about 10.75115 (exercise 125).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz) p.34

### Cost and measurements

- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/7.1.4/), p. 34 (draft pagination); observed): Standard order: profile of h11 is (1,2,4,8,15,27,46,40,18,7,2,2), B(h11) = 172 (eq. (89)); bk = F(k+4) - k - 2 for k \< n/2, growing like the Fibonacci rather than doubling; B(h32) = 86,636, B(h100) = 17,530,618,296,680 with b59 = 2,947,635,944,748.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz) p.34; recomputed by [`research/inventory/pf1b-bdd/tools/verify_numbers.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/tools/verify_numbers.py) (line 'profile of h11')
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/7.1.4/), p. 35 (draft pagination); observed): A permutation (95) reduces B(h100^pi) from 17.5 trillion to 1,124,432,105.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz) p.35
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/7.1.4/), p. 36 (draft pagination); observed): Bollig, Lobbing, Sauerhoff and Wegener (Theoretical Informatics and Applications 33, 1999) give orderings with B(h_n^pi) = O(2^(0.2029n)) (large constant): the first n/5 positions alternate between indices above 9n/10 and at most n/10, the rest in colex order of 9n/10 - j.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz) p.36
- **data** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/7.1.4/), p. 38 (draft pagination); observed): For n = 25, Bmin(h25) = 2090 and Bmax(h25) = 35,441 (master profile chart).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz) p.38

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [2^m-way multiplexer M_m](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/multiplexer-function/) | (observed) | pf1b p.33 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz)) |
| ← analysed by | [Theorem B (Bryant: hidden weighted bit needs exponential BDDs)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/concepts/theorem-7-1-4b/) | (observed) | pf1b p.35 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:100`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/errata/#err4f1-textxt-100) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/works/v4f1/) | p. 214, in answer 152 | new-text | Adds results on sifting for the hundred-variable case (node counts before and after) and a record ordering found by F. Stappers in 2010. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) Networks and circuits as models of computation; circuit complexity | related | (observed) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikidata/) | [`Q2345603`](https://www.wikidata.org/wiki/Q2345603) | related | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Plastic ratio' is about Q2345603 ('plastic ratio') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'plastic ratio' (unique real number solution to the equation x^3-x-1=0), enwiki sitelink Plastic ratio, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-188/classifications/wikipedia/) | [`en:Plastic_ratio`](https://en.wikipedia.org/wiki/Plastic_ratio) | related | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Plastic ratio' is an article, not a redirect, with wikibase_item=Q2345603 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
