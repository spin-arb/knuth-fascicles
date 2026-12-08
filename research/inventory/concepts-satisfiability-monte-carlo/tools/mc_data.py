"""Concept data condensed from Section 7.2.2.2 pp.77-95 of pre-fascicle 6a (alpha test, 23 Sep 2015).

Same layout as research/inventory/concepts-satisfiability/tools/sat_data.py. Each content item is
(kind, page, text). Text is our own wording; formulas and numbers restated as facts. Notation:
~A is the complement of event A; i -- j means i and j are adjacent in G; N[a] is the closed
neighbourhood {a} plus the neighbours of a (Knuth writes it with a starred letter); x1...xn are
subscripts; Mmu/Gmu/Kmu = megamems/gigamems/kilomems. Relations are (rel, target, where); a
`where` beginning "judgement" is provisional. Facets are (scheme, code, match[, evidence]); MSC and
CCS codes are checked against the pinned files by write_mc.py, other schemes carry evidence.
"""

SRC = "sources/registry.tsv:fasc6a.ps.gz"
U = "pf6a:7.2.2.2"
CONCEPTS = []


def C(id, label, type, summary, content, rels=(), facets=(), aliases=(), occurs=()):
    CONCEPTS.append(dict(id=id, label=label, type=type, summary=" ".join(summary.split()),
                         content=list(content), relations=list(rels), facets=list(facets),
                         aliases=list(aliases), occurs_in=list(occurs)))


M = lambda code, match="broadMatch": ("msc2020", code, match)  # noqa: E731
A = lambda code, match="broadMatch": ("acm-ccs-2012", code, match)  # noqa: E731
WQS = "research/inventory/concepts-satisfiability-monte-carlo/data/wqs-20261208.json"


def W(qid, label, title, match, why):
    """A Wikidata item and its enwiki sitelink, both read in the saved query response."""
    ev = (f"Wikidata Query Service 2026-12-08: enwiki article '{title}' is about {qid} ('{label}') "
          f"({WQS}); match strength is a classification judgement: {why}")
    return [("wikidata", qid, match, ev),
            ("wikipedia", "en:" + title, match, f"enwiki sitelink of {qid} in the same response ({WQS}); {why}")]


CCS_SAT = "10010583.10010717.10010721.10010727"
CCS_AUTOREASON = "10003752.10003790.10003794"
CCS_RANDSEARCH = "10003752.10010061.10011795"
CCS_RLS = "10003752.10003809.10003716.10011136.10011797.10011801"
CCS_PROBALG = "10002950.10003648.10003671"
CCS_RANDWALK = "10003752.10010061.10010065"
CCS_GENFUN = "10002950.10003624.10003625.10003629"
CCS_WORDS = "10002950.10003624.10003625.10003631"
CCS_ALGLANG = "10003752.10003766.10003767.10003768"
CCS_EXTREMAL = "10002950.10003624.10003633.10003646"
CCS_GRAPH = "10002950.10003624.10003633"
CCS_LOOPYBP = "10002950.10003648.10003670.10003674"
CCS_RANDSTRUCT = "10003752.10010061"

# ------------------------------------------------------------------ Monte Carlo methods, pp.77-81

C("algorithm-7-2-2-2p", "Algorithm 7.2.2.2P (Satisfiability by random walk)", "algorithm", """
Stochastic local search for SAT: start from a random assignment and repeatedly flip a random
literal of an unsatisfied clause, giving up after N flips.""", [
    ("history", 77, "The simplest SAT-oriented stochastic local search, introduced by J. Gu (SIGART Bulletin 3,1 (January 1992), 8-12) and C. H. Papadimitriou (FOCS 32 (1991), 163-169)."),
    ("contract", 77, "Input: m nonempty clauses C1...Cm on x1...xn and a trial limit N. Output: a satisfying assignment, or unsuccessful termination after N flips; it can never prove unsatisfiability."),
    ("method", 77, "Steps P1-P4: assign random values; cycle j through the clauses counting how many in a row are satisfied (s), succeeding when s = m; otherwise, unless t = N flips have been made, pick a uniformly random literal of the violated clause Cj, make it true, reset s and count the flip."),
    ("example", 77, "On the seven clauses R0 of eq. (7) (m = 7, n = 4, two solutions) every nonsolution violates exactly one clause; exact analysis (exercise 294) gives 8.25 flips on average, no better than brute force over the 2^4 = 16 assignments."),
    ("assumption", 77, "Papadimitriou: on 2SAT each flip has roughly a 50-50 chance of progress, so the walk is reasonably effective."),
    ("assumption", 80, "Trial limits discussed for it: N = 2n for 3SAT (Corollary W) and N = n^2 for 2SAT (exercise 299)."),
    ("limitation", 79, "If the clauses are unsatisfiable the algorithm never says so conclusively; repeated failure only makes satisfiability improbable (after 100(4/3)^n runs with N = 2n, below 10^-21 by Corollary W)."),
], rels=[
    ("solves", "satisfiability-problem", "pf6a p.77"),
    ("analyses", "two-sat", "judgement: the text reports Papadimitriou's observation that the walk suits 2SAT (p.77); recorded as the algorithm being applied to that problem"),
], facets=[M("68R07"), M("68W20", "relatedMatch"), A(CCS_RLS), A(CCS_SAT, "relatedMatch")],
  aliases=["Algorithm P (7.2.2.2)", "Papadimitriou's random walk", "Schoening's algorithm"])

