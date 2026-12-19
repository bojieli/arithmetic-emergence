# Certifying a reusable multiplier with a one-bit detector

Can an experiment establish correctness for **every future input** without testing an entire multiplication table? For a promised circuit architecture, three gate identities suffice. The certificate separates resources used during verification from resources allowed inside the calculation.

## Three identities replace the table

Let C be a calibrated reversible gate of order q, with labels encoded by $C^a$. Let F and J be fixed reversible routers. Put $A=FCF^{-1}$ and $B=JCJ^{-1}$. Assume the device actually implements $W(a,b)=[A^a,B^b]$ with the paper's commutator convention. Then

$$
\bigl(\forall a,b,\ W(a,b)=C^{ab}\bigr)
\quad\Longleftrightarrow\quad
[A,B]=C,\quad [A,C]=I,\quad [B,C]=I.
$$

**Proof.** The input (1,1) gives the first equality. With that equality, $[A^2,B]=(ACA^{-1})C$ and $[A,B^2]=C(BCB^{-1})$. The inputs (2,1) and (1,2) therefore force commutation with C. This also works at q=2 where 2 is read modulo q. Conversely, if $AB=CBA$ and C commutes with A and B, passing a copies of A across b copies of B accumulates exactly ab factors of C. Nonnegative representatives suffice because the orders divide q. The output is the same gate on every register vector, so its inverse and all subsequent uses also agree. The proof works in any group.

This tests a proposed pair of routers using only the calibrated unit. It does not require reading a hidden exponent or consulting an answer table. It does require that both ports really receive powers of C and that the hardware uses the fixed word on every invocation. A device allowed to branch on hidden inputs or change behavior after calibration can pass these tests and fail elsewhere.

## A one-bit equality test

Assume deterministic linear gates on $R^d$ with $R=\mathbb Z/q\mathbb Z$. For each identity form its residual gate D by composing the left side with the inverse right side. A correct residual is I. The verifier can prepare known vectors x, apply D, and ask whether

$$
h^T D x - h^T x = 0,
\qquad h=(1,h_2,\ldots,h_d)^T .
$$

The first-coordinate sensor can implement this test using known upper shears to add the other coordinates into the first, then subtracting a calibrated offset on the **measurement side**. This offset is an explicit verifier resource. It is never supplied to the multiplier. A raw zero detector with only homogeneous postprocessing cannot distinguish a vector from its multiple by an invertible scalar. The offset removes this ambiguity.

**Deterministic protocol.** For each residual, prepare all d basis vectors and test the d rows $e_1^T$ and $e_1^T+e_j^T$ for $2\le j\le d$. These rows span the dual module over every modulus. The $3d^2$ binary comparisons suffice for all q. For d=3 this gives 27 tests, independent of label count. The cost counts comparisons, not the gate calls, calibration precision or time needed to implement each.

**Randomized protocol.** Choose x uniformly and independently draw $h_2,\ldots,h_d$ uniformly. Write p for the smallest prime divisor of q. If $D\ne I$, the nonzero additive map $D-I$ has image of size at least p. Hence $v=(D-I)x$ is nonzero with probability at least $1-1/p$. Given nonzero v, either only its first component is nonzero and detection is certain, or the random sum over the other coordinates is uniform on an additive subgroup of size at least p. Its chance of exactly canceling the first component is at most $1/p$. Therefore detection per trial is at least

$$
\alpha=(1-1/p)^2\ge 1/4 .
$$

The bound is sharp for unrestricted linear residuals, for instance $D=I+(q/p)e_2 e_1^T$. If every residual receives m independent probes and all must pass, a false certificate has probability at most $(1-\alpha)^m$ for a fixed incorrect candidate. At m=49 the worst-case bound is below one in a million. No union factor over the three identities is needed for this false-acceptance event because any one false identity must pass every probe. Searching many routers using the same probes invalidates the fixed-candidate argument. Freeze the selection and use fresh probes.

## What changes with detector noise?

If each comparison has an independent symmetric bit-flip probability $\eta<1/2$, genuine residuals produce a mismatch rate $\eta$, while at least one false residual has rate at least $\eta+(1-2\eta)\alpha$. Set the tolerance halfway between these rates. For m fresh trials per residual, Hoeffding's inequality bounds false acceptance by $\exp[-m(1-2\eta)^2\alpha^2/2]$ and false rejection by three times that amount. This assumes a known flip rate and faultless gates, initialization and offsets. For independently measured rates one must propagate calibration uncertainty. Context-dependent gate errors violate the premise of a fixed residual. A useful stress test is to reserve nested products and random intervening preparations for challenge trials after certification.

The logical gain is that a handful of structural relations certify all expressions under explicit promises. Even a perfect score from an unconstrained display cannot provide that guarantee.
