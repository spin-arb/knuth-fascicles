# Zero-byte test (Mycroft)

> Mycroft's three-operation test h & (x - l) & ~x for a zero byte in a word, with a four-operation exact variant that flags every zero byte.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/zero-byte-test/

Concept `zero-byte-test`, type technique.

# Zero-byte test (Mycroft)

Mycroft's three-operation test h & (x - l) & ~x for a zero byte in a word, with a four-operation exact variant that flags every zero byte.

- **Record**: `zero-byte-test` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/zero-byte-test.toml))
- **Type**: technique
- **Aliases**: haszero, Mycroft's trick, find zero byte

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 20 (draft pagination); observed): Decide whether any byte of a word is zero, e.g. to find the end of a 0-terminated string 8 bytes at a time (pf1a p.20). With h = #80...80 and l = #01...01: t = h & (x - l) & ~x is zero iff every byte is nonzero (eq. (90), Mycroft 1987, three operations): for x_j != 0, (x_j - 1) & ~x_j = 2^(rho x_j) - 1 \< #80; for the rightmost zero byte the subtraction yields #ff there. rho t = 8j + 7 locates the rightmost zero byte, but t does not determine the leftmost (exercise 94).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.20

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 20 (draft pagination); observed): Exact flags t_j = 128\[x_j = 0\] in four operations: t = h & ~(x | ((x | h) - l)) (eq. (91)); then lambda t = 8j + 7 gives the leftmost zero byte. Variants: search for byte value c by testing x ^ (cc...c)_256; replace l by c\*l (c \<= 128) to flag bytes less than c; byte-difference mask '\*' substitution example 'beaching'/'belching' (eq. (92)). MMIX 'BDIF t,l,x' does it in one instruction since 1 monus x_j = \[x_j = 0\].
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.20

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 21 (draft pagination); provisional): Derived about (94): a = (2^56 - 1)/(2^7 - 1) = (1 + 2^7)(1 + 2^14)(1 + 2^28) exactly, so the three shift-and-add steps the text offers are the same multiplication; and for t = sum of f_j 2^(8j+7) the top byte of a\*t mod 2^64 is exactly the flag pattern (f_7...f_0)_2, so the 256-byte table is indexed by the flag pattern itself (checked for all 256 patterns).
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt); second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: a = #2040810204081 = (1+2^7)(1+2^14)(1+2^28); the three shift-and-add steps equal the product and the top byte is the flag pattern for all 256 patterns ([`research/verify/pf1a-broadword-second-reader/tools/check_b.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_b.c), [`research/verify/pf1a-broadword-second-reader/data/check_b-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_b-output.txt))

### Cost and measurements

- **data** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/), p. 20 (draft pagination); provisional): Executed on words built from adversarial byte values: (90) is zero iff no byte is zero and then rho t = 8j + 7 at the rightmost zero byte; (91) gives exactly 128\[x_j = 0\] per byte; (91) with c\*l (c \<= 128) gives exactly 128\[x_j \< c\] per byte (derived reason: (x_j | 128) \>= c, so no borrow crosses a byte); (93) gives 128\[x_j \< y_j\] for all byte values and reduces to (91) at y = l; (92) turns 'beaching', 'belching' into 'be\*ching'; answer 94's first paragraph (t_j nonzero iff (x_j...x_0)_256 \< (1...1)_256) holds.
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt); second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: (90) (rightmost zero byte, rho t = 8j + 7), (91), (91) with c*l for c = 1..128, (93), (92) on beaching/belching, and answer 94's first paragraph, on 400000 adversarial words and exhaustive pair models ([`research/verify/pf1a-broadword-second-reader/tools/check_b.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_b.c), [`research/verify/pf1a-broadword-second-reader/data/check_b-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_b-output.txt))

### Limitations

- **limitation** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/) [§7.1.3, answers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/exercises/), p. 86 (draft pagination); provisional): Finding: answer 94's general statement (for an arbitrary constant l = (l_7...l_0)_256, t_j is nonzero iff (x_j...x_0)_256 \< (l_j...l_0)_256 and x_j \< 128) is false as stated. With b_j the borrow from the lower bytes, executing (90) over all 256 x 256 x 2 values of (x_j, l_j, b_j) shows t_j nonzero iff x_j \< 128 and x_j \< l_j + b_j \<= x_j + 128; the printed condition omits the upper bound and disagrees in 16384 of the 131072 cases, all with l_j \>= 128 (for l_j = 128 only at x_j = 0 with a borrow). Smallest-shaped counterexample: x = 0, l = #c80a, byte 1. The statement is right when every l_j \<= 127, and the main text's use (c\*l with c \<= 128, testing whether any byte is below c) remains exact. No entry of err4f1 or err4a addresses it (searched 2026-12-06); whether the printed fascicle keeps the statement is unknown.
  Evidence: derived by fascicle-inventory--broadword-operative-readback; checked in [`research/inventory/broadword-operative-readback/data/readback-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/broadword-operative-readback/data/readback-run.txt); statement read at [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz) p.86 (answer 94); second reading 2026-12-08 (reproduce-and-verify--pf1a-broadword-second-reader, independent code from the printed text; fasc1a.ps.gz fetched afresh, sha256 9c86bfde... checked): agrees: byte model 16384 of 131072 disagreements, all with l_j >= 128, at l_j = 128 only x_j = 0 with a borrow; x = 0, l = #c80a leaves byte 1 unflagged; the errata search was not repeated ([`research/verify/pf1a-broadword-second-reader/tools/check_b.c`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/tools/check_b.c), [`research/verify/pf1a-broadword-second-reader/data/check_b-output.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/verify/pf1a-broadword-second-reader/data/check_b-output.txt))

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → specialises | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/swar/) | (observed) | pf1a p.20 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| → requires | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/ruler-function/) | (observed) | pf1a p.20 (rho t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| → requires | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/binary-logarithm-function/) | (observed) | pf1a p.20 (lambda t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Bytewise comparison (SWAR less-than flags)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/bytewise-comparison/) | (observed) | pf1a p.21: (93) reduces to (91) when y = l ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/concepts/swar/) | (observed) | pf1a p.20 eqs. (90)-(92) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [broadword-operative-readback](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/broadword-operative-readback/) | `research/inventory/broadword-operative-readback/` | 3 observation, 2 operation, 1 obstruction | 1 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |
| [pf1a-broadword-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/research/verify/pf1a-broadword-second-reader/) | `research/verify/pf1a-broadword-second-reader/` | 4 observation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.20: Mycroft's test whether a word contains a zero byte, used to search a string for the first appearance of a byte value; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (observed) | code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-179/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.20: the test serves to search a long string for the first appearance of a byte value; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
