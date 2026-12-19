# Status of the number-theory claims that motivated this project

Checked 2026-12-14 by reading primary pages. This note exists so the article does not rest on an unverified claim.
The article currently makes no reference to Alpöge, shtukas, the Riemann hypothesis or the zeta function. That is the
correct state, and this note records why.

## 1. The claimed proof of the Riemann hypothesis

Alpöge released a Lean library on 2026-11-20. A joint Lean FRO and Mathlib Initiative post dated 2026-11-21 certifies
"that both the statement and the proof of the Riemann Hypothesis are correct", citing Lean's kernel, the con-leche and
con-ron checkers, third-party checkers, and the comparator tools matching the proved theorem against Mathlib's
`RiemannHypothesis`. That is the Lean community's own certification, not an independent referee report.
https://leanprover-community.github.io/blog/posts/riemann-hypothesis/

An independent build audit (Schiller, arXiv:2611.37492, submitted 2026-11-27, preprint) rebuilt the archive with its
pinned toolchain without error and reports the axiom set as exactly propext, Classical.choice and Quot.sound. It
describes the archive as 175,187 source files, a different unit from the blog's 17 million lines, unreconciled here.
The same audit reports a public critique by Nielsen that "the formalization fails because its geometric witnesses are
trivial or degenerate", and confirms that the geometry predicate on the theorem's dependency route is the constant
predicate True, with the non-trivial `geoOf` not reached. The audit's own position is that trivially inhabited
predicates "do not, by themselves, invalidate a theorem accepted by a sound verification chain", while adding that its
build "is not a certification of the claimed proof". https://arxiv.org/abs/2611.37492

## 2. Absolute shtuki

No public, precise definition attributed to Alpöge was found on the Lean post, the audit, or alpo.ge. The December 7
list of results is the only public statement, and the shtuka item is the one without supporting material. Treat it as an
announced intention, not an available structure.

## 3. "Repeated promotion" and promoting √n times

No such mechanism appears in any page read. The audit states explicitly that it does not identify the mathematical
mechanism of the archive. Nothing found connects an iterated-promotion step to the additive and multiplicative
structure of the integers. A reader of the project should not expect our second-order multiplication loop to be the
same object. The resemblance that motivated this work is a motivation, not a result.
The 41-statements commentary at math.uwaterloo.ca was fetched as a PDF whose text could not be read in this pass, so
its content is unverified here.

## 4. What our model does say about primes

The model's own prime statement is in article section 2 and needs no external claim. A rectangle of side lengths a and b
returns the counter to its starting value exactly when the counter modulus n divides ab. For prime n no rectangle with
both sides strictly between 1 and n leaves the counter unchanged, while at n = 6 a 2 by 3 rectangle does. This is the
elementary fact that a prime modulus has no zero divisors, realized as a physical return condition. It is not a result
about the distribution of primes, and we have not derived one.

## 5. Orders of the expansion, stated carefully

In this model a single step displaces at first order and the counter increment appears only in the commutator of two
steps, at second order in the loop size. In relativity, time dilation appears at second order in v/c and the commutator
of two boosts closes on a rotation, also at second order. These are expansions in different parameters: loop area in
lattice steps against velocity in units of the limiting speed. Calling both "second order" is a verbal coincidence
unless an explicit map between the two algebras is exhibited. The algebraic comparison is the subject of round413.
