"""Scripted page probes for the second reading of the MPR facets.

usage: python3 -I tools/probe.py fasc5a.ps.gz fasc5a.txt > data/probe.txt
fasc5a.txt is pdftotext -layout of the ghostscript rendering; printed page n is form-feed page n+5.
Each probe names a concept, a printed page and a pattern that the page must contain (whitespace
and hyphenation folded, case ignored). Prints found/missing per probe.
"""
import hashlib, re, sys

PIN = "81293c62503bb15746d8936e069e7fdab0476181457d54f69a28d3d1aeb44675"
PROBES = [
    ("ace-now", 8, r"Ace Now"), ("ace-now", 8, r"stopping rule"),
    ("almost-surely", 11, r"lim\S* ?n?→∞ ?Pr\(An ?\) ?= ?1|almost surely, when n is large"),
    ("cantelli-inequality", 34, r"Cantelli"),
    ("chebyshevs-inequality", 4, r"Chebyshev"),
    ("combinatorial-nullstellensatz", 23, r"combinatorial nullstellensatz"),
    ("combinatorial-nullstellensatz", 45, r"mod p arithmetic"),
    ("conditional-expectation", 2, r"conditional expectation"),
    ("conditional-expectation", 6, r"martingale"),
    ("conditional-expectation-inequality", 5, r"conditional expectation inequality"),
    ("conditional-probability", 2, r"Pr\(A \| B\)|conditional probability"),
    ("coupling-of-random-variables", 22, r"coupling"),
    ("coupling-of-random-variables", 42, r"coupling from the past"),
    ("coupling-of-random-variables", 42, r"Monte Carlo"),
    ("doob-martingale", 10, r"Doob martingale"),
    ("fair-sequence", 7, r"martingale differences, see fair sequences"),
    ("first-moment-principle", 4, r"first moment principle"),
    ("fkg-inequality", 5, r"FKG"), ("fkg-inequality", 17, r"Fortuin"),
    ("four-functions-theorem", 17, r"four functions theorem"),
    ("four-functions-theorem", 35, r"Ahlswede and D\. E\. Daykin"),
    ("hoeffding-azuma-inequality", 9, r"Hoeffding"), ("hoeffding-azuma-inequality", 9, r"Azuma"),
    ("importance-sampling", 25, r"importance sampling"),
    ("jensens-inequality", 4, r"Jensen"),
    ("k-wise-independence", 1, r"k-wise independent"), ("k-wise-independence", 1, r"pairwise independent"),
    ("kolmogorovs-inequality", 9, r"Kolmogorov"),
    ("markovs-inequality", 4, r"Markov"),
    ("martingale", 6, r"martingale"),
    ("maximal-inequality", 8, r"maximal inequality"),
    ("method-of-bounded-differences", 10, r"method of bounded differences"),
    ("method-of-bounded-differences", 10, r"McDiarmid"),
    ("minwise-independent-permutations", 23, r"minwise"), ("minwise-independent-permutations", 23, r"sketch"),
    ("minwise-independent-permutations", 44, r"Jaccard index"), ("minwise-independent-permutations", 44, r"web page"),
    ("nontransitive-dice", 12, r"nontransitive"),
    ("optional-stopping-principle", 8, r"optional stopping principle"),
    ("paley-zygmund-inequality", 24, r"Paley"),
    ("polya-urn-model", 6, r"urn"),
    ("probability-space", 1, r"probability space"),
    ("quite-surely", 12, r"quite surely"), ("quite-surely", 12, r"superpolynomially small"),
    ("random-variable", 1, r"A random variable is a function"),
    ("relative-entropy", 24, r"relative entropy"), ("relative-entropy", 24, r"Kullback"),
    ("second-moment-principle", 4, r"second moment principle"),
    ("stopping-rule", 7, r"stopping rule"),
    ("submartingale", 8, r"submartingale"), ("submartingale", 8, r"supermartingale"),
    ("union-inequality", 14, r"union inequality"),
    ("wald-equation", 20, r"Wald"),
]

def fold(s):
    return re.sub(r"\s+", " ", s.replace("-\n", "").replace("ﬁ", "fi").replace("ﬀ", "ff").replace("ﬂ", "fl"))

def main(ps, txt):
    assert hashlib.sha256(open(ps, "rb").read()).hexdigest() == PIN, "fasc5a digest mismatch"
    pages = open(txt, encoding="utf-8").read().split("\f")
    ok = 0
    for c, pg, pat in PROBES:
        hit = re.search(pat, fold(pages[pg + 5]), re.I) is not None
        ok += hit
        print(f"{c}\tp.{pg}\t{pat}\t{'found' if hit else 'MISSING'}")
    print(f"# {ok}/{len(PROBES)} found")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