C("theorem-7-2-2-2u", "Theorem 7.2.2.2U (random walk on satisfiable 3SAT)", "theorem", """
On satisfiable clauses of length at most 3, a run of Algorithm P with N = n succeeds with
probability Omega((3/4)^n / n).""", [
    ("theorem", 78, "If the clauses are satisfiable and each has at most three literals, Algorithm P succeeds with probability Omega((3/4)^n/n) after at most n flips."),
    ("proof", 78, "Complement variables so that 0...0 is a solution (every clause then has a negative literal); X_t = number of 1s after t flips. Dominate X_t by a walk Y_t that steps down only when the flipped literal is the lowest-subscript negative one (penalising shorter clauses further), so X_t <= Y_t and Pr(X_t = 0) >= Pr(Y_t = 0), with Pr(down) = 1/3, Pr(up) = 2/3 while Y_t > 0."),
    ("formula", 78, "Walks from Y_0 = q to a first zero after p ups and p+q downs are counted by the ballot number C_{p,p+q-1} = (q/(2p+q)) binom(2p+q, p) (eq. (128), from Eq. 7.2.1.6-(23)); hence the probability f(p,q) = 2^-n binom(n,q) (q/(2p+q)) binom(2p+q,p) (1/3)^(p+q) (2/3)^p (eq. (129))."),
    ("proof", 79, "Each (p,q) gives a lower bound; exercise 296 obtains Theorem U by taking p = q close to n/3."),
    ("cost", 79, "Repeating Algorithm P K n (4/3)^n times, for large enough K, almost surely finds a solution of satisfiable ternary clauses."),
    ("history", 78, "U. Schoning, Algorithmica 32 (2002), 615-623, found that the walk does surprisingly well on 3SAT."),
], rels=[
    ("analyses", "algorithm-7-2-2-2p", "pf6a p.78"),
    ("requires", "ballot-number", "pf6a p.78 (eq. (128))"),
], facets=[M("68W40"), M("60G50", "relatedMatch"), M("68R07", "relatedMatch"), A(CCS_RANDWALK)],
  aliases=["Theorem U (7.2.2.2)", "Schoening's theorem"])

C("corollary-7-2-2-2w", "Corollary 7.2.2.2W (repeated random walks on 3SAT)", "theorem", """
K(4/3)^n independent runs of Algorithm P with N = 2n succeed on satisfiable ternary clauses with
probability above 1 - e^(-K/2).""", [
    ("theorem", 79, "When Algorithm P is applied K(4/3)^n times with N = 2n to a satisfiable set of ternary clauses, its success probability exceeds 1 - e^(-K/2)."),
    ("proof", 79, "Exercise 297 extracts more from eq. (129) than the proof of Theorem U does."),
    ("example", 79, "With K = 100, failure on a satisfiable instance has probability below 10^-21, so repeated failure is strong evidence of unsatisfiability."),
], rels=[
    ("analyses", "algorithm-7-2-2-2p", "pf6a p.79"),
    ("generalises", "theorem-7-2-2-2u", "judgement: the corollary sharpens Theorem U's single-run bound into a bound for repeated runs (pf6a p.79)"),
], facets=[M("68W40"), M("68W20", "relatedMatch"), A(CCS_RANDWALK)],
  aliases=["Corollary W (7.2.2.2)"])

C("algorithm-7-2-2-2w", "Algorithm 7.2.2.2W (WalkSAT)", "algorithm", """
Stochastic local search that flips a literal of a random unsatisfied clause, choosing greedily by
break count unless a nongreedy move is taken with probability p. Knuth's implementation, per his
programs page, is SAT8.""", [
    ("history", 79, "Devised by B. Selman, H. A. Kautz and B. Cohen (Nat. Conf. Artificial Intelligence 12 (1994), 337-343); popularly called WalkSAT."),
    ("contract", 79, "Input: m nonempty clauses on x1...xn, a greed-avoidance parameter p and a trial limit N. Output: a solution, or unsuccessful termination after N flips. Auxiliary arrays c1...cn, f0...f(m-1), k1...km, w1...wm."),
    ("definition", 79, "The cost or break count c_i of variable x_i is the number of clauses that would become false if x_i were flipped: the clauses whose only true literal is x_i or ~x_i. k_j counts true literals of C_j; f lists the r unsatisfied clauses and w_j is C_j's position in f."),
    ("method", 79, "W1-W5: random initial assignment and initial counts; succeed when r = 0, fail when t = N; choose an unsatisfied clause uniformly from f; among its literals take the minimum cost c; if c = 0, or with probability 1 - p otherwise, flip a random literal of cost c (a greedy choice), else flip a random literal of the clause; update all arrays (exercise 302 gives an efficient scheme)."),
    ("example", 80, "On the clauses of (7) with x1x2x3x4 = 0110 the violated clause leads to costs c1c2c3c4 = 0110, so x4 is flipped, giving the solution 0111 (exercise 303)."),
    ("data", 80, "Seitz, Alava and Orponen (J. Statistical Mechanics (June 2005), P06006) found p = .57 best for large random 3SAT; with m = 4.2n it finds solutions in fewer than 10000n flips for n = 10^4 and fewer than 2500n flips for 10^5 <= n <= 10^6."),
    ("limitation", 80, "The best cutoff N is unclear (2n for 3SAT with Algorithm P, n^2 for 2SAT, 2500n here); exercise 306 shows an optimum cutoff N* exists for restarts, possibly infinite, but it needs perfect knowledge of the algorithm's behaviour; reluctant doubling is the practical remedy."),
    ("data", 94, "On random 3SAT with 10,000 variables and 42,000 clauses, WalkSAT alone (p = .57) needed more than 31 million steps and 3.4 Gmu; on n = 10^6, m = 4.2n it needed 237 Gmu and 2.1 billion steps; it failed with 4,250,000 clauses on a million variables."),
], rels=[
    ("solves", "satisfiability-problem", "pf6a p.79"),
    ("variant-of", "algorithm-7-2-2-2p", "pf6a p.79 (a walk that chooses its flips intelligently)"),
    ("implements", "reluctant-doubling", "judgement: reluctant doubling is presented as the restart schedule for Algorithm W (pf6a p.80-81)"),
], facets=[M("68R07"), M("68W20", "relatedMatch"), A(CCS_RLS), A(CCS_SAT, "relatedMatch")],
  aliases=["Algorithm W (7.2.2.2)", "WalkSAT"])

