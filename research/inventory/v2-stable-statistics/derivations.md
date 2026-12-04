# Supplementary mathematical derivations

These are original explanations of the two pinned corrections, not transcriptions
or claims about unseen textbook passages. They have `provisional` standing. The
`at` locator in each concept points to the correction being explained; an
extension is explicitly identified as such in its text and evidence.

## 1. Sequential mean and centered sum

For k>=1 define M_k=(sum x_i)/k and S_k=sum (x_i-M_k)^2. Put
delta=x_k-M_(k-1). The new mean differs from the old by delta/k. Expanding
squares of the old k-1 residuals gives S_(k-1)+(k-1)delta^2/k^2, because
their sum is zero. The new residual contributes (k-1)^2 delta^2/k^2.
Their sum is S_(k-1)+(k-1)delta^2/k, which equals
S_(k-1)+(x_k-M_(k-1))(x_k-M_k). This proves the invariant inductively;
k=1 gives M_1=x_1 and S_1=0 directly from the specified initialization.

The sample variance is S_n/(n-1), n>=2; population variance of the finite list
is S_n/n. To justify the statistical qualification, if the x_i are iid with
mean mu and variance v<infinity, then
S_n=sum (x_i-mu)^2-n(M_n-mu)^2. Taking expectations gives
E[S_n]=nv-n(v/n)=(n-1)v. Independence is sufficient, not necessary;
none of it is required for the descriptive finite-list identity.

The source uses floating-point operators, so its expression must be evaluated
with both old and new mean available. Replacing their product by a square is
an algebraic alternative, not a claim of identical rounding behaviour.

## 2. Merge identity

Two blocks of sizes n,m have means A,B and centered sums SA,SB. Write
C=(nA+mB)/(n+m). Zero residual sums give
S=SA+n(A-C)^2+SB+m(B-C)^2.
Substituting A-C=-m(B-A)/(n+m) and B-C=n(B-A)/(n+m) proves the
stated merge formula. This is our extension of the source recurrence, not a
located textbook merge algorithm. A singleton second block has m=1, B=x,
SB=0 and recovers the sequential update. Empty blocks need a separate identity
case because their means are undefined. Algebraically repeated merges represent
the union independent of grouping; finite-precision evaluation can depend on it.

## 3. Alternative moments and cancellation

With y_i=x_i-c, expanding sum(y_i-mean(y))^2 gives
sum y_i^2-(sum y_i)^2/n. Taking c=0 exposes cancellation when the mean is
large relative to the spread. The recorded binary64 example has exact mean
10^12+5/2 and squared residual sum 9/4+1/4+1/4+9/4=5. It demonstrates a
particular failure of the raw-moment computation; it is not a universal stability
comparison. The online result's sample variance is 5/3, population variance 5/4.

## 4. Cost and limitations

The recurrence needs k, M and S, plus a fixed number of temporaries. Each
sample performs a fixed number of scalar operations. Counting them as unit
cost gives O(n) time and O(1) extra storage, not a bit-complexity claim for
unbounded integers or rationals. Finite x and M of opposite signs can overflow
in x-M, even if a differently arranged average would be finite. Rounded input
values also cannot reveal information lost before the recurrence starts.
The erratum contains no global forward-error theorem for the recurrence.

## 5. Nearest rounding

The normalized model explicitly added in the concept is sufficient for the
p.234 bound. Adjacent positive numbers a<c have gap <=epsilon0*a. On the
half-interval rounding to a, |x-a|/min(x,a) increases up to the midpoint
value (c-a)/(2a). On the half rounding to c,
(c-x)/min(x,c)=(c-x)/x decreases from a value no larger than that same
bound. Negative values follow by reflection. At exponent boundaries the
last spacing of the lower binade is still bounded by epsilon0 times its
lower endpoint. No subnormal/underflow claim is made. For example, a positive
value rounded to zero would falsify the displayed relative bound.

For b=2,p=53 the parameter is 2^-52 and its half is 2^-53. This substitution
is not a statement that the entire IEEE standard has been inventoried.

## 6. Relative forms and product accumulation

Divide the source inequality by |x| or |round(x)| to get the two relative
forms (when the denominator is nonzero). For n direct perturbation factors,
(1-u)^n <= product(1+delta_i) <= (1+u)^n. The upper deviation dominates
the lower, by expanding the binomial expressions. If nu<1, the binomial
coefficients in (1+u)^n are bounded coefficientwise by n^k, giving
(1+u)^n <= sum(k>=0)(nu)^k = 1/(1-nu).
This establishes the conservative bound nu/(1-nu). General products with
reciprocal factors need the corresponding accounting; no unstated reciprocal
bound is included in the record.

## 7. Error propagation before subtraction

If a and b have absolute errors e_a,e_b with magnitudes at most u|a| and
u|b|, their exact difference has pre-rounding error e_a-e_b of magnitude at
most u(|a|+|b|). Relative to a-b this may be arbitrarily large. This does not
contradict the small bound for rounding an exact subtraction result: the two
statements concern different sources of error.
