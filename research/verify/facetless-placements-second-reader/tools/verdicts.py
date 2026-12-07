"""Join check A with the check B judgements recorded below into data/verdicts.tsv.

Check B judgements are this reader's, made from the record text, the fresh authority labels and
the located pages read in pf8a and pf9b (rendered from the pinned PostScript as a reading aid).
A facet not listed in NOTES agrees on both checks without comment."""
import csv, sys
NOTES = {
 ("cycle-cover", "wikidata", "Q17090992"): ("disagree", "exactMatch overstated: the item (P31 Q3435924 'computational problem') and its enwiki article 'Vertex cycle cover' (rev 1336677582) define a cover by cycles that may share vertices, with the vertex-disjoint cover as a named special case; pf8a p.37 defines Knuth's cycle cover as cycles in which every vertex appears exactly once (and its asymmetry clauses exclude 2-cycles). The target properly contains the record's concept: broadMatch."),
 ("cycle-cover", "wikipedia", "en:Vertex cycle cover"): ("disagree", "as for Q17090992: the article's lead defines a vertex cycle cover without disjointness and names the disjoint case separately; the record's concept (pf8a p.37) is the disjoint case, so broadMatch, not exactMatch."),
 ("algorithm-7-2-2-8p", "acm-ccs-2012", "10003752.10003809.10011254.10011255"): ("agree (note)", "relatedMatch is weaker than the author's own basis supports: pf9b p.12 calls Algorithm P a backtrack algorithm (phrase located on p.12), so CCS 'Backtracking' contains it and broadMatch would fit; not contradictory."),
 ("algorithm-7-2-2-4h", "acm-ccs-2012", "10003752.10003809.10011254.10011255"): ("agree (note)", "relatedMatch where the record's relation 'implements backtracking' would support broadMatch; not contradictory."),
 ("delta-tree", "msc2020", "68P05"): ("agree (note)", "the record's type is data-structure, so 68P05 'Data structures' could be broadMatch rather than relatedMatch; not contradictory."),
 ("ran-array-generator", "wikidata", "Q2719731"): ("agree (note)", "relatedMatch, while the algorithm record subtractive-lagged-fibonacci-generator takes broadMatch to the same item; a program record relating to the family is defensible."),
 ("algorithm-7-2-2-4f", "msc2020", "05C45"): ("agree (note)", "locator: pf8a p.10 carries Algorithm F but not the word Hamiltonian; the link to Hamiltonian paths is the section title 'Hamiltonian paths and cycles: path flipping' on p.9 and the record's relation."),
 ("algorithm-7-2-2-2s", "wikidata", "Q4060686"): ("agree (note)", "belief propagation as relatedMatch rests on the author's own stated judgement, not a located statement; survey propagation is a message-passing method generalising belief propagation, so related, not broad, is the cautious reading."),
 ("algorithm-7-2-2-8p", "oeis", "A023052"): ("agree (note)", "pf9b p.11 (pdf page 15) prints 153, 370, 371 (order 3; 407 on the same page) and 8208 (order 4) and names them perfect digital invariants of order m, all present in the saved A023052 data; its margin index also names narcissistic numbers, so A005188 is a candidate further relatedMatch (a lead, not a verdict)."),
 ("fullswap", "oeis", "A001147"): ("agree", "pf9b p.1 (pdf page 5) gives the count of fullswaps on 26 letters as 25·23·…·3·1 = 7,905,853,580,625; recomputed here as the product of the odd numbers to 25; saved A001147 (offset 0) has a(13) = 7905853580625."),
}
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["concept", "scheme", "code", "match", "check_a", "check_b", "note"])
for r in csv.DictReader(open(sys.argv[1]), delimiter="\t"):
    v, n = NOTES.get((r["concept"], r["scheme"], r["code"]), ("agree", ""))
    w.writerow([r["concept"], r["scheme"], r["code"], r["match"], r["check_a"], v, n])
