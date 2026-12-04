#!/usr/bin/env python3
"""Concept records for Sections 7.4-7.4.1.2 (pre-fascicle 12a) and 7.5-7.5.1 (pre-fascicle 14a).

The data below were written by reading the pinned drafts (rendered locally from fasc12a.ps.gz and
fasc14a.ps.gz, digests checked) and the authorities' own responses saved in ../data/. Summaries
are our own words; statements of theorems are paraphrases for identification and use, not
transcriptions. Every relation and facet carries its standing and evidence.

Printed pages: pf12a printed page = PDF page - 4 (pp.1-16 text, 17-24 exercises/answers);
pf14a printed page = PDF page - 5 (p.0 is the 7.5 opening).

Usage: build_concepts.py REPO_ROOT   (writes inventory/concepts/<id>.toml for the ids below)
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
WD = json.loads((ROOT / "research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json").read_text())

MSC_PIN = ("inventory/vocabularies/msc2020/codes.tsv (from MSC_2020.csv, sha256 f7c88935...d3c78c, "
           "retrieved 2026-12-04): code and label verified there; the match strength is our judgement")


def p12(sec, page):
    return f"pf12a:{sec} p.{page} (sources/registry.tsv:fasc12a.ps.gz)"


def p14(sec, page):
    return f"pf14a:{sec} p.{page} (sources/registry.tsv:fasc14a.ps.gz)"


S2 = "7.4.1.2"


def msc(code, match="broadMatch", why=""):
    ev = MSC_PIN + (f"; {why}" if why else "")
    return dict(scheme="msc2020", code=code, match=match, standing="provisional", evidence=ev)


def wd(q, match="exactMatch", standing="observed", why=""):
    e = WD[q]
    ev = (f"Wikidata {q} rev {e['lastrevid']} (Special:EntityData, 2026-12-04; "
          f"research/inventory/concepts-graph-traversal-matching/data/wikidata-entities.json): "
          f"label '{e['label']}', description '{e['description']}'")
    if why:
        ev += f"; {why}"
    return dict(scheme="wikidata", code=q, match=match, standing=standing, evidence=ev)


def wp(title, q, match="exactMatch", standing="observed", why=""):
    ev = f"enwiki sitelink of Wikidata {q} (rev {WD[q]['lastrevid']}), title resolved by the Wikipedia API on 2026-12-04"
    if why:
        ev += f"; {why}"
    return dict(scheme="wikipedia", code="en:" + title.replace(" ", "_"), match=match, standing=standing, evidence=ev)


def mw(page, match, standing, why):
    return dict(scheme="mathworld", code=page, match=match, standing=standing,
                evidence=f"https://mathworld.wolfram.com/{page}.html read 2026-12-04 (page description): {why}")


def dads(page, match, standing, why):
    return dict(scheme="nist-dads", code=page, match=match, standing=standing,
                evidence=f"https://xlinux.nist.gov/dads/HTML/{page}.html read 2026-12-04 (Definition): {why}")


def rel(r, to, standing, evidence):
    return dict(rel=r, to=to, standing=standing, evidence=evidence)


C = {}


def concept(id, label, type, summary, defined_in=(), occurs_in=(), aliases=(), relations=(), facets=()):
    C[id] = dict(id=id, label=label, aliases=list(aliases), type=type, summary=" ".join(summary.split()),
                 defined_in=list(defined_in), occurs_in=list(occurs_in), relations=list(relations),
                 facets=list(facets))


# ---------------------------------------------------------------- 7.4.1.1 connectivity, union-find

concept(
    "connected-component", "Connected component (of a graph)", "mathematical-object",
    """Vertex w is reachable from v when w = v or some path runs from v to w; reachability is an
    equivalence relation and its classes are the connected components. A graph is connected when
    it is nonempty and has a single component (the empty graph is deliberately not connected, as 1
    is not prime). Equivalently, every split of the vertices into two nonempty parts is crossed by an
    edge. When edges arrive one at a time as individual equivalences, Algorithm 2.3.3E already
    computes the components, which is the starting point of the union-find algorithms of 7.4.1.1.""",
    defined_in=["pf12a:7.4.1.1"], occurs_in=["pf12a:7.4.1.2"],
    aliases=["component", "connected components"],
    facets=[
        wd("Q2997928"),
        wp("Component (graph theory)", "Q2997928"),
        msc("05C40", why="05C40 Connectivity"),
    ])

concept(
    "union-find", "Union-find algorithms", "algorithm",
    """Algorithms that maintain a partition of a set under merging of blocks and answer whether two
    elements lie in the same block. Planned as Section 7.4.1.1, which in pre-fascicle 12a is
    barely started (an opening and one exercise): it introduces connectivity as the first
    application, observing that edges given one at a time are individual equivalences, so Algorithm
    2.3.3E already determines the connected components, and announces several improvements and the
    history of union-find. Also indexed in 7.2.2.8's Enigma analysis.""",
    occurs_in=["pf9b:7.2.2.8", "pf12a:7.4.1.1"],
    aliases=["disjoint-set union", "union-find structure"],
    relations=[
        rel("applied-to", "enigma-machine", "provisional", "pf9b p.7 margin index hints: union-find algorithm"),
        rel("applied-to", "connected-component", "observed",
            p12("7.4.1.1", 1) + ": Algorithm 2.3.3E regarded as an algorithm to determine the connected components of a graph given as individual equivalences"),
    ],
    facets=[
        wd("Q1259393", match="closeMatch",
           why="the item is the data structure; Knuth's record is the family of algorithms operating on it"),
        wp("Disjoint-set data structure", "Q1259393", match="closeMatch"),
        msc("68P05", why="68P05 Data structures"),
    ])

