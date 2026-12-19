# Exact non-identifiability from a family of field preparations

Consider a 20 by 10 by 10 array with a five-state counter. The X and Y steps preserve the original multiplication rule. In graph I the W coordinate wraps after ten steps. In graph II the wrap also sends x to x+10 modulo 20. Both are connected because a unit X,Y commutator reaches every counter state. Both allow the background sign (−1)^(x+y+w) to alternate on all unit and fifth links.

## A graph invariant separates the two worlds

Every walk with zero net w winding ends at the same state in both graphs because adding ten to x commutes with Y modulo the counter. A ten-link closed walk has net w displacement zero or ±10. Only the two straight walks can produce ±10. They return to the same state in I but finish ten x steps away in II. Hence the trace of the tenth power of the unit adjacency matrix differs by 2×10,000. This rules out an isomorphism even if axis labels are erased. The count at the origin applies everywhere by translations, with the compensating z shift for x translations. Direct enumeration gives 6,389,200,000 and 6,389,180,000 rooted directed walks. The two graphs are different discrete connectivities. This does not assert different homeomorphism classes of a continuum limit.

## Why observations can nevertheless agree

Project x modulo ten while keeping the other coordinates. Every oriented step and its inverse on either graph projects to the same step on the quotient. This holds for every repeated step. If both displacement and momentum are repeated under x→x+10, every neighbor difference, counter mean, filter, local nonlinearity, force and next-state update is also a lifted quotient function. Induction gives identical full state histories for as long as the recurrence is used. No weak-field approximation or loss of detector precision is required. All arithmetic preparations repeated with period five are included.

All 25 tested lifted launches through tick 797 and a separate deterministic perturbation through tick 160 gave zero maximum discrepancy in displacement and momentum. The normalized arithmetic signals differed from the predicted point pairs by at most .002785, inside the .09 decision radius. The original large-graph initializer used the wrong y stride. original.cpp and original.txt preserve that test. The corrected initialization matches the R186 transverse labels. See correction.md.

## An experiment that distinguishes the graphs

Take a neutral displacement f=cos(2πx/20) and zero momentum. It changes sign under the hidden translation. At zero coupling the filtered sextic potential still contributes. With L the free weighted graph Laplacian, P=I−L/[12(K+J)] and r the next periodic factor, the first displacement is

    f₁ = f − .02/r × [Lf + ε⁴ P((Pf)⁵)].

The initial shortcut used only the long W link. At the origin the negative unit W step also crosses the boundary, and the nonlinear term does not cancel. The direct two-coordinate calculation in score.py gives the observed difference −.04818545206941105 instead of the original −.04805654780847569. Adding a 10⁻⁴ version to the coupled zero-label preparation changes the local first-step difference to −4.81870×10⁻⁶. The averaged w coefficient changes by only 1.8×10⁻¹⁵. A measurement at one location can contain information lost by averaging.

The general lesson is conditional. A periodic measurement protocol can identify the quotient dynamics well enough to predict new data, while leaving the connectivity of the larger system undetermined. A probe outside the shared invariant subspace is necessary to separate these two graphs.
