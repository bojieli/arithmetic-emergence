# Does a shared counter gap distinguish three spatial dimensions?

**No.** A nonzero alternating form guarantees an observable calibrated arithmetic phase and a positive lower bound in every charged sector. Equal fifth-link weights produce an isotropic continuum limit in both dimensions. Requiring exactly the same rest gap for all four nonzero counter harmonics actually excludes the original three-dimensional one-plane model. A five-dimensional example satisfies all three tests with one commuting coordinate. A different three-dimensional example passes when the commuting direction may combine two coordinates.

## Invariants and the physical question

Take visible integer translations and one counter in F₅, with product

    (x,z)(y,w) = (x+y, z+w+½ xᵀBy),   Bᵀ=−B mod 5.

The half is 3 in F₅. A loop of a steps along u and b along v followed by the opposite steps in the same order shifts the counter by ab uᵀBv. In harmonic k it gives phase ζ^(kab uᵀBv), ζ=exp(2πi/5). The reference loop with a=b=1 is primitive whenever k and uᵀBv are nonzero. Its five powers distinguish all five products. With z′=s z, B′=sB and k′=k/s, the phase is unchanged. A signed axis permutation carries the operands with the axes. The model specifies a graph metric through its generators, so a general change of basis over F₅ need not preserve the experimental apparatus. Arithmetic here is modulo five.

A central translation commutes with free propagation. A reference prepared and propagated alongside the signal cancels any sector's free evolution. An uncalibrated average of the four phases is 1 for zero product and −1/4 otherwise. Each individual phase has intensity one. Neither observation alone decodes the five results. Explicit loops passed 2,000 checks per example across initial counter values, all products, nonzero harmonics and counter relabelings. The loop and the detector were both programmed.

## Three gap statements

Let L=Σᵢ wᵢ(2−Uᵢ−Uᵢ†) for unit shifts with positive weights. For normalized ψ set aᵢ=‖(Uᵢ−I)ψ‖. For any noncommuting pair,

    |1−ζ^(kBᵢⱼ)| = ‖(UᵢUⱼ−UⱼUᵢ)ψ‖ ≤ 2(aᵢ+aⱼ).
    ⟨L⟩ ≥ min(wᵢ,wⱼ) sin²(π/5)/2.

The inequality follows by inserting ψ between the two ordered products and applying the triangle inequality. This uniform bound holds for any Bloch momentum, k≠0, B≠0. It applies to the short operator. Its weight in the full operator vanishes as ε² and physical time scales as ε.

Define gₖ as the lowest short eigenvalue over the five-cell periodic tile in sector k. For **equality** of gₖ, a sufficient symmetry is a weight-preserving signed permutation R satisfying RᵀBR=2B. Since 2 generates F₅*, this sends the sectors around a single orbit. Full spectra agree at rest and at corresponding rotated momenta. At a common momentum fixed by R they agree exactly as well. This gives stability of equality under symmetry-preserving perturbations. It does not imply equality for the same generic nonzero momentum.

**Isolation** compares the lowest distinct internal energy with the next at fixed envelope momentum. The five examples have a reduced simple ground level for each k. The minimum short separation across k is 0.22857 or larger. Magnetic translations force a multiplicity 5^(rank B/2) in the regular sector. The packet has continuously varying spatial momentum in the infinite-volume limit, so the internal separation is no global spectral isolation of a particle.

## Exact classification in two specified families

We included every nonzero alternating 3×3 matrix and every rank-four 4×4 matrix with a zero fifth row and column appended. In the second family the commuting coordinate is designated as the fifth. Signed permutations and counter units reduce 124 and 12,400 matrices to 5 and 38 classes respectively. In these families an equal bottom occurs **if and only if** the symmetry above exists. Exactly 1 and 4 classes pass, covering 24 and 360 labeled matrices. These counts refer to the chosen families and carry no probability interpretation.

The complete finite verification is in classes.txt and brackets.txt. Entries of B are upper triangular in lexicographic order, omitting the designated spectator in d=5. The fourth moment of adjacency A=2dI−L at unit weights is

    tr(A⁴)/dim = 6d + Σᵢ<ⱼ [16 + 8 cos(2πkBᵢⱼ/5)].

Four-step returns use one axis, two axes with canceled area, or oriented elementary squares. Matching the full spectra requires equal counts of entries ±1 and ±2. Five of nine balanced d=5 classes still fail gap equality.

For the exact check, factor B into symplectic coordinate pairs as in R148. In each harmonic the shifts act as translations and phases on F₅^(rank B/2). The one unpaired column supplies five possible scalar twists. These exhaust the blocks since their squared dimensions sum to 5^d and the independent radical characters distinguish them. A zero row allows the zero-twist minimum directly. The code retains all twists for mixed radicals, which matters for classes 111 and 112. For every block it counts closed walks with their counter phases, computes the characteristic polynomial of A using Newton identities in ℤ[w], w=ζ+ζ⁻¹, w²=1−w, and checks rational bounds of radius 10⁻⁷ on the spectral minimum. All coefficients of det((2d−b+x)I−A) are strictly positive iff the Laplacian minimum exceeds b, since all roots are real. Disjoint bounds prove every reported inequality. Exact equalities follow from enumerated signed permutations. The floating-point eigensolver only suggests brackets.

