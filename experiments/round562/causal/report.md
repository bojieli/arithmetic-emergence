# R562 • A near-unit exponential cone for the full nonlinear arithmetic lattice

**Result.** For bounded-field solutions of the original continuous-time R372 Hamiltonian, finite differences propagate with an exponential bound whose speed approaches one as the grid is refined. This holds for the three spatial axes together, arbitrary internal excitations and inhomogeneous backgrounds, without requiring smooth envelopes. The lattice has nonzero tails. The bound controls their size. At distance δ outside the smooth cone, the near-front exponent is proportional to −δ^(5/4)/(5h t^(1/4)). This gives the same front-width scale as R524 found for a special linear pulse.

No global mean pin, external forcing, screening, additional gradient couplings or integrator is included. A pin determined by the instantaneous global mean is a nonlocal operation. The normalization of the speed comes directly from the R372 spatial-gradient coefficient. These statements do not derive that coefficient from the arithmetic.

## Precise estimate

Let h be the microscopic spatial spacing and a=5h. Put one real X=1+Q at each (x,y,w,z) with three integer spatial coordinates and counter z mod 5. Let r=h(x,y,w). Take two solutions whose absolute values are bounded by A on 0≤t≤T. Let u=X−Y and p=∂ₜu. For a unit direction n and 0<λ≤1/a set

    ||f||λ = ||exp(λ n·r) f||₂
    L = 2.692 A²
    κ = λ [1 + (aλ)⁴ / 10]
    Ω = √(κ² + L).

On the infinite lattice assume finite initial weighted and unweighted norms, for instance a localized disturbance. The following estimate holds, in either counting measure or the same volume-weighted ℓ² normalization throughout,

    ||u(t)||λ ≤ cosh(Ωt) ||u(0)||λ + [sinh(Ωt)/Ω] ||p(0)||λ.             (1)

In particular, for an initial difference supported in n·r≤0 and any R≥0,

    ||1_{n·r≥R} u(t)||₂ ≤ exp[−λ(R−vλ t)] (||u(0)||₂ + t ||p(0)||₂),
    vλ = Ω/λ ≤ 1 + (aλ)⁴/10 + L/(2λ²).                                (2)

Taking λ=a^(−2/3) in model length units for a≤1 gives vλ≤1+(.1+L/2)a^(4/3). With arbitrary fixed inverse-length units one can insert the corresponding factors. This is an exponential inequality, not a sharp front location. The decay length for that choice is a^(2/3). A different optimization below gives a narrower transition for fixed time.

## Proof

### 1. The spatial gradient retains the sharp real speed

In the original variables Ẍ=−G X−F(X), F(X)=X M(X²)/2 with pointwise products. G is the independent positive axial fourth-order stencil with hops 5h and 10h. Its scalar Fourier symbol is

    G(k) = a⁻² Σᵢ b(a kᵢ)²,     b(z) = 2 sin(z/2) √[1 + sin²(z/2)/3].

The complex square root in b is the analytic choice positive on the real axis. Its argument has no zeros in |Im z|<2 asinh(√3)>2.5. The signed factor b need not be periodic with period 2π. Only its square enters G. An absolute-value estimate directly on the hopping coefficients of G would cost an order-one excess in speed.

For real x put u₀=sin²(x/2). Differentiation gives

    b'(x) = cos(x/2)(1+2u₀/3)/√(1+u₀/3),
    1−b'(x)² = (8u₀²+4u₀³)/(9+3u₀),
    b'''(x) = −u₀ cos(x/2)(12+5u₀+2u₀²/3)/(9(1+u₀/3)^(5/2)).

In particular |b'|≤1−4u₀²/9, using 1+|b'|≤2. Also |b'''|≤4u₀/3 because (1+u₀/3)^(5/2)≥1+5u₀/6. The modulus of b on the circle of radius 2.5 about x is at most 2 cosh(1.25)√(1+cosh²(1.25)/3)<5.6. By Cauchy's coefficient bound the odd Taylor terms of order at least five contribute at most 5.6 |y|⁵ /(2.5⁵(1−1/2.5²)) when |y|≤1. Therefore

    |Im b(x+iy)| / |y|
      ≤ 1 − 4u₀²/9 + 2u₀ y²/9 + [5.6/(2.5⁵(1−1/2.5²))] y⁴
      ≤ 1 + .1 y⁴.                                                   (3)

The quadratic in u₀ contributes at most y⁴/36. The combined coefficient is below .09605. The case y=0 follows directly.

Conjugating by the exponential weight shifts k by iλn, up to the Fourier sign convention. For a complex vector B=P+iQ with real P,Q, take either square root ω of Σ Bᵢ². Then

    (Im ω)² = (|Σ Bᵢ²|−|P|²+|Q|²)/2 ≤ |Q|².

