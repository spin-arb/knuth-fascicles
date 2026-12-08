# Permutation of a multiset

> An arrangement in a row of all the elements of a multiset, equal elements being indistinguishable; Algorithm 7.2.1.2L visits them in lexicographic order. (s,t)-combinations as bit strings and partitions of n via the rim are both permutations of a two-letter multiset.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/multiset-permutation/

Concept `multiset-permutation`, type mathematical-object.

# Permutation of a multiset

An arrangement in a row of all the elements of a multiset, equal elements being indistinguishable; Algorithm 7.2.1.2L visits them in lexicographic order. (s,t)-combinations as bit strings and partitions of n via the rim are both permutations of a two-letter multiset.

- **Record**: `multiset-permutation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/multiset-permutation.toml))
- **Type**: mathematical-object
- **Aliases**: multiset permutation, permutations of {n1*x1,...,nt*xt}

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf2b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2b/) [§7.2.1.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2b/7.2.1.2/), p. 1 (draft pagination); observed): Algorithm L takes a1 \<= ... \<= an and visits all permutations of the multiset {a1,...,an} in lexicographic order; for {1,2,2,3} there are 12 of them, beginning 1223, 1232, 1322.
  Evidence: [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2b-ps-gz) p.1

### How it works

- **construction** ([pf3a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf3a/) [§7.2.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf3a/7.2.1.3/), p. 4 (draft pagination); observed): (s,t)-combinations in bit-string form are exactly the permutations of the multiset {s\*0, t\*1}, so Algorithm L generates them.
  Evidence: [fasc3a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc3a-ps-gz) p.4
- **construction** ([pf3b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf3b/) [§7.2.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf3b/7.2.1.4/), p. 5 (draft pagination); observed): Partitions of n correspond one-to-one to the permutations of {n\*0, n\*1} with exactly n inversions (the rim's bit string).
  Evidence: [fasc3b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc3b-ps-gz) p.5

## Where it is treated

| How | Section |
|---|---|
| defined | pf2b [§7.2.1.2 Generating all permutations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf2b/7.2.1.2/) |
| occurs | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf3a/7.2.1.3/) |
| occurs | pf3b [§7.2.1.4 Generating all partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf3b/7.2.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← specialised by | [Combination ((s,t)-combination)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/combination/) | (observed) | pf3a p.4: (s,t)-combinations as bit strings are the permutations of the multiset {s*0, t*1} |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | broader external class | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); placement is a classification judgement, one reader ([`research/inventory/missing-concept-records`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/missing-concept-records)); basis: permutations and words (pf2b p.1); second reading 2026-12-08, [`research/crosswalk/mcr-msc-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/mcr-msc-second-reader:) code and label 'Permutations, words, matrices' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on [fasc2b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/sources/#src-fasc2b-ps-gz) p.1 (sha256 78f5235f…, fetched afresh, digest checked): Algorithm L visits all permutations of a multiset, e.g. of {1,2,2,3}; match judged agree (match strength remains a classification judgement) |
