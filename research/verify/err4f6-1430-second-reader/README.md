# Second reading: err4f6:1430 only

Frozen rule (2026-12-10, before computation): read the pinned draft's definition
of Z and answer 448 against the erratum; independently derive the parity bound
and directly check just the five even-m witnesses in the existing certificate.
Exact integer agreement is required. Record separately support for the general
upper bound, equality in the tested cases, and equality for all admissible m.
Budget: one hour wall time, one CPU, 1 GB memory. No other exercises reopened.

Sources: PR #217 at d9a34cdbd462ab6e00aba93f14f916615462a275,
`research/verify/pf6a-zarankiewicz-exercises/{README.md,tools/ex448_verify.py,data/ex448-results.json}`;
`fasc6a.ps.gz` from https://www-cs-faculty.stanford.edu/~knuth/fasc6a.ps.gz,
SHA-256 a200492143d9717988041b83cbc1ceab9ee837d8c8f2e393b91d9dbe9e634cbf;
vendored `sources/knuth/errata/err4f6.textxt`, SHA-256
150809ff5caee54008a0a52523130b723ec1fdea7fe5cb8259b2a8349c4a8bfa.
Both source hashes matched on 2026-12-10. Draft consulted at printed pp. 106,
176 and 274 (PDF pp. 114, 184 and 282); erratum lines 1430–1433.

## Verdict

**Supported as a source amendment; independently supported mathematically with
an explicit limit.** The pinned draft already gives the same formula in the
bracketed paragraph of answer 448. The erratum replaces the provisional
attribution/paper-in-preparation wording with an assertion that Horsley proved
it in 2015; it does not change the formula. This reading verifies that source
relationship, not the external publication history or a missing general
construction.

The draft defines Z as the first forced-quad threshold (p. 106), so a quad-free
witness has Z−1 ones. For even m and integral n with C(m,2)=3n, write column
sizes c=3+d, r=3n−k, and let u count uncovered pairs. Pair counting gives
2u=5k−sum(d²). Each row has odd total degree m−1 in the complete row-pair graph;
it therefore meets either an even-size column or an uncovered pair. Hence
m ≤ sum(c over even c)+2u = 14k−4u+sum(h(d)). Independently simplifying the
certificate's polynomial gives h(d)=−d(3d+1) for even d, and h(d)=3−3d² for
odd d. Both are nonpositive for every integer d, without a finite-range
assumption. Thus k≥ceil(m/14) and Z≤3n+floor(1−m/14).

`check.py` loads only the existing pinned certificate's five even-m witness
constructors and independently checks row intersections with bit masks. It
calls neither the original checker nor its main routine; no odd cases or other
exercises run. All five witnesses are quad-free and attain the upper bound:

| m | n | maximum ones | Z |
|---|---|---|---|
| 4 | 2 | 5 | 6 |
| 6 | 5 | 14 | 15 |
| 10 | 15 | 44 | 45 |
| 12 | 22 | 65 | 66 |
| 16 | 40 | 118 | 119 |

**General equality is not independently established by this certificate:** it
contains a general upper-bound proof and five constructions, not a construction
for every admissible even m. This is an evidence limitation, not a counterexample
to Horsley's result. PR #217's scoped result row describes that distinction
correctly; its broad “all sub-claims settled” wording must be read subject to it.
Also, the PR body calls the m=16 witness “119”; the certificate correctly has
118 ones and Z=119. That threshold/witness distinction is confirmed here.

Reproduce from this checkout (fetch PR #217 if its pin is absent):
`python3 research/verify/err4f6-1430-second-reader/check.py`.
The output is `results.json`. No solver or external numerical library is used.