C("reluctant-doubling", "Reluctant doubling (Luby-Sinclair-Zuckerman restart sequence)", "sequence", """
The sequence 1,1,2,1,1,2,4,... of powers of 2 used as a universal restart schedule for randomized
algorithms with unknown best cutoff.""", [
    ("definition", 80, "S1, S2, ... = 1, 1, 2, 1, 1, 2, 4, 1, 1, 2, 1, 1, 2, 4, 8, 1, ... (eq. (130)); every term is a power of 2."),
    ("formula", 81, "S(n+1) = 2 S(n) if the value S(n) has already occurred an even number of times, otherwise S(n+1) = 1. Generator: (u1,v1) = (1,1); (u(n+1), v(n+1)) = (un & -un = vn ? (un + 1, 1) : (un, 2vn)) (eq. (131)), and S(n) = v(n); the pairs run (1,1), (2,1), (2,2), (3,1), (4,1), (4,2), (4,4), (5,1), ..."),
    ("method", 81, "Run the randomized algorithm (e.g. Algorithm W) with N = cS1, cS2, cS3, ... until success, where c is a constant, ideally a best guess at the optimum cutoff N*."),
    ("theorem", 81, "The expected running time X obtained this way exceeds the optimum by at most a factor O(log X) (exercise 308); other sequences share the property and are sometimes better (exercise 311)."),
    ("history", 80, "M. Luby, A. Sinclair and D. Zuckerman, Information Proc. Letters 47 (1993), 173-180."),
    ("data", 77, "The same sequence schedules the agility-threshold checks of literal flushing in Algorithm C (exercise 293)."),
], rels=[
    ("applied-to", "satisfiability-problem", "pf6a p.81"),
    ("requires", "sat-restarts", "judgement: the p.77 use inside the flushing schedule of Algorithm C ties it to the restart machinery recorded there"),
], facets=[M("68W20"), M("68W40", "relatedMatch"), A(CCS_PROBALG),
           ("oeis", "A182105", "exactMatch",
            "OEIS A182105 read 2026-12-08 (research/inventory/concepts-satisfiability-monte-carlo/data/oeis-A182105.json): data 1,1,2,1,1,2,4,1,1,2,1,1,2,4,8,...; its references cite TAOCP 7.2.2.2 eq. (130) (Fascicle 6 p.80; Volume 4B p.264) and Luby, Sinclair and Zuckerman (1993); the same terms as eq. (130) on pf6a p.80. Note: its reference to Pre-Fascicle 6A gives eq. (97), not (130) as printed in the pinned draft")],
  aliases=["Luby sequence", "reluctant doubling sequence"])

# ------------------------------------------------------------------ the Local Lemma, pp.81-83

C("probabilistic-method", "Probabilistic method", "technique", """
Prove that a combinatorial object exists by showing that a random one has the desired property
with positive probability.""", [
    ("definition", 81, "If Pr(X) > 0 in some probability space, X holds in at least one case; a nonconstructive existence technique pioneered by P. Erdos."),
    ("example", 81, "Erdos (Bull. Amer. Math. Soc. 53 (1947), 292-294): some n-vertex graph G has neither G nor its complement containing a k-clique whenever binom(n,k) < 2^(k(k-1)/2 - 1) (eq. (132)); in a uniform random graph a fixed k-set is a clique of G or of its complement with probability 2/2^(k(k-1)/2)."),
    ("cost", 81, "The argument is turned into a search: at most 1/(1 - binom(n,k) 2^(1-k(k-1)/2)) random trials on average, if all binom(n,k) subgraphs can be tested."),
    ("limitation", 81, "Dependencies between events (overlapping cliques) complicate the probabilities; the Local Lemma handles dependencies that are localized."),
], rels=[
    ("requires", "probability-space", "pf6a p.81"),
], facets=[M("05D40"), M("05D10", "relatedMatch"), A(CCS_EXTREMAL, "relatedMatch")]
  + W("Q3333679", "probabilistic method", "Probabilistic method", "exactMatch", "the same technique, credited to Erdos on p.81"),
  aliases=["Erdos's probabilistic method"])