# ---------------------------------------------------------------- 7.4.1.2 traversal

concept(
    "graph-search", "Digraph search (visiting every vertex and arc)", "problem",
    """The task of 7.4.1.2: visit every vertex and every arc of a given digraph, an undirected graph
    being the case in which each edge is a pair of opposite arcs. It resembles forest traversal but
    must cope with cycles, so a vertex must not be processed twice. Knuth's inputs are digraphs in
    Stanford GraphBase format (vertices with ARCS lists; arcs with TIP and NEXT); Algorithm
    7.4.1.2Q solves it with a stack in an arbitrary order, depth-first search (Algorithm 7.4.1.2D)
    in a recursive order that also yields a spanning forest. Nilsson's 'state spaces' in artificial
    intelligence are the historical setting of the term depth-first search.""",
    defined_in=["pf12a:7.4.1.2"],
    aliases=["graph traversal", "digraph traversal"],
    facets=[
        wd("Q907955", match="closeMatch", why="checking each vertex; Knuth's task also visits every arc"),
        wp("Graph traversal", "Q907955", match="closeMatch"),
        msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)"),
        msc("68R10", why="68R10 Graph theory (including graph drawing) in computer science"),
    ])

concept(
    "depth-first-search", "Depth-first search", "technique",
    """Traverse a digraph by always continuing from the most recently discovered vertex that still
    has unexamined arcs, moving only along arcs and retreating along the arc by which a vertex was
    entered. The arcs that lead to newly discovered vertices form an oriented spanning forest, which
    Knuth calls the depth-first jungle, and vertices are discovered in its preorder; recording
    preorder and postorder ranks (PRE, POST) classifies every other arc as a back arc, forward arc,
    cross arc or loop (Theorem 7.4.1.2D). The jungle depends on the order of vertices and arcs, not
    on the graph alone, yet that choice hardly affects the efficiency of algorithms built on it
    (strong components, weak components, bicomponents). Each vertex goes unseen, then active,
    then explored.""",
    defined_in=["pf12a:7.4.1.2"],
    aliases=["DFS", "depth-first traversal", "depth-first jungle (the forest it builds)"],
    relations=[
        rel("applied-to", "graph-search", "observed", p12(S2, 4) + ": depth-first search introduced as a better way to do the traversal of Algorithm Q"),
        rel("attributed-to", "person:nils-nilsson", "observed", p12(S2, 16) + ": the term introduced by Nilsson (1969), popularised in his 1971 book"),
        rel("attributed-to", "person:charles-pierre-tremaux", "observed", p12(S2, 16) + ": the connected undirected case devised by Trémaux in the 19th century (via Lucas 1882); first proved valid by König (1936)"),
        rel("attributed-to", "person:john-hopcroft", "observed", p12(S2, 16) + ": its usefulness for graph algorithms discovered by Hopcroft and Tarjan"),
        rel("attributed-to", "person:robert-e-tarjan", "observed", p12(S2, 16) + ": its usefulness for graph algorithms discovered by Hopcroft and Tarjan"),
    ],
    facets=[
        wd("Q816319"),
        wp("Depth-first search", "Q816319"),
        dads("depthfirst", "exactMatch", "observed", "a search that considers a vertex's outgoing edges before its siblings"),
        mw("Depth-FirstTraversal", "closeMatch", "observed", "MathWorld describes depth-first traversal of a tree and cites Tarjan (1972) and Hopcroft and Tarjan (1973) for graphs"),
        msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)"),
        msc("68R10", why="68R10 Graph theory (including graph drawing) in computer science"),
    ])

