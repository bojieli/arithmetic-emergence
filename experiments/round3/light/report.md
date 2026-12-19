# Can two scalar waves imitate light?

**Yes at selected wave vectors. Yes at all nonzero wave vectors with a nonlocal change of variables.** Local preparation together with a local field readout gives a sharper test. The diagnostic below uses the spatial first moments of compact electric and magnetic loops. It separates a model with two ordinary scalar copies from the full cubic Maxwell dynamics under explicit assumptions.

## Contract

Work on the infinite unit cubic lattice. Use forward differences D, curl C = D ×, and counting adjoints. At wave vector k put ξᵢ = exp(ikᵢ)−1 and p = ‖ξ‖. Then C* = −conj(ξ) × and C*C = p²I−ξξ*. With a = 1/4 the staggered Maxwell state is (Eⁿ,Bⁿ⁻¹ᐟ²). A prime means one update.

    B' = B − a C E            E' = E + a C* B'
    D* E = 0                  D·B = 0

For each free scalar copy take (q,w) = (uⁿ⁻¹,(uⁿ−uⁿ⁻¹)/a). With L = D*D,

    q' = q + a w              w' = w − a L q'.

The scalar model has m independently preparable copies. The readout R is linear, translation invariant, time independent and of finite spatial range. It maps **all** free scalar Cauchy data into the Maxwell constraints and commutes with evolution. A fixed finite history can be folded into R because scalar evolution is locally invertible. Local preparations mean compact scalar Cauchy data for each test. The experiment tests initialization and subsequent free evolution. It does not model external charged matter.

## A sharp local test

Launch the three elementary electric loops (C*eⱼδ₀,0) and the three magnetic loops (0,C eⱼδ₀), where eⱼ is a Cartesian unit vector. Form a matrix M with one column per launch, stacking all 18 entries Σₓ xᵢFⱼ(x) for F = E,B. The curl stencils give M* M = 2I₆. Each column has two entries ±1, and no pair shares an occupied row.

**Claim.** For any such m-scalar implementation with measured moment matrix A,

    rank A ≤ m,     ‖A−M‖_F / ‖M‖_F ≥ sqrt(max(0,1−m/6)).

For just the electric loops replace 6 by 3. The bounds are attainable. Thus two copies miss at least 81.65% of the joint moments in relative Frobenius norm (rounded), or 57.74% in the electric-only test. These percentages concern moments, not total field energy or per-site error.

**Proof.** The six output components of every compact admissible Maxwell state have zero spatial sum. Indeed the divergence constraints in Fourier space, expanded to first order at k = 0, annihilate the constant coefficient against all directions. Hence R(0) = 0 by testing each scalar impulse. Write R₁(k) for its linear Taylor term. Maxwell evolution at k = 0 is the identity. Scalar evolution there is the shear (q,w) → (q+a w,w). Comparing degree one in the intertwining equation gives

    R₁(k)(q+a w,w) = R₁(k)(q,w).

Thus R₁ kills every displacement column. The first derivative of the output symbol for any compact preparation depends only on the m scalar sums Σₓw(x), since R(0) kills derivatives of the preparation. These derivatives are the spatial moments up to a common factor of i. Stacking all directions gives rank ≤ m. Projecting M onto the orthogonal complement of the column space of A leaves squared norm at least 2(6−m) when m ≤ 6. This proves the bound.

For **exact** reproduction by two copies, even the all-data requirement follows if the six prepared launches match at steps zero and one. At any k ≠ 0 the target columns span the four-dimensional constrained state space. The scalar state space also has dimension four, so its six prepared columns must span it. The constraint and intertwining identities then hold on the whole space there, and by continuity also at zero. The quantitative bound for approximate preparations assumes the exact structural contract above.

## Constructions that test the bound

**Local.** Split six scalar copies into triples (qₑ,wₑ) and (qᵦ,wᵦ), with qᵦ' = qᵦ+a wᵦ. Use

    E = C* wₑ + C* C qᵦ'            B = −C C* qₑ + C wᵦ.

The identity C C* C = L C and its adjoint give the constraints and both updates by substitution. For an electric loop set wₑ = eⱼδ₀, leaving all other entries zero. For a magnetic loop set wᵦ = eⱼδ₀, qᵦ = −a wᵦ and all others zero. Retaining only m of these channels realizes those m columns and zero on the rest, saturating the bound for m ≤ 6. These six copies are redundant potentials for compact loops. They do not count physical photon polarizations.

Retain only the first two electric channels and launch scalar positive-frequency states w=eⱼ, q=a w/(exp(−iθ)−1), with θ = 2 asin(ap/2). The two transverse electric columns are C*e₁ and C*e₂. Their unsigned determinant in any orthonormal transverse basis is p|ξ₃| by the Gram identity for C C*. At generic k they span both polarizations at the correct frequency. At k₃ = 0 they are dependent. This directional failure concerns this construction. The moment bound applies to every model obeying the contract.

**Nonlocal.** At each nonzero k choose any orthonormal 3×2 frame U for ker ξ*. For real fields choose U(−k) = conj U(k). The code chooses the least aligned coordinate axis, normalizes C* of that axis to obtain f and uses normalized C*conj(f) for the second column. Then two scalar copies suffice via

    E = U w,                 B = −C U q,
    w = U* E,                q = −U* C* B / p².

These are mutual inverses on constrained data and intertwine evolution because C*C U = p²U. The spatially constant sector is excluded. This Fourier construction is exact on zero-mean finite tori. On the infinite lattice the inverse may require an energy space because of 1/p near zero. The compact loops have bounded encoded spectra. A normalized transverse frame cannot extend continuously to zero, where any continuous divergence-free readout must vanish. In particular this one is not a finite stencil. A detector with unrestricted nonlocal encoding and decoding cannot distinguish these two descriptions by free nonzero-mode observations alone.

## Reproduction

Run `python3 run.py` to write `results.json` using only the Python standard library. The test computes integer moments directly from the real-space stencils. It evolves all six launches with the two constructions and independently with the Maxwell update for 96 steps at k = 2πd/N with N = 16,32,64,128. The joint moment Gram matrix was exactly 2I₆. Maximum per-vector errors were below 1.01 × 10⁻¹⁵ for six local copies and 1.25 × 10⁻¹⁵ for two nonlocal copies. Maximum divergence residual was below 1.01 × 10⁻¹⁶.

| d | Two local electric channels, absolute determinant divided by p² at N = 128 |
|---|---:|
| (1,2,−1) | 0.408330 |
| (1,2,0) | 0 |
| (0,0,1) | 1 |

As a separate locality check, restrict the nonlocal frame to the z frequency axis and put zero at the origin. The first column has a single nonzero component −conj(ξ₃)/p away from zero. Its inverse discrete Fourier transform on a 256-point ring has squared norm 0.04158 outside radius four. This numerical example illustrates the tail. The continuity argument excludes every fixed range.

The lower bound uses unwrapped first moments on the infinite lattice, or a box containing the complete finite supports without wraparound. Truncating long tails or using periodic coordinate representatives across a seam can spoil the test. The argument also does not apply to a constrained scalar input space, a nonlocal initialization, arbitrary time-dependent decoding, or an observation restricted to one momentum.
