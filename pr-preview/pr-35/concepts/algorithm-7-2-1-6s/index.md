# Algorithm 7.2.1.6S (All spanning trees)

> Visits all spanning trees of a connected multigraph in revolving-door order (each differs from its predecessor by one edge out, one in), implementing Feussner's contract/delete recursion on doubly linked arc lists with dancing-links deletion and a bridge test (M. J. Smith 1999).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/algorithm-7-2-1-6s/

Concept `algorithm-7-2-1-6s`, type algorithm.

# Algorithm 7.2.1.6S (All spanning trees)

Visits all spanning trees of a connected multigraph in revolving-door order (each differs from its predecessor by one edge out, one in), implementing Feussner's contract/delete recursion on doubly linked arc lists with dancing-links deletion and a bridge test (M. J. Smith 1999).

- **Record**: `algorithm-7-2-1-6s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6s.toml))
- **Type**: algorithm
- **Aliases**: Algorithm S (7.2.1.6), Smith's algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/7.2.1.6/), p. 24 (draft pagination); observed): Input: a connected loopless multigraph as doubly linked arc lists (each edge two mated arcs a, a XOR 1 with tip, name, next, prev and an undelete link; header node v-1 per vertex; degrees d_v). Output: every spanning tree a1...a_{n-1} once, each obtained from the previous by deleting one edge x and inserting e.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz) p.24; pp.23-25
- **assumption** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/7.2.1.6/), p. 24 (draft pagination); observed): Must keep the current graph connected, so a bridge is never deleted; the initial spanning tree (exercise 94) and the bridge test (exercise 95) are supplied separately.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz) p.24; exercises 94-95 p.41

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/7.2.1.6/), p. 23 (draft pagination); observed): Smith's recursion: to list S(G) starting with a tree containing a given near tree {e1,...,e_{n-2}}, list e1 + S(G/e1) starting from {e2,...,e_{n-2}}, then S(G\\e1) starting from the near tree formed by the last tree's other edges; the base n = 2 lists the parallel edges.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz) p.23
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/7.2.1.6/), p. 25 (draft pagination); observed): Level l contracts edge a_l by merging the smaller-degree endpoint's arc list into the other's (deleting parallel copies that would become loops, keeping them on a list for restoration), descends, and on return uncontracts and, unless the edge is a bridge, deletes it (stacked per level) and tries again; deletions use the dancing-links pair n_{p_a} \<- n_a, p_{n_a} \<- p_a and are undone in reverse.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz) p.25; steps S3, S7-S9; eqs. (51)-(52)

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/7.2.1.6/), p. 29 (draft pagination); observed): Table 5: from 794 mems for the path P10 to 3,759.58 M mems (37.6 per tree) for K10; poor on sparse graphs (cycle C100: 3556 mems per tree).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz) p.29; Table 5

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/7.2.1.6/), p. 23 (draft pagination); observed): Malcolm J. Smith, Master's thesis, University of Victoria (1999); Feussner's recursion dates from 1902.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz) p.23

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/works/pf4a/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/spanning-tree/) | (observed) | pf4a p.24 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/dancing-links/) | (observed) | pf4a p.24 eqs. (51)-(52) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz)) |
| → implements | [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/concepts/revolving-door-gray-code/) | (observed) | pf4a p.23: revolving-door order ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) | broader external class | (provisional) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) | related | (provisional) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-35/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10010917` | broader external class | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
