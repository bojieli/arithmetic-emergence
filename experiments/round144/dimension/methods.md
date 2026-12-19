# Derivations

Write e=1/8, h=.2e, k=κ₀e², w=1+κ₀−k, C=12(1+κ₀), g=(1,r,r,1) repeated with the [R141 constants](../../round141/local/tile.inc). The letter h denotes the measured time step. The bare Laplacian is kL₁+wL₅. For the free kick and drift, the only path reaching transverse separation 5n in n ticks uses the outward fifth step every time. Its coefficient in uₙ from u₀ is (.04w)ⁿg₀/(2gₙ) because of the initial half kick. For generic full R129 fields the maximal 14-step path uses the composition T L₄ T in the neutral derivative. At a uniform, sufficiently small nonzero neutral displacement the derivative of the bond force contains a nonzero scalar multiple of b(S)T L₄ T. All other terms have shorter reach. For any fixed finite number of ticks this background can be chosen small enough to remain nonzero by continuity of its ratio to its initial value at zero amplitude. The extreme path therefore also survives in the derivative of the full update. On a periodic transverse array a guarantee against two independent exterior histories requires separating the replicated boundaries. Exact tiling of identical histories is a different assumption.

## A group velocity certificate

For site momentum p and a normalized eigenvector of L, differentiate an eigenvalue λ in each direction. For step length s=1 or 5 of weight a, let l be the expectation of 2−U−U* for its unitary translation U. Then |∂λ| from this term is at most sa√(4l−l²) since |⟨U⟩|≤1. Cauchy on each axis and then across all terms gives

    |∇λ|² ≤ (k+25w) Σ a(4l−l²)
          ≤ 4(k+25w)λ(1−λ/C).

At a degeneracy apply the estimate to directional derivatives. Transforming to gₙuₙ yields recurrence aₙ₊₁+aₙ₋₁=(1+g_other/gₙ−.04λ)aₙ where g_other exchanges r and 1. With x=.04λ, A=1+r−x, B=1+1/r−x, the half trace over four ticks is

    T=1+[(AB)²−(A+B)²]/2.

Speed in measured units is |∇ arccos T|/4. Set z=λ/C, D=dT/dx, G=(1−T²)/z and V²=(25w+k)(1+1/r)²(1+r²)/200. [speed.py](speed.py) expands G and

    V²G − (.04C/100)(25w+k)(1−z)D²

in Bernstein form on [0,1]. All coefficients of G are strictly positive, those of the difference are nonnegative. This proves the bound by positivity of the Bernstein basis. The calculation uses the rounded r and the decimal κ₀ as exact rationals. Neutral long waves attain V in the limit since λ=(25w+k)|p|²+O(|p|⁴). The ray bound is specific to the free law.

## Five-band propagation and bounds

After extracting exp[4πi(z−xy)/5] in counter harmonic two, the initial five-component transverse vector is χ=(1,a,a,a,a), a=(√5−1)/4. For transverse site momenta X,Y the short-link adjacency has diagonal 2cos(X−4πy/5) and cyclic forward and backward entries exp(±iY). For eigenvalue t, with axial site momentum p, use

    λ=k(4−t)+4w[sin²(5X/2)+sin²(5Y/2)]
      +4k sin²(p/2)+4w sin²(5p/2).

Project the initial χ onto each eigenvector, evolve canonical position and momentum via the four-tick transfer raised to power 300, and project back onto χ over the centered detector tile, including the plane-wave phases. The zero-transverse-momentum reference uses t=(3+√5)/2. Its value was checked by an independent real-space stepping code [direct.cpp](direct.cpp) after correcting an erroneous reference eigenvalue in the preliminary calculation. check.txt (`check.txt`) compares representative scalar propagators against direct stepping. The axial coefficients are the DFT of the R141 launch multiplied by the smoothing transfer raised to power 24. The omitted coefficient 1-norm is below 1.1×10⁻¹⁵. A crude response multiplier below 10⁵ follows by rescaling momentum to h p, bounding the maximum row sum of each tick by 3 and using |sin(300θ)/sin θ|≤300. The omitted Gaussian weights are below 96²×10⁻²¹ in total.

Use independent X,Y with Gaussian standard deviation h/σ. Their characteristic function produces the sampled initial envelope exactly. For each axial frequency p, let Fₚ(X,Y) be the resulting detector coefficient before averaging. A translated detector tile indexed by integers i,j receives

    Rᵢⱼ(p)=E[Fₚ exp(5i𝒾X+5j𝒾Y)]

where 𝒾 is the imaginary unit. The second moment E|Fₚ|² bounds every |Rᵢⱼ(p)|² from above. Multiply by 65² and sum over p for an interior bound U. For each exterior ring 32a < max(|i|,|j|) ≤ 32(a+1), a=1,…,5, sum the detector coefficients using differences of products of Dirichlet kernels. Its squared modulus divided by ring size bounds the ring sum of squares from below. Sum these lower bounds over p and rings to obtain L. Parseval gives an enclosed fraction ≤ U/(U+L). The axial normalization cancels. Enlarging the exterior beyond 24 cannot weaken this result if the initial data agree inside the needed causal region. The projection is a field intensity, with no positivity assumption on charge.

enclosure.txt (`enclosure.txt`) columns give quadrature order per axis, σ, launch flag (0 rest, 1 moving), U, L and U/(U+L). center.txt (`center.txt`) gives order, σ, number of weighted terms, and the real and imaginary parts of rest and moving center amplitudes. Order zero denotes the tiled reference. Gauss quadrature at 32 and 64 changed normalized centers by <3×10⁻¹¹. Orders 64 and 96 changed the enclosure bounds by <6×10⁻¹². The inequalities are analytic. Evaluations are converged numerical estimates with no interval certification. Replay uses C++17, Python 3 and LAPACK via [eig.py](../../round117/species/eig.py).