Apply (3) componentwise to Bᵢ=b(a kᵢ+i aλ nᵢ)/a. The norm of n is one, so |Im ω|≤κ, **without** a factor √3. This computation also covers the multiple folded zero bands.

### 2. Finite-amplitude local interactions cost a bounded constant

Let bⱼ be the seven signed weights (73920,13860,−9240,−2464,2016,264,−231)/625000 for positive displacements j=(1,4,6,9,11,14,16), each accompanied by its reverse, on each axis. M has diagonal 6/8. The y twist permutes the counter in a position-dependent way but each hop is a bijection, with weight ratio exp(±λ jh nᵢ). Thus

    ||M||∞→∞ ≤ m₀ = .75 + 6Σ |bⱼ| = 1.729152,
    ||M||λ→λ ≤ m* = .75 + Σ |bⱼ| [4+2 cosh(j/5)] < 1.826939.

For the second inequality expand Σᵢ cosh(s nᵢ) in even powers and use Σᵢ nᵢ^(2k)≤1 for k≥1. No Fourier diagonalization of the twisted operator is assumed. The difference identity

    F(X)−F(Y) = [u M(X²) + Y M((X+Y)u)]/2

bounds its weighted norm by (m₀/2+m*) A² ||u||λ ≤ L ||u||λ. This is a finite-difference estimate, with no infinitesimal or vacuum approximation. For fixed solutions it also defines an exact time-dependent linear equation for u with known bounded coefficients. For compact initial data the weighted evolution is justified by Picard iteration in the intersection of the weighted and unweighted spaces, both invariant under these bounded finite-range operators at fixed h. The same series gives uniqueness among bounded solutions.

### 3. Duhamel closes at the quadrature sum

The free operators C(t)=cos(t√G) and S(t)=sin(t√G)/√G have weighted norms at most cosh(κt) and sinh(κt)/κ. Indeed |cos(z)|≤cosh(Im z) and S is the integral of C. Both are entire functions of G, so the choice of square root and possible zero denominators cause no singularity. Their conjugated scalar Fourier multipliers give the norms by Plancherel.

Duhamel and the previous Lipschitz bound give an inequality for f(t)=||u(t)||λ with free majorant cosh(κt)D+sinh(κt)B/κ, D=||u(0)||λ and B=||p(0)||λ, and positive convolution kernel L sinh(κt)/κ. The scalar equality solution has initial values D,B and second derivative (κ²+L)f. Iterating the positive Volterra kernel bounds f by that solution, proving (1). Replacing the sine propagator by t exp(κt) at this step would lose part of the speed estimate.

For a phase-space version, |ω|≤8/a follows from |sin((x+iy)/2)|≤cosh(.5) for |y|≤1, in three dimensions. Therefore ||C'(t)||λ≤(8/a)cosh(κt). Differentiating the original Duhamel formula and majorizing the convolution by the derivative of the equality solution gives

    ||p(t)||λ ≤ (8/a) cosh(κt)D + Ω sinh(Ωt)D + cosh(Ωt)B.

The polynomial prefactor reflects possible microscopic oscillations. This does not require bounded derivatives of the background.

## Exponential tails and the transition scale

Set δ=R−t>0. Since Ω≤κ+√L, choosing λ=min(1,(2δ/t)^(1/4))/a gives

    ||1_{n·r≥R} u(t)||₂
       ≤ (||u(0)||₂+t||p(0)||₂)
         exp[ √L t − (4/5)(δ/a) min(1,(2δ/t)^(1/4)) ].                 (4)

At t=0 the support statement is immediate. At fixed δ,t the suppression is exponential in 1/h. At a fixed desired attenuation and positive finite t the near-cone width from (4) is O(a^(4/5) t^(1/5)), up to the amplitude and attenuation constants. No pointwise claim for unbounded delta-function normalization is implicit. Polynomially growing initial norms can cost a logarithm in the width, and do not affect the fixed-δ conclusion.

### Sharp leading coefficient of the free exponential growth rate

The leading coefficient .1 in (3) can be replaced asymptotically by 1/45. Fold x into [−π,π]. An optimizer of |Im b(x+iy)| lies at |x|=O(|y|) for small y, by comparing the first line of (3) to the value at x=0. Write x=s y with s bounded. Then b(z)=z−z⁵/180+O(z⁷) gives

    |Im b| / |y| = 1 + [4−5(s²−1)²] y⁴/180 + O(y⁶).

The maximum occurs to this order at s=±1. Applying the vector contraction gives

    sup_k |Im √G(k+iλn)| / λ
       = 1 + (aλ)⁴ Σ nᵢ⁶ /45 + O((aλ)⁶).

