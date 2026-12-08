"""Write data/facet-verdicts.tsv from this reader's page readings (one row per facet).

usage: python3 -I tools/verdicts.py REPO > data/facet-verdicts.tsv
PAGE gives, per concept, the printed pf5a page read and what it says that the placements assume;
OVERRIDE gives per-facet verdicts that differ (disagree: corrected match; hold: basis not on the
pages, left provisional). Every other facet is 'agree'.
"""
import csv, os, sys, tomllib

PAGE = {
 "ace-now": ("p.8", "Ace Now is a card game with a stopping rule, and every strategy breaks even"),
 "almost-surely": ("p.11", "'An a.s.' means lim Pr(An) = 1 as n -> infinity, the asymptotic sense"),
 "cantelli-inequality": ("p.34", "answer 48 names Cantelli's inequality Pr(X >= E X + a) <= var(X)/(var(X) + a^2)"),
 "chebyshevs-inequality": ("p.4", "Chebyshev's inequality as Markov's with f = (x - E X)^2"),
 "combinatorial-nullstellensatz": ("p.23", "exercise 114 states the 'combinatorial nullstellensatz' for a polynomial with a nonzero top-degree coefficient over grid sets Sj"),
 "conditional-expectation": ("p.2", "defines E(X | A) and E(X | Y) on a discrete space; p.6 uses them to define martingales"),
 "conditional-expectation-inequality": ("p.5", "Ross's conditional expectation inequality as a lower bound on Pr(X > 0), compared with the second moment principle"),
 "conditional-probability": ("p.2", "Pr(A | B) = Pr(A and B)/Pr(B)"),
 "coupling-of-random-variables": ("p.22", "'coupling' redefines X and Y on a common space keeping their distributions"),
 "doob-martingale": ("p.10", "Zn = E(Q | X0..Xn), named the Doob martingale"),
 "fair-sequence": ("p.7", "fair sequences, with the margin entry 'martingale differences, see fair sequences'"),
 "first-moment-principle": ("p.4", "'the first moment principle' Pr(X > 0) <= E X for nonnegative integer X"),
 "fkg-inequality": ("p.17", "the FKG inequality (Fortuin, Kasteleyn, Ginibre) for set functions, from the four functions theorem; p.5 calls it the book's most significant expectation inequality"),
 "four-functions-theorem": ("p.17", "exercise 59 'The four functions theorem' on four nonnegative sequences; answer p.35 credits Ahlswede and Daykin"),
 "hoeffding-azuma-inequality": ("p.9", "the 'Hoeffding-Azuma inequality' for a fair sequence with an <= Yn <= bn given the past"),
 "importance-sampling": ("p.25", "importance sampling, with sample size governed by D(y||x) (exercise 124)"),
 "jensens-inequality": ("p.4", "Jensen's inequality f(E X) <= E f(X) for convex f"),
 "k-wise-independence": ("p.1", "independent, k-wise independent and pairwise independent random variables"),
 "kolmogorovs-inequality": ("p.9", "Kolmogorov's inequality for partial sums of independent zero-mean variables"),
 "markovs-inequality": ("p.4", "Markov's inequality Pr(X in S) <= E f(X)/s"),
 "martingale": ("p.6", "martingales with discrete index n, defined by conditional expectations"),
 "maximal-inequality": ("p.8", "the maximal inequality for nonnegative submartingales"),
 "method-of-bounded-differences": ("p.10", "the method of bounded differences through the Doob martingale, with McDiarmid's example and a Lipschitz condition"),
 "minwise-independent-permutations": ("p.23", "exercise 111 defines minwise independent families and sketches; answer p.44 gives Broder's web-page Jaccard estimate and minhash"),
 "nontransitive-dice": ("p.12", "nontransitive dice A, B, C each beating the next"),
 "optional-stopping-principle": ("p.8", "the optional stopping principle for stopping rules that stop within m steps"),
 "paley-zygmund-inequality": ("p.24", "exercise 118 proves the Paley-Zygmund inequality from the second moment principle"),
 "polya-urn-model": ("p.6", "the Eggenberger-Polya urn whose red fraction is a martingale"),
 "probability-space": ("p.1", "a finite or countably infinite set of atomic events with probabilities summing to 1, called a probability space"),
 "quite-surely": ("p.12", "'quite surely' (q.s.) for superpolynomially small failure probability"),
 "random-variable": ("p.1", "'A random variable is a function that assigns a value to every atomic event'"),
 "relative-entropy": ("p.24", "exercise 121 defines relative entropy, 'also called the Kullback-Leibler divergence', and part (b) proves D(y||x) >= 0"),
 "second-moment-principle": ("p.4", "'the second moment principle' Pr(X > 0) >= (E X)^2/E X^2"),
 "stopping-rule": ("p.7", "stopping rules as 0-1 functions Nn of the past"),
 "submartingale": ("p.8", "submartingales and supermartingales with discrete index"),
 "union-inequality": ("p.14", "exercise 22 'union inequality' Pr(A1 or ... or An) <= sum Pr(Aj)"),
 "wald-equation": ("p.20", "exercise 83: 'Wald's equation' E S_N = (E N)(E X1) for independent nonnegative Xn and a stopping rule"),
}
OVERRIDE = {
 ("coupling-of-random-variables", "msc2020", "60J10"): ("agree", "", "p.42", "answer 101 uses coupling from the past on a three-state chain, with monotone Monte Carlo"),
 ("coupling-of-random-variables", "acm-ccs-2012", "10002950.10003648.10003670.10003677"): ("agree", "", "p.42", "answer 101 uses coupling from the past, with monotone Monte Carlo"),
 ("coupling-of-random-variables", "wikidata", "Q5178037"): ("agree", "", "p.42", "coupling from the past is named in answer 101"),
 ("coupling-of-random-variables", "wikipedia", "en:Coupling from the past"): ("agree", "", "p.42", "coupling from the past is named in answer 101"),
 ("minwise-independent-permutations", "msc2020", "68P20"): ("agree", "", "p.44", "answer 111: minwise independence introduced by Broder to compare web pages"),
 ("minwise-independent-permutations", "acm-ccs-2012", "10002951.10003317.10003338.10003342"): ("agree", "", "p.44", "answer 111: the sketches estimate the Jaccard index of two web pages"),
 ("minwise-independent-permutations", "wikidata", "Q865360"): ("agree", "", "p.44", "answer 111 names the Jaccard index"),
 ("minwise-independent-permutations", "wikipedia", "en:Jaccard index"): ("agree", "", "p.44", "answer 111 names the Jaccard index"),
 ("minwise-independent-permutations", "wikidata", "Q11091745"): ("agree", "", "p.44", "answer 111 names approximate 'minhash' algorithms"),
 ("minwise-independent-permutations", "wikipedia", "en:MinHash"): ("agree", "", "p.44", "answer 111 names approximate 'minhash' algorithms"),
 ("four-functions-theorem", "wikidata", "Q4695203"): ("agree", "", "p.35", "answer 59 credits the result to R. Ahlswede and D. E. Daykin (1978)"),
 ("four-functions-theorem", "wikipedia", "en:Ahlswede–Daykin inequality"): ("agree", "", "p.35", "answer 59 credits the result to R. Ahlswede and D. E. Daykin (1978)"),
 ("fkg-inequality", "msc2020", "60E15"): ("agree", "", "p.5", "named among expectation inequalities, 'the most significant' for the book"),
 ("ace-now", "wikidata", "Q7098950"): ("agree", "", "p.8", "Ace Now is a stopping problem; this reader's answer has no item for the game"),
 ("submartingale", "wikidata", "Q534112"): ("disagree", "relatedMatch", "p.8", "every martingale is a submartingale (p.8), so the martingale item is narrower, not broader; the article treats sub- and supermartingales, hence relatedMatch; this reader's entity search finds no labelled item for submartingale or supermartingale"),
 ("submartingale", "wikipedia", "en:Martingale (probability theory)"): ("disagree", "relatedMatch", "p.8", "as for the Wikidata facet: martingale is the narrower notion"),
 ("combinatorial-nullstellensatz", "msc2020", "11C08"): ("hold", "", "p.23", "the first reader's basis (Cauchy-Davenport-type applications) is not on pp.23-24 or answers pp.44-45, whose application (answer 116, p.45) is a graph theorem mod p"),
 ("k-wise-independence", "msc2020", "68W20"): ("hold", "", "p.1", "pf5a's pages define k-wise independence but nowhere tie it to randomized algorithms or derandomisation"),
 ("k-wise-independence", "acm-ccs-2012", "10003752.10010061.10010062"): ("hold", "", "p.1", "pf5a's pages define k-wise independence but nowhere tie it to derandomisation"),
}

def main(repo):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "scheme", "code", "match", "verdict", "new_match", "page", "note"])
    used = set()
    for c in open(os.path.join(here, "data/concepts.txt")).read().split():
        for f in tomllib.load(open(os.path.join(repo, "inventory/concepts", c + ".toml"), "rb"))["facets"]:
            k = (c, f["scheme"], f["code"])
            if k in OVERRIDE:
                used.add(k); v, nm, pg, note = OVERRIDE[k]
            else:
                v, nm, (pg, note) = "agree", "", PAGE[c]
            w.writerow([c, f["scheme"], f["code"], f["match"], v, nm, pg, note])
    assert used == set(OVERRIDE), set(OVERRIDE) - used

if __name__ == "__main__":
    main(sys.argv[1])
