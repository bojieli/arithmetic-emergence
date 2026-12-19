# When does a wave symmetry force the multiplication loop?

The earlier work starts with a multiplication loop and predicts wave interference. Here the implication runs in the other direction. Within a restricted class of graphs, equality of frequencies forces a multiplication loop. This is a conditional mathematical result. We do not assume every physical wave system has this symmetry.

## What is varied

An east step advances x. A north step advances y and adds f(x) modulo n to a cyclic label z. The function f is arbitrary with period n. For the fundamental pattern around z and a wave with y phase 2πk/n per step, the remaining displacement has n amplitudes indexed by x. Use zero coarse wave number and no dependence on other axes. For n=5 this is an invariant sector of the canonical R372 linearized equation about zero. All fifth steps act as the identity. Every signed primitive hop is congruent to ±1 and the weights sum to one. Hence the squared frequency matrix times eight is exactly

    Hₖ(t) = t (2I−U−U†) + diag[2−2 cos(2π(k+f(x))/n)].

U shifts x cyclically. In R372 the relative stiffness t=1. For other n we study this cell operator as a generalization, without asserting that the same seven-hop stencil implements it. The k sectors are different microscopic y phase patterns at the same coarse momentum. They are neither different moving observers nor different directions of macroscopic time. The target condition is equal lowest frequency across k. This is stronger than equal long-wave speed.

The rectangle changes the label by b[f(x+a)−f(x)]. If f(x)=c+sx with s invertible, the change is sab for every x. Calling one unit-square change the unit of the counter gives ab modulo n. Conversely, independence from x for unit squares forces constant increments. The symmetry does not specify the sign or normalization of s. Ordinary unbounded integer multiplication is not measured here.

## Fixed spring strengths, exact finite result

For n=5 or 7 and t=1, even one common squared frequency across all k is equivalent to f=c+sx with s invertible. For n=11 we checked this only among permutations. Sufficiency follows by shifting the x origin, which conjugates the full matrices for different k. Necessity at these sizes is a finite proof by polynomial exclusion.

Let ζ be a primitive nth root and λ=4−8ω². The monic secular polynomial is the trace of the product over the cycle of

    [[λ−ζ^(k+f(x))−ζ^(−k−f(x)), −1], [1, 0]]

minus two. This follows by advancing adjacent x amplitudes under the recurrence. Periodicity requires a unit eigenvalue of the product and its determinant is one. A common complex root of all n polynomials implies that the root is integral over the cyclotomic integers. For any prime P with a primitive nth root r in the finite field, reduce ζ to r. A prime ideal extends to the integral ring containing the common root, so the reduced monic polynomials must still have a common root over the algebraic closure. A constant polynomial gcd after even one such reduction therefore rules out the original common root. Failure to exclude would be inconclusive. Every nonaffine case tested was excluded.

Subtract f(0) to relabel k. For n=5 and 7 this leaves 625 and 117649 functions, respectively. Exactly 4 and 6 remain. For n=11, permutations allow scaling f(1) to one by a cyclotomic automorphism with the corresponding permutation of k. Among the 362880 normalized permutations exactly one remains. This argument for scaling concerns the existence of a common eigenvalue, not the ordering of individual eigenvalues.

The initial transfer implementation used the opposite sign for the cosine, giving spurious constant-rule candidates on odd cycles. We corrected the sign and reran the exclusion. An independent permutation expansion of all 3125 five-cell determinants over the field of 11 elements, interpolated at six λ values, gives the same exclusion. The absence of extra modular candidates is recorded in dynamics.txt. In exact.cpp, contributions are reduced after each step, with degree at most n≤11 and primes at most 881. The positive cases already have the analytic conjugacy proof.

## Independent wave experiment

Among the 3120 connected n=5 rules there were precisely 20 affine choices. The remaining 3100 split the lowest frequencies by at least 7.02% of the maximum in a floating-point scan. For example f=(2,1,3,4,0) gives frequencies .38657, .35944, .38657, .37961 and .37961. The counter still has five labels, the graph is connected and every north increment occurs exactly once.

We also integrated the nonlinear canonical field on the full 5×5×5 cell (x,y,z), uniform along the remaining spatial axis. For each k, five separate pulses excite individual x columns with a real cosine around y and z. Sum the projected returns, take a Hann-windowed spectrum over 1024 time units and identify the lowest peak above 12% of the largest. Correct for the known staggered time step. This uses no eigenvector to prepare or identify a vibration. At amplitude 10⁻⁵ the measured lowest frequencies across four rules, each with five k values, were within 1.5×10⁻⁷ of the linear predictions at both time steps. The larger amplitude 10⁻⁴ shifted them by as much as 1.49×10⁻⁵. This is a small-amplitude test on a repeated cell.

