# Multiple-precision Newton division

Claim: fascicle-inventory--v2-newton-division. Session 663f70126f7f.

## Frozen scope and decision rule (2026-12-04)

Investigate TAOCP Volume 2 section 4.3.3 through legitimate free author-hosted
or institutional papers explicitly referencing it. Bound: 90 minutes, at most
four related concept records, and at most three source documents. Record the
reciprocal/inverse-square-root contracts, errors and convergence conditions,
precision scheduling, and asymptotic multiplication-cost reductions wherever
the sources establish them. Preserve the distinction between source mathematics
and exact TAOCP location: source page numbers are never TAOCP page numbers.
Completeness means the four declared concepts have their operative formulas,
assumptions, proof ideas, and costs, or an explicit obstruction. No claim of
whole-section completeness. Recheck at least ten assertions against sources
before integrating; run the inventory and frontier validators. New external
mappings are out of scope. Secondary-source assertions remain provisional.

## Attempts

- Author-hosted ANU rpb028.pdf and HAL inria-00075438/document returned HTTP 403;
  no content was read, copied or assumed. Search for a legitimate alternative
  host within the same source budget.

## Source-access result and unchanged admission rule

The managed environment reports enforced restricted egress; author and academic
hosts are not allowed. The launcher independently confirmed a network grant was
not approved. No proxy configuration was changed and no raw-download workaround
was attempted. Web search can read the author paper and the publisher's MSRI
chapter; that gives precise leads, not a byte-level source pin.

`source-status.tsv` preserves the exact editions and page locators. In particular,
Bernstein's permanent document ID is not a SHA-256. Neither source is silently
added to the registry with a guessed digest. The four intended concept files and
the unit file are **not changed**. The research condensation below is quarantined
from the inventory until the frozen source-pin requirement can be met.

## Mathematical condensation (candidate, not admitted)

The source-derived facts below total fewer than 200 words per source; formulas
are stated as mathematical facts, with our own notation. Independent algebra and
examples are labelled separately; they do not purport to reproduce Knuth's text.

### Source facts: Brent, printed pp.2-4

Precision n means relative error O(2^-n). Assume n=o(M(n)) and
M(cn)~cM(n), c>0. For a != 0, epsilon=ax-1 and x'=x(1-epsilon).
At the final reciprocal step, ax uses precision n and x epsilon uses n/2;
preceding steps halve precision. Reciprocal cost ~3M(n); division b/a adds
one multiplication, giving ~4M(n).

For a>0, epsilon=ax^2-1 and x'=x[1-epsilon/2+3epsilon^2/8].
The final ax^2, epsilon^2, and correction use precisions n, n/3, and 2n/3.
Inverse-square-root cost ~9M(n)/2; multiplication by a gives square-root
cost ~11M(n)/2. These are asymptotic costs under the stated model, not
lower bounds or present-day optimality claims. Good starting approximations
are assumed.

For 0<c<1, the geometric precision sum obeys
sum_{j>=0} M(c^j n) ~ M(n)/(1-c), with M(t)=0 for t<1.

### Source facts: Bernstein, section 6.6, printed p.341

Real reciprocal computation on 1/4 <= f <= 1 uses
g'=g+(1-fg)g and nearly doubles precision. Rounding requires additional
care; Bernstein points specifically to TAOCP (1997), Algorithm 4.3.3R,
for a complete algorithm. This locates the reciprocal mechanism, not every
Brent cost constant or the inverse-square-root comparison, in Knuth's section.

### Independently derived contract and invariant

Let a be a nonzero real number, x an approximation to 1/a, and e=1-ax.
With x'=x(2-ax), direct multiplication gives

    1-a*x' = (1-a*x)^2 = e^2.

Thus |e0|<1 implies e_k=e0^(2^k) and x_k -> 1/a. This is an exact-arithmetic
contract; the proof is substitution followed by induction. A positive a with
0<a*x0<2 satisfies it. For k>=1, e_k>=0; consequently a*x_k<=1.
For a=3, x0=1/4, the next iterates are 5/16 and 85/256, with residuals
1/4, 1/16, 1/256. The recurrence also shows failure at x0=0: the iterate
stays zero. These statements are our derivations, not identified exercises.

