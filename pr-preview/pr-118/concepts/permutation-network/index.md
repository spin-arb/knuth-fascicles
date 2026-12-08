# Permutation network P(2n) (Duguid-Le Corre / Benes)

> The recursive Duguid-Le Corre/Benes network of crossbars that realises every permutation of 2n lines, routed by following the even cycles that pair inputs with outputs.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/concepts/permutation-network/

Concept `permutation-network`, type data-structure.

# Permutation network P(2n) (Duguid-Le Corre / Benes)

The recursive Duguid-Le Corre/Benes network of crossbars that realises every permutation of 2n lines, routed by following the even cycles that pair inputs with outputs.

- **Record**: `permutation-network` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/permutation-network.toml))
- **Type**: data-structure
- **Aliases**: Benes network, rearrangeable network, P(2n)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): A network of 2-element crossbars (each passes or exchanges its two lines) that can realise every permutation of its inputs: P(2n) is a first column of n crossbars, two copies of P(n) fed by the upper and lower outputs, and a last column of n crossbars (pf1a p.14, Fig. 12 for n = 4). Discovered independently by A. M. Duguid and J. Le Corre in 1959 after D. Slepian; see Benes 1965, Sec. 3.3 (p.13).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.14, p.13
- **assumption** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): Direction convention: a permutation pi is specified by the contents wanted on the output lines, output line j receiving input element j pi; in register form x' = (x_{(N-1)pi} ... x_{1 pi} x_{0 pi})_2, so new bit j is old bit j pi. The example 'route (0,...,7) to (3,2,4,1,6,0,5,7)' means output line 0 gets 3, line 1 gets 2, ..., line 7 gets 7.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.13 (statement before (71)), p.14 (72) and the constraints {A,B} = {3,2}, ..., {G,H} = {5,7}

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): Routing (pp.14-15): build the multigraph whose vertices are input pairs {ab, cd, ...} and output pairs {AB, CD, ...}, with an edge when an input pair and an output pair share an element; every vertex has degree 2 and edges alternate lower/upper case, so it is a union of disjoint even cycles (double bonds allowed). Choosing one crossbar setting on a cycle forces the rest; k cycles give 2^k settings of the outer columns; recurse into the inner P(n). Worked example: route (0..7) to (3,2,4,1,6,0,5,7), forced chains (73)-(74), cycles (75).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.14-15
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 14 (draft pagination); provisional): Operative routing procedure (editorial reconstruction of pp.14-15 with answer 51(b); not printed as numbered steps). Input: N = 2^d and the output list p (output line j receives element p_j). If N = 2 the single crossbar exchanges iff p_0 = 1 (mask c with Theta(1,c) = {c}). Otherwise give every element a side s(x) in {even, odd} subject to s(x) != s(x xor 1) (the two members of an input pair go to different inner networks) and s(p_2i) != s(p_2i+1) (the two members of an output pair come from different inner networks); following these two constraints alternately from any unassigned element walks one cycle of the graph (75), the first choice on each cycle is free and the rest forced. Then first-column crossbar i exchanges iff element 2i goes odd; last-column crossbar i exchanges iff p_2i comes from the odd network. The even (odd) inner network has input i = the even-side (odd-side) member of input pair i, and must deliver at its output i the even-side (odd-side) member of output pair {p_2i, p_2i+1}; numbering every element by x \>\> 1 gives the two half-size output lists. Route both recursively and combine masks as in the zipper formula below. Masks are in execution order theta_0..theta_{d-1}, theta^_{d-2}..theta^_0 of (71), a 1 at the lower line of each exchanging crossbar.
  Evidence: editorial reconstruction from [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.14-15 and p.80 (answer 51(b)); executed by [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py), which reproduces (73), (74), (75) and realises all 8! permutations for d = 3 and random permutations for d <= 6 through (69)/(71); no second reader
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 13 (draft pagination); observed): For N = 2^d lines: 2d-1 columns, the source of the 2d-1 delta-swaps of (71); settings storable in about N lg N - N/2 bits (answer 62).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.13
- **construction** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): Wiring for N = 2^d lines numbered 0..N-1 (line j = bit position j): each first-column crossbar joins lines 2i and 2i+1; the lines left on even positions (a, c, e, g in (72)) form one inner P(N/2) and the odd ones (b, d, f, h) the other, and the last column again joins 2i and 2i+1, so {a,c,e,g} = {A,C,E,G} and {b,d,f,h} = {B,D,F,H}. Unrolled, each inner network works on one parity class with every distance doubled, so the 2d-1 columns are 2^0-, 2^1-, ..., 2^(d-1)-, ..., 2^1-, 2^0-swaps; a crossbar between lines j and j + 2^k has bit k of j equal to 0, hence column masks theta_k, theta^_k are submasks of the magic mask mu_{d,k}. Exercise 58 states that the first d columns, stretched into horizontal lines, perform a 1-swap, 2-swap, ..., 2^(d-1)-swap.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.14 ((72) and the parity constraints), p.56 (exercise 51 statement: theta_k, theta^_k contained in mu_{d,k} 'so that (71) corresponds to Fig. 12'; exercise 58 statement)
- **construction** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/exercises/), p. 56 (draft pagination); observed): Omega router (exercise 58): the first d columns of P(2^d) alone (N d/2 crossbars) form a banyan network, with exactly one path from each input i to each output j; after k swapping steps that path is on line l(i,j,k) = ((i \>\> k) \<\< k) + (j mod 2^k). It realises exactly 2^(N d/2) permutations (lg of that is about half of lg N!), namely those phi with lambda(i phi xor j phi) \>= rho(i xor j) for all i != j; D. Lawrie (IEEE Trans. C-24, 1975) proved the corresponding condition necessary and sufficient for arbitrary, possibly partial, mappings with 2x2 mapping modules. These are the permutations (71) handles with all theta^_k = 0.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.56-57 (exercise 58), p.81-82 (answer 58), p.80 (answer 51: 'many other useful permutations ... handled by (71) with theta^_k = 0')

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/exercises/), p. 82 (draft pagination); observed): Choices and their number: each cycle of the input-pair/output-pair graph admits exactly two settings of the crossbars it touches, complementary to each other, so k cycles give 2^k settings of the first and last columns (p.15). For a uniformly random permutation of 2n elements, the number k of cycles has generating function G(z) = prod_{j=1..n} (2n - 2j + z)/(2n - 2j + 1); E k = H_{2n} - H_n/2 = (1/2) ln n + ln 2 + gamma/2 + O(1/n), and the mean number of outer settings E 2^k = G(2) = (2^n n!)^2/(2n)! = sqrt(pi n) + O(n^{-1/2}) (answer 60).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.15 (75) and text, p.57 (exercise 60), p.82 (answer 60); the distribution was also checked exhaustively for 2n = 4 and 8 by [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py)
- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/exercises/), p. 80 (draft pagination); observed): Mask recursion (answer 51(b)): the masks of P(2^d) are theta_k = theta'_{k-1} zip theta''_{k-1} and theta^_k = theta^'_{k-1} zip theta^''_{k-1} for 1 \<= k, where (theta'...), (theta''...) are mask sequences of the two inner P(2^(d-1)) and theta_0, theta^_0 are the outer columns; base Theta(1,c) = {c}. With the zipper x zip y = (... x1 y1 x0 y0)_2 of (76), the primed (first) sequence lands on the odd lines.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.80 (answer 51(b)), p.16 (76); the odd-line placement of the primed sequence follows from (76) and was checked by [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py)

### Cost and measurements

- **cost** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/exercises/), p. 82 (draft pagination); observed): P(2^d) has (2d-1)2^(d-1) crossbars (exercise 57). Since the two choices on each cycle are complementary (for d \> 1), one can always take the setting with at least half its crossbars inactive, so every permutation is realisable with at most d 2^(d-1) active crossbars, the middle column being the exception to the halving (answer 57). Storing all settings takes (2d-1)2^(d-1) = Nd - N/2 bits, and the inverse permutation is obtained by running the columns right to left; any representation of an arbitrary permutation needs at least lg N! \> Nd - N/ln 2 bits, so this is nearly optimal in space (answer 62, after Heckel and Schroeppel 1980).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.56 (exercise 57), p.81 (answer 57), p.82 (answer 62)