C("lemma-7-2-2-2l", "Lemma 7.2.2.2L (the Local Lemma)", "theorem", """
If each bad event has small probability given the avoidance of any set of events it is not
adjacent to in a graph G, all bad events can be avoided simultaneously when the bounds lie in R(G).""", [
    ("theorem", 82, "Let A1...Am be events, G a graph on {1,...,m}, and p1...pm numbers with Pr(Ai | ~Aj1 ∩ ... ∩ ~Ajk) <= pi whenever k >= 0 and i is adjacent to none of j1...jk (eq. (133)). Then Pr(~A1 ∩ ... ∩ ~Am) > 0 whenever (p1,...,pm) lies in a set R(G)."),
    ("definition", 82, "The Aj are 'bad' events; G is a lopsidependency graph. Lovasz's original dependency graph required equality '= pi' in (133)."),
    ("formula", 82, "For G = K_m, R(G) = {p >= 0 : p1 + ... + pm < 1}, the smallest possible; for the empty graph, R(G) = {0 <= pj < 1}, the largest. Adding an edge shrinks R(G); R(G) is closed under decreasing coordinates."),
    ("definition", 87, "Exact form: R(G) is the set of nonnegative vectors (p1,...,pm) with M_G(p'1,...,p'm) > 0 for all 0 <= p'j <= pj, where M_G is the Mobius polynomial of G; consistent with Lemma L by Theorem S."),
    ("definition", 88, "The slack delta of p with respect to G: 1 + delta is the smallest real root of M_G(p1 z,...,pm z) = 0. p is in R(G) iff the slack is positive, and then (1+eps)p stays in R(G) for eps < delta."),
    ("proof", 88, "By Pringsheim's theorem (exercise 348) the series 1/M_G(pz), with nonnegative coefficients summing traces of length n, converges for z < 1 + delta."),
    ("history", 81, "Introduced by L. Lovasz early in the 1970s; first published as a lemma on pp.616-617 of Erdos and Lovasz, Infinite and Finite Sets, Colloq. Math. Soc. Janos Bolyai 10 (1975), 609-627; the lopsided form is due to P. Erdos and J. Spencer, Discrete Applied Math. 30 (1991), 151-154."),
], rels=[
    ("generalises", "probabilistic-method", "judgement: the Local Lemma extends the positive-probability argument of p.81 to dependent events"),
    ("requires", "conditional-probability", "pf6a p.82 (eq. (133))"),
    ("requires", "mobius-polynomial-of-graph", "pf6a p.87"),
], facets=[M("05D40"), M("60C05", "relatedMatch"), A(CCS_EXTREMAL, "relatedMatch")]
  + W("Q831721", "Lovász local lemma", "Lovász local lemma", "exactMatch", "the lemma as stated on p.82 in its lopsided form"),
  aliases=["Lemma L (7.2.2.2)", "Lovasz Local Lemma", "lopsided Local Lemma", "LLL"])

C("theorem-7-2-2-2l", "Theorem 7.2.2.2L (Lovasz's local condition)", "theorem", """
A probability vector is in R(G) when pi = theta_i times the product of (1 - theta_j) over
neighbours j, for some 0 <= theta < 1.""", [
    ("theorem", 82, "(p1,...,pm) is in R(G) when there are numbers 0 <= theta_1,...,theta_m < 1 with pi = theta_i * prod_{j -- i in G} (1 - theta_j) (eq. (134))."),
    ("proof", 82, "Exercise 344(e) proves Pr(~A1 ∩ ... ∩ ~Am) >= (1 - theta_1)...(1 - theta_m)."),
    ("history", 82, "Lovasz's local condition; see J. Spencer, Discrete Math. 20 (1977), 69-76."),
], rels=[
    ("specialises", "lemma-7-2-2-2l", "pf6a p.82 (a sufficient condition for membership in R(G))"),
], facets=[M("05D40"), M("60C05", "relatedMatch")]
  + W("Q831721", "Lovász local lemma", "Lovász local lemma", "narrowMatch", "the asymmetric form is one statement of the lemma the article covers"),
  aliases=["Theorem L (7.2.2.2)", "asymmetric Local Lemma"])

C("theorem-7-2-2-2j", "Theorem 7.2.2.2J (Shearer's degree bound for the Local Lemma)", "theorem", """
If every vertex of G has degree at most d > 1, then (p,...,p) is in R(G) for
p <= (d-1)^(d-1)/d^d.""", [
    ("theorem", 82, "If every vertex of G has degree <= d, where d > 1, then (p,...,p) is in R(G) whenever p <= (d-1)^(d-1)/d^d."),
    ("proof", 82, "An inductive argument (exercise 317)."),
    ("formula", 82, "The condition holds whenever p <= 1/(ed) (exercise 319)."),
    ("history", 82, "J. B. Shearer, Combinatorica 5 (1985), 241-245, who also determined the exact extent of R(G) for every graph (Theorem S)."),
], rels=[
    ("specialises", "lemma-7-2-2-2l", "pf6a p.82"),
], facets=[M("05D40"), M("05C69", "relatedMatch")]
  + W("Q831721", "Lovász local lemma", "Lovász local lemma", "narrowMatch", "the symmetric degree form of the lemma"),
  aliases=["Theorem J (7.2.2.2)", "symmetric Local Lemma"])

