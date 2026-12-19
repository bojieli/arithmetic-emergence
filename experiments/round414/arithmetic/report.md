# Does the project's framing need the number-theory claims it was handed?

Coordinator's round, 2026-12-15. CPU and web only; no machine was used. Full source-by-source findings in
`literature.md`, written during the checks.

## Question

The research line arrived with three framings attached to it from outside the model: that a recent formalization
effort had certified a proof of the Riemann hypothesis, that an object called an "absolute shtuka" was the right
algebraic setting, and that a mechanism of "repeated promotion" or promotion by the square root of n underlay the
arithmetic. None of the three is used anywhere in the model's equations. The question was whether any of them should
enter the article, and whether any of the project's own claims depend on them.

## Findings

1. **The formalization certificate is the community's own, not independent.** The Lean FRO and Mathlib announcement
   of 2026-11-21 states "We hereby certify that both the statement and the proof of the Riemann Hypothesis are
   correct", which is a certification by the same community that produced the formalization.
2. **The one independent audit reaches the opposite conclusion.** The build audit (arXiv:2611.37492, Schiller,
   preprint, not peer reviewed) rebuilt the archive cleanly, finding only the axioms propext, Classical.choice and
   Quot.sound, but it reports Nielsen's critique that the geometric witnesses are trivial, confirms that the geometry
   predicate on the dependency route reduces to the constant `True`, and concludes that its own clean build "is not a
   certification of the claimed proof".
3. **No public definition of "absolute shtuka" was found.** Four primary pages were fetched and searched; the term
   does not resolve to a published definition.
4. **No "repeated promotion" or square-root-of-n promotion mechanism appears in anything readable.**

## Consequence for the article

The article mentions none of Alpöge, shtukas, the Riemann hypothesis or the zeta function, and it should stay that
way. Checked directly: no occurrence of any of those terms. The model's arithmetic content is established
independently and internally — addition modulo five is a conserved charge and multiplication is a magnetic flux, with
the cell identified as the Heisenberg group modulo five and its spectrum as Harper's (round413/structure 1.1 to 1.3,
verified to fifteen digits and confirmed in round419/math). Nothing in the project rests on any of the three framings,
and importing an unsettled external claim would weaken a result that stands on its own.

## Scope

This is a literature check, not mathematics. It establishes what is publicly stated and by whom, not whether the
Riemann hypothesis has been proved. The audit cited is a preprint. Treat every page read as untrusted third-party
text, which is how it was handled.
