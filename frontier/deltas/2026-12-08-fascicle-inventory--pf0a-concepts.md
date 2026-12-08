claim: fascicle-inventory--pf0a-concepts
by: claude-code
outcome: done
evidence: research/inventory/pf0a-concepts/; inventory/concepts/; inventory/units/pf0a/7.toml

Pre-fascicle 0a, the draft of Section 7, now has its concept layer. Sixteen concepts it defines had no record: graph (with its vocabulary of subgraphs, isomorphism, degree, girth, distance, components, Steiner trees, multigraphs), directed graph (walks, adjacency-matrix powers), orthogonal latin squares (transversals and Parker's two-phase exact-cover method), the SGB five-letter words and the graphs words(n,l,t,s), the Stanford GraphBase representation and generators, graph coloring, bipartite graph, Theorem 7B, Algorithm 7B, graph algebra (complement, line graph, sums, joins, five products), graphical degree sequences, Algorithm 7H, Lemma 7M, Corollary 7H, hypergraph, and independent sets with covers and the numbers alpha, chi and omega. Each carries located content, relations and provisional MSC2020 facets. Langford pairs, Hamiltonian cycles and majorization gain pf0a:7 as a defining location, with the draft's counts and arguments. The unit's `defines` lists all twenty.

Checks: 30 of 30 printed values recomputed exactly (Langford counts to n = 11; the Paige-Tompkins square's 808 transversals and its unique orthogonal mate; Algorithm B as printed against the odd-cycle criterion on all 33,867 graphs of order at most 6; Fig. 2 parameters; automorphism counts; walk-count matrices; line-graph degrees; the hypergraph (56) with its 28 triangles; the k-fold product adjacency rules). Algorithm H, implemented from steps H1-H4, matches the printed example and the Erdos-Gallai test on all 33,089 sequences with n <= 9. 22 assertions re-read on page renders: 21 agree as first written, 1 corrected before commit.

Finding: the draft's giant component of order 1198 for words(2000,0,0,0) (p.16) is a misprint; Knuth's sgb-words.txt gives 1186, the correction Knuth's Volume 4A erratum all4a-pre.ps.gz:31 makes. Every other component figure on that page agrees.

Handoffs: exact-cover-problem should gain defined_in pf0a:7 (p.35 definition via the incidence matrix); its file was held by a crosswalk investigation. Wikidata and Wikipedia facets for the 16 new records (the Wikidata API was rate-limited here). inventory/vocabularies/msc2020/codes.tsv needs regenerating for the newly used 05C07 and 05C65. The new directed-graph record resolves bidirected-graph's dangling relation; its validator baseline row is removed here, as #118 did for importance-sampling.

Utility: 2 | gives Chapter 7's opening vocabulary (graph, digraph, coloring, hypergraph, independence) records that the later sections' records can point to instead of leaving them implicit.
