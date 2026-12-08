# Transfer-matrix method

> Enumeration by propagating counts over a finite set of boundary states, column by column.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/concepts/transfer-matrix-method/

Concept `transfer-matrix-method`, type technique.

# Transfer-matrix method

Enumeration by propagating counts over a finite set of boundary states, column by column.

- **Record**: `transfer-matrix-method` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/transfer-matrix-method.toml))
- **Type**: technique

## Where it is treated

| How | Section |
|---|---|
| occurs | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4 p.45 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc8a-ps-gz)) |
| ← implemented by | [Algorithm 7.2.2.4E (Enumerate Hamiltonian cycles)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/concepts/algorithm-7-2-2-4e/) | (observed) | pf8a:7.2.2.4 p.45 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/sources/#src-fasc8a-ps-gz)) History: the approach 'often called the transfer-matrix' method |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f7.textxt:147`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/errata/#err4f7-textxt-147) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/v4f7/) | p. 170, line 8 of answer {55(c)} | math | Corrects an exponent in a trace formula in line 8 of answer 55(c). | (observed) |
| [`err4f7.textxt:151`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/errata/#err4f7-textxt-151) | [v4f7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/works/v4f7/) | p. 172, in answer 62 | math | Corrects a subscript and the coefficients of a recurrence for c_{n+1}(0,1) in answer 62. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) Exact enumeration problems, generating functions | broader external class | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-159/classifications/wikipedia/) | `en:Transfer-matrix_method` | close match | (unknown) | this title now belongs to Wikidata Q130544104, described as a Wikimedia disambiguation page ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/wikidata-pages-lookup.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/wikidata-pages-lookup.json), 2026-12-08T00:39:59Z), so the article is not the record's concept; no enwiki article on the combinatorial method was found (titles tried in data/titles-2.txt); the statistical-mechanics article (Q7833983) is a different technique. Earlier evidence: title judgement; verify the article exists and matches |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
