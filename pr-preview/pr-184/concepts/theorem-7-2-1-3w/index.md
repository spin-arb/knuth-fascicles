# Theorem 7.2.1.3W (Wang-Wang theorem on the discrete torus)

> In the discrete torus T(m_1,...,m_n) ordered by cross order, the standard sets (first N points) have the smallest spread and the largest core among all N-point sets; due to Da-Lun Wang and Ping Wang (1977), proved by compression following Whipple (pf3a pp.20-24, with Lemma S on p.23). Theorems 7.2.1

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/theorem-7-2-1-3w/

Concept `theorem-7-2-1-3w`, type theorem.

# Theorem 7.2.1.3W (Wang-Wang theorem on the discrete torus)

In the discrete torus T(m_1,...,m_n) ordered by cross order, the standard sets (first N points) have the smallest spread and the largest core among all N-point sets; due to Da-Lun Wang and Ping Wang (1977), proved by compression following Whipple (pf3a pp.20-24, with Lemma S on p.23). Theorems 7.2.1.3K and M and Corollary C (the Clements-Lindstrom theorem, p.25) follow from it.

- **Record**: `theorem-7-2-1-3w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-1-3w.toml))
- **Type**: theorem
- **Aliases**: Wang and Wang's theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `v4f3:7.2.1.3:thm-W` (no unit record yet) |
| defined | v4f3 [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4f3/7.2.1.3/) |
| defined | pf3a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/pf3a/7.2.1.3/) |
| defined | `v4a:7.2.1.3:thm-W` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.3 Generating all combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/7.2.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Theorem 7.2.1.3K (Kruskal-Katona theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/theorem-7-2-1-3k/) | (observed) | pf3a p.20 |
| → generalises | [Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/theorem-7-2-1-3m/) | (observed) | pf3a p.20 |
| ← specialised by | [Theorem 7.2.1.3K (Kruskal-Katona theorem)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/theorem-7-2-1-3k/) | (observed) | pf3a p.20: K is a corollary of the Wang-Wang theorem |
| ← specialised by | [Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/concepts/theorem-7-2-1-3m/) | (observed) | pf3a p.20 |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4a.textxt:34`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#err4a-textxt-34) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/) | p. 374, a new sentence to be inserted after {\eq(67)} | new-text | New sentence after (67): each bound m_j is assumed to be at least 2 so that no component is identically zero. | (observed) |
| [`err4a.textxt:35`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/errata/#err4a-textxt-35) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/works/v4a/) | p. 376, in Theorem W | math | Hypothesis of Theorem W strengthened from m_1 <= ... <= m_n to 2 <= m_1 <= ... <= m_n. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-facets-second-reader: second reading of the facets on printed-work concepts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/crosswalk/printed-facets-second-reader/) | `research/crosswalk/printed-facets-second-reader/` | 3 observation, 1 counterexample, 1 obstruction | 2 |
| [concepts-combinations-partitions](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/concepts-combinations-partitions/) | `research/inventory/concepts-combinations-partitions/` | 3 observation, 1 oracle, 1 operation, 1 obstruction | 2 |
| [printed-7-2-1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/research/inventory/printed-7-2-1-concept-locators/) | `research/inventory/printed-7-2-1-concept-locators/` | 5  | 4 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-184/classifications/msc2020/) | [`05D05`](https://zbmath.org/classification/?q=cc%3A05D05) Extremal set theory | broader external class | (observed) | MSC_2020.csv ([`research/inventory/concepts-combinations-partitions/data/authority-pins.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-combinations-partitions/data/authority-pins.tsv)): code exists with this label; classification judgement; second reading 2026-12-08: code re-read in the authority (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked), which gives 'Extremal set theory'; match judged agree ([`research/crosswalk/printed-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/printed-facets-second-reader/data/judgements.tsv)) |
