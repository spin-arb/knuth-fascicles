# 4 x 4-bit S-boxes whose coordinates all have cost 7

> Permutations of {0,1}^4 whose four coordinate functions each have the maximum 4-variable cost 7 (exercise 58); every balanced cost-7 function lies in one of three classes. Our exact count of such S-boxes up to equivalence does not reproduce the printed 9656.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/cost-seven-s-box/

Concept `cost-seven-s-box`, type mathematical-object.

# 4 x 4-bit S-boxes whose coordinates all have cost 7

Permutations of {0,1}^4 whose four coordinate functions each have the maximum 4-variable cost 7 (exercise 58); every balanced cost-7 function lies in one of three classes. Our exact count of such S-boxes up to equivalence does not reproduce the printed 9656.

- **Record**: `cost-seven-s-box` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/cost-seven-s-box.toml))
- **Type**: mathematical-object
- **Aliases**: maximally difficult S-box

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Cost and measurements

- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf0c/) [§7.1.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf0c/7.1.2/exercises/), p. 48 (draft pagination); observed): The balanced cost-7 functions (eight 1s) are equivalent to 0779, 169b or 179a; combining them yields 9656 solutions distinct under permutation and/or complementation of {x1, x2, x3, x4} and of {f1, f2, f3, f4} (answer 58).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc0c-ps-gz) p.48; answer 58 p.48; the three classes recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/sbox58.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/sbox58.c) (480 normalized functions, 960 in all, in exactly those three classes)
- **data** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf0c/) [§7.1.2, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf0c/7.1.2/exercises/), p. 48 (draft pagination); provisional): Not reproduced: an exact enumeration finds 890880 sets of four normalized balanced cost-7 coordinates forming a bijection (342097920 ordered S-boxes, about 1.6% of 16!), which fall into 2338 classes under permutation and complementation of inputs and of outputs (confirmed by Burnside's lemma). Restricting the input group gives 37130 (permutations only) or 55680 (complementations only); none equals 9656. The cause is unknown: the intended equivalence or counting may differ from our reading.
  Evidence: [`research/inventory/pf0c-boolean-evaluation/tools/sbox58.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/sbox58.c) run in [`research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/reproduction-run.txt); no errata entry for answer 58 found in err4f0.textxt or err4a.textxt

### Examples

- **example** ([pf0c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf0c/) [§7.1.2, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf0c/7.1.2/exercises/), p. 33 (draft pagination); observed): S-box (0,6,5,b,3,9,f,e,c,4,7,8,d,2,a,1) has coordinates 179a, 63e8, 5b26, 3e29, all of cost 7 (exercise 59).
  Evidence: [fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc0c-ps-gz) p.33; recomputed by [`research/inventory/pf0c-boolean-evaluation/tools/checks_text.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/tools/checks_text.py)

## Where it is treated

| How | Section |
|---|---|
| defined | pf0c [§7.1.2 Boolean evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf0c/7.1.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Boolean chain (straight-line Boolean computation)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/boolean-chain/) | (observed) | pf0c p.33 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc0c-ps-gz)) |
| → exemplifies | [Footprint heuristic (upper bounds U(f) and footprints phi(f))](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/footprint-heuristic/) | (observed) | pf0c p.49 ([fasc0c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc0c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf0c-boolean-evaluation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/research/inventory/pf0c-boolean-evaluation/) | `research/inventory/pf0c-boolean-evaluation/` | 5 observation, 3 next, 1 finding, 1 disagreement | 14 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`94A60`](https://zbmath.org/classification/?q=cc%3A94A60) Cryptography | related | (provisional) | code and label 'Cryptography' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20..., re-fetched and digest-matched 2026-12-06); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/wikidata/) | [`Q748364`](https://www.wikidata.org/wiki/Q748364) | narrower external class | (provisional) | Wikidata Query Service 2026-12-06: the English Wikipedia article 'S-box' is about Q748364 ('substitution box') ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/wikipedia/) | [`en:S-box`](https://en.wikipedia.org/wiki/S-box) | narrower external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf0c-boolean-evaluation/data/wikidata-enwiki-titles-2026-12-06.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
