# Worm walk (depth sequence) of a forest

> The sequence w0...w2n of a worm's depth while it crawls round a forest (+1 at each '(', -1 at each ')'); its plot is the forest's outline, a lattice path that tends to a Brownian excursion, and its statistics give the shape of a random forest.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/worm-walk/

Concept `worm-walk`, type mathematical-object.

# Worm walk (depth sequence) of a forest

The sequence w0...w2n of a worm's depth while it crawls round a forest (+1 at each '(', -1 at each ')'); its plot is the forest's outline, a lattice path that tends to a Brownian excursion, and its statistics give the shape of a random forest.

- **Record**: `worm-walk` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/worm-walk.toml))
- **Type**: mathematical-object
- **Aliases**: outline of a forest, Dyck path

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/7.2.1.6/), p. 13 (draft pagination); observed): w0 = 0, w_m = w_{m-1} + 1 if a_m = '(' and w_{m-1} - 1 if a_m = ')'; nested iff all w_m \>= 0 and w_2n = 0. Example (1)-(2) has w = 0121012321234345432321232343210. The outline is the path through (m, w_m).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz) p.13; exercise 10 p.31

### How it works

- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/7.2.1.6/), p. 13 (draft pagination); observed): Algorithm W samples it directly: at state (p,q) in digraph (28) with p remaining '(' and q remaining ')', step up with probability (q+1)(q-p)/((q+p)(q-p+1)); there q+p = 2n+1-m and q-p = w_{m-1}.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz) p.13

### Results

- **theorem** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/7.2.1.6/), p. 14 (draft pagination); observed): As n grows, the normalised worm walk approaches the Brownian excursion (references Levy 1948, Louchard 1984/1986, Aldous 1998, Warren 1999, Marckert 2004).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz) p.14
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/7.2.1.6/), p. 14 (draft pagination); observed): Pr(w_2m = 2k) = C_(m-k)(m+k) C_(n-m-k)(n-m+k) / C_n ~ (2k+1)^2/(sqrt(pi) (theta(1-theta)n)^{3/2}) e^{-k^2/(theta(1-theta)n)} (1 + O((k+1)/n) + O(k^3/n^2)) for m = theta n, 0 \< theta \< 1.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz) p.14; eq. (29)
- **formula** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/7.2.1.6/), p. 14 (draft pagination); observed): E w_2m = (4m(n-m)+n) binom(2m,m) binom(2n-2m,n-m) / (n binom(2n,n)) - 1 = 4 sqrt(theta(1-theta)n/pi) - 1 + O(n^-1/2); plotted for n = 50 in Fig. 36 (a random 50-node forest is a half-ellipse-like hump).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz) p.14; eq. (30); exercise 57 p.37

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf4a/7.2.1.6/) |
| defined | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Strings of nested parentheses and their encodings](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/nested-parentheses/) | (observed) | pf4a p.13 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz)) |
| → requires | [Ballot numbers C_pq (Catalan triangle)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/ballot-number/) | (observed) | pf4a p.13-14: probabilities from C_pq ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.1.6W (Uniformly random strings of nested parentheses)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-1-6w/) | (observed) | pf4a p.13 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz)) |
| ← required by | [Prepostorder and postpreorder traversal](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/prepostorder/) | (observed) | pf4a p.31 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4a.textxt:40`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/errata/#err4a-textxt-40) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/v4a/) | p. 453, line 6 above Figure 57 | wording | "Forests that lie above it" becomes "forest whose worm walk lies below it". | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf4a-trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/pf4a-trees/) | `research/inventory/pf4a-trees/` | 9 observation, 4 next, 2 gap | 6 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`60C05`](https://zbmath.org/classification/?q=cc%3A60C05) Combinatorial probability | broader external class | (observed) | code and label 'Combinatorial probability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05A16`](https://zbmath.org/classification/?q=cc%3A05A16) Asymptotic enumeration | related | (observed) | code and label 'Asymptotic enumeration' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`60J65`](https://zbmath.org/classification/?q=cc%3A60J65) Brownian motion | related | (observed) | code and label 'Brownian motion' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10002950.10003624.10003625.10003626` | related | (observed) | concept 'Mathematics of computing → Discrete mathematics → Combinatorics → Combinatoric problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q4976524`](https://www.wikidata.org/wiki/Q4976524) | related | (observed) | Wikidata item for the English Wikipedia article 'Brownian excursion' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Brownian excursion' (Stochastic process), enwiki sitelink Brownian excursion, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | `en:Brownian excursion` | related | (observed) | article title confirmed as a sitelink of Q4976524 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Brownian excursion' is an article, not a redirect, with wikibase_item=Q4976524 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q18888837`](https://www.wikidata.org/wiki/Q18888837) | broader external class | (observed) | Wikidata item for the English Wikipedia article 'Lattice path' (Wikidata Query Service, [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json)); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'lattice path' (sequence of end-to-end vectors across points of a lattice), enwiki sitelink Lattice path, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | `en:Lattice path` | broader external class | (observed) | article title confirmed as a sitelink of Q18888837 in [`research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf4a-trees/data/wikidata-enwiki-titles-pf4a.json); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Lattice path' is an article, not a redirect, with wikibase_item=Q18888837 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
