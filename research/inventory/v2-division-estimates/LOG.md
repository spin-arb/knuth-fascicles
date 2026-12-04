# Volume 2 quotient estimates

## Frozen rule (2026-12-04, before systematic extraction)

Question: make the May 14, 2026 replacements at Volume 2 pp.271–272 independently usable: quotient definition, normalization assumptions, both trial estimates, upper/lower error bounds, equality restrictions, proof, and the exceptional Algorithm D step. Inventory every substantive mathematical assertion in that bounded replacement cluster, without asserting completeness for the chapter or reconstructing the rest of Algorithm D as observed text.

Sources: the unmodified, registry-pinned `sources/knuth/errata/err2.textxt` (SHA256 8faa21566312314ec6bda0f8956913deb312517fd9fa688dcc0bf19e1f21962e); existing Appendix C locators in `inventory/units/v2/4.3.1.toml`. Freely accessible Stanford sources only; no book copies. Exploratory fetches of archival errata at the registered Stanford host and its alternate host returned HTTP 403, so this investigation uses the already-vendored permitted errata rather than claiming archival access.

Accuracy: preserve literal-index ambiguity (`v_1` versus leading `v_{n-1}`) openly; mark necessary mathematical reconstruction provisional; no invented section title, page span or exercise count. Re-read at least ten located assertions, exhaustively compare both estimates to exact division for radices 2–11, divisor lengths 2–3 (cap total 5 million inputs), and exhibit odd-radix error 3 plus a failure without normalization. Independently derive the estimate inequalities and distinguish derivation from source observation.

Budget: 90 minutes, four concept records and one existing unit; at most two verification passes after repairs. Completion: integrate the validated bounded records, log and delta, then release. No successor or refill. The whole chapter remains outside completeness claims.

## Exploration context

`evidence division` found no prior division investigation; relevant concept filenames absent. Chosen mechanism is `concepts:v2:4.3.1:quotient-estimates`. The protocol-ambiguity incident 2026-12-04T151500Z-7b04bf concerns consolidation admissions; this is an ordinary acquired programme investigation, so it does not obstruct this work and no duplicate receipt is created.

## Attempt 1: extraction, exact check and derivation

The retained source range is exactly the five replacement/amendment blocks headed 2.271 or 2.272 and dated 26.05.14; the nearby renumbering on pp.277–278 is only structural and is not included. Source digest matches its registry pin. The old unit's Appendix C theorem page (272) is not overwritten with the new replacement page (271).

Four records contain 23 content assertions: one digit-division contract, the leading-digit estimate, corrected Theorem B, and the two-leading-digit estimate. Definitions needed to make the theorem locally operative, proofs reconstructed from inequalities, and independently calculated examples are provisional. Directly read formulas, the normalization hypothesis, the D3 change and the printed-index ambiguity are observed. Classification is a provisional subject match to already pinned MSC 11A63; no unverified authority identifiers are supplied. No full-section or exercise completeness is claimed.

The finite exhaustive grid was reduced before relying on its results to all n=2 divisors in b=2..11 and all n=3 divisors in b=2..7, well inside the five-million-input cap. `check-result.json` records 627,601 exact cases: for each normalized divisor and every 0<=u<b*v, both quotient bounds, the error-three restrictions interpreted with the leading digit, the exceptional D3 replacement and the derived correction loop agree with exact integer division. The script's loop range is explicit; higher radices at n=3 and all n>=4 are outside this experiment. General claims rest on proofs, not exhaustive extrapolation.

### Derivations (editorial, not transcribed steps)

Put B=b^(n-1), a=floor(v/B), with a>0. Truncating divisor digits gives aB<=v, so q=floor(u/v)<=floor(u/(aB))=h. Also u<(q+1)v<(q+1)(a+1)B, whence h<q+1+(q+1)/a. Normalization a>=floor(b/2) and the one-digit condition q<b imply h<q+4; integrality gives h<=q+3. If b is even, the ratio (q+1)/a is <=2. For odd b=2t+1 the ratio is <=2 unless q=b-1 and a=t. Therefore error three has exactly those necessary conditions. They are necessary, not sufficient.

The source uses v_1 where this proof requires a=v_{n-1}. Exact counterexample to a literal all-n reading: radix 3, n=3, u=45=(1200)_3 and v=16=(121)_3. Here q=2 and h=5, but v_1=2 is not (b-1)/2=1. The leading digit v_2=1 has the required value. The same inconsistency affects the printed proof's substitutions. The theorem record preserves the discrepancy and makes the repair provisional; this is an inventory finding, not a claim that Knuth has issued another correction.

For the two-digit estimate let C=b^(n-2) and d=floor(v/C)>=b*floor(b/2)>=b. The same argument gives q<=H<q+1+(q+1)/d<=q+2, hence H<=q+1. When n=2, C=1 and the estimate is exact. In the radix-3 counterexample above H=3, so the general one-error bound is sharp.

For any upper estimate h, the directly derived correction loop maintains u=hv+R and h>=q. Each decrement of h adds v to R. It stops exactly at h=q; the original bound on h-q therefore bounds the iteration count. This is not an asserted transcription of D3 or the complete Algorithm D.

### Author readback, 12 assertions

Re-read against the pinned TeX, 12/12 agree with the standing stated in the records:

1. p.271 equation (2): numerator u_n b+u_{n-1} and denominator v_{n-1}.
2. p.271 after (2): positive leading divisor digit required.
3. p.271 Theorem B: normalized threshold floor(b/2).
4. p.271 Theorem B: maximum error three.
5. p.271 Theorem B: odd radix necessary for error three.
6. p.271 Theorem B: q=b-1 necessary.
7. p.271 Theorem B and proof: v_1/v_{n-1} discrepancy retained, repaired result provisional.
8. p.271 proof: strict bound using u< (q+1)(a+1)b^(n-1), in the corrected leading-digit notation.
9. p.271 equation (3): three dividend digits over two divisor digits.
10. p.271 equation (3): H-1<=q<=H.
11. p.272 D3 change: odd b and h=b+2 trigger assignment h=b-1.
12. p.271 attribution: N. Kaludjerovic, 2026.

No independent second reader is claimed. The experiment independently checks mathematics, not the source attribution. `software/validate/validate.py` passes with no new problems. The rest of §4.3.1, full Algorithm D, whole-division cost, and exercise semantics remain outside this slice. No frontier coverage percentage is changed: the unit already existed, and this bounded mathematical increment does not establish full-section coverage.