concept(
    "algorithm-7-4-1-2q", "Algorithm 7.4.1.2Q (Quick digraph search)", "algorithm",
    """Marks every vertex and visits every arc of a Stanford GraphBase digraph with a single utility
    field MARK per vertex: the stack of vertices seen but not yet explored is threaded through the
    MARK fields themselves, so a nonnull MARK doubles as the seen flag, and roots are tried in
    decreasing vertex order with a sentinel SENT. Fewer than 3m+5n memory accesses for m arcs and n
    vertices (exercise 5). Its weakness is the order: popping a stacked vertex teleports the search,
    so the visiting order has no clean recursive characterization, which is why depth-first search
    (Algorithm 7.4.1.2D) supersedes it; Nilsson's early methods resembled it.""",
    defined_in=["pf12a:7.4.1.2:alg-Q"],
    relations=[
        rel("solves", "graph-search", "observed", p12(S2, 3) + ": marks every vertex and visits every arc of g"),
    ],
    facets=[
        wd("Q907955", match="broadMatch", standing="provisional", why="graph traversal is broader; our judgement"),
        msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)"),
    ])

concept(
    "algorithm-7-4-1-2d", "Algorithm 7.4.1.2D (Depth-first search)", "algorithm",
    """Given a Stanford GraphBase digraph, builds the depth-first spanning forest (PARENT, with the
    sentinel SENT marking roots) and assigns preorder and postorder ranks PRE and POST, moving only
    along arcs: step D7 descends to a newly discovered vertex, D4 and D8 retreat to the parent and
    resume its saved arc pointer ARC, and D6 skips arcs to vertices already seen. Roots are tried in
    decreasing vertex order. Every vertex and arc is examined once. It is the skeleton that
    Algorithm 7.4.1.2T extends to strong components.""",
    defined_in=["pf12a:7.4.1.2:alg-D"],
    relations=[
        rel("implements", "depth-first-search", "observed", p12(S2, 4)),
        rel("solves", "graph-search", "observed", p12(S2, 4) + ": traverses g and constructs an oriented spanning forest"),
    ],
    facets=[
        wd("Q816319", match="closeMatch", standing="provisional", why="the item is the technique; this is Knuth's formulation of it"),
        msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)"),
    ])

