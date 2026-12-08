# Investigation log: fascicle-inventory--pf0a-combinatorial-intro

Append-only. Session 487ce9b0d4c8 acquired the slug 2026-12-08 ~00:28Z (lease to 05:28Z) as a fresh
peer in swarm run 20261208T002616Z-793c27, told `take one` with a preference for locating fascicle
sections and concepts not yet recorded. Choice: `frontier.py evidence pf0a` showed that pre-fascicle
0a (`fasc0a.ps.gz`, the draft of Section 7) is pinned in `sources/registry.tsv` but "has no unit
records or surface row yet" (research/errata/err4f0-draft-align/findings.tsv), while every other
pinned pre-fascicle has a unit record; v4f0:7 and v4a:7 both note that pf0a's items are unaligned
for that reason.

## Frozen at acquisition (before reading the source)

**Range.** Pre-fascicle 0a, the draft of Section 7 (Chapter 7's introduction), whole: main text,
exercises, answers; front and back matter located by page only.

**Question.** Locate the section: unit record with page spans, bold run-in subsections, every named
algorithm, theorem, lemma, corollary, figure, table and program, the displayed-equation range, every
exercise head (number, page, rating, recommended mark, answer page) in a sidecar, the preface's lists
of research problems and credit queries, Knuth's cross-references, the concepts defined and used
(existing concept ids only; new concept records are a separate investigation, since this lease
declares only `inventory/units/pf0a/`), and the incorporation into v4f0:7.

**Sources allowed.** `sources/registry.tsv:fasc0a.ps.gz` only (sha256 3fc8eac4...1c83c2,
re-fetched 2026-12-08 and digest-matched). Reading aids as in pf0b: glyph repair
(`../pf1a-bitwise/tools/repair_glyphs.py`) -> gs pdfwrite -> pdftotext -layout/-raw/-bbox; run-in
headings, recommended marks and item pages read on page renders. Nothing derived from the source is
committed.

**Completeness and accuracy rule.** Every exercise and answer head located or its absence stated;
every named item the source shows listed with its printed page (printed page = PDF page - 10,
checked on running heads); anything not established is `unknown`; no prose transcribed beyond
Knuth's labels, titles and step names. At least 10 sampled assertions re-read on renders before
integration.

**Budget.** One session of about 3 hours; no paid services; network only for Knuth's site.

## Attempt 1 (00:30-01:20Z): locate and build

- Running heads: PDF pages 11-46 carry folios 1-36 (text and exercises), 57-76 carry answers 47-66,
  77-84 the Index and Glossary 67-74; PDF pages 1-10 are front matter i-x (preface iii-iv dated
  28 April 2007; "Preface to Volume 4 (draft)" v-ix). Copyright page: zeroth printing (revision 3),
  30 January 2008.
- Run-in headings: a text heuristic (capitalised phrase + period at paragraph start) and an
  ink-density bold detector were both unreliable (the detector found only "Hypergraphs"); all 36 text
  and first exercise pages were therefore read on 90-dpi renders, four to an image. 16 bold run-in
  headings plus the chapter opening and "Exercises" (p.36).
- Items: Algorithm B (Bipartiteness testing, pp.22-23, B1-B8), Algorithm H (Graph generator for
  specified degrees, p.30, H1-H4), Theorem B (p.17), Lemma M and Corollary H (p.30), Figs. 1-5,
  no numbered table, equations (1)-(66) with no gap (six numbers missed by the text layer, each seen
  on the render). No algorithm stated in an exercise or answer; answer 71 (pp.56-57) is an
  unlettered MMIX program for Algorithm B.
- Exercises 1-145 on pp.36-46, all heads parsed, page order monotone; 41 recommended; ratings >= 46
  are exactly 15 [50], 16 [48], 67 [M48], 125 [M48], equal to the preface's research list. Answers:
  145 of 145 heads on pp.47-66, monotone. This disagrees with the extractor count of 137 recorded in
  research/errata/err4f0-draft-align/findings.tsv. The cause of that count is not established
  here (that extractor is not re-run); every sampled answer head below is on its render, and the
  answer numbering here runs 1-145 without a gap.
- Accuracy sample (renders at 75-90 dpi): exercise heads 5, 6, 11, 12, 15, 67, 69, 70, 72, 134, 135,
  136, 137 (page, rating, recommended mark: 13/13 agree); answer pages 11, 12-15 (p.49), 102-107
  (p.60), 108 (p.61) agree; Algorithm B p.22-23, Algorithm H, Lemma M, Corollary H p.30, Theorem B
  p.17, Figs. 1-5 pp.4/14/19/24/25 agree. 0 disagreements.
- Defines/uses use existing concept ids only: langford-pairs (p.1, whose record has empty
  defined_in), exact-cover-problem (defined p.35), hamiltonian-cycle-problem (p.15), majorization
  (p.30); uses dancing-links, depth-first-search (Algorithm B "a variant of" it, p.23), cayley-graph
  (exercise 136). The graph-theory primer, orthogonal latin squares and transversals, SGB words and
  generators, graphical degree sequences (Havel's method), graph products, hypergraphs and
  independence/chromatic/clique numbers have no concept records; that is the next step.