C("algorithm-7-2-2-2m", "Algorithm 7.2.2.2M (Local resampling)", "algorithm", """
Moser and Tardos's constructive Local Lemma: while some bad event holds, resample the variables
it depends on.""", [
    ("contract", 82, "Input: events A1...Am, each a function of the variables {xk : k in Xi_j} for a given subset Xi_j of {1,...,n}, and probabilities pi_k. Output: x1...xn making no event true; it may loop forever."),
    ("method", 83, "M1-M3: set each xk to 1 with probability pi_k independently; while some event Aj is true (chosen in any way), resample every xk with k in Xi_j; stop when no event holds. Binary variables are only a convenience: any independent discrete distributions work."),
    ("assumption", 83, "Each Ai holds with probability <= pi under the given distribution (for the event 'x3 != x5', pi >= pi_3(1-pi_5) + (1-pi_3)pi_5), and (133) holds for a graph G with i -- j whenever Xi_i ∩ Xi_j is nonempty; a lopsidependency graph may need fewer edges (exercise 351)."),
    ("example", 88, "Two case studies with m = 6 events A-F on n = 7 fair bits, Aj depending on two adjacent bits and true with probability 1/4: Case 1 bad when the pair is '10' (solutions: sorted bit strings), Case 2 when it is '11' (no two consecutive 1s). The resampling sequence BCEBAFDC is an empilement (150) and equals EFBCDBCA as a trace if each variable has its own random stream."),
    ("cost", 89, "Case 1 runs much faster than Case 2 although each diagram has the same probability (1/2)^7 (1/4)^8: in Case 2 competing true events make any particular diagram less likely. Worst-case bounds come from situations like Case 1; an empilement occurs with probability at most the product of the events' bounds (using the FKG inequality for positively correlated events in one layer)."),
    ("formula", 89, "When p is in R(G) the running time is maximized by events B1...Bm with the extreme distribution (148), for which sum_N Pr(N resamplings) z^N = M*_G(1)/M*_G(z) with M*_G(z) = M_G(p1 z,...,pm z) (eqs. (149), (151))."),
    ("history", 82, "R. Moser and G. Tardos, JACM 57 (2010), 11:1-11:15: the Local Lemma's patterns can be computed efficiently by an algorithm analogous to WalkSAT."),
], rels=[
    ("solves", "lemma-7-2-2-2l", "judgement: the algorithm constructs the outcome whose existence Lemma L asserts (pf6a p.82-83); recorded with solves as the nearest relation"),
    ("variant-of", "algorithm-7-2-2-2w", "judgement: the text calls it analogous to WalkSAT (p.82)"),
    ("requires", "trace-monoid", "pf6a p.83, 88"),
    ("requires", "fkg-inequality", "pf6a p.89"),
], facets=[M("68W20"), M("05D40", "relatedMatch"), A(CCS_PROBALG), A(CCS_RANDSTRUCT, "relatedMatch")]
  + W("Q4724359", "algorithmic Lovász local lemma", "Algorithmic Lovász local lemma", "exactMatch", "the Moser-Tardos resampling algorithm, credited on p.82"),
  aliases=["Algorithm M (7.2.2.2)", "Moser-Tardos algorithm", "algorithmic Local Lemma"])

C("theorem-7-2-2-2m", "Theorem 7.2.2.2M (Moser-Tardos bound)", "theorem", """
Under Lovasz's local condition, Algorithm M resamples Aj at most theta_j/(1 - theta_j) times on
average.""", [
    ("theorem", 83, "If (133) holds with probabilities satisfying condition (134) of Theorem L, step M3 is performed for Aj at most theta_j/(1 - theta_j) times on average."),
    ("proof", 83, "A corollary of the trace analysis that leads to Theorem K (exercise 352)."),
], rels=[
    ("analyses", "algorithm-7-2-2-2m", "pf6a p.83"),
    ("requires", "theorem-7-2-2-2l", "pf6a p.83"),
], facets=[M("68W40"), M("05D40", "relatedMatch"), A(CCS_PROBALG)],
  aliases=["Theorem M (7.2.2.2)"])

# ------------------------------------------------------------------ traces, pp.83-87

C("trace-monoid", "Trace (partially commutative word) and its empilement", "mathematical-object", """
An equivalence class of strings under swapping adjacent letters that commute, the commutation
being given by a graph of clashing letters; visualised by Viennot as a heap of pieces.""", [
    ("definition", 84, "Each pair of letters commutes (ab = ba) or clashes; a trace is a class of strings interconvertible by swapping adjacent nonclashing letters, represented by any member. A graph on the letters defines the traces: letters clash iff adjacent. K_n gives ordinary strings, the empty graph gives monomials."),
    ("example", 84, "With a commuting with c and b clashing with both, acbbaca = cabbaac and has six variants; baccaab has ten. For the path a--b--c the traces listed by size then lexicographically begin empty, a, b, c, aa, ab, ac, ba, bb, bc, cb, cc, aaa, aab, ... (ca is absent) (eq. (135)). For the path a--b--c--d--e--f, bcebafdc = efbcdbca."),
    ("definition", 84, "Viennot's pieces: letter a occupies a nonempty territory T(a), and a clashes with b iff T(a) ∩ T(b) is nonempty. Stacking the pieces left to right, each falling onto the ground or onto the latest piece it clashes with, gives the empilement (heap); territories need not be connected. Example: T(a) = {1,2}, T(b) = {2,3}, ..., T(f) = {6,7} realises the path a--...--f (diagram (136))."),
    ("theorem", 85, "Two traces are equal iff they have the same empilement; the empilement is a partial order and the number of strings representing the trace is its number of topological sorts (exercise 324)."),
    ("definition", 85, "Length |alpha| = number of letters; height h(alpha) = number of levels of the empilement; e.g. |bcebafdc| = 8, h(bcebafdc) = 4."),
    ("formula", 85, "Multiplication is concatenation: |alpha beta| = |alpha| + |beta|, h(alpha beta) <= h(alpha) + h(beta), h(alpha alpha^R) = 2h(alpha) (diagram (137); exercise 327). Division is unique: alpha = (alpha beta)/beta and beta = alpha \\ (alpha beta) by removing pieces from the top (exercises 328, 329)."),
    ("formula", 85, "Formal sums of traces form a partially commutative polynomial and power-series algebra; for the path a--b--c the sum of all traces is 1/(1 - a - b - c + ac) (eqs. (138), (139))."),
    ("definition", 87, "The sources (minimal pieces) of a trace are the letters that can come first, its bottom level; the sinks (maximal pieces) can come last. A cone has one source; a pyramid has one sink."),
    ("history", 83, "Formulated by P. Cartier and D. Foata (Lecture Notes in Math. 85 (1969)); developed independently by R. M. Keller (JACM 20 (1973), 514-537, 696-710) and A. Mazurkiewicz (DAIMI Report PB 78, Aarhus, July 1977); G. X. Viennot (Lecture Notes in Math. 1234 (1985), 321-350) introduced heaps of pieces."),
], rels=[
    ("requires", "graph", "pf6a p.84"),
], facets=[M("20M05"), M("68Q70", "relatedMatch"), M("05A15", "relatedMatch"), A(CCS_WORDS), A(CCS_ALGLANG, "relatedMatch")]
  + W("Q3321292", "trace monoid", "Trace monoid", "closeMatch", "Knuth's traces are the elements of the trace monoid; the record also carries Viennot's heaps"),
  aliases=["trace", "partially commutative word", "heap of pieces", "empilement", "Cartier-Foata monoid"])

