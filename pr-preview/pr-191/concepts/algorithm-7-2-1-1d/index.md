# Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)

> Given two independently running coroutines for m-ary de Bruijn cycles of length m^n (whose cycles may be identical, as err4f2.textxt:28 rewords), a coroutine for one of length m^(2n); used for even orders in exercise 96 as amended. Heading at pf2a p.24 = v4f2 p.24.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-2-1-1d/

Concept `algorithm-7-2-1-1d`, type algorithm.

# Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)

Given two independently running coroutines for m-ary de Bruijn cycles of length m^n (whose cycles may be identical, as err4f2.textxt:28 rewords), a coroutine for one of length m^(2n); used for even orders in exercise 96 as amended. Heading at pf2a p.24 = v4f2 p.24.

- **Record**: `algorithm-7-2-1-1d` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1d.toml))
- **Type**: algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/7.2.1.1/), p. 24 (draft pagination); observed): Input: two independent coroutines f() and f'() each emitting an m-ary de Bruijn cycle of order n beginning with n zeros (the same cycle, consumed at different rates). Output: a coroutine emitting an m-ary de Bruijn cycle of order 2n, beginning with 2n zeros. Requires a constant r with 0 \<= r \<= m and gcd(m^n - r, m^n + r) = 2 (58); usually r = 1 for odd m, r = 2 for even m. Private x, x' start at m (a value no digit equals); t, t' are set before use.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc2a-ps-gz) p.24 Algorithm D, eq.(58)

### How it works

- **method** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/7.2.1.1/), p. 25 (draft pagination); observed): Idea: output digits from f and f' alternately, tracking t (t') = length of the current run of equal digits from f (f'). Two adjustments for digits below r: when f's current run reaches n copies of a digit x \< r, f is not invoked once, so that run is emitted as x^(n+1) (the f-side sequence then has period m^n + r); when f' completes a run (x')^n with x' \< r, that digit is normally dropped by invoking f' again (period m^n - r). This simplified interleaving has period m^(2n) - r^2 and misses exactly the 2n-tuples (xy)^n with x, y \< r (answer 95(b)); the remaining branches of step D6 (output from f again when x' = x, or emit the dropped x' when x \< x' \< r) insert the r^2 missing digits at the right moments (answer 95(c)).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc2a-ps-gz) p.24-25 steps D1-D7 (outline in own words); answer 95 p.58-59; relations lost in text extraction confirmed on the page image and by reproducing p.25's trace

### Results

- **formula** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/) [§7.2.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/7.2.1.1/exercises/), p. 58 (draft pagination); observed): Interleaving lemma (answer 95(a)): interleaving sequences of periods p and q gives period pq exactly when gcd(p, q) = 2 (apart from the trivial p = q = 1); this is why (58) asks gcd(m^n - r, m^n + r) = 2.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc2a-ps-gz) p.58 answer 95(a); reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: exhaustive over binary sequences of exact periods p, q <= 6 ([`research/verify/pf2a-debruijn-computed/data/misc-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/misc-output.tsv))

### Cost and measurements

- **cost** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/) [§7.2.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/7.2.1.1/exercises/), p. 59 (draft pagination); observed): Combined with R from the order-2 base, a family for order n has S_n = 2^(floor(lg n)-1) base coroutines, D_n = S_n - 1 D's and R_n = n - 2 S_n R's, n - 1 in all (answer 96(a)); usually floor(lg n) - 1 D-activations and nu(n) - 1 R-activations per output digit. The draft's worst-case bound in answer 96(b) is superseded by err4f2.textxt:105: 2 floor(lg n) + 2 nu(n) - 3 activations.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc2a-ps-gz) p.59 answer 96; [`inventory/errata/err4f2.textxt`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f2.textxt) rows 103-105; reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: counts for n = 2..4096; maximum activations equal 2 floor(lg n) + 2 nu(n) - 3 in 40 (m, n); draft bound exceeded (m = 2, n = 7: 7 > 6); the 'usually' per-digit counts not separately measured ([`research/verify/pf2a-debruijn-computed/data/rd-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/rd-output.tsv))

### Examples

- **example** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/7.2.1.1/), p. 25 (draft pagination); observed): m = 3, n = 2, both coroutines emitting (57), r = 1: the output 81-cycle begins 00001011012 and ends 2222. Exercise 94: m = 5, n = 1, r = 3 on the trivial cycle 01234 gives 0010203041121314223243344.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc2a-ps-gz) p.25; answer 94 p.58; both reproduced by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py)

### History

- **history** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/7.2.1.1/), p. 25 (draft pagination); observed): C. J. Mitchell, T. Etzion and K. G. Paterson, IEEE Trans. IT-42 (1996), 1472-1478.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc2a-ps-gz) p.25

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1:alg-D` (no unit record yet) |
| defined | `pf2a:7.2.1.1:alg-D` (no unit record yet) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ex-96` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-96` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/pf2a/7.2.1.1/) |
| defines (unit record) | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f2/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → variant-of | [Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/concepts/algorithm-7-2-1-1r/) | (observed) | pf2a p.24 = v4f2 p.24 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): R raises the order from n to n+1, D doubles it to 2n |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f2-textxt-103) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f2/) | p. 95, replacement for lines 1--3 of answer 96 | answer | Answer 96(a) rewritten: recurrences for the numbers of R, D and S coroutines, solved as S_n = 2^{floor(lg n)-1}, D_n = S_n - 1, R_n = n - 2S_n, totalling n - 1. | (observed) |
| [`err4f2.textxt:105`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f2-textxt-105) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f2/) | p. 95, replacement for last paragraph of answer 96 | math | Answer 96's last paragraph replaced: no exceptions arise at the end of a run x^n or just after it, so the worst case is 2 floor(lg n) + 2 nu(n) - 3 coroutine activations in all. | (observed) |
| [`err4f2.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f2-textxt-29) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f2/) | p. 25, line 12 | algorithm | In the commentary on Algorithm D a reference to step D6 should be to step D5. | (observed) |
| [`err4f2.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/errata/#err4f2-textxt-42) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/works/v4f2/) | p. 37, replacement for lines 1--4 of exercise 96 | exercise | Exercise 96 restated: coroutines R, D and S build a de Bruijn cycle with S as base case n = 2 and D for even n > 2; part (a) asks how many coroutines of each type; re-rated M28. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [debruijn-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/debruijn-operative-readback/) | `research/inventory/debruijn-operative-readback/` | 4 observation, 1 counterexample | 1 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [pf2a-debruijn-computed](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/research/verify/pf2a-debruijn-computed/) | `research/verify/pf2a-debruijn-computed/` | 4 observation | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikidata/) | [`Q1953457`](https://www.wikidata.org/wiki/Q1953457) | related | (observed) | Wikidata item 'De Bruijn sequence' (circular sequence of symbols that contains each possible length-k contiguous subsequence exactly once), enwiki sitelink en:De_Bruijn_sequence, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary names m-ary de Bruijn cycles as its output; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-191/classifications/wikipedia/) | [`en:De_Bruijn_sequence`](https://en.wikipedia.org/wiki/De_Bruijn_sequence) | related | (observed) | enwiki sitelink of Wikidata Q1953457 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary names m-ary de Bruijn cycles as its output; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