concept(
    "theorem-7-4-1-2d", "Theorem 7.4.1.2D (classifying nontree arcs by PRE and POST)", "theorem",
    """After a depth-first search, a nontree arc v->u is a back arc exactly when PRE(v) > PRE(u) and
    POST(v) < POST(u), a forward arc exactly when PRE(v) < PRE(u) and POST(v) > POST(u), and a cross
    arc exactly when both ranks of v exceed those of u; the fourth combination cannot occur. The
    proof follows a vertex from unseen to active to explored and uses the characterization of
    ancestry by preorder and postorder (exercise 2.3.2-20), completed in exercise 18.""",
    defined_in=["pf12a:7.4.1.2:thm-D"],
    relations=[
        rel("analyses", "algorithm-7-4-1-2d", "observed", p12(S2, 6)),
        rel("requires", "depth-first-search", "observed", p12(S2, 6)),
    ],
    facets=[msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)")])

# ---------------------------------------------------------------- strong components

concept(
    "strong-component", "Strong component", "mathematical-object",
    """Vertices u and v of a digraph are in the same strong component when each is reachable from
    the other; a digraph with one strong component is strongly connected. Loops and forward arcs do
    not affect them. Shrinking oriented cycles to points until none remain leaves the strong
    components as the vertices of an acyclic digraph, which always has a sink component with no arcs
    leaving it; removing a sink component and recursing gives the components, and Tarjan's method
    (Algorithm 7.4.1.2T) recognizes sink components on the fly during depth-first search. Strong
    components are partially ordered by reachability; weak components are the coarser, totally
    ordered counterpart. Term 'strongly connected' from Harary (1955), after Robbins (1939) and
    Luce (1952).""",
    defined_in=["pf12a:7.4.1.2"],
    aliases=["strongly connected component", "SCC", "strong equivalence class"],
    relations=[
        rel("generalises", "connected-component", "provisional",
            p12(S2, 3) + " treats an undirected graph as a digraph with each edge as two opposite arcs, so mutual reachability there is reachability; the relation is our reading"),
        rel("attributed-to", "person:frank-harary", "observed", p12(S2, 16) + ": the term 'strongly connected' introduced by Harary (1955)"),
    ],
    facets=[
        wd("Q2003238"),
        wp("Strongly connected component", "Q2003238"),
        mw("StronglyConnectedComponent", "exactMatch", "observed", "maximal subdigraph with a directed path between every ordered pair of distinct vertices"),
        dads("stronglyConnectedCompo", "exactMatch", "observed", "maximal subgraph in which every vertex is reachable from every other"),
        msc("05C40", why="05C40 Connectivity"),
        msc("05C20", why="05C20 Directed graphs (digraphs), tournaments"),
    ])

concept(
    "lemma-7-4-1-2s", "Lemma 7.4.1.2S (structure of the unsettled vertices)", "theorem",
    """During a depth-first search for strong components, list the vertices that are seen but not yet
    settled in preorder. In the digraph of arcs seen so far among them, each strong component is a
    consecutive interval of the list whose leftmost element (its leader) is still active;
    consecutive components are joined by exactly one tree arc, from the rightmost active vertex of
    one to the leader of the next, so the components form a path; every other arc stays inside a
    component. The invariant is maintained by the four events of the search (finish a vertex, ignore
    an arc, merge a suffix of components, discover a vertex). Based largely on Dijkstra's ideas in A
    Discipline of Programming (1976), Chapter 25.""",
    defined_in=["pf12a:7.4.1.2:lemma-S"],
    relations=[
        rel("analyses", "algorithm-7-4-1-2t", "observed", p12(S2, 8) + "-9: the structure that 'almost gives' the efficient algorithm"),
        rel("requires", "depth-first-search", "observed", p12(S2, 8)),
        rel("requires", "strong-component", "observed", p12(S2, 8)),
        rel("attributed-to", "person:edsger-w-dijkstra", "observed", p12(S2, 16) + ": Lemma S based largely on Dijkstra (1976), Chapter 25"),
    ],
    facets=[msc("05C40", why="05C40 Connectivity")])

concept(
    "corollary-7-4-1-2s", "Corollary 7.4.1.2S (strong components as forest pieces)", "theorem",
    """Let v_j be the preorder-first vertex of the j-th strong component, numbering the components so
    that POST(v_1) < ... < POST(v_s). Then component C_j consists of the descendants of v_j in the
    depth-first forest that are not descendants of v_1, ..., v_(j-1). Equivalently, deleting the
    forest arcs that enter v_1, ..., v_s cuts the forest into pieces that are exactly the strong
    components.""",
    defined_in=["pf12a:7.4.1.2:cor-S"],
    relations=[
        rel("requires", "lemma-7-4-1-2s", "observed", p12(S2, 9) + ": stated directly after the proof of Lemma S, as its corollary"),
        rel("requires", "strong-component", "observed", p12(S2, 9)),
        rel("requires", "connected-component", "observed", p12(S2, 9) + ": the parenthetical restatement in terms of connected components"),
    ],
    facets=[msc("05C40", why="05C40 Connectivity")])

concept(
    "theorem-7-4-1-2t", "Theorem 7.4.1.2T (LOW = PRE identifies a sink-component leader)", "theorem",
    """When vertex v becomes inactive during a depth-first search for strong components, v is the
    leader of the current sink component exactly when LOW(v) = PRE(v). Here, while v is seen and
    unsettled, LOW(v) is the least preorder rank of an unsettled vertex reached from v by a
    'downpath', an oriented path whose arcs matured in reverse order along it (a tree arc matures
    when its head becomes inactive, a nontree arc when first seen); at most one LOW changes per step.
    Knuth calls it Tarjan's 'secret sauce'; proof in exercise 60. Tarjan's original 1972 LOW was
    defined differently; this version follows Eve and Kurki-Suonio (1977).""",
    defined_in=["pf12a:7.4.1.2:thm-T"],
    relations=[
        rel("analyses", "algorithm-7-4-1-2t", "observed", p12(S2, 10) + ": step T7 refers to Theorem T"),
        rel("requires", "lemma-7-4-1-2s", "provisional", p12(S2, 9) + ": LOW is introduced as the ingredient missing from Lemma S's structure; the dependency is our reading"),
        rel("attributed-to", "person:robert-e-tarjan", "observed", p12(S2, 9)),
    ],
    facets=[msc("05C40", why="05C40 Connectivity"), msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)")])

concept(
    "algorithm-7-4-1-2t", "Algorithm 7.4.1.2T (Strong components)", "algorithm",
    """Tarjan's one-pass method: a depth-first search that keeps the inactive but unsettled vertices
    on a stack (top SINK, linked through LINK) and, when a vertex finishes with LOW = PRE
    (Theorem 7.4.1.2T), pops it together with its unsettled descendants as a new strong component,
    setting REP to SENT plus the leader for each, so REP(v) = REP(w) at the end exactly when v and w
    are strongly connected. This draft stores only whether LOW = PRE (in LINK) and keeps LOW itself
    in REP, a space saving Tarjan noticed in 2021. At most 6m+14n memory accesses (exercise 63); it
    may stop before seeing every arc once the last component is known (step T6). Components emerge
    in reverse topological order, so on an acyclic digraph it is a backwards topological sort. Knuth
    names it the algorithm he loves best. Precursor in Tarjan, SICOMP 1 (1972); earlier, less
    efficient methods by Sargent and Westerberg (1964), Leifman (1966), Purdom (1970), Munro (1971).
    The preface points to the CWEB program tarjan-strong.w.""",
    defined_in=["pf12a:7.4.1.2:alg-T"],
    aliases=["Tarjan's strongly connected components algorithm", "Tarjan's algorithm for strong components"],
    relations=[
        rel("solves", "strong-component", "observed", p12(S2, 10)),
        rel("implements", "depth-first-search", "observed", p12(S2, 6) + ": strong components found during a depth-first search by modest changes to Algorithm D"),
        rel("attributed-to", "person:robert-e-tarjan", "observed", p12(S2, 6) + "; p.16 historical notes"),
    ],
    facets=[
        wd("Q1972285"),
        wp("Tarjan's strongly connected components algorithm", "Q1972285"),
        dict(scheme="acm-ccs-2012", code="10010917", match="broadMatch", standing="provisional",
             evidence=f"Wikidata Q1972285 rev {WD['Q1972285']['lastrevid']} property P2179 (ACM CCS id); not checked in the CCS 2012 SKOS file, which was not reachable (dl.acm.org refused, 2026-12-04); match strength our judgement"),
        msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)"),
        msc("68R10", why="68R10 Graph theory (including graph drawing) in computer science"),
        msc("05C40", match="relatedMatch", why="05C40 Connectivity"),
    ])

# ---------------------------------------------------------------- weak components

concept(
    "weak-component", "Weak component (Knuth's sense)", "mathematical-object",
    """Call vertices weakly equivalent when a chain links them in which each step joins two vertices
    that are either mutually reachable or mutually unreachable. The classes, the weak components,
    are unions of strong components and are totally ordered by reachability (every vertex of an
    earlier one reaches every vertex of a later one): the finest vertex partition with that
    property, just as strong components are the finest partially ordered by it. A digraph is weakly
    connected when it has one weak component; by Lemma 7.4.1.2W, exactly when no split into L and R
    has all of R reachable from all of L and nothing of L reachable from R. On the dag of strong
    components, adjacent weak components are joined by arcs from every sink of one to every source
    of the next. Warning: many authors (MathWorld among them) use 'weakly connected component' for
    the components of the underlying undirected graph; Knuth calls those undirected components.""",
    defined_in=["pf12a:7.4.1.2"],
    aliases=["weak equivalence class", "weakly connected (digraph with one weak component)"],
    relations=[
        rel("requires", "strong-component", "observed", p12(S2, 11) + ": weak equivalence is built from strong equivalence and mutual unreachability"),
    ],
    facets=[
        wd("Q110612946"),
        wp("Weak component", "Q110612946",
           why="article lead (rev 1354582825, 2026-05-17) read 2026-12-04: partition of a digraph's vertices into subsets totally ordered by reachability, the finest such"),
        mw("WeaklyConnectedComponent", "relatedMatch", "observed",
           "MathWorld's weakly connected component uses undirected paths, which Knuth explicitly distinguishes as 'undirected components' (pf12a p.11); not the same notion"),
        msc("05C40", why="05C40 Connectivity"),
        msc("05C20", why="05C20 Directed graphs (digraphs), tournaments"),
    ])

concept(
    "lemma-7-4-1-2w", "Lemma 7.4.1.2W (weak connectivity by cuts)", "theorem",
    """A nonempty digraph is weakly connected exactly when its vertices cannot be split into two
    nonempty parts L and R such that every vertex of R is reachable from every vertex of L while no
    vertex of L is reachable from any vertex of R. (The second condition alone characterizes
    ordinary connectedness of undirected graphs.) Consequence noted in the text: a weak component
    with more than one vertex has at least two sources and two sinks. Proved in exercise 84, among
    alternative definitions in exercises 80-85.""",
    defined_in=["pf12a:7.4.1.2:lemma-W"],
    relations=[
        rel("requires", "weak-component", "observed", p12(S2, 12)),
    ],
    facets=[msc("05C40", why="05C40 Connectivity")])

concept(
    "algorithm-7-4-1-2w", "Algorithm 7.4.1.2W (Weak components)", "algorithm",
    """Extends Algorithm 7.4.1.2T (its steps W1-W8 replace step T8) so that the weak components are
    found in the same pass, still in O(m+n). Because T discovers strong components from right to
    left in topological order, each newly found component acts like a new vertex inserted at the
    left of the current dag of weak components, and the case analysis of where it lands needs only
    the sources of each weak component. Extra vertex fields: WLINK (leader of the next weak
    component), SRC (next source), one-bit HIT and WHIT (keep the time linear), SRANK (serial number
    of a strong component in topological order). At the end all vertices are linked so that every
    strong and every weak component is consecutive, led by its leader. After Tarjan, Information
    Processing Letters 3 (1974). The preface points to the CWEB program tarjan-strong-and-weak.w.""",
    defined_in=["pf12a:7.4.1.2:alg-W"],
    relations=[
        rel("variant-of", "algorithm-7-4-1-2t", "observed", p12(S2, 14) + ": extends Algorithm T; steps W1-W8 take the place of T8"),
        rel("solves", "weak-component", "observed", p12(S2, 14)),
        rel("solves", "strong-component", "observed", p12(S2, 14) + ": identifies the weak components while still finding the strong ones"),
        rel("attributed-to", "person:robert-e-tarjan", "observed", p12(S2, 13) + ": Tarjan, IPL 3 (1974), 13-15"),
    ],
    facets=[msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)"), msc("05C40", match="relatedMatch", why="05C40 Connectivity")])

concept(
    "biconnected-component", "Biconnected component (bicomponent)", "mathematical-object",
    """Named in pre-fascicle 12a only as the subject of a planned major algorithm, Algorithm
    7.4.1.2B, the Hopcroft-Tarjan method for bicomponents; the subsection 'Biconnected components'
    has a heading and an epigraph but no text yet, and no definition is given. The historical notes
    credit Hopcroft and Tarjan's discovery of Algorithm B with revealing how useful depth-first
    search is for graph algorithms. External mappings are therefore presumptive until the
    definition appears.""",
    occurs_in=["pf12a:7.4.1.2"],
    aliases=["bicomponent", "block (graph theory)", "2-connected component"],
    relations=[
        rel("attributed-to", "person:john-hopcroft", "observed", p12(S2, 15) + ": 'the Hopcroft-Tarjan [algorithm] for bicomponents'"),
        rel("attributed-to", "person:robert-e-tarjan", "observed", p12(S2, 15)),
    ],
    facets=[
        wd("Q25439959", standing="provisional", why="Knuth gives no definition yet; the identification rests on the name"),
        wp("Biconnected component", "Q25439959", standing="provisional"),
        mw("Block", "closeMatch", "provisional", "graph block, a maximal connected subgraph without a cut vertex"),
        dads("biconnectedComponent", "exactMatch", "provisional", "maximal set of edges whose induced subgraph cannot be disconnected by deleting a vertex"),
        msc("05C40", why="05C40 Connectivity"),
    ])

# ---------------------------------------------------------------- 7.5.1 bipartite matching

S5 = "7.5.1"

concept(
    "bipartite-matching", "Maximum bipartite matching", "problem",
    """In a bipartite graph every edge joins the two parts (equivalently, a binary relation between
    two sets, or a 0-1 matrix); a matching is a set of edges with no common vertex (in the matrix,
    1s in distinct rows and columns). The problem is to find a maximum matching, one of largest
    possible cardinality, as opposed to a maximal one that no edge can extend, which greedy choice
    finds easily: in Knuth's puzzle of the 60 two-letter US postal codes, greedy pairing gives 16
    codes with distinct first and distinct last letters, while 18 is possible. Knuth calls the two
    parts girls and boys, partners mates, and unmatched vertices free. A maximum matching is
    certified by an independent set of size M + N - (matching size) (exercise 10).""",
    defined_in=["pf14a:7.5.1"],
    aliases=["maximum cardinality bipartite matching", "bipartite matching problem", "maximum matching"],
    relations=[],
    facets=[
        wd("Q65088751", match="broadMatch", why="the item is maximum cardinality matching in general graphs; Knuth's problem is its bipartite case"),
        wd("Q1065144", match="broadMatch", why="matching as an edge set; Knuth's record is the optimisation problem"),
        wp("Maximum-cardinality matching", "Q65088751", match="broadMatch"),
        mw("Matching", "broadMatch", "observed", "independent edge set on a graph"),
        dads("matching", "broadMatch", "observed", "a subgraph in which every vertex has degree at most one, or the problem of finding one"),
        msc("05C70", why="05C70 Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)"),
        msc("05D15", why="05D15 Transversal (matching) theory"),
        msc("68R10", why="68R10 Graph theory (including graph drawing) in computer science"),
    ])

concept(
    "augmenting-path", "Augmenting paths", "technique",
    """Given a matching M', an augmenting path joins two vertices left free by M' and alternates
    between edges outside and inside M'; exchanging its edges gives a matching with one more edge.
    Berge's observation: the union of two matchings breaks into isolated points, even cycles and
    alternating paths, so if a maximum matching has s edges and M' has s' there are at least s - s'
    vertex-disjoint augmenting paths; hence M' is maximum exactly when none exists. Hopcroft and
    Karp work with shortest augmenting paths (SAPs), all found at once as the top-to-bottom paths of
    a layered dag built breadth-first from the free girls.""",
    defined_in=["pf14a:7.5.1"],
    aliases=["alternating path (augmenting)", "SAP (shortest augmenting path)", "Berge's lemma"],
    relations=[
        rel("applied-to", "bipartite-matching", "observed", p14(S5, 1)),
        rel("attributed-to", "person:claude-berge", "observed", p14(S5, 1) + ": Berge, PNAS 43 (1957)"),
    ],
    facets=[
        wd("Q552367", match="relatedMatch", why="Berge's lemma is the theorem that a matching is maximum iff it has no augmenting path; the item is the theorem, this record the technique"),
        wp("Berge's theorem", "Q552367", match="relatedMatch"),
        msc("05C70", why="05C70 Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)"),
    ])

concept(
    "algorithm-7-5-1h", "Algorithm 7.5.1H (Maximum bipartite matching)", "algorithm",
    """Hopcroft and Karp's method, SICOMP 2 (1973). Start from any maximal matching (H1), then repeat
    rounds: build breadth-first, from the free girls, a layered dag whose paths from the special top
    node to the bottom node are exactly the current shortest augmenting paths (H2-H10); then
    dismantle it depth-first, augmenting along vertex-disjoint SAPs and deleting their vertices,
    which provably loses no other augmenting path of that length (H11-H17; exercise 5). Stop when a
    round finds none. Input: sparse edge nodes (GTIP, BTIP, GNEXT, BNEXT); output: the GMATE and
    BMATE tables. On termination the data certify optimality: girls in the final dag plus boys
    outside it form a maximum independent set. Time O((M+N+E) sqrt(s)) (Corollary 7.5.1K), and in
    practice close to O(E) because long SAPs are rare (Motwani); empirically better with fewer girls
    than boys (Stappers). Dinitz's max-flow algorithm, as improved by Even and Itai, is essentially
    equivalent when a maximum flow is a maximum bipartite matching.""",
    defined_in=["pf14a:7.5.1:alg-H"],
    aliases=["Hopcroft-Karp algorithm", "Hopcroft–Karp algorithm"],
    relations=[
        rel("solves", "bipartite-matching", "observed", p14(S5, 4)),
        rel("implements", "augmenting-path", "observed", p14(S5, 2) + "-5"),
        rel("attributed-to", "person:john-hopcroft", "observed", p14(S5, 2) + "; exercise 6 (p.8) calls it Hopcroft and Karp's Algorithm H"),
        rel("attributed-to", "person:richard-m-karp", "observed", p14(S5, 2)),
    ],
    facets=[
        wd("Q1516988"),
        wp("Hopcroft–Karp algorithm", "Q1516988"),
        wd("Q730933", match="relatedMatch", standing="provisional",
           why=p14(S5, 7) + ": Dinitz's algorithm (with Even and Itai's improvements) essentially equivalent in the matching case; our mapping"),
        msc("05C70", why="05C70 Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)"),
        msc("05C85", why="05C85 Graph algorithms (graph-theoretic aspects)"),
        msc("68R10", why="68R10 Graph theory (including graph drawing) in computer science"),
    ])

concept(
    "theorem-7-5-1h", "Theorem 7.5.1H (shortest augmenting paths are good augmenters)", "theorem",
    """Let s be the size of a maximum matching. When Algorithm 7.5.1H has exhausted the dag whose
    augmenting paths have length 2L - 1 (r = 0 in step H11), the current matching has at least
    L/(L+1) times s edges: there are at least s - s' disjoint augmenting paths, each containing at
    least L + 1 edges of a maximum matching. Label clash in this draft: p.6 says that other sections
    refer to the marriage theorem as 'Theorem 7.5.1H', while the head printed on p.5 is this bound;
    the two uses of the label are different statements.""",
    defined_in=["pf14a:7.5.1:thm-H"],
    relations=[
        rel("analyses", "algorithm-7-5-1h", "observed", p14(S5, 5)),
        rel("requires", "augmenting-path", "observed", p14(S5, 5)),
    ],
    facets=[msc("05C70", why="05C70 Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)"),
            msc("68W40", match="relatedMatch", why="68W40 Analysis of algorithms")])

concept(
    "corollary-7-5-1k", "Corollary 7.5.1K (running time of Algorithm H)", "theorem",
    """Algorithm 7.5.1H finds a maximum matching of size s in O((M+N+E) sqrt(s)) time for M girls,
    N boys and E edges: each build-and-dismantle round costs O(M+N+E), L grows every round, and once
    L exceeds sqrt(s) the matching is within sqrt(s) of maximum, so about sqrt(s) further rounds
    finish. Inputs that force anything like sqrt(s) rounds are hard to construct (exercise 15).""",
    defined_in=["pf14a:7.5.1:cor-K"],
    relations=[
        rel("analyses", "algorithm-7-5-1h", "observed", p14(S5, 5)),
        rel("requires", "theorem-7-5-1h", "observed", p14(S5, 5) + ": the proof applies Theorem H's bound"),
    ],
    facets=[msc("68W40", why="68W40 Analysis of algorithms"), msc("05C85", match="relatedMatch", why="05C85 Graph algorithms (graph-theoretic aspects)")])

concept(
    "halls-marriage-theorem", "Marriage theorem (Hall)", "theorem",
    """A perfect matching exists exactly when no k boys together have fewer than k potential mates.
    Pre-fascicle 14a has not yet written it up: a placeholder paragraph (p.6) says it will be
    mentioned and that other sections cite it as Theorem 7.5.1H, with the corollaries Theorem 7.5.1E
    (every regular bipartite graph has a perfect matching) and Theorem 7.5.1L (every m x n Latin
    rectangle with m < n completes to an n x n Latin square). The name Hall is from the external
    authorities; the draft says 'marriage theorem'. See the label clash noted on
    theorem-7-5-1h.""",
    occurs_in=["pf14a:7.5.1"],
    aliases=["Hall's marriage theorem", "Hall's theorem", "Theorem 7.5.1H (as cited elsewhere)"],
    relations=[
        rel("requires", "bipartite-matching", "observed", p14(S5, 6)),
    ],
    facets=[
        wd("Q536640"),
        wp("Hall's marriage theorem", "Q536640"),
        mw("HallsTheorem", "closeMatch", "observed", "stated for systems of distinct representatives, an equivalent formulation"),
        msc("05D15", why="05D15 Transversal (matching) theory"),
        msc("05C70", why="05C70 Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)"),
    ])


# ---------------------------------------------------------------- emit

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def inline(d):
    return "{ " + ", ".join(f"{k} = {q(v)}" for k, v in d.items()) + " }"


def emit(c, known):
    lines = [f"id = {q(c['id'])}", f"label = {q(c['label'])}",
             "aliases = [" + ", ".join(q(a) for a in c["aliases"]) + "]",
             f"type = {q(c['type'])}", f'summary = """{c["summary"]}"""',
             "defined_in = [" + ", ".join(q(a) for a in c["defined_in"]) + "]",
             "occurs_in = [" + ", ".join(q(a) for a in c["occurs_in"]) + "]",
             "relations = [", ",\n".join("  " + inline(r) for r in c["relations"]), "]",
             "facets = [", ",\n".join("  " + inline(f) for f in c["facets"]), "]",
             'merged_into = ""']
    missing = sorted({r["to"] for r in c["relations"] if r["to"] not in known})
    lines.append("# targets not (yet) recorded as concepts: " + (", ".join(missing) or "none"))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    assert '"""' not in "".join(c["summary"] for c in C.values())
    existing = {p.stem for p in (ROOT / "inventory/concepts").glob("*.toml")}
    known = existing | set(C)
    for c in C.values():
        (ROOT / "inventory/concepts" / f"{c['id']}.toml").write_text(emit(c, known))
    print(len(C), "records written")
