# Algorithm 7.2.1.6S (All spanning trees)

> Visits all spanning trees of a connected multigraph in revolving-door order (each differs from its predecessor by one edge out, one in), implementing Feussner's contract/delete recursion on doubly linked arc lists with dancing-links deletion and a bridge test (M. J. Smith 1999).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/algorithm-7-2-1-6s/

Concept `algorithm-7-2-1-6s`, type algorithm.

# Algorithm 7.2.1.6S (All spanning trees)

Visits all spanning trees of a connected multigraph in revolving-door order (each differs from its predecessor by one edge out, one in), implementing Feussner's contract/delete recursion on doubly linked arc lists with dancing-links deletion and a bridge test (M. J. Smith 1999).

- **Record**: `algorithm-7-2-1-6s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-1-6s.toml))
- **Type**: algorithm
- **Aliases**: Algorithm S (7.2.1.6), Smith's algorithm

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 24 (draft pagination); observed): Input: a connected loopless multigraph as doubly linked arc lists (each edge two mated arcs a, a XOR 1 with tip, name, next, prev and an undelete link; header node v-1 per vertex; degrees d_v). Output: every spanning tree a1...a_{n-1} once, each obtained from the previous by deleting one edge x and inserting e.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.24; pp.23-25
- **assumption** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 24 (draft pagination); observed): Must keep the current graph connected, so a bridge is never deleted; the initial spanning tree (exercise 94) and the bridge test (exercise 95) are supplied separately.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.24; exercises 94-95 p.41

### How it works

- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 23 (draft pagination); observed): Smith's recursion: to list S(G) starting with a tree containing a given near tree {e1,...,e_{n-2}}, list e1 + S(G/e1) starting from {e2,...,e_{n-2}}, then S(G\\e1) starting from the near tree formed by the last tree's other edges; the base n = 2 lists the parallel edges.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.23
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 25 (draft pagination); observed): Level l contracts edge a_l by merging the smaller-degree endpoint's arc list into the other's (deleting parallel copies that would become loops, keeping them on a list for restoration), descends, and on return uncontracts and, unless the edge is a bridge, deletes it (stacked per level) and tries again; deletions use the dancing-links pair n_{p_a} \<- n_a, p_{n_a} \<- p_a and are undone in reverse.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.25; steps S3, S7-S9; eqs. (51)-(52)
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 25 (draft pagination); observed): Operative form, state: a_1...a_{n-1} hold the current tree by level (a_1...a_{l-1} contracted into the tree, a_{l+1}...a_{n-1} a near tree of the contracted graph to be completed next), s_l is the top of level l's stack of deleted edges, x the previously inserted edge. Start with a_1...a_{n-1} any spanning tree, x = 0, l = 1, s_1 = 0 (if n = 2, go straight to the visiting loop with v = 1 and e the first arc of vertex 1).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.25; steps S1, S4; readback R3
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 25 (draft pagination); observed): Operative form, descend: at level l take e = a_{l+1} with endpoints u = t_e and v = t_{e XOR 1}, swapping so that u has the smaller degree (and replacing e by its mate). Contract e by merging u into v: walk u's arc list; an arc f with t_f = v is an edge parallel to e (or e itself): unlink f and its mate from their lists and push f on a chain stored in l_e; any other arc keeps its place but its mate's tip is redirected from u to v. Set d_v = d_u + d_v - 2(number removed), splice u's remaining list as a block right after v's header (u's header keeps pointers to the block's ends), record a_l = e, and go one level deeper (with an empty stack s_l) until only two vertices remain.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.25; steps S2-S4; readback R3
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 25 (draft pagination); observed): Operative form, visit and ascend: with two vertices left, every arc e on v's list joins them; for each in turn set a_{n-1} = e and visit (the first visit is the initial tree; each later one deletes x and inserts e), then x = e. Going up a level (stop at level 0), take e = a_l, u = t_e, v = t_{e XOR 1} and undo the contraction exactly: cut u's block back out of v's list, restore the mates' tips to u along u's list, re-link the chained parallel arcs (both arcs of each, in reverse order), and restore d_v.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.25; steps S5-S7; readback R3
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 25 (draft pagination); observed): Operative form, delete or backtrack: if e is now a bridge of the current graph, re-insert every edge on level l's stack (both arcs, restoring both degrees) and go up another level; otherwise set x = e, push e on s_l (l_e = old s_l), unlink both its arcs, decrement d_u and d_v, and descend again at the same level, so that the next trees avoid e.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.25; steps S8-S9; readback R3
- **method** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/exercises/), p. 67 (draft pagination); observed): Initial tree (answer 94): depth-first search from vertex 1 with a table b_1...b_n (b marks visited vertices and doubles as the return path), storing each tree arc into a_k for k = n-1 down to 1; reaching no more vertices before k = 0 means the graph is disconnected. Bridge test (answer 95): breadth-first search from u for v in the current graph without using e, with an arc table cleared afterwards; cheap shortcuts are d_u = 1 (certainly a bridge) and a second u - v edge on e's restored parallel chain (certainly not), the latter saving about 3% of the running time.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.67; answers 94-95 p.67; readback R3
- **construction** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 24 (draft pagination); observed): Representation (p.24): each edge u - v is a mated pair of arcs a and a XOR 1 (a for u -\> v, its mate for v -\> u); t_a is the tip (t_a = v, t_{a XOR 1} = u), i_a an optional edge name; arc a sits in u's circular doubly linked list (next n_a, previous p_a) whose header is arc v-1 for vertex v, recognisable by t = 0; d_v is the degree; l_a chains arcs on undo lists. Graph (48) is given this way with d = (2,3,3,2) and 14 arc nodes, arcs 4-13 being p, p, q, q, r, r, s, s, t, t.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.24; readback R3

### Cost and measurements

- **cost** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 29 (draft pagination); observed): Table 5: from 794 mems for the path P10 to 3,759.58 M mems (37.6 per tree) for K10; poor on sparse graphs (cycle C100: 3556 mems per tree).
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.29; Table 5

### History

- **history** ([pf4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/) [§7.2.1.6](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/), p. 23 (draft pagination); observed): Malcolm J. Smith, Master's thesis, University of Victoria (1999); Feussner's recursion dates from 1902.
  Evidence: [fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz) p.23

## Where it is treated

| How | Section |
|---|---|
| defined | pf4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/pf4a/7.2.1.6/) |
| defined | `v4f4:7.2.1.6:alg-S` (no unit record yet) |
| defined | `v4a:7.2.1.6:alg-S` (no unit record yet) |
| defines (unit record) | v4a [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4a/7.2.1.6/) |
| defines (unit record) | v4f4 [§7.2.1.6 Generating all trees](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f4/7.2.1.6/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Spanning trees of a graph](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/spanning-tree/) | (observed) | pf4a p.24 ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/dancing-links/) | (observed) | pf4a p.24 eqs. (51)-(52) ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz)) |
| → implements | [Revolving-door Gray code for combinations](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/concepts/revolving-door-gray-code/) | (observed) | pf4a p.23: revolving-door order ([fasc4a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/sources/#src-fasc4a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all4a-pre.ps.gz:207`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#all4a-pre-ps-gz-207) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4a/) | p. 464, line 2 | wording | The text before Algorithm S adds that everything is arranged in memory so that the following holds. | (observed) |
| [`err4a.textxt:42`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4a-textxt-42) | [v4a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4a/) | p. 464, line 2 of Algorithm S becomes two lines | wording | Line 2 of Algorithm S becomes two lines, adding that the trees come in revolving-door Gray code order. | (observed) |
| [`err4f4.textxt:15`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f4-textxt-15) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f4/) | p. 25, line 8 | bibliography | Corrects the year of Smith's master's thesis from 1999 to 1997 (draft page 22 gives 1999). | (observed) |
| [`err4f4.textxt:18`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f4-textxt-18) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f4/) | p. 31, notational changes in Table 5 | notation | Table 5 row labels switch from the times sign to the Cartesian-product symbol (P_4 x P_4 and so on), in line with the new graph notation of the preface note. | (observed) |
| [`err4f4.textxt:19`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f4-textxt-19) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f4/) | p. 31, in the column for Algorithm S in Table 5 | table | Corrects one cell of Table 5's Algorithm S column (draft page 28 shows the old value on the 4-cube row). | (observed) |
| [`err4f4.textxt:20`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/errata/#err4f4-textxt-20) | [v4f4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/works/v4f4/) | p. 31, in the column for Algorithm S$'$ in Table 5 | table | Corrects the unit prefix on one time in the S' column of Table 5 (draft page 28 prints 49.09 K). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf4a-facets-confirm: second reading of the pf4a (7.2.1.6) facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/pf4a-facets-confirm/) | `research/crosswalk/pf4a-facets-confirm/` | 3 observation, 1 obstruction | 1 |
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [wikidata-7-2-1-generation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/crosswalk/wikidata-7-2-1-generation/) | `research/crosswalk/wikidata-7-2-1-generation/` | 3 observation | 4 |
| [printed-v4f4-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/research/inventory/printed-v4f4-concept-locators/) | `research/inventory/printed-v4f4-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | broader external class | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/msc2020/) | [`05C05`](https://zbmath.org/classification/?q=cc%3A05C05) Trees | related | (observed) | code and label 'Trees' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: code and label re-read in the pinned file (MSC_2020.csv sha256 f7c889354c20…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10010917` | broader external class | (observed) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07: concept id and prefLabel path re-read in the pinned file (ACM CCS 2012 SKOS sha256 49f791172553…, fetched afresh, digest checked) and the match judged agree ([`research/crosswalk/pf4a-facets-confirm/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf4a-facets-confirm/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/wikidata/) | [`Q831672`](https://www.wikidata.org/wiki/Q831672) | related | (observed) | Wikidata item 'spanning tree' (subgraph of an undirected graph G that is a tree which includes all of the vertices of G), enwiki sitelink en:Spanning_tree, fetched from the Wikidata Query Service 2026-12-07T21:21:15Z ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); match strength is a classification judgement: the record's summary: visits all spanning trees of a connected multigraph; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'spanning tree' (subgraph of an undirected graph G that is a tree which includes all of the vertices of G), enwiki sitelink Spanning tree, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-176/classifications/wikipedia/) | [`en:Spanning_tree`](https://en.wikipedia.org/wiki/Spanning_tree) | related | (observed) | enwiki sitelink of Wikidata Q831672 ([`research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-7-2-1-generation/data/items-20261207.json)); same match as the item: the record's summary: visits all spanning trees of a connected multigraph; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Spanning tree' is an article, not a redirect, with wikibase_item=Q831672 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-1.json)); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