### Independently derived rounding bound

Suppose the computed residual is e_hat=e+delta and the returned update is
x_hat'=x+x*e_hat+eta, where delta and eta represent all residual and final
update errors in the stated absolute units. Then

    1-a*x_hat' = e^2 - a*x*delta - a*eta,
    |1-a*x_hat'| <= |e|^2 + |a*x|*|delta| + |a|*|eta|.

This explains the need for guard accuracy: reducing e from O(2^-m) to
O(2^-2m) requires both perturbation terms to be O(2^-2m). Merely declaring
quadratic convergence supplies neither a rounding mode nor a correctly rounded
quotient. Exponent normalization, final rounding, and integer quotient correction
remain separate algorithm obligations.

### Independently derived inverse-square-root comparison

For a>0 put y=sqrt(a)*x and e=a*x^2-1=y^2-1. A quadratic Newton correction
x'=x(1-e/2) gives

    e' = -3e^2/4 + e^3/4.

The cubic correction stated by Brent gives

    e' = 5e^3/8 - 15e^4/64 + 9e^5/64.

Both follow by expanding (1+e) times the square of their correction factor,
then subtracting 1. In the quadratic case, 0<y<sqrt(3) gives
0<y'=y(3-y^2)/2<=1; once 0<y<=1, y'>=y. Monotonicity and the fixed-point
equation force y->1. This proves a sufficient real basin. Negative starting
x approaches the negative root instead, and x=0 stagnates. The cubic formula
is recorded as local third-order convergence; no unsupported global basin is
claimed for it.

### Independently derived precision-cost comparison

If each stage uses two full products at precisions n,n/2,n/4,... and
M(t)=Theta(t^alpha), alpha>=1, its multiplication cost is bounded by a
geometric sum with factor 1/(1-2^-alpha). Under Brent's stronger near-linear
scaling, counting one full and one half product instead yields
(1+1/2)/(1-1/2)=3. A cubic iteration's levels have ratio 1/3; the final
cost 2+1/3+2/3=3 then yields 3/(1-1/3)=9/2. This distinction matters:
quadratic convergence alone does not prove the sharp constant 3, and the
near-linear hypothesis excludes multiplication cost proportional to n^2.

The relationships to preserve on eventual admission are: reciprocal and
inverse-square-root methods specialise multiple-precision Newton iteration;
precision scheduling supplies their complexity analysis; division reduces to
reciprocal followed by multiplication. Only the reciprocal-to-Algorithm-R
location has the explicit secondary TAOCP bridge established here.

## Validation and disposition (2026-12-04)

Author re-reading checked these twelve source assertions: (1) precision is
relative O(2^-n), (2) n=o(M(n)), (3) near-linear scaling M(cn)~cM(n),
(4) reciprocal update, (5) full/half final-step precisions, (6) reciprocal
constant 3, (7) division constant 4, (8) cubic inverse-square-root update,
(9) its three precisions, (10) its constant 9/2, (11) square-root constant
11/2, (12) Bernstein's explicit Algorithm 4.3.3R citation. The first eleven
agree with Brent pp.2-4; the twelfth agrees with Bernstein p.341. The paper
version is not the original proceedings pagination. No second reader or
byte-digest verification is claimed.

`python3 research/inventory/v2-newton-division/check_math.py` passes:
two polynomial residual identities, sixty exact perturbation cases, the
reciprocal example, and two cost constants. These checks are independent
algebraic evidence, not an upgrade of the source provenance.

**Frozen verdict:** blocked admission, not mathematical failure. Zero concept
records admitted; no section-completeness increase. A scoped useful result is
the precise Algorithm-R bridge plus the checked condensation and distinction
between exact arithmetic, perturbation bounds, and asymptotic cost models.

**Exact next action if access independently becomes available:** retrieve the
two URLs in `source-status.tsv`, record raw byte lengths and SHA-256 pins, re-read
the cited pages against those bytes, and independently check the proposed
condensation. Only then consider canonical concept records under a newly
acquired or resumed hold. Keep inverse-square-root facts as externally sourced
comparison unless a separate precise TAOCP locator is established. There is no
automatic successor or pending request for the owner to change network policy.
