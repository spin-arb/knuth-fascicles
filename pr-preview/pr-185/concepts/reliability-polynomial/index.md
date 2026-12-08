# Reliability polynomial (multilinear representation)

> The unique multilinear integer polynomial F(x1..xn) agreeing with f on 0-1 inputs; evaluated at probabilities it is the probability that f = 1 when each xj is independently 1 with probability pj, and it is computed from the BDD bottom-up by Boole's law of development in O(B(f)) steps.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/reliability-polynomial/

Concept `reliability-polynomial`, type mathematical-object.

# Reliability polynomial (multilinear representation)

The unique multilinear integer polynomial F(x1..xn) agreeing with f on 0-1 inputs; evaluated at probabilities it is the probability that f = 1 when each xj is independently 1 with probability pj, and it is computed from the BDD bottom-up by Boole's law of development in O(B(f)) steps.

- **Record**: `reliability-polynomial` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/reliability-polynomial.toml))
- **Type**: mathematical-object
- **Aliases**: multilinear representation, network reliability polynomial, Boole's law of development

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 9 (draft pagination); observed): Every Boolean f has a unique polynomial F with F = f on {0,1}^n and degree at most 1 in each variable; F has integer coefficients (exercise 7.1.1-12).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.9

### How it works

- **method** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 10 (draft pagination); observed): Work upward through the BDD computing the reliability of each bead from those of its LO and HI beads with (20) (exercise 26, O(B(f)) steps); exercise 29 also gives F'(p); exercise 30 finds the single solution of maximum probability contribution.
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.10

### Results

- **formula** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 9 (draft pagination); observed): F(x1..xn) = (1 - x1) F0(x2..xn) + x1 F1(x2..xn), with F0, F1 the representations of f(0, ...) and f(1, ...) (eq. (20)), Boole's 'law of development'; the same recurrence makes F the reliability polynomial F(p1..pn).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.9

### Examples

- **example** ([pf1b](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/) [§7.1.4](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/), p. 9 (draft pagination); observed): Edge-connectivity of P3xP3 with independent edge probabilities p_uv; for P8xP8 (112 edge variables, BDD 43,790 nodes) F(p) and F'(p) are computed in a second or two and plotted in (21).
  Evidence: [fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz) p.9

## Where it is treated

| How | Section |
|---|---|
| defined | pf1b [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/pf1b/7.1.4/) |
| defined | v4f1 [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4f1/7.1.4/) |
| defined | v4a [§7.1.4 Binary decision diagrams](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/works/v4a/7.1.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Binary decision diagram (BDD)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/binary-decision-diagram/) | (observed) | pf1b p.10 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz)) |
| → specialises | [Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/bdd-semiring-evaluation/) | (observed) | pf1b p.11 ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz)) |
| ← approached by | [Conditional expectation inequality (Ross)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/concepts/conditional-expectation-inequality/) | (observed) | pf5a:mpr p.5 ([fasc5a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc5a-ps-gz)): approximating reliability polynomials of monotone Boolean functions |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [prefascicle-facets-second-reader: second reading of the remaining pre-fascicle facets](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/crosswalk/prefascicle-facets-second-reader/) | `research/crosswalk/prefascicle-facets-second-reader/` | 3 observation, 1 obstruction | 4 |
| [pf1b-bdd](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/pf1b-bdd/) | `research/inventory/pf1b-bdd/` | 9 observation, 4 next, 1 obstruction | 5 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`90B25`](https://zbmath.org/classification/?q=cc%3A90B25) Reliability, availability, maintenance, inspection in operations research | related | (observed) | code and label 'Reliability, availability, maintenance, inspection in operations research' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`62N05`](https://zbmath.org/classification/?q=cc%3A62N05) Reliability and life testing | related | (observed) | code and label 'Reliability and life testing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 disputes the scope: 62N05 sits under 62Nxx Survival analysis and censored data (statistical inference on lifetimes), while the draft (pp.9-10) treats the reliability polynomial as an exact probability computed from the BDD by Boole's law of development, with no statistical estimation; 90B25, which 62N05 itself cross-references, already carries the placement ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)); left provisional; further reading 2026-12-08, [`research/crosswalk/prefascicle-corrections-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-corrections-second-reader:) code and label 'Reliability and life testing' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); read on pf1b ([fasc1b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/sources/#src-fasc1b-ps-gz), sha256 f48aa27b…, digest checked) p.9: p.9: the reliability polynomial is the probability that a random subgraph is connected, the reliability of a system; 62N05 'Reliability and life testing' treats system reliability statistically and itself points to 90B25; relatedMatch asserts only that association, not containment, so the 2026-12-07 scope objection does not defeat it; match agreed by this further reader, so the placement now has two readers; match strength is a classification judgement; settled 2026-12-08, [`research/crosswalk/contested-placements:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/contested-placements:) kept (objection fails): code, label and description 'Reliability and life testing (See also 90B25)' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); 90B25 in turn says '(See also 60K10, 62N05)'; the 2026-12-07 objection is one of containment (62Nxx is statistical inference on lifetimes, pf1b pp.9-10 compute an exact probability), but relatedMatch asserts association, not containment, and pf1b p.9 names the polynomial a reliability polynomial, the probability that a system of independent components works, which is the reliability function that 62N05 and the 90B25 it cites study; the 2026-12-08 reader's answer stands; no withdrawal (only one reader rejects it) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-07 ([`research/crosswalk/pf1b-msc-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1b-msc-second-reader)): code and label re-read in MSC_2020.csv (sha256 f7c889354c20…); class scope, parent headings and cross-references checked against the record's located content; placement agreed |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/acm-ccs-2012/) | `10003033.10003083.10003095` | related | (observed) | concept 'Networks → Network properties → Network reliability' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): concept and path 'Networks → Network properties → Network reliability' re-read in the pinned acm_ccs2012-1626988337597.xml (sha256 49f791172553…, digest checked); match judged agree ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikidata/) | [`Q7254398`](https://www.wikidata.org/wiki/Q7254398) | related | (observed) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Pseudo-Boolean function' is about Q7254398 ('Pseudo-Boolean function') ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): item 'Pseudo-Boolean function' (generalization of binary functions), enwiki sitelink Pseudo-Boolean function, not a redirect, re-read through the Wikidata Query Service 2026-12-08 ([`research/crosswalk/prefascicle-facets-second-reader/data/wqs.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wqs.json)); match judged agree with a note: the multilinear representation is a pseudo-Boolean function, so broadMatch would also be defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-185/classifications/wikipedia/) | [`en:Pseudo-Boolean_function`](https://en.wikipedia.org/wiki/Pseudo-Boolean_function) | related | (observed) | article title confirmed to exist by the same query ([`research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1b-bdd/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement; match strength is a classification judgement; second reading 2026-12-08 (classification-crosswalk--prefascicle-facets-second-reader): page 'Pseudo-Boolean function' is an article, not a redirect, with wikibase_item=Q7254398 (Wikipedia pageprops 2026-12-08, [`research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/wp-0.json)); match judged agree with a note: the multilinear representation is a pseudo-Boolean function, so broadMatch would also be defensible ([`research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/prefascicle-facets-second-reader/data/judgements.tsv)) |
