# oeis-facets-second-reader

> Investigation research/crosswalk/oeis-facets-second-reader/ of the knuth-fascicles inventory: 4 recorded findings, 3 tool files, and the records that cite it. Independent research, not a canonical record.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/oeis-facets-second-reader/

Investigation `research/crosswalk/oeis-facets-second-reader/`.

# oeis-facets-second-reader

- **Record**: [`research/crosswalk/oeis-facets-second-reader/`](https://github.com/spin-arb/knuth-fascicles/tree/master/research/crosswalk/oeis-facets-second-reader/)
- **Programme**: `classification-crosswalk`
- **Log**: [`research/crosswalk/oeis-facets-second-reader/LOG.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/LOG.md)
- **Data files**: 30

An investigation's working record: independent research, distinct from Knuth's text and from the canonical inventory records, which adopt a finding only with their own standing and evidence. Findings are shown as the investigation recorded them.

## Records that cite it

Concepts: [Algorithm 7.2.2.8P (Perfect digital invariants)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/algorithm-7-2-2-8p/), [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/backtracking/), [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/binary-decision-diagram/), [Fullswap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/fullswap/), [Monte Carlo estimation of backtrack cost](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/backtrack-cost-estimation/).

## Findings

An investigation's own kinds: observation, operation (an executed check), counterexample, obstruction, conjecture, oracle, theorem, derivation, gap, next (a stated next step) and others as written. From [`research/crosswalk/oeis-facets-second-reader/findings.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/findings.tsv); each row has a permalink (`#finding-1`).

| No. | Kind | Finding | Evidence |
|---|---|---|---|
| [1](#finding-1) | operation | When oeis.org blocks this client ("temporarily blocked due to excessive usage", plain text where fmt=json was asked), an entry by id is still readable from raw.githubusercontent.com/oeis/oeisdata/main/seq/Annn/Annnnnn.seq (terms in %S/%T/%U, offset in %O). Searches still need oeis.org: space them 5 s or more, and treat a non-JSON body as a refusal, never as 'no results' (an empty search is the body 'null'). | authorities.tsv; data/oeis/*.seq; LOG.md |
| [2](#finding-2) | observation | OEIS A182105 cites pre-fascicle 6A Section 7.2.2.2 eq. (97) for the reluctant doubling sequence; the pinned fasc6a.ps.gz prints it as eq. (130) on p.80, so the OEIS citation is to an earlier draft. The same entry gives Volume 4B p.264, eq. (130), a hardcover locator the repository holds no copy to check. | data/oeis/A182105.seq (%D lines); fasc6a.ps.gz p.80 via tools/pstext.py |
| [3](#finding-3) | observation | The n-omino placement counts 1, 4, 22, 113, 571, 2816, 13616, 64678, 302574 are printed in the answer to exercise 76 on pf5b p.52; exercise 75 (connected subsets) is on p.34. The concept's content row cites pf5b:p34 for both. | fasc5b.ps.gz pp.34, 51, 52 via tools/pstext.py |
| [4](#finding-4) | observation | The K32 matching count quoted at pf5c p.57, 191,898,783,962,510,625, is 31!! = A001147(16); by the reasoning #88 used for fullswap it supports a relatedMatch facet to A001147. Not written: the file is outside this investigation's paths. | data/oeis/A001147.seq |

## Tools

Executable checks and constructions kept with the investigation; each runs from the repository as its log describes.

- [`tools/compare.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/tools/compare.py)
- [`tools/pstext.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/tools/pstext.py)
- [`tools/runs2.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/tools/runs2.py)
