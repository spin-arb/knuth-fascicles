# Prime string

> Definition P: a nonempty string lexicographically smaller than each of its proper suffixes; Knuth's name for Lyndon words (Lyndon's 'standard sequences'). Preprime strings and n-extensions (Definition Q, Theorem Q) underlie Algorithm F, which Fredricksen and Maiorana found while seeking de Bruijn cy

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/prime-string/

Concept `prime-string`, type mathematical-object.

# Prime string

Definition P: a nonempty string lexicographically smaller than each of its proper suffixes; Knuth's name for Lyndon words (Lyndon's 'standard sequences'). Preprime strings and n-extensions (Definition Q, Theorem Q) underlie Algorithm F, which Fredricksen and Maiorana found while seeking de Bruijn cycles.

- **Record**: `prime-string` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/prime-string.toml))
- **Type**: mathematical-object
- **Aliases**: Lyndon word, standard sequence

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/), p. 25 (draft pagination); observed): Strings over a linearly ordered alphabet, compared lexicographically (a proper prefix is smaller than the whole). A string is prime iff it is nonempty and strictly smaller than every proper suffix. Example: 01101 is not prime (01 is smaller), 01102 is. Same objects as Lyndon's 'standard sequences' (Lyndon words).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz) p.25-26
- **definition** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/), p. 26 (draft pagination); observed): n-extension of a nonempty string l with |l| = k: the first n letters of l l l ..., i.e. l^(floor(n/k)) followed by the prefix of l of length n mod k (10-extension of 123 is 1231231231). Definition Q: a preprime string is a nonempty prefix of some prime (over some alphabet).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz) p.26

### How it works

