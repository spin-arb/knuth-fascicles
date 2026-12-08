# Walsh functions

> The orthogonal +-1 step functions w_k(x) on [0,1), expressed by Eq. (17) as products of Rademacher functions through the Gray digits of k, with the Walsh matrix and Walsh transform; Paley functions and Sylvester's construction follow in exercises 33-39.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/walsh-function/

Concept `walsh-function`, type mathematical-object.

# Walsh functions

The orthogonal +-1 step functions w_k(x) on [0,1), expressed by Eq. (17) as products of Rademacher functions through the Gray digits of k, with the Walsh matrix and Walsh transform; Paley functions and Sylvester's construction follow in exercises 33-39.

- **Record**: `walsh-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/walsh-function.toml))
- **Type**: mathematical-object
- **Aliases**: Walsh function w_k(x)

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1:eq-17` (no unit record yet) |
| defined | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf2a/7.2.1.1/) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ans-36` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-37` (no unit record yet) |
| defines (unit record) | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Gray binary code](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/gray-binary-code/) | (observed) | pf2a p.8 = v4f2 p.8 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Walsh's discovery tied to Gray binary code; (17) uses b_j XOR b_{j+1} |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:157`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-157) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 288, four lines before (20) | typo | Typographic change to the words The Walsh transform before (20). | (observed) |
| [`all4a-pre.ps.gz:280`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-280) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 556, lines 4{6 | answer | Lines 4-6 of page 556 are replaced by an explicit example function whose Walsh-type coefficients are all zero but one, with the leading term of its multilinear representation. | (observed) |
| [`all4a-pre.ps.gz:378`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-378) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 684, replacement for lines 3{7 of answer 33 | answer | Lines 3-7 of answer 33 are replaced by a corrected derivation of the Walsh functions as products of Rademacher functions on the two halves of the interval. | (observed) |
| [`all4a-pre.ps.gz:379`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#all4a-pre-ps-gz-379) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4a/) | p. 684, append two new lines to answer 33 | history | Answer 33 adds that Felix Hausdorff had discovered the Rademacher functions independently in 1915 without publishing them. | (observed) |
| [`err4f2.textxt:86`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-86) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 82, line 3 of answer 37 | math | Answer 37 (sign changes of Walsh functions): denominator 2^e corrected to 2^{e+1}. | (observed) |
| [`err4f2.textxt:16`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/errata/#err4f2-textxt-16) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f2/) | p. 8, in {\eq(17)} | notation | In the Walsh-function formula (17) the binary expansion of k is written as an unbounded (...b2b1b0)_2 instead of n bits. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikipedia/) | [`en:Walsh_function`](https://en.wikipedia.org/wiki/Walsh_function) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q1934233); title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/wikidata/) | [`Q1934233`](https://www.wikidata.org/wiki/Q1934233) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Walsh_function; title and scope judgement; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`42C10`](https://zbmath.org/classification/?q=cc%3A42C10) Fourier series in special orthogonal functions (Legendre polynomials, Walsh functions, etc.) | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 42C10, whose label names Walsh functions |
