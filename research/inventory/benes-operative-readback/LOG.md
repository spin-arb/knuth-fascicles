# Investigation log: fascicle-inventory--benes-operative-readback

Append-only. Session f924a8214143 acquired the slug 2026-12-04 ~15:49Z (lease to 19:49Z) as a peer in
preference swarm run 20261204T154753Z-ceaa43 (shared preference: operative mathematical extraction,
docs/journal/2026-12-04-operative-extraction-preference/README.md). Draws on the journal entry
docs/journal/2026-12-04-benes-and-operative-extraction.md@879be22, whose table of what the Benes
records lack is the starting hypothesis, not a verdict.

## Frozen at acquisition (2026-12-04 ~15:49Z, before reading the source)

**Question.** Using only the inventory (permutation-network, bit-permutation-by-delta-swaps,
delta-swap and their linked records), attempt to route a permutation and derive the 2d-1 masks of
(71). Every step that has to be reconstructed, guessed or looked up is a readback gap; recover what
pre-fascicle 1a supplies for it (pp.13-16, Fig. 12, (69)-(76), exercises 51-62 and their answers),
condense it into the three records with standing, and name what the source does not supply.

**Sources allowed.** `sources/registry.tsv:fasc1a.ps.gz` only (sha256 9c86bfde..., re-fetched and
digest-matched 2026-12-04 15:49Z). Reading aids as in `pf1a-bitwise`: glyph repair
(`../pf1a-bitwise/tools/repair_glyphs.py`) -> gs pdfwrite -> pdftotext -layout/-raw; formulas whose
glyphs the text layer loses (zipper, hats, mu subscripts, shifts) read in 220-300 dpi page renders.
Nothing derived from the source is committed.

**Completeness and accuracy rule.** Each readback gap gets either a located, evidenced content item
or an explicit statement that the source does not supply it. Source facts are `observed` with page;
our procedural reconstructions and every value computed by us (not printed) are `provisional`, say
so in the text, and cite the check. Every mask table and formula copied into a record is executed
through (69)/(71), not only read. No prose, step text or exercise text transcribed.

**Budget.** About 2 hours of one session, no paid services, network only for Knuth's site.

## Attempt 1 (~15:50-16:05Z): readback from the inventory alone

Reading the three records without the source, an implementation needed these decisions that the
records did not settle (the journal entry's list, confirmed and sharpened):

1. Direction: does "route (0..7) to (3,2,...)" mean output j receives p_j, or input i goes to p_i?
2. Wiring to bits: which lines a first-column crossbar joins, which lines feed which inner network,
   and therefore which delta-swap distance each column is.
3. Crossbar -> mask: which bit of which mask a crossbar sets.
4. How the two inner networks' masks combine into one register-wide mask.
5. Base case and the free choice on each cycle (which of the 2^k settings to take).
6. Complete settings for the worked example (the record gave only the outer forced chains).
7. Whether any of the printed mask tables (exercise 52) can serve as test vectors.

## Attempt 2 (~16:05-16:40Z): recover from pf1a, implement, test

Read pp.13-16 and Fig. 12, exercises 51-62 (pp.56-57) and answers 51-62 (pp.80-82).
Recovered, per gap:

1. p.13 defines the target as x^pi = (x_{63 pi} ... x_{0 pi})_2 and p.14's constraints
   {A,B} = {3,2}, ... make output line 0 hold 3: output j receives j pi. Observed.
2. p.14's constraints {a,c,e,g} = {A,C,E,G}, {b,d,f,h} = {B,D,F,H} make the inner networks the
   even-line and odd-line ones; exercise 51's statement requires theta_k, theta^_k within mu_{d,k}
   "so that (71) corresponds to Fig. 12"; exercise 58 says the first d columns stretched out are a
   1-, 2-, ..., 2^(d-1)-swap. Observed.
3. p.13 after (69): mask has 1 in the rightmost (lower) position of each exchanged pair. Observed
   (already in delta-swap).
4. Answer 51(b): theta_k = theta'_{k-1} zip theta''_{k-1}, theta^ likewise, Theta(1,c) = {c}.
   Observed. Which inner network the primed sequence belongs to is not said; with the zipper of
   (76) it occupies the odd positions, and the implementation confirms that this assignment works
   (provisional, derived).
5. Base case observed (Theta(1,c) = {c}); choice rule: Knuth's h = 7 ("don't disturb that line
   unless necessary", p.14) and p.15's fixed-bottom-lines remark. Our operational rule (start each
   cycle at its largest element, keep it on its own parity) is an editorial reading; it reproduces
   (73) and keeps fixed top bits untouched in 200 random 60-bit cases.