- **method** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/) [§7.2.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/exercises/), p. 62 (draft pagination); observed): Finding the first prime factor in one left-to-right pass (Duval 1983, answer 106 steps B4-B5): keep j = length of the current candidate prime and scan k = 2, 3, ...; compare a_k with a_(k-j): if a_(k-j) \> a_k stop (a1...a_(k-1) is the (k-1)-extension of the prime a1...aj); if a_(k-j) \< a_k set j = k (the whole prefix so far is prime); if equal, continue. Repeating on the remainder after removing the floor((k-1)/j) copies of the prime yields the full nonincreasing factorization in linear time.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz) p.62 answer 106; exercised on all ternary 7-strings and ex.101(e) by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py); reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: ternary <= 7, binary <= 10 ([`research/verify/pf2a-debruijn-computed/data/misc-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/misc-output.tsv))

### Results

- **theorem** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/), p. 26 (draft pagination); observed): Theorem P (Chen-Fox-Lyndon 1958): a nonempty string strictly smaller than all of its nontrivial cyclic shifts is prime. Proof idea: if l = ab with a, b nonempty and b \<= l \< ba, then l = b g with g \< a of the same length as a; then also l \< gb would force g \< a \< ab \< gb, impossible for equal-length g, a.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz) p.26
- **theorem** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/), p. 37 (draft pagination); observed): Unique factorization (exercise 101): if l and l' are prime and l \< l', then l l' is prime; hence every string factors as l1 l2 ... lt with each lj prime and l1 \>= l2 \>= ... \>= lt, and the factorization is unique, since lt must be the lexicographically smallest nonempty suffix. l1 is the longest prime prefix (101(d), true). Example 101(e): the 40 digits 3141592653589793238462643383279502884197 factor as 3 | 1415926535897932384626433832795 | 02884197.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz) p.37 ex.101, answer p.61; example reproduced by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py)
- **theorem** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/), p. 26 (draft pagination); observed): Theorem Q: a string of length n \> 0 is preprime iff it is the n-extension of a prime of length k \<= n, and that prime is unique; so preprimes of length n correspond one-to-one to primes of length \<= n. Proof route (exercise 105): (a) raising the last letter of a preprime gives a prime; (b) a preprime is the n-extension of its first prime factor l1 (exercise 101); (c) uniqueness, since two such primes would force a contradiction in lexicographic order.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz) p.26 Thm Q; ex.105 p.38, answer p.61
- **formula** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/) [§7.2.1.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/), p. 26 (draft pagination); observed): Counting: every length-n string and its cyclic shifts form a class of d distinct strings, d | n, whose least period block is exactly one prime of length d; hence sum over d|n of d\*L_m(d) = m^n (59), and by Moebius inversion L_m(n) = (1/n) sum over d|n of mu(d) m^(n/d) (60). Equivalent generating-function form from unique factorization: 1/(1 - m z) = prod over n\>=1 of (1 - z^n)^(-L_m(n)) (answer 102). Special case n = p prime gives m + p L_m(p) = m^p, i.e. Fermat's m^p = m (mod p) (answer 103).
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz) p.26 eqs.(59),(60); answers 102-103 p.61; checked by [`research/inventory/debruijn-operative-readback/tools/readback.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/debruijn-operative-readback/tools/readback.py); reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: (59), (60), answers 102-103 on the stated ranges ([`research/verify/pf2a-debruijn-computed/data/misc-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/misc-output.tsv))

### Cost and measurements

- **data** ([pf2a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/) [§7.2.1.1, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/exercises/), p. 61 (draft pagination); observed): Exercise 104: of the 5757 five-letter Stanford GraphBase words, 1274 are prime and 4483 are not; the smallest nonprime is abaca and the largest prime rutty.
  Evidence: [fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz) p.61 answer 104; reproduced 2026-12-08 (reproduce-and-verify--pf2a-debruijn-computed, independent code from the printed text; fasc2a.ps.gz fetched afresh, sha256 461aa5bc... checked): agrees: 1274 / 4483, abaca, rutty exactly ([`research/verify/pf2a-debruijn-computed/data/ex104-output.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf2a-debruijn-computed/data/ex104-output.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | v4f2 [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f2/7.2.1.1/) |
| defined | `pf2a:7.2.1.1:def-P` (no unit record yet) |
| defined | `pf2a:7.2.1.1:thm-P` (no unit record yet) |
| defined | v4a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/7.2.1.1/) |
| occurs | `pf2a:7.2.1.1:def-Q` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:thm-Q` (no unit record yet) |
| occurs | `pf2a:7.2.1.1:alg-F` (no unit record yet) |
| defines (unit record) | pf2a [§7.2.1.1 Generating all n-tuples](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2a/7.2.1.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Algorithm 7.2.1.1F (Prime and preprime string generation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/algorithm-7-2-1-1f/) | (observed) | pf2a p.27 = v4f2 p.27 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)): Theorem Q explains why the algorithm is correct |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:392`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#all4a-pre-ps-gz-392) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/) | p. 700, in answer 105(b) | answer | Answer 105(b) is corrected with an added condition and a new argument comparing a_j and a_{j+r}. | (observed) |
| [`all4a-pre.ps.gz:393`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#all4a-pre-ps-gz-393) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/) | p. 701, in answer 108 | answer | Answer 108 adds two missing justifications on lines 1 and 8. | (observed) |
| [`all4a-pre.ps.gz:394`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#all4a-pre-ps-gz-394) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/) | p. 701, append to the last line of answer 108 | bibliography | Answer 108 adds references to E. Moreno and D. Perrin, Advances in Applied Mathematics (2004, 2015). | (observed) |
| [`err4f2.textxt:110`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#err4f2-textxt-110) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f2/) | p. 98, in answer 106 | notation | The decreasing-order prime/preprime algorithm in answer 106 has steps renamed B1-B5 to E1-E5. | (observed) |
| [`err4f2.textxt:30`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#err4f2-textxt-30) | [v4f2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f2/) | p. 26, line 9 | bibliography | The 1958 citation for the basic result on prime strings gains its series number "(2)". | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [err4f2: every entry of Knuth's Volume 4 Fascicle 2 errata, resolved](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/errata/err4f2/) | `research/errata/err4f2/` | 4 observation, 3 counterexample, 1 operation, 1 unknown | 3 |
| [debruijn-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/debruijn-operative-readback/) | `research/inventory/debruijn-operative-readback/` | 4 observation, 1 counterexample | 1 |
| [prefascicles-2a-2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/prefascicles-2a-2b/) | `research/inventory/prefascicles-2a-2b/` | 4 observation, 1 operation, 1 conjecture | 3 |
| [pf2a-debruijn-computed](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/verify/pf2a-debruijn-computed/) | `research/verify/pf2a-debruijn-computed/` | 4 observation | 6 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikipedia/) | [`en:Lyndon_word`](https://en.wikipedia.org/wiki/Lyndon_word) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) (article exists, Wikidata Q1878827); pf2a p.26 = v4f2 p.26 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) equates prime strings with Lyndon words |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/wikidata/) | [`Q1878827`](https://www.wikidata.org/wiki/Q1878827) | exact match | (observed) | [`research/errata/err4f2/authorities/authorities.tsv:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv:) wikibase_item of en:Lyndon_word; pf2a p.26 = v4f2 p.26 ([fasc2a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2a-ps-gz); page zone offset 0, [`research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/prefascicles-2a-2b/data/errata-align-4f2.tsv)) equates prime strings with Lyndon words |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/oeis/) | [`A001037`](https://oeis.org/A001037) | related | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row A001037; counts binary Lyndon words (its comments); the binary case only; match strength is a classification judgement; second reading 2026-12-08: code re-read in the authority (OEIS entry JSON fetched 2026-12-08, digest in [`research/crosswalk/printed-facets-second-reader/data/pins.sha256`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/pins.sha256)); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`68R15`](https://zbmath.org/classification/?q=cc%3A68R15) Combinatorics on words | broader external class | (observed) | [`research/errata/err4f2/authorities/authorities.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/errata/err4f2/authorities/authorities.tsv) row msc2020 68R15 'Combinatorics on words'; the match is a classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked); match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
