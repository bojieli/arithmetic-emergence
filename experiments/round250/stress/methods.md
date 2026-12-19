# From a free four-tick invariant to a symmetric conserved tensor

## Which fields and which energy?

Take the ideal, exactly tuned linear recurrence. All results here use the principal frequency of a four-tick sample. A different sampling convention can change which generator one calls energy. Write h = .2 ε, H = 4h, k = K ε², J = 1+K−k, K = .20890894205034952, 0 < ε ≤ 1. The code defines η from the first background coefficient and takes its exact reciprocal for the second. Independent rounding can perturb the zero mode.

Fourier transform the five counter positions with the counter-average norm. The constant component has three ordinary directions. For each other component r the unit X,Y part at momentum P is a five by five Hermitian matrix. Its diagonal is 4−2 cos(P_y+2πrj/5) and its two adjacent entries are −exp(±iP_x), with cyclic indices j. Project to each ordered eigenvalue σ_b using orthogonal spectral projectors. The eigenvalues are positive (zero would require both unit moves to fix a vector despite their nontrivial commutator), simple and analytic by R251/gap. Conjugation and reversal of j imply evenness in each momentum and equality for opposite charges. Shifting P_x by 2π/5 conjugates the matrix by a diagonal unitary.

The fifth moves commute with these projections. Each projected amplitude in ordinary position has five possible shifted X harmonics, all satisfying the same scalar equation, with

    λ(P) = k[σ_b(P) + 2−2cos P_w] + J Σᵢ (2−2cos 5Pᵢ).

For r = 0 replace σ by the two ordinary unit differences. Use the scalar construction within bands, pairing only conjugate charges in the same band. Sum over all bands, counting both signs. Orthogonality gives the correct summed energy. The construction assigns no cross-band interference to the local energy. This is a choice.

Write x,p for the current and previous scaled field values. The update x′ = (a−.04λ)x−p cycles a through 1+η, 1+1/η, 1+1/η, 1+η. At any fixed phase let A,B,C,D be the four entries in row order of the determinant-one four-step map. Put z = (A+D)/2 = cos θ, θ in [0,π), f = (1−z)/λ. For t=.04λ and M=2+η+1/η,

    f = .02 (M−2−t)(2M−(M+2)t+t²).
    N² = −4θ/(B sin θ),     yₙ = N x₄ₙ.

Use the continuous limits at zero. R251/timefactor certifies B < 0 and z > −1 over the entire range. Then y₋+y₊ = 2zy. Substituting Ax+Bp and Dx−Bp for the two strobe neighbors gives, for real coordinates,

    (y²−y₋y₊)/(2H²) = θ[Cx²+(D−A)xp−Bp²]/(8h² sin θ).

For complex data take Hermitian products and real parts. The right side is the quadratic generator with the chosen frequency. The identity holds per normal mode. Its left side in position space can have either sign before the following correction.

## A divergence-free change of density

Use unwrapped Fourier phases p=(p₀,P), q=(q₀,Q) with factors exp(i p·x) in lattice indices. Let d=(H,h,h,h) and Kμ=2sin((pμ+qμ)/2)/dμ. A centered staggered divergence acts by iKμ when component μν is evaluated on the offsets (eμ+eν)/2. Keep phases unwrapped for these half steps.

For any spatial symbol U, change coordinates of −Q to P one at a time. Divide each increment by Kᵢ and average the two paths XYZ and ZYX (Z here denotes the third spatial axis). Call the result Jᵢ(U). Continue through zero denominators by differentiation. Thus Σ Kᵢ Jᵢ(U) = U(P)−U(−Q). With w=2(1−z)/H² put

    F(p) = w(P) − 4 sin²(p₀/2)/H²
    j = (−2sin((p₀−q₀)/2)/H, J(w))
    S = j ⊗ j / 4.

Then K·j = F(p)−F(q). The free equation is F=0. The temporal component of S gives the unsigned-coefficient expression on the left of the preceding energy identity, which can be locally negative.

Choose a list L of spatial symbols whose squared moduli sum to λ. Include √(kσ_b) in charged bands. For each remaining term of weight a and displacement s include both √(a/2)(exp(±isPᵢ)−1). Define

    V = (z, √[f(1+z)] L),      Σ |Vₗ|² = 1
    R(U) = (U(P)−U(−Q), −K₀ J(U))
    T = S − Σₗ Re[R(Vₗ) ⊗ R(Vₗ)*]/(4H²).

Take the real part of the symbol before multiplying amplitudes. K·R=0 identically. Reversing the path and exchanging p,q changes j to −j and R to −R* since V(−P)=V(P)*. Consequently T is symmetric in tensor indices and exchange of the waves. Its contracted divergence is exactly (F(p)−F(q))j/4 apart from the Fourier i. The correction leaves the spatial integral of T₀₀ unchanged because R₀ vanishes when P=−Q.

For on-shell waves, expand the squared difference using the unit norm of V and z(P)=cos p₀. The kernel of T₀₀ becomes

    [−sin p₀ sin q₀ + Σₗ>₀ Vₗ(P)Vₗ(Q)]/(2H²).

Thus the measured density is a sum of the squared modulus of (y₊−y₋)/2 and those of the filtered fields Vₗ y for l>0, divided by 2H². This covers uniform drift directly using the recurrence and cosines of the time shift, without dividing by the zero frequency. On a single traveling mode q=−p the correction vanishes. The derivative of the dispersion relation gives T₀ᵢ/T₀₀ = (h/H)∂ᵢθ for p₀=−θ and Tᵢⱼ/T₀₀=vᵢvⱼ away from degeneracy.

For fixed ε the symbols extend analytically into a strip about the real torus by the gap and time-factor bounds, compactness and the removable divided differences. Conjugation in a symbol on the real torus extends by reflection. Half-site phase factors restore periodicity of each staggered kernel. Shifting the Fourier integration contours slightly then bounds the coefficients by a decaying exponential. The time stencil in the sampled field is finite. The exact spatial normalization has infinite range. No uniform bound for larger counters, no unique stress and no boost symmetry follow.