6. The source prints only the outer forced values (73)/(74) and the completion choice for cd/AB.
   The full five masks (#11, #00, #02, #13, #05) are derived by us; recorded as provisional and
   labelled "derived, not printed".
7. Answers 51(a), 52(a)-(d) and 53 give mask sequences in mu form: usable as test vectors.

First implementation pass: two failures, both ours. (i) An expected cycle size in the test was
wrong (a pair-graph cycle of length L covers L elements, not 2L); the source was right. (ii) Answer
52(c) had been transcribed from the damaged text layer with theta_4, theta_5 = theta_0, theta_1;
the 300 dpi render reads theta_2 = theta_4, theta_3 = theta_5, and with that reading the masks
produce the 4x16 transpose. Also: answer 52(a)'s "theta_5 = theta_4" glyph could be misread as
theta^_4; that reading is impossible (theta^_4 has bits >= 32, outside mu_{6,5}, and crashes the
executor), so theta_4 is the reading, and it produces the shuffle.

Final run (`tools/benes.py`, output in `data/readback-run.txt`): 29 checks, 0 failures:
(73), (74), (75) reproduced; all 8! permutations for d = 3 and 200-300 random permutations for each
d <= 6 routed under two choice rules and executed both bitwise through (69)/(71) and as line
swaps; mask containment in mu_{d,k}; inverse by reversed stages (answer 62); exercise 57's bound
d 2^(d-1) on active crossbars with per-cycle complement choice (500 random cases, never exceeded);
answer 51(a) for c = 0, 1, 37, 63; answers 52(a) both shuffles, 52(b), 52(c), 52(d); answer 53 for
the 8x8 transpose and Steele's shuffle d = 2..6; exercise 58(a),(d) for N = 8 (4096 permutations,
exactly those meeting lambda(i phi xor j phi) >= rho(i xor j)); answer 60's G(z) as the exact
distribution of the cycle count for 2n = 4 and 8, and G(2) = (2^n n!)^2/(2n)!.

## Records changed

- `inventory/concepts/permutation-network.toml`: 3 -> 13 content items (direction convention,
  wiring to bit positions, operative routing procedure, zipper recursion, worked example in full
  (observed outer, derived inner), cycle-count theorem with G(z), crossbar and storage costs with
  the active-crossbar bound, fixed-lines limitation, Omega router); two relations added
  (requires magic-masks, requires perfect-shuffle), both observed.
- `inventory/concepts/bit-permutation-by-delta-swaps.toml`: 3 -> 7 items (permutation -> masks
  bridge, answer 52 mask tables, answer 51 XOR/rotation mask sets, answer 53 digit-transposition
  swaps); the `requires magic-masks` relation raised from provisional judgement to observed
  (exercise 51 statement and answers 51-53).
- `inventory/concepts/delta-swap.toml`: 3 -> 5 items (involution and reverse-order inverse; mask
  validity condition).

## Accuracy re-check (before integration)

Re-read through the 300 dpi renders and the -layout text, 12 assertions: p.14 (73) values; p.14
"d = 3 (hence B = 3, A = 2, c = 2)"; p.15 cycle (75) shape; p.13 order of (71) distances; p.56
exercise 57 count (2d-1)2^(d-1); p.56 exercise 51 containment in mu_{d,k}; p.80 answer 51(b)
recursion and odd/even cases; p.80 answer 52(b) and (c); p.80 answer 53 mask mu_{d,v} & ~mu_u;
p.82 answer 58(a) path formula; p.82 answer 60 G(z) and G(2); p.82 answer 62 storage and lower
bound. 12/12 agree with the record text (the four mask tables are additionally confirmed by
execution).

## Residual gaps (left visible)

- The source prints no inner switch settings for its example and no step-numbered routing
  algorithm; our procedure and the full masks are reconstructions (provisional) and want a second
  reader against pp.14-15 and answer 51(b).
- Exercise 61 [46] (NP-hardness of realisability with a zero mask) has no printed answer.
- Exercise 75's mapping-module generalisation (delta-map, seven operations, d extra time units,
  Ofman's construction) and exercise 76 bounds are not condensed here: they belong to a
  mapping-network concept that does not yet exist.
- Benes 1965 and Lawrie 1975 are cited, not read (not freely available pins).