### Examples

- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 14 (draft pagination); observed): Worked example (72)-(75): routing (0..7) to (3,2,4,1,6,0,5,7), choosing h = 7 (do not disturb line 7) forces H=7, G=5, e=5, f=4, D=4, C=1, a=1, b=0, F=0, E=6, g=6 (73); h = 6 gives the complementary chain (74); either completes with d = 3 (B=3, A=2, c=2) or d = 2 (B=2, A=3, c=3). The graph has two cycles, ab-EF-gh-GH-ef-CD-ab (from (73)/(74)) and the double bond cd = AB, so 2^2 outer settings.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.14 (73)-(74), p.15 (75)
- **example** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 14 (draft pagination); provisional): Complete settings for that example (derived, not printed): with (73) and d = 3, the outer columns are theta_0 = #11 (crossbars at lines 0-1 and 4-5 exchange) and theta^_0 = #05 (lines 0-1 and 2-3); the inner networks must realise even-side list (1,0,3,2) and odd-side list (1,2,0,3) in their own numbering, which with the same rule (keep each cycle's largest element in place) give theta_1 = 0, theta_2 = #02, theta^_1 = #13; the five delta-swaps at distances 1, 2, 4, 2, 1 with masks #11, #00, #02, #13, #05 turn x = (x7 ... x0)_2 into (x7 x5 x0 x6 x1 x4 x2 x3)_2, i.e. the required permutation.
  Evidence: derived by [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py) from the procedure above; outer columns agree with (73) and the d = 3 completion on p.14; inner settings are one of the 2^k choices at each level

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/), p. 15 (draft pagination); observed): Fixed lines: when input and output agree on the bottom lines, the free choices can be made so that no crossbar touching those lines is active, which is why the 64-bit (71) also serves a 60-bit register without needing the four extra bits (p.15). Operationally, starting each cycle at its largest element and leaving that element on its own line achieves this for fixed top bit positions.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz) p.15; the operational rule is an editorial reading of the choice h = 7 in (73), checked on 200 random 60-bit cases by [`research/inventory/benes-operative-readback/tools/benes.py`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/benes-operative-readback/tools/benes.py)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.13-15 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz)) |
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/concepts/magic-masks/) | (observed) | pf1a p.56 exercise 51: column masks are submasks of mu_{d,k} ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz)) |
| → requires | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/concepts/perfect-shuffle/) | (observed) | pf1a p.80 answer 51(b): inner mask sequences combine by the zipper of (76) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.13-15 Fig. 12 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f1.textxt:72`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-72) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 159, line 3 of answer {58(d)} | new-text | Fixes two glyphs and adds a remark on the Sylow 2-subgroup T of permutations realisable by whole-block switching, which includes bit reversal and cyclic shifts. | (observed) |
| [`err4f1.textxt:73`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-73) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 160, new paragraph for end of answer 58 | answer | Adds the answer to the new part (f) of exercise 58. | (observed) |
| [`err4f1.textxt:75`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-75) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 161, replacement for answers 72 and 73 | answer | Replaces answers 72 and 73 for the rewritten exercises: gather-flip as a cyclic shift of a bitonic permutation, mask computation, and the radix-sort argument for d steps. | (observed) |
| [`err4f1.textxt:10`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-10) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 14, lines 4--5 | new-text | Adds the base case of the recursive crossbar construction (P(2) is a single crossbar) and reinforces the claim that every setting of the crossbars gives a permutation. | (observed) |
| [`err4f1.textxt:12`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-12) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 17, replacement for the paragraph containing {\eq(81)} | new-text | Rewrites the paragraph around (81): presents the sheep-and-goats (grouping) operation, introduces the gather-flip variant (81') as easier to implement, and says d steps of either give any permutation of 2^d bits (exercises 72-73); the layout shift moves lines from page 16 to 15 and alters the index. | (observed) |
| [`err4f1.textxt:26`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-26) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 56, line 5 of exercise 58 | wording | Gives 'inverse butterfly' as a second name for the Omega router. | (observed) |
| [`err4f1.textxt:27`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-27) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 57, new part for exercise 58 | exercise | Adds part (f) to exercise 58: a permutation is Omega-routable iff Batcher's bitonic sorting network sorts it. | (observed) |
| [`err4f1.textxt:28`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-28) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 57, replacement for exercise 72 | exercise | Replaces exercise 72: now asks to show gather-flip is Omega-routable, crediting Hilewitz and Lee. | (observed) |
| [`err4f1.textxt:29`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/errata/#err4f1-textxt-29) | [v4f1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/works/v4f1/) | p. 58, replacement for exercise 73 | exercise | Replaces exercise 73: d well-chosen sheep-and-goats or gather-flip steps implement any 2^d-bit permutation. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [benes-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/research/inventory/benes-operative-readback/) | `research/inventory/benes-operative-readback/` | 2 observation, 1 operation, 1 obstruction | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/classifications/acm-ccs-2012/) | `10010520.10010521.10010528.10010530` | related | (provisional) | concept 'Computer systems organization → Architectures → Parallel architectures → Interconnection architectures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) Mathematical problems of computer architecture | related | (provisional) | code and label 'Mathematical problems of computer architecture' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-118/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
