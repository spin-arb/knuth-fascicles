# Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)

> Given a coroutine that outputs an m-ary de Bruijn cycle of length m^n, a coroutine that outputs one of length m^(n+1) (for n >= 2); with Algorithm D it forms the coroutine families analysed in exercises 96-98. Heading at pf2a p.24 = v4f2 p.24.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/algorithm-7-2-1-1r/

Concept `algorithm-7-2-1-1r`, type algorithm.

# Algorithm 7.2.1.1R (Recursive de Bruijn cycle generation)

Given a coroutine that outputs an m-ary de Bruijn cycle of length m^n, a coroutine that outputs one of length m^(n+1) (for n >= 2); with Algorithm D it forms the coroutine families analysed in exercises 96-98. Heading at pf2a p.24 = v4f2 p.24.

- **Record**: `algorithm-7-2-1-1r` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-1r.toml))
- **Type**: algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/7.2.1.1/), p. 24 (draft pagination); observed): Input: a coroutine f() emitting, repeatedly, the digits of an m-ary de Bruijn cycle of order n that begins with n zeros (n \>= 2). Output: a coroutine emitting an m-ary de Bruijn cycle of order n+1, again beginning with n+1 zeros, so R can be stacked. Private state x (initially 0), y, t; t's initial value is never read before being set.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc2a-ps-gz) p.24 Algorithm R; initial-t remark from execution by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py)

### How it works

- **method** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/7.2.1.1/), p. 24 (draft pagination); observed): Idea: treat f's digits y as the differences of the new cycle: emit x, take the next y, set x = (x + y) mod m (a modular m-ary Gray-code integration, exercise 78). Bookkeeping: t counts the current run of consecutive y = 1; when the run reaches length n while x != 0, that y is skipped (fetch another y without changing x); while x != 0 and t \>= n the output step reuses the current y without invoking f. In effect the difference sequence is b = a^m 1^m with a the base cycle less one 1 (answer 93), lengthening m^n to m^(n+1).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc2a-ps-gz) p.24 steps R1-R5 (outline in own words); answer 93 p.58; relations lost in text extraction confirmed on the page image

### Results

- **proof** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/) [§7.2.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/7.2.1.1/exercises/), p. 58 (draft pagination); observed): Proof idea (answer 93): an (n+1)-window x0...xn of the output determines its n differences y_j = (x_(j+1) - x_j) mod m, which occur in b at m positions k spaced (m^n - 1) apart (or, for 1^n, in a special range); the m choices give m different x0 because the digit sum of a is m-1 (mod m) when n \>= 2, so every (n+1)-tuple occurs exactly once.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc2a-ps-gz) p.58 answer 93

### Examples

- **example** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/7.2.1.1/), p. 24 (draft pagination); observed): m = 3, n = 2, f emitting the 9-cycle 001102122 (57): the outputs x begin 000110102220120020211122121, a 27-cycle; the printed y and t traces are 001021220011110212200102122 and 001001000012340010000100100.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc2a-ps-gz) p.24 (57); x reproduced by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py)

### Limitations

- **limitation** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/) [§7.2.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/7.2.1.1/exercises/), p. 58 (draft pagination); observed): Requires n \>= 2; for n = 1 it also works exactly when m mod 4 != 2 (answer 93), e.g. fails for m = 2, 6, 10.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc2a-ps-gz) p.58 answer 93; boundary checked for m=2..10 by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py); reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: m = 2..18 ([`research/verify/pf2a-debruijn-computed/data/rd-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/rd-output.tsv))

### History

- **history** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/7.2.1.1/), p. 25 (draft pagination); observed): Binary case: A. Lempel, IEEE Trans. C-19 (1970), 1204-1209.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc2a-ps-gz) p.25

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f2:7.2.1.1:alg-R` (no unit record yet) |
| defined | `pf2a:7.2.1.1:alg-R` (no unit record yet) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4a/7.2.1.1/) |
| occurs | `v4f2:7.2.1.1:ex-96` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-96` (no unit record yet) |
| occurs | `v4f2:7.2.1.1:ans-97` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/pf2a/7.2.1.1/) |
| defines (unit record) | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f2/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← has variant | [Algorithm 7.2.1.1D (Doubly recursive de Bruijn cycle generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/concepts/algorithm-7-2-1-1d/) | (observed) | pf2a p.24 = v4f2 p.24 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): R raises the order from n to n+1, D doubles it to 2n |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f2.textxt:103`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f2-textxt-103) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f2/) | p. 95, replacement for lines 1--3 of answer 96 | answer | Answer 96(a) rewritten: recurrences for the numbers of R, D and S coroutines, solved as S_n = 2^{floor(lg n)-1}, D_n = S_n - 1, R_n = n - 2S_n, totalling n - 1. | (observed) |
| [`err4f2.textxt:105`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f2-textxt-105) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f2/) | p. 95, replacement for last paragraph of answer 96 | math | Answer 96's last paragraph replaced: no exceptions arise at the end of a run x^n or just after it, so the worst case is 2 floor(lg n) + 2 nu(n) - 3 coroutine activations in all. | (observed) |
| [`err4f2.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f2-textxt-28) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f2/) | p. 24, line $-10$ | wording | The two cycles consumed by separate coroutines in the recursive de Bruijn construction "may be" identical rather than "are". | (observed) |
| [`err4f2.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/errata/#err4f2-textxt-42) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/works/v4f2/) | p. 37, replacement for lines 1--4 of exercise 96 | exercise | Exercise 96 restated: coroutines R, D and S build a de Bruijn cycle with S as base case n = 2 and D for even n > 2; part (a) asks how many coroutines of each type; re-rated M28. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [debruijn-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/inventory/debruijn-operative-readback/) | `research/inventory/debruijn-operative-readback/` | 4 observation, 1 counterexample | 1 |
| [pf2a-debruijn-computed](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/research/verify/pf2a-debruijn-computed/) | `research/verify/pf2a-debruijn-computed/` | 4 observation | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R05 'Combinatorics in computer science'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikidata/) | [`Q1953457`](https://www.wikidata.org/wiki/Q1953457) | related | (observed) | Wikidata item 'De Bruijn sequence' (circular sequence of symbols that contains each possible length-k contiguous subsequence exactly once), enwiki sitelink en:De_Bruijn_sequence, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary names m-ary de Bruijn cycles as its output; second reading 2026-12-08: code re-read in the authority (Wikidata Query Service 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-186/classifications/wikipedia/) | [`en:De_Bruijn_sequence`](https://en.wikipedia.org/wiki/De_Bruijn_sequence) | related | (observed) | enwiki sitelink of Wikidata Q1953457 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary names m-ary de Bruijn cycles as its output; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (Wikipedia pageprops 2026-12-08, [`research/crosswalk/printed-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/wp-0.json)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