C("mobius-polynomial-of-graph", "Mobius series (Mobius polynomial) of a graph", "mathematical-object", """
The signed sum of the independent sets of a graph, as products of their letters; its reciprocal is
the sum of all traces for the graph.""", [
    ("definition", 86, "The Mobius function of a trace: mu_G(alpha) = 0 if h_G(alpha) > 1, else (-1)^|alpha| (eq. (140)), analogous to the number-theoretic mu(n). The Mobius series M_G = sum over traces of mu_G(alpha) alpha (eq. (141)) has one nonzero term per independent set of G, so it is a polynomial for finite G."),
    ("formula", 86, "Recurrence M_G = M_{G\\a} - a M_{G\\N[a]}, N[a] = {a} plus the neighbours of a, for any vertex a (eq. (142)). For the path a--b--c, M_G = 1 - a - b - c + ac; for the path a--...--f, M_G = 1 - a - b - c - d - e - f + ac + ad + ae + af + bd + be + bf + ce + cf + df - ace - acf - adf - bdf (eq. (143))."),
    ("formula", 86, "M_G is multilinear, and M_{G\\a}(b,...) = M_G(0,b,...)."),
    ("formula", 87, "Substituting z for every letter: for the 6-vertex path M_G(z) = 1 - 6z + 10z^2 - 4z^3, so the number of traces of length n is [z^n] 1/M_G(z) = (1/4)(2+sqrt 2)^(n+2) + (1/4)(2-sqrt 2)^(n+2) - 2^(n+1)."),
    ("limitation", 87, "The degree of M_G is the maximum independent set size, so computing M_G is NP-hard in general; for interval graphs and forests it takes linear time."),
], rels=[
    ("requires", "independent-set", "pf6a p.86"),
    ("requires", "trace-monoid", "pf6a p.86"),
], facets=[M("05C31"), M("05C69", "relatedMatch"), M("05A15", "relatedMatch"), A(CCS_GENFUN), A(CCS_GRAPH, "relatedMatch")],
  aliases=["Mobius series", "Mobius polynomial", "M_G", "independence polynomial (signed)"])

C("theorem-7-2-2-2f", "Theorem 7.2.2.2F (Cartier-Foata: the sum of all traces is 1/M_G)", "theorem", """
For any graph G, the generating function of all traces equals the reciprocal of the Mobius
series.""", [
    ("theorem", 86, "The generating function T_G of all traces with respect to any graph G is 1/M_G, in the partially commutative algebra of traces."),
    ("proof", 86, "Show M_G T_G = 1: for nonempty gamma, the sum of mu_G(alpha) over factorizations gamma = alpha beta vanishes, by pairing factorizations through moving the smallest bottom-level letter a of gamma between alpha (which must be independent letters) and beta; paired terms cancel."),
    ("theorem", 87, "Viennot's generalization: M_{G\\A}/M_G is the sum of all traces whose sources lie in A (eq. (144), exercise 338; Theorem F is A = all vertices); cones with sole source a are generated by M_{G\\a}/M_G - 1 = a M_{G\\N[a]}/M_G (eq. (145))."),
    ("history", 86, "Shown by Cartier and Foata in their 1969 monograph."),
], rels=[
    ("requires", "trace-monoid", "pf6a p.86"),
    ("requires", "mobius-polynomial-of-graph", "pf6a p.86"),
], facets=[M("05A15"), M("05A19", "relatedMatch"), M("20M05", "relatedMatch"), A(CCS_GENFUN)],
  aliases=["Theorem F (7.2.2.2)", "Cartier-Foata theorem", "inversion formula for heaps"])

# ------------------------------------------------------------------ traces and the Local Lemma, pp.87-90