For the matching lower bound take k=λn and expand the complex square root about (1+i)λ. This describes the optimal imaginary-frequency bound of the free gradient, not a lower bound on every nonlinear response.

If η=Σ nᵢ⁶ and δ/t→0, choose aλ=(9δ/(ηt))^(1/4). The negative part of the exponent becomes

    −(4/5)(9/η)^(1/4) δ^(5/4)/(a t^(1/4)) [1+O(√(δ/t))].

For fixed positive t and δ on the transition scale, λ grows and the extra Duhamel exponent is bounded by Lt/(2λ), tending to zero. In R524 units z=δ/[t a⁴ η/180]^(1/5) the leading exponent is −4 z^(5/4)/(5·20^(1/4)). This recovers the directional dependence and decay scale of the quintic front. It does not determine the oscillations, normalization or first threshold crossing.

## Geometry and periodic boxes

For one source site y and one destination x choose n parallel to their physical separation. Equation (2) bounds the internal block of the transfer operator by exp(Ωt−λ|x−y|) for displacement and t times this for velocity input. This uses the linear difference equation with coefficients fixed by the two solutions. In particular there is no convexity restriction on point-to-point estimates. For extended supports one can sum these block bounds, or use (1) directly if the sets are separated by planes. A finite directional net gives a bound outside a ball with an arbitrarily small fixed angular loss.

On a periodic box of physical side lengths Lᵢ, use periods that respect the twisted stencil (multiples of five microscopic sites). Lift the two solutions and the difference coefficients periodically to the cover, then superpose translates of each initial difference using the *linear difference equation*. The sum converges absolutely for finite time by the pointwise bound. Uniqueness gives the torus solution. Replace exp(−λ|x−y|) by

    Σ_{m∈ℤ³} exp(−λ |x−y + (mᵢ Lᵢ)ᵢ|).

This handles the seam without illegally conjugating a periodic field by a nonperiodic weight. For fixed positive side lengths and large λ the sum is bounded by a box-dependent constant times exp(−λ d_torus). To see uniformity choose shortest componentwise offsets and bound the sum after factoring the nearest exponential by its value at any fixed smaller λ₀>0. Its distant terms decay uniformly by the triangle inequality.

## Why no fixed smaller speed can replace one uniformly

The upper bound is sharp in its limiting speed for this class of backgrounds. Take the exact background X=0 and a compactly supported smooth velocity difference ε f with zero displacement difference. The derivative of the orig force at zero vanishes. At fixed grid and finite T, divide a putative uniform bound on finite differences by ε and let ε→0. The resulting bound would apply to the free spatial-gradient wave equation. Here small enough ε can always keep both solutions within the same prescribed A over that interval for fixed h, by continuous dependence at zero. The argument only requires the bound to be uniform in ε.

Choose a smooth three-dimensional f supported in the half-space x₁≤0. Make it a nonnegative bump in the first coordinate just behind the boundary, constant across a wide transverse disk with smooth cutoff. On an interior disk after time t, its free continuum response equals the one-dimensional d'Alembert integral. It is bounded away from zero on some positive-volume region with x₁>v t for any fixed v<1, by placing the bump sufficiently near zero. On compact time intervals the free lattice response to samples of f converges in the volume-weighted norm to this sampled continuum response. Indeed the spatial truncation residual is O(a⁴) on bounded support, and the unweighted sine operator has norm at most t. A bound with fixed limiting speed v<1, diverging λ and bounded prefactor there would force this same norm to vanish. This contradiction shows why one is the optimal uniform limiting speed over the allowed class. It does not require every background or observable to attain it.

## Checks and limits

Run `sh replay.sh` here. The symbolic identities above are derived independently of numerical optimization. The script checks all three scalar derivatives by complex steps, 100,000 random three-dimensional contractions, and the approach to 1/45 and its directional versions. At imaginary argument 1/128 the scalar excess divided by y⁴ is .02222198, versus .02222222 asymptotically.

The auxiliary nonlinear W-axis reduction compares two evolving fields by integrating their exact force difference directly to avoid subtractive loss in the tails. The large finite ring uses a weight centered far from the seam, so its single weighted norm is a numerical illustration only, not the periodic theorem. At h=.05,.025,.0125 with two timesteps each, sampled amplitudes stayed below 1.23; taking A=1.5 gave ratios to (1) below .65 over the recorded .25…1 window. The proof uses a uniform amplitude bound as a hypothesis and does not infer one from sampled values.

The nonzero analytic tails in R515 are consistent with (4). This is an upper estimate for causal influence in the stated law. It does not prove a microscopic maximum signal speed at finite h or a universal measured group velocity. It also does not show that arbitrary initial conditions maintain an h-independent bound A.