## All odd n≥3 under an additional assumption

Suppose the common lowest eigenvalue persists as t varies all the way toward zero. It suffices for this equality to hold on any open interval of positive t. Each lowest eigenvalue is simple there by connectedness and the strictly negative off-diagonal couplings, hence analytic in t. At t=0 a zero minimum in one sector requires zero in every sector. Thus f is a permutation.

Write δᵢ=f(i+1)−f(i) modulo n and wᵢ=1/[4 sin²(πδᵢ/n)]. At k=−f(i) the minimum at t=0 is nondegenerate at i. Ordinary second-order perturbation about that site gives

    λ_min(Hₖ) = 2t − t²(wᵢ₋₁+wᵢ) + O(t³).

Only the two neighbors contribute, each with off-diagonal matrix element −t. Equality of the t² coefficients requires wᵢ=wᵢ₊₂. For odd n all weights are equal, so the increments are ±s. A change of sign would give the same value two columns apart, impossible for a permutation. Thus the increments are constant and generate the counter. This establishes the converse for every odd size under the additional robustness assumption. It does not extend the fixed-t finite proof to all sizes.

## Why even n is different

For each even n≥6 take f(i)=i at even i and i+2 at odd i. The steps alternate between 3 and −1. Translation by two maps k to k+2 and reflection i→1−i gives f(1−i)=3−f(i), mapping k to −3−k via cosine symmetry. These operations connect every k. The whole spectrum is identical at all positive t, yet unit rectangles do not have a constant effect. The n=4 example (0,1,3,2) also has the symmetry. The second-order condition alone is insufficient for even n, as the n=8 enumeration demonstrates.

## Resolving the even ambiguity

For the cell family add an adjustable common phase p inside the cosine. This is a north wave-number offset in a nearest-neighbor spatial extension. Require equality for small p and small t. Each former minimum remains at its own site for sufficiently small p. A forward gap is 2[cos p−cos(p+2πδᵢ/n)]. The derivative of its reciprocal at p=0 is

    g(δ) = −cos(πδ/n) / [4 sin³(πδ/n)].

The backward gap contributes −g(δᵢ₋₁). Equality forces g(δᵢ)−g(δᵢ₋₁) constant. Summing around the cycle sets it to zero. The derivative of −cos x/sin³ x is positive on (0,π), so all directed increments agree. This works for every n≥3. It requires the tilted operator family. The original signed stencil was tested at zero coarse momentum only.

For n=6,8,...,16, the even counterexamples have spectral differences below 2×10⁻¹⁴ at p=0. At t=.001, the finite-difference tilted slopes divided by t² agree with the predicted pattern to better than .007% of the predicted spread. Affine controls remain degenerate. See tilt.txt.

## What the result establishes

The specified wave symmetry determines a bilinear rectangle law inside a family that already assumes cyclic addition, reversible steps, periodicity and particular springs. The proof does not explain why this frequency equality should be required, establish an arbitrary graph from its spectrum, or select gravity. It gives an independently measurable cost of breaking multiplication within this family. A stronger claim must survive changes in link weights and additional local terms.

Replay using bash check.sh. Scan files list f, normalized ground-frequency split, maximum squared-frequency spread and the lowest frequencies. exact.txt records normalized counts. dynamics.txt contains detector estimates, maximum error and normalized splitting. odd.txt records permutation counts after fixing f(0), the number of affine and second-order candidates, and the maximum full-spectrum split among the latter. tilt.txt records size, stiffness, predicted and measured slope spread, maximum residual divided by predicted spread and affine control spread.

## A control that removes the implication

Keep n=5 and split a fixed eastward spring strength between one- and two-step links, with weight ratio r. At r=1 the east operator becomes the complete-graph Laplacian divided by two. It commutes with every permutation of the five columns. For any permutation f, increasing k simply permutes the diagonal entries. Hence all 120 permutations have identical spectra across k. Exactly 100 of these violate constant unit-square multiplication. This extension changes the allowed links while preserving cyclic counter addition and positive spring energy. For each of the other ten ratios tested only the original 20 passed to numerical tolerance. As r approaches one, even a strongly nonaffine rule can approach perfect frequency equality. The fixed link assumption is essential. See links.txt for ratio, lowest-frequency matches, full-spectrum matches, largest relative split among permutations and smallest split among other rules.
