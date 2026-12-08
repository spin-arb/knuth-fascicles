# Theorem 7.1.3P (bit reversal needs Omega(log n) steps)

> Reversing g bits with n-bit broadword chains needs at least floor((1/3) lg g) steps that are not shifts, so bit permutation in general needs Omega(log n).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/theorem-7-1-3p/

Concept `theorem-7-1-3p`, type theorem.

# Theorem 7.1.3P (bit reversal needs Omega(log n) steps)

Reversing g bits with n-bit broadword chains needs at least floor((1/3) lg g) steps that are not shifts, so bit permutation in general needs Omega(log n).

- **Record**: `theorem-7-1-3p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-3p.toml))
- **Type**: theorem
- **Aliases**: Theorem P (7.1.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf1a/7.1.3/), p. 25 (draft pagination); observed): Statement (pf1a p.25): if 2 \<= g \<= n, every n-bit broadword chain that computes the g-bit reversal x^R for 0 \<= x \< 2^g has at least floor((1/3) lg g) steps that are not shifts. Consequently bit permutation in general needs Omega(log n).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc1a-ps-gz) p.25
- **proof** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf1a/7.1.3/), p. 25 (draft pagination); observed): Proof idea (pp.25-26): let h = floor(g^(1/3)) and suppose l \< floor(lg(h+1)) nonshifts, so |S_r| \<= (h+1)/2. Apply Lemma B with p = q + h: reversal sends window \[q, q+h) to a window that is independent of the shifted zeroed windows unless some index coincidence occurs; at most (h+1)h^2/2 \< g - h choices of q are bad, so some good q gives |X_pqr| = 2^h \> B_r, a contradiction.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc1a-ps-gz) p.25-26

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/lemma-7-1-3b/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc1a-ps-gz)) |
| → analyses | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/bit-reversal/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/corollary-7-1-3m/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc1a-ps-gz)) |
| ← proved by | [Lemma 7.1.3B (few output patterns when input windows are zero)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/lemma-7-1-3b/) | (observed) | pf1a p.25-26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Theorem 7.1.3P′ (bit reversal on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/concepts/theorem-7-1-3p-prime/) | (observed) | pf1a p.27 (from chains to the RAM) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/msc2020/) | [`68Q17`](https://zbmath.org/classification/?q=cc%3A68Q17) Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.) | related | (observed) | code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.25: Theorem P: bit reversal needs Omega(log n) non-shift broadword steps, a lower bound; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikidata/) | [`Q4918660`](https://www.wikidata.org/wiki/Q4918660) | related | (provisional) | Wikidata item 'bit-reversal permutation' (permutation that reverses binary numbers), enwiki sitelink en:Bit-reversal_permutation, fetched from Special:EntityData rev 2188827419 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: a lower bound for bit reversal; the item is the bit-reversal permutation |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-165/classifications/wikipedia/) | [`en:Bit-reversal_permutation`](https://en.wikipedia.org/wiki/Bit-reversal_permutation) | related | (provisional) | enwiki sitelink of Wikidata Q4918660 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: a lower bound for bit reversal; the item is the bit-reversal permutation |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