C("theorem-7-2-2-2s", "Theorem 7.2.2.2S (Shearer's exact region for the Local Lemma)", "theorem", """
Under (133), membership of p in R(G) gives Pr(no bad event) >= M_G(p) > 0, and outside R(G) the
bound is unattainable: some events meeting (133) with equality all occur together.""", [
    ("theorem", 87, "Under condition (133), (p1,...,pm) in R(G) implies Pr(~A1 ∩ ... ∩ ~Am) >= M_G(p1,...,pm) > 0 (eq. (146)). Conversely, if p is not in R(G), there are events B1...Bm with Pr(Bi | ~Bj1 ∩ ... ∩ ~Bjk) = pi whenever i is adjacent to none of j1...jk (eq. (147)) and Pr(~B1 ∩ ... ∩ ~Bm) = 0."),
    ("proof", 87, "For p in R(G) there is a unique 'extreme' distribution of events B satisfying (147) with Pr(∩_{j in J} ~Aj) >= Pr(∩_{j in J} ~Bj) = M_G(p1[1 in J],...,pm[m in J]) for every J (eq. (148), exercise 344); in it Pr(Bi ∩ Bj) = 0 whenever i -- j. Exercise 345 proves the converse."),
    ("history", 82, "J. B. Shearer (Combinatorica 5 (1985), 241-245) determined the exact maximum extent of R(G) for all graphs; the characterization is attributed to him again on p.87."),
], rels=[
    ("generalises", "theorem-7-2-2-2l", "judgement: Theorem S gives the exact region that Theorem L's local condition only bounds (pf6a p.82, 87)"),
    ("requires", "mobius-polynomial-of-graph", "pf6a p.87"),
    ("specialises", "lemma-7-2-2-2l", "judgement: Theorem S settles Lemma L's set R(G) exactly (pf6a p.87)"),
], facets=[M("05D40"), M("05C31", "relatedMatch"), M("60C05", "relatedMatch")],
  aliases=["Theorem S (7.2.2.2)", "Shearer's theorem"])

C("theorem-7-2-2-2k", "Theorem 7.2.2.2K (Kolipaka-Szegedy bound for local resampling)", "theorem", """
Whenever p is in R(G), Algorithm M resamples each event a bounded expected number of times given
by ratios of Mobius polynomials, at most m/slack in total.""", [
    ("theorem", 90, "If p is in R(G), Algorithm M resamples Xi_j at most E_j = p_j M_{G\\N[j]}(p1,...,pm)/M_G(p1,...,pm) times on average (eq. (152)); the expected total number of M3 steps is at most E1 + ... + Em <= m/delta, delta the slack of p."),
    ("proof", 90, "The extreme distribution maximizes each resampling count; its generating function is M_G(p1,...,pm)/M_G(p1,...,pj z,...,pm) (eq. (153)); differentiating at z = 1 gives (152) because the denominator's derivative is p_j M_{G\\N[j]}(p). The m/delta bound is exercise 355."),
    ("assumption", 90, "Theorem F treats 1/M*_G as a formal series; for p in R(G) it converges, with positive slack."),
    ("history", 90, "K. Kolipaka and M. Szegedy, STOC 43 (2011), 235-243."),
], rels=[
    ("analyses", "algorithm-7-2-2-2m", "pf6a p.90"),
    ("requires", "theorem-7-2-2-2f", "pf6a p.90"),
    ("generalises", "theorem-7-2-2-2m", "pf6a p.83 (Theorem M is a corollary of this analysis, exercise 352)"),
], facets=[M("68W40"), M("05D40", "relatedMatch"), A(CCS_PROBALG)],
  aliases=["Theorem K (7.2.2.2)", "Kolipaka-Szegedy theorem"])

# ------------------------------------------------------------------ message passing, pp.90-95