For a single twisted plane and a commuting third axis, even independent positive plane weights x,y cannot close the split. In the five-state plane block, adjacency traces of orders 1,2,3,5 are harmonic independent. Odd length five permits only straight windings, and the first trace vanishes. The fourth trace difference is proportional to x²y²[cos(2π/5)−cos(4π/5)]. Newton identities then give two characteristic polynomials differing by a nonzero multiple of the spectral variable. Their largest roots are positive by tracelessness and nonzero variance, hence distinct. The spectator adds zero at its minimum.

## Examples and transport

With J the unit alternating plane, axis3 uses J⊕0 with g₁=1.033552 and g₂=1.381966. Axis5 uses J⊕J⊕0 and doubles the split. Pair5 uses J⊕2J⊕0. Exchanging planes and reversing one orientation multiplies B by 2. Every charged gap is the sum 2.415518. Dense5 uses transverse entries 112224 and a cyclic permutation of axes 1 through 4. Its common gap is 3.649001. Mixed3 has B₁₂=1, B₁₃=2, B₂₃=0 and gap 1.612381. Sending e₂ to e₃ and e₃ to −e₂ gives the symmetry. The radical modulo five is generated by (0,−2,1). No individual unit axis commutes with all others.

Changing the transverse weights together by 1% or 10% preserves equality in both balanced d=5 examples, as does changing axes 2 and 3 together in mixed3. Increasing one of the exchanged weights by 10% splits the three gaps by 0.01386, 0.02188 and 0.01363 respectively. Independent weight robustness is stronger than discrete symmetry protection.

In R148 units, K=0.20890894205, q=εp/5 and λₖ(q) is the chosen short band. With fixed total incident weight for the unperturbed tests,

    ℓ = (3/d)[K ε² λₖ(q) + 4(1+K−Kε²) Σᵢ sin²(5qᵢ/2)],
    Ω² = [θ(ℓ)/(0.8 ε)]² → (3D/d)[K gₖ + (1+K)|p|²].

Here θ is the R148 positive four-step angle. Writing a=1+η, b=1+1/η, η=0.41524542946407314+0.04[12(1+K)+0.2], D=(a+b)(a+b−2)/8 follows by expanding θ² at zero. Continuity of eigenvalues suffices at fixed p. For a true band minimum over all Bloch shifts, the fifth links confine any minimizing sequence to O(ε) of a reciprocal tile point because testing gₖ costs O(ε²). The minimum therefore has the same limiting scaled gap. Equality at the finite tile itself does not prove the location of every minimum at finite spacing.

The directional secant [Ω²(p)−Ω²(0)]/|p|² at |p|=.6 approaches 3D(1+K)/d with maximum relative error 1.22×10⁻⁵ at ε=1/128. The largest directional range normalized by that target is below 1.59×10⁻⁶ there. Equal fifth-link weights impose the isotropic leading term. There is finite-spacing dispersion. This test measures neither microscopic rotational symmetry nor full Lorentz covariance.

## A moving arithmetic signal

We prepared equal amplitudes in the four lowest positive bands, one normalized mode per harmonic and momentum. For a Gaussian momentum probability of width .18 centered at .6, sampled at 2πj/256 out to eight widths, the score for a label offset h is

    Fₕ(T)=Σₚ P(p) |¼ Σₖ₌₁⁴ ζ^(kh) exp(−iΩₖ(p)T)|².

This projects onto calibrated internal modes without removing relative free phases. Scores overlap since the neutral mode is absent. They are not probabilities of five exclusive outcomes. The measured direction is the commuting axis or the normalized radical representative in mixed3. At ε=1/64 and T=40, F₀ is 0.39608 in axis3 and 0.16793 in axis5. In axis5 a wrong label scores 0.27052. Both balanced d=5 cases have F₀=1 exactly by the fixed-axis symmetry. Mixed3 reaches unity to printed precision with a residual frequency spread 1.25×10⁻⁷. Its direction is not fixed by the rotation. An ordinary free reference still enables phase recovery in the split models. The test assumes band preparation and projection, leaving raw local readout open.

## Replay

Run `sh replay.sh` in this directory with Python 3 and system LAPACK exposing zheev_. The scripts reuse ../../round148/geometry/algebra.py and spectra.py read-only. They check protocol and output hashes on the original platform. Rounding of floating columns may differ across LAPACK builds. The exact certificate uses integer arithmetic. The experiment concerns the linear charged bands of these graphs. It gives no mechanism selecting the graph dimension, the weights, stable nonlinear matter or gravitational dynamics.
