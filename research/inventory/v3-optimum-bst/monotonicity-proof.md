# A direct proof for successful-search binary trees

Standing: provisional, independently derived here; **not a transcription or
identification of Knuth's printed proof**. Sources for the recurrence and general
quadrangle method are the two pins in `source-pins.json`. This fills the
specialization gap left explicit by those sources. Assume nonnegative real key
weights and exact cost comparisons throughout.

Let E(i,j) be the minimum of sum(wk*(depth(k)+1)) over ordered binary trees on
keys i,...,j; E(i,i-1)=0. Put W(i,j)=sum(wk). The optimal-substructure recurrence is

    E(i,j) = W(i,j) + min_{i<=r<=j} (E(i,r-1) + E(r+1,j)).

## Quadrangle inequality, including the empty overlap

For a<=b<=c+1<=d+1, with all written intervals either nonempty or of the form
[t,t-1], we prove

    E(a,c) + E(b,d) <= E(a,d) + E(b,c).                    (Q)

When b=c+1, take an optimum tree for [a,d] and restrict it separately to [a,c]
and [b,d]. Since each retained key set is an interval, deleting an unwanted node
can promote its only subtree containing retained keys. The resulting trees
preserve order and do not increase any retained key's depth. Nonnegative weights
therefore give E(a,c)+E(b,d)<=E(a,d); E(b,c)=0. Empty end intervals and repeated
endpoints are harmless equality cases.

For b<=c, induct on d-a. Let r be an optimum root for [a,d] and s an optimum
root for [b,c]. Four cases exhaust their order.

* If r<b, use r as a candidate root for [a,c]. The induction inequality
  E(r+1,c)+E(b,d)<=E(r+1,d)+E(b,c), together with
  W(a,c)<=W(a,d), proves (Q) after adding E(a,r-1).
* If r>c, use r for [b,d]. Apply induction to
  E(a,c)+E(b,r-1)<=E(a,r-1)+E(b,c) and use W(b,d)<=W(a,d).
* If b<=r<=s<=c, use r for [a,c] and s for [b,d]. Cancel the shared left
  subtree costs and use induction on
  E(r+1,c)+E(s+1,d)<=E(r+1,d)+E(s+1,c).
* If b<=s<r<=c, use s for [a,c] and r for [b,d]. Cancel the shared right
  subtree costs and use induction on
  E(a,s-1)+E(b,r-1)<=E(a,r-1)+E(b,s-1).

In the last two cases interval weights cancel because
W(a,c)+W(b,d)=W(a,d)+W(b,c). Every induction call has a strictly shorter outer
interval; an empty overlap is handled by the separate boundary argument above.
This proves (Q), without importing the differently indexed split recurrence.

## Largest roots are monotone

Let R(i,j) be the **largest** minimizing root. For a candidate r write
B_r(i,j)=E(i,r-1)+E(r+1,j); W(i,j) is common to all candidates.

For the lower bound, let q=R(i,j-1) and take any p<q. Apply (Q) to
p+1<=q+1<=j<=j+1, in its notation a=p+1, b=q+1, c=j-1, d=j:

    B_p(i,j)-B_q(i,j) >= B_p(i,j-1)-B_q(i,j-1) >= 0.

Thus no root left of q is strictly better than q in the enlarged interval. If q
is not optimal there, some root right of q must be better; otherwise q itself
is optimal. In either case R(i,j)>=q.

For the upper bound, let q=R(i+1,j) and take p>q. Applying (Q) to
(a,b,c,d)=(i,i+1,q-1,p-1) gives

    B_p(i,j)-B_q(i,j) >= B_p(i+1,j)-B_q(i+1,j) > 0.

The last inequality is strict because q was the largest old minimizer and p>q.
No p>q can minimize the new interval, so R(i,j)<=q. Together these establish

    R(i,j-1) <= R(i,j) <= R(i+1,j).

Singleton roots start the induction. Arbitrary independent choices among ties
would not give this conclusion; the all-zero three-key example in the concept
record demonstrates the distinction. `check.py` checks (Q), both root bounds,
restricted candidate scans and exhaustive tree costs on its stated finite grid;
that computation is a cross-check, not a replacement for the proof.
