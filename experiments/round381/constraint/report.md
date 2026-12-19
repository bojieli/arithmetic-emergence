# A constrained exchange law and a causality test

**A static force can be changed while leaving every co-moving binding test and radiative weight unchanged. In the class below the change creates a response outside the wave cone.** This is a continuum consistency calculation. It introduces new fields and constraints and does not derive gravity from the lattice.

## One realization of the R379 response

Take a conserved Fourier stress T=(ρ,J,S), with S a symmetric spatial stress. Write k=|q|>0, n=q/k, s=ω/k and z=1−s². Conservation gives n·J=sρ and S n=sJ. Define P=I−nnᵀ, j=PJ, A=PSP, τ=tr A, H=A−Pτ/2 and t=tr S. H contains the two transverse traceless components. Use real quadratic forms, obtaining bilinear exchange by polarization and Hermitian forms for complex sources. Suppress an overall coupling. A positive static numerator means attraction of like densities.

    T:T₄ = z²ρ² − 2z|j|² + H:H + τ²/2
    tr₄ T = zρ − τ = ρ − t
    D = k² − ω²
    K_d = d T:T₄ + (1−d)(tr₄ T)²

The first line contracts J with a minus sign and both spatial stress indices with plus signs. Substitution gives an exact off-shell identity for conserved sources.

    K_d / D = [(1−d/2)(ρ−t)² + d H:H] / D
              + d [(1+s²)ρ²/2 + ρt − 2|J|²] / k².

The retarded prescription applies to the wave denominator. Scalar and tensor radiation have positive weights for 0≤d≤2. The remaining term is instantaneous on conserved sources because sρ=n·J. Although its vector coefficient is negative, this term carries no propagating wave pole.

An explicit linear implementation takes the R372 scalar in its dilute, long-wave trace-coupling approximation. Let a scalar obey □φ = ρ−t, with □=∂ₜ²−∇². Add a symmetric transverse traceless field obeying □h=√β H. Supply elliptic solutions via the inverse of −∇² for ρ, t and J. In Fourier space add the following quadratic response, with the same convention as the displayed exchange equation.

    β [ ρ²/2 + ρt − 2|J|² + (n·J)²/2 ] / k².

The last projection requires another inverse Laplacian. This is equivalent to solving linear constraints on each time slice. Dividing the total exchange by its static density coefficient 1+β/2 gives d=β/(1+β/2). Retaining unit scalar strength changes the absolute binding scale. Keeping the previous static strength requires a compensating change of the overall coupling. Exactly d=2 at finite normalized strength requires decoupling the radiative scalar. In this representation the additional propagating content at d>0 is two tensor polarizations, required by the rank of the positive traceless radiative block. This is a count of radiative channels under the assumptions here.

The stress coupling, constraints, speed and coefficients have been supplied to implement [the earlier family](../../round379/audit/report.md). The microscopic lattice has yet to supply a suitable conserved stress, nonlinear completion or mechanism for the constraints. With the matched coefficients, the full expression reduces to a constant numerator multiplying a retarded wave Green function. Thus the projected and instantaneous pieces cancel outside the cone in bilinear tests with compact conserved sources.

## Can the constraints be changed?

Permit a rotationally invariant, frequency-independent symmetric correction to the exchange with constant numerator on all stress components and denominator k². The five quadratic terms are ρ², 2ρt, |J|², t² and S:S. On T=(1,v,vvᵀ) they span just 1, |v|² and |v|⁴. Keeping the moving diagonal leaves exactly

    Δ = [2λ(ρt−|J|²) + μ(S:S−t²)] / k².

Neither addition carries a radiative pole. The normalized static response between a resting density and a unit-energy massless beam transverse to q becomes d+λ. The moving diagonal required in [R371](../../round371/inertia/derivation.md) remains exact in the approximation. Thus changing just the nonradiative response is a real ambiguity if one checks only clock rates and radiation.

With β=2 the unmodified d is one. Setting λ=.6 changes the static coefficient to 1.6 while the pole weight for transverse xx stress stays one. Even λ=1.5, giving static coefficient 2.5, leaves these tests unchanged. On 4,096 random velocities the maximum moving numerator error for λ=.6 was 3.42×10⁻¹⁶. On random conserved tensors the off-shell identity and null limit agreed within 4.27×10⁻¹⁴ and 2.31×10⁻¹⁴ respectively.

## Spacelike source and detector

For fixed symmetric E and a normalized spherical shell g of radius .2, let f(t)=sin⁴(πt) on [0,1], zero elsewhere. Use a compact conserved perturbation

    ρ = f E_ab ∂a∂b g
    J_a = −f′ E_ab ∂b g
    S_ab = f″ E_ab g.

Time differentiation and spatial divergence cancel exactly. Take E=xx at one center and E=yy at the other, separated by R along z. Here xx and yy denote unit dyads. With R≥2 all source and detector points are spacelike separated. The test uses signed differential stresses. Actual preparation from lattice matter remains open. Thin shells are distributional and can be replaced by smooth radial profiles of the same support.

The Newton kernel G=1/(4πR) averages to its center value on each disjoint sphere by harmonicity, as do its derivatives. Vector cross terms vanish. The λ response involves (∂xx+∂yy)G=−2/(4πR³) and ∫ff″=−5π²/8. The μ response involves −G and ∫(f″)²=4π⁴. The integrated cross response, using the bilinear convention, is

    λ 2(5π²/8)/(4πR³) − μ 4π⁴/(4πR).

A cancellation at one separation fails at another unless both coefficients vanish. Direct double-shell quadrature at R=2,3,4 gave responses .0736311, .0218166, .00920388 for λ=.6 and μ=0. The two column-normalized singular values were 1.386 and .280. Maximum relative quadrature errors at orders 3, 5, 8 and 12 were 1.98×10⁻⁵, 3.47×10⁻⁹, 8.1×10⁻¹⁵ and 4.6×10⁻¹⁵. This is an analytic and numerical counterexample test, not evidence of superluminal signaling in the original model.

## Extension of the support argument

Assume only parity-even rotational symmetry, reciprocity, and additional instantaneous terms with coefficients polynomial in s² times 1/k² on the independent conserved variables. This permits longitudinal projections. Under rotations about n the scalars ρ,τ mix with each other, while j and H have separate vector and tensor weights. At fixed s a translating source has ρ=1, τ=|j|² and H:H=τ²/2. Comparing coefficients in τ on an open velocity interval leaves exactly

    [2F(s²)(ρτ−|j|²) + L(s²)(H:H−τ²/2)] / k².

For arbitrary compact symmetric potentials E_ab(t,x) use the derivative construction above with E replacing f g E. Put e=nᵀEn, b=PEn and B=PEP. The induced quadratic kernel on E is

    2ω² F(s²) [e tr B−|b|²] + (ω⁴/k²) L(s²) [B:B−(tr B)²].

It is supported at equal times. Causality on all such potentials therefore requires spatial support only at coincidence. A distribution supported at one point has a polynomial Fourier transform. At order ω² that polynomial must be independent of n by degree zero in spatial momentum. Taking E=diag(1,1,0) and comparing n along x and z forces F(0)=0. All higher orders have negative spatial degree, so must vanish. A purely mixed E with b nonzero and B=0 then eliminates F, and B=P eliminates L. This argument excludes the stated instantaneous class for a fixed radiative family. It does not cover additional propagating modes, nonpolynomial memory kernels, or a restricted physical source set. Causality alone here does not select the value of d.

Run bash run.sh to reproduce check.py on cloudml. See protocol.md and result.txt. The last support argument was added after the numerical design.
