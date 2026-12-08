# Theorem W (optimal orderings of read-once functions keep subformulas contiguous)

> If f = g(x1..xk) o h(x(k+1)..xn) is read-once, some ordering minimises both B(f^pi) and B(f^pi, f-bar^pi) and places x1..xk entirely first or entirely last; with (112)-(113) this yields optimum orderings in O(n).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/theorem-7-1-4w/

Concept `theorem-7-1-4w`, type theorem.

# Theorem W (optimal orderings of read-once functions keep subformulas contiguous)

If f = g(x1..xk) o h(x(k+1)..xn) is read-once, some ordering minimises both B(f^pi) and B(f^pi, f-bar^pi) and places x1..xk entirely first or entirely last; with (112)-(113) this yields optimum orderings in O(n).

- **Record**: `theorem-7-1-4w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-1-4w.toml))
- **Type**: theorem

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### Results

- **theorem** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/works/pf1b/7.1.4/), p. 44 (draft pagination); observed): For read-once f = g(x1..xk) o h(x(k+1)..xn) there is a permutation pi minimising B(f^pi) and B(f^pi, f-bar^pi) simultaneously in which {x1, ..., xk} occur either first or last.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/sources/#src-fasc1b-ps-gz) p.44
- **proof** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/works/pf1b/7.1.4/), p. 45 (draft pagination); observed): From any pi form the 'unshuffled' sigma that keeps the relative order within {1..k} and within {k+1..n} but puts one group first; exercise 166 shows B(f^sigma) \<= B(f^pi) and B(f^sigma, f-bar^sigma) \<= B(f^pi, f-bar^pi) in the appropriate cases.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/sources/#src-fasc1b-ps-gz) p.45

### History

- **history** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/works/pf1b/7.1.4/), p. 44 (draft pagination); observed): M. Sauerhoff, I. Wegener and R. Werchner.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/sources/#src-fasc1b-ps-gz) p.44

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/works/pf1b/7.1.4/) |
| defines (unit record) | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/works/v4f1/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Read-once function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/read-once-function/) | (observed) | pf1b p.44 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/sources/#src-fasc1b-ps-gz)) |
| ← required by | [Read-once function](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/concepts/read-once-function/) | (observed) | pf1b p.45 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/sources/#src-fasc1b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-1-boolean](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/research/crosswalk/wikidata-oeis-7-1-boolean/) | `research/crosswalk/wikidata-oeis-7-1-boolean/` | 4 observation | 10 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | related | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/classifications/wikidata/) | [`Q25305410`](https://www.wikidata.org/wiki/Q25305410) | related | (provisional) | Wikidata item 'Read-once function' (special type of Boolean function), enwiki sitelink en:Read-once_function, fetched from Special:EntityData rev 2568979653 2026-12-08T05:24:30Z ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); match strength is a classification judgement: optimal BDD orderings for read-once functions; the item is read-once functions |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-161/classifications/wikipedia/) | [`en:Read-once_function`](https://en.wikipedia.org/wiki/Read-once_function) | related | (provisional) | enwiki sitelink of Wikidata Q25305410 ([`research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-1-boolean/data/items-20261208.json)); same match as the item: optimal BDD orderings for read-once functions; the item is read-once functions |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
