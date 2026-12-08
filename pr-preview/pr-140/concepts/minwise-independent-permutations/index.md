# Minwise independent permutations

> A family of permutations of {1..n} in which every element of every subset is equally likely to map to the subset's minimum; a random member gives set sketches that collide with probability equal to the Jaccard index, the basis of minhash similarity estimation.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/concepts/minwise-independent-permutations/

Concept `minwise-independent-permutations`, type mathematical-object.

# Minwise independent permutations

A family of permutations of {1..n} in which every element of every subset is equally likely to map to the subset's minimum; a random member gives set sketches that collide with probability equal to the Jaccard index, the basis of minhash similarity estimation.

- **Record**: `minwise-independent-permutations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/minwise-independent-permutations.toml))
- **Type**: mathematical-object
- **Aliases**: minhash, Jaccard index

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): A family of N permutations of {1..n} is minwise independent if for every subset {a1, ..., ak} and every j, exactly N/k of the permutations make aj pi the minimum of a1 pi, ..., ak pi; a family of 60 permutations of {1..6} (cyclic shifts of ten listed ones) is an example.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc5a-ps-gz) p.23 (exercise 111)

### Results

- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): With sketch S_A = min of a pi over a in A for a random pi from such a family, Pr(S_A = S_B) = |A intersect B|/|A union B|, and for three sets |A intersect B intersect C|/|A union B union C|.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc5a-ps-gz) p.23 (exercise 111(b),(c); answer p.43)
- **theorem** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf5a/) [§mpr, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf5a/mpr/exercises/), p. 23 (draft pagination); observed): The family size is a multiple of every k \< n, hence at least lcm(1, 2, ..., n), and minimum-size families can be built by lifting truncated families; a minwise family is also maxwise independent and more.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc5a-ps-gz) p.23 (exercises 112-113)

### History

- **history** ([pf5a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf5a/) p. 44 (draft pagination); observed): The ratio |A intersect B|/|A union B| is Jaccard's index (Bulletin de la Societe Vaudoise des Sciences Naturelles 37 (1901), 249); minwise independence was introduced by A. Broder in 1997 for web-page similarity; see Broder, Charikar, Frieze and Mitzenmacher, JCSS 60 (2000), 630-659, and independent work of K. Mulmuley, Algorithmica 16 (1996), 450-463. Perfect families are impractical for huge n, but approximate minhash algorithms work well.
  Evidence: [fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc5a-ps-gz) p.44 (answer 111, pp.43-44)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5a [§mpr Mathematical Preliminaries Redux](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/works/pf5a/mpr/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → attributed-to | `person:a-z-broder` (no concept record yet) | (observed) | pf5a:mpr p.44 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-140/sources/#src-fasc5a-ps-gz)): answer 111 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

No external classifications recorded yet.