C("survey-propagation", "Survey propagation", "technique", """
A message-passing heuristic from statistical physics: clauses send literals 'surveys' of how
urgently they need them true, literals answer with biases, and the resulting fields pick
variables to fix.""", [
    ("definition", 90, "Viewpoint of statistical mechanics: variables are spins, a SAT instance a distribution whose minimum-energy states satisfy the most clauses; variables and clauses form a bipartite network exchanging messages until it settles."),
    ("definition", 91, "A survey message eta_{C->l} in [0,1] says how urgently clause C needs literal l true (1: desperately; 0: not at all); initially random. Reinforcement messages eta_l (initially 0) act as an external force on each literal (the extension of Chavas, Furtlehner, Mezard and Zecchina and of Braunstein and Zecchina)."),
    ("formula", 91, "Flexibility coefficient of literal l: pi_l = (1 - eta_l) prod_{C containing l} (1 - eta_{C->l}) (eq. (154)). Example: v positive in A, B and negative in C with eta_v = eta_~v = 0 and all three surveys 2/3 gives pi_v = 1/9, pi_~v = 1/3."),
    ("formula", 91, "Field of variable v: p = (1 - pi_v) pi_~v / (pi_v + pi_~v - pi_v pi_~v), q = (1 - pi_~v) pi_v / (same), r = pi_v pi_~v / (same), with p + q + r = 1, the tendencies to be true, false or wild (*) (eq. (155)). The example gives (8/11, 2/11, 1/11); with surveys 1/3 on A and B it gives (5/17, 8/17, 4/17). Fig. 51 draws lines of constant p - q; the field is undefined when pi_v = pi_~v = 0."),
    ("formula", 92, "Bias message from l to C: gamma_{l->C} = (1 - pi_~l) pi'_l / (pi_~l + (1 - pi_~l) pi'_l) with pi'_l = pi_l/(1 - eta_{C->l}) (eq. (156)); new surveys eta'_{C->l} = (prod_{l' in C} gamma_{l'->C}) / gamma_{l->C} (eq. (157); division by zero handled in exercise 359)."),
    ("formula", 92, "Reinforcement update eta'_l = kappa (pi_~l monus pi_l) / (pi_l + pi_~l - pi_l pi_~l), where x monus y = max(x - y, 0) and kappa is a reinforcement parameter (eq. (158)); eta'_l > 0 only if eta'_~l = 0."),
    ("example", 92, "Table (159): a fixed point of the messages for the seven clauses of (7), whose only solutions are those listed on p.92; every solution of a satisfiable clause set yields a fixed point of (154), (156), (157) with eta_l = [l is true in the solution] (exercise 361)."),
    ("history", 95, "An extension of belief propagation in Bayesian networks (J. Pearl, 1988, Chapter 4) from {0,1} to the three values {0,1,*}; analogous heuristics by H. A. Bethe and R. E. Peierls (Proc. Royal Society of London A150 (1935), 552-575) and R. G. Gallager (IRE Transactions IT-8 (1962), 21-28); see Mezard and Montanari, Information, Physics, and Computation (2009), Chapters 14-22."),
    ("history", 90, "Survey propagation: A. Braunstein, M. Mezard and R. Zecchina, Random Structures & Algorithms 27 (2005), 201-226; astonishingly good on random instances just below the satisfiability threshold."),
], rels=[
    ("applied-to", "satisfiability-problem", "pf6a p.90-91"),
    ("applied-to", "random-k-sat", "pf6a p.91 (random instances near the threshold)"),
    ("requires", "sat-threshold", "pf6a p.91"),
], facets=[M("68R07"), M("82B44", "relatedMatch"), M("68T37", "relatedMatch"), A(CCS_LOOPYBP, "relatedMatch"), A(CCS_SAT, "relatedMatch"),
           ("wikidata", "Q4060686", "broadMatch",
            f"Wikidata Query Service 2026-12-08: enwiki article 'Belief propagation' is about Q4060686 ('belief propagation') ({WQS}); match strength is a classification judgement: p.95 presents survey propagation as an extension of belief propagation; no item for survey propagation itself (the enwiki title 'Survey propagation' returned no item in the same query)")],
  aliases=["SP", "survey propagation with reinforcement"])

C("algorithm-7-2-2-2s", "Algorithm 7.2.2.2S (Survey propagation)", "algorithm", """
Iterate survey, flexibility and reinforcement messages until the clauses look pseudo-satisfied,
then fix the strongly biased variables and leave a residual problem for another solver. Knuth's
implementation, per his programs page, is SAT9.""", [
    ("contract", 93, "Input: m nonempty clauses on n variables and parameters kappa (reinforcement damping), N0 and N (minimum and maximum iterations), epsilon (convergence tolerance) and psi (confidence). Output: values for most variables so that the remaining clauses are easy, or unsuccessful termination."),
    ("method", 93, "S1-S8: random surveys, zero reinforcements and flexibilities; on odd iterations i >= N0, strengthen the reinforcement (which starts at 0 and approaches 1 exponentially under the damping factor kappa), update reinforcements by (158), failing if some pi_l = pi_~l = 0, and test pseudo-satisfiability (every clause has a literal not apparently false, in the sense of exercise 358), exiting to S8 if so; otherwise recompute flexibilities (154) and surveys (157), tracking the largest change delta, looping while delta >= epsilon; S8 fixes every variable whose field has |p - q| >= psi (exercise 362)."),
    ("history", 93, "Incorporates two ideas from C. Baldassi's 2012 implementation: reinforcement strength starting at 0 and approaching 1 exponentially, and rating variables 1, 0 or * by the largest component of their field, stopping when every clause has a literal that is true or *."),
    ("data", 93, "Defaults kappa = .995, N0 = 5, N = 1000, epsilon = .01, psi = .50."),
    ("data", 93, "Random 3SAT with 42,000 clauses on 10,000 variables: pseudo-satisfiable at i = 143 (delta about .43), S8 fixed 8,282 variables and unit propagation 57 more, about 218 Mmu; the residual 1526 2-clauses and 196 3-clauses on 1464 variables took WalkSAT 626 steps and 42 Kmu."),
    ("data", 94, "Random 3SAT with n = 10^6, m = 4.2n: more than 800,000 variables eliminated in 32.8 Gmu, then WalkSAT finished with 8.5 Mmu."),
    ("data", 94, "With 4,250,000 clauses on a million variables the defaults failed; kappa = .9999, N0 = 9 gave a poorly biased distribution of (pi_v, pi_~v) after 110 iterations (delta about 0.0098); epsilon = .001 with N = 2000 reached pseudo-satisfaction at i = 1373 with strong biases; psi had to be raised to .99, after which more than 800,000 variables were set and a solution found in 210 Gmu (21 Mmu of it WalkSAT)."),
    ("limitation", 95, "Success is not guaranteed; best used as preliminary screening to set the most delicate variables, not run to full satisfaction (p.93)."),
], rels=[
    ("implements", "survey-propagation", "pf6a p.93"),
    ("solves", "satisfiability-problem", "pf6a p.93"),
    ("requires", "unit-propagation", "pf6a p.93 (applied to the reduced problem)"),
    ("requires", "algorithm-7-2-2-2w", "pf6a p.93-94 (finishes the residual problem)"),
], facets=[M("68R07"), M("68T20", "relatedMatch"), A(CCS_SAT, "relatedMatch")],
  aliases=["Algorithm S (7.2.2.2)", "SP with reinforcement"])
