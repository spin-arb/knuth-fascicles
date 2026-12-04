"""Wikidata/Wikipedia facets for the pf1a 7.1.3 concepts.

Source: one Wikidata Query Service request (2026-12-04) asking which items the English
Wikipedia articles with these exact titles are about; the response is kept in
data/wikidata-enwiki-titles-2026-12-04.json (CC0). A title in the response is an existing
article (schema:name is the article's own title, not a redirect) about that item. Titles that
returned nothing (Gosper's hack, Beneš network, Pentagrid, Branch predication) are not used.
Match strengths are our judgements: exactMatch only where the article's subject is the concept.
"""

# concept id -> [(enwiki title, match)]; each title is recorded twice: as a wikidata facet
# (the item) and as a wikipedia facet (the article)
WD = {
    "bitwise-boolean-operations": [("Bitwise operation", "closeMatch")],
    "two-adic-integers": [("P-adic number", "broadMatch")],
    "nim-sum": [("Exclusive or", "broadMatch"), ("Nimber", "relatedMatch")],
    "packing-and-unpacking": [("Bit field", "closeMatch"), ("Bit array", "relatedMatch")],
    "endianness": [("Endianness", "exactMatch")],
    "rightmost-bit-operations": [("Bit manipulation", "broadMatch")],
    "ruler-function": [("Find first set", "broadMatch")],
    "binary-logarithm-function": [("Find first set", "broadMatch"), ("Binary logarithm", "relatedMatch")],
    "sideways-addition": [("Hamming weight", "exactMatch")],
    "bit-reversal": [("Bit-reversal permutation", "relatedMatch")],
    "perfect-shuffle": [("Z-order curve", "relatedMatch"), ("Moser–de Bruijn sequence", "relatedMatch")],
    "swar": [("SWAR", "exactMatch")],
    "basic-ram": [("Word RAM", "closeMatch")],
    "reachability-problem": [("Reachability", "exactMatch"), ("Transitive closure", "relatedMatch")],
    "lukasiewicz-three-valued-logic": [("Łukasiewicz logic", "broadMatch"), ("Three-valued logic", "broadMatch")],
    "nearest-common-ancestor-problem": [("Lowest common ancestor", "exactMatch")],
    "range-minimum-query": [("Range minimum query", "exactMatch"), ("Cartesian tree", "relatedMatch")],
    "negafibonacci-number-system": [("Negafibonacci coding", "exactMatch")],
    "pentagrid": [("Order-4 pentagonal tiling", "closeMatch")],
    "cellular-automaton-3x3": [("Cellular automaton", "broadMatch"), ("Conway's Game of Life", "relatedMatch")],
    "guo-hall-thinning": [("Topological skeleton", "relatedMatch")],
    "surroundedness-tree": [("Connected-component labeling", "relatedMatch")],
    "edge-parity-filling": [("Jordan curve theorem", "relatedMatch")],
    "squine": [("Bézier curve", "broadMatch")],
    "cyclic-redundancy-check": [("Cyclic redundancy check", "broadMatch")],
    "nim": [("Nim", "exactMatch"), ("Sprague–Grundy theorem", "relatedMatch")],
    "minimal-excludant": [("Mex (mathematics)", "exactMatch"), ("Sprague–Grundy theorem", "relatedMatch")],
    "nim-multiplication": [("Nimber", "broadMatch")],
    "moody-hollis-maximal-cliques": [("Clique problem", "broadMatch")],
    "algorithm-7-1-3v": [("Lowest common ancestor", "broadMatch")],
}
