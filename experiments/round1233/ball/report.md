# R1233 · Energy retention in a three-dimensional ball

At radius 24, **50% retention throughout 256 time units is possible for both free clocks. Keeping 80% even at just the two endpoints is impossible. By time 512 every free packet must have dropped below 50% at least once.** These statements include any mixture of the ordinary and central masses of [R1223](../../round1223/combined/report.md). The initial state for the lower bound is prepared specifically for the time span. There is no claim of natural formation or a bound state.

For each mass take q_tt=c²Δq−m²q on all of three-dimensional space, c²=.95, and measure the fraction F(t) of conserved energy inside a stationary ball of radius R=24. Use density |q_t|²+c²|∇q|²+m²|q|². The table rounds the interval results (`proof.log`) outward.

| Mass | Constructed minimum throughout [0,256], lower bound | Average at 0,256, upper bound | Average at 0,256,512, upper bound |
|---|---:|---:|---:|
| Ordinary .415627 | .57209 | .654910 | .496861 |
| Central .359436 | .53215 | .624859 | .465122 |

The upper bounds apply to every finite-energy initial state, including nonradial waves, both temporal frequency signs and arbitrarily high spatial frequencies. With 99% initial localization they imply F(256) ≤ .31982 ordinary or .259718 central. The constructive lower bounds use radial complex positive-frequency fields, corresponding to two real quadratures per clock. The table applies to additive energy in independent modes by weighting each column by the modes' conserved energy fractions. The three-time bound therefore forces even their sum below half at one of those same three observations. Once translation in time is allowed, the same obstruction holds on any interval of length 512.

## Upper bound without an angular cutoff

Adapt the [R1230](../../round1230/bound/report.md) unitary embedding. Choose Hermitian Clifford matrices αᵢ and skew-Hermitian β with αᵢ²=I, β²=−I, all different generators anticommuting. For instance use αᵢ=σ₁⊗σᵢ, β=iσ₃⊗I with Pauli matrices σ. Define H=cα·∇+mβ. Then H is skew-adjoint, H²=c²Δ−m² and the matrix field Ψ=q_t I+H(qI) satisfies Ψ_t=HΨ. The normalized squared Frobenius norm of Ψ equals the physical density pointwise by trace orthogonality. Thus any concentration bound for an arbitrary spinor column applies also to KG energy by summing the columns.

Write P for restriction to the ball and b(t) for an upper bound on ‖P exp(tH)P*‖. For N observation times, stack the operators P exp(tᵢH)/√N. Their output Gram matrix has diagonal I/N and off-diagonal blocks P exp((tᵢ−tⱼ)H)P*/N. Bounding the quadratic form by component norms reduces the problem to the largest eigenvalue of a scalar matrix with diagonal 1/N and off-diagonal b(|tᵢ−tⱼ|)/N. For two endpoints and then three equally spaced times spanning T, the respective bounds are

    (1+b(T))/2
    (1+b(T)/2+√((b(T)/2)²+2 b(T/2)²))/3.

To bound the kernel, set d=|x−y|/c, j=√(t²−d²), z=mj. The 3D KG sine kernel within the cone is −m J₁(z)/(4πc³j). This follows by applying −(2πr)⁻¹∂ᵣ to the one-dimensional sine kernel J₀(z)/(2c), with r=|x−y|. The dimension recurrence follows directly by angular integration of the Fourier inverse. All time differences used exceed 2R/c, so every pair of ball points is strictly inside and the characteristic surface terms vanish. Apply ∂t+H to the sine kernel. For n=(x−y)/|x−y| the interior matrix kernel is

    m²/(4πc³j) [ J₂(z) (t I − d α·n)/j − β J₁(z) ].

The scalar and β terms together have operator norm √((tJ₂/j)²+J₁²) before the common factor. Adding the gradient term bounds the bracket by (t+d)√(J₁²+J₂²)/j.

Here is a uniform Bessel estimate. Set u=√z J₁(z), p=1−3/(4z²). Then u″=−pu. Hence (u′²+p u²)′=p′u²≥0 and its limit at infinity is 2/π by the leading Bessel asymptotic. For p>0 this implies u′²+u²≤2/(πp). Using √z J₂=3u/(2z)−u′ gives

    √(J₁²+J₂²) ≤ B(z) = √(2/(πzp)) (1+3/(2z)).

Take j₀=√(t²−(2R/c)²) in the decreasing factors. For fixed x in the ball and uniform y, the mean d is at most √(8/5) R/c by Cauchy–Schwarz and E|y|²=3R²/5. The same holds for columns. Integrating the matrix norm and using Schur's test gives

    b(t) = m²R³ B(mj₀) (t+√(8/5) R/c) / (3c³ j₀²).

This decays as t⁻³ᐟ². The weaker t⁻¹ᐟ² decay in one dimension helps explain the different time spans. The estimate requires a fixed ball and continuum dispersion. A window moving near the characteristic speed can retain a short-wavelength beam. A lattice can have slow high-frequency modes. Neither situation is controlled here.

## Positive-frequency witnesses throughout 256 units

At midpoint time 128 specify the real radial spectral coefficient f(k) in energy norm with k=|wave vector|, ω=√(m²+c²k²). Specifically the scalar field is the radial inverse Fourier transform of f(k)/(√2 k ω) with temporal factor exp(−iω(t−128)), using the unitary Fourier convention. Constants from angular integration cancel in ratios. The denominator is ∫ f² dk and the numerator is the integral from 0 to R of squared Euclidean norm of

    ∫ f(k) exp(−iω(t−128)) [sin(kr), (m/ω)sin(kr),
       (c/ω)(k cos(kr)−sin(kr)/r)] dk / √π.

This includes the physical radial gradient. Using a one-dimensional odd field and forgetting the derivative of 1/r would change the boundary contribution.

Take f=0 outside [0,.2], and within that band choose f=(1+x)Σ Cⱼ Tⱼ(x)/10000 for x=10k−1, using Chebyshev polynomials. The two coefficient lists in ordinary and central order are

    −21626, 28535, 7817, −10724, −5534, 2743, 1843
    −21372, 27205, 7463, −12539, −5573, 4206, 2309.

[Design](design.py) minimized the largest eigenvalue of a weighted sum of sampled retention operators over the weights. [Polynomial fitting](choose.py) turned the selected vectors into the explicit rounded trials above. No optimality of the search is assumed. The [certificate](proof.py) checks these coefficients directly.

Use 48 Gauss–Legendre nodes in k and 22 in r with 300-bit Arb arithmetic. The denominator is polynomial and integrates exactly apart from enclosed arithmetic rounding. In the numerator apply quadrature to each of k,k′,r separately. For a Bernstein ellipse of log radius η and bound M on the integrand scaled by the volume of the domain, the error per axis is ≤4M exp(−2nη)/(1−exp(−η)), from truncating the Chebyshev series and using exactness through degree 2n−1. The other axes remain real at each step. [proof.py](proof.py) uses η=.9 in k and 1.5 in r. Its bounds follow from |Tⱼ|≤exp(jη), |Im ω|≤c|Im k|, |ω|²≥m²−c²(Im k)² and |j₀(kr)|, |j₁(kr)|≤exp(|Im kr|) for the spherical Bessel functions by their angular integrals. In particular k cos(kr)−sin(kr)/r=−k²r j₁(kr). Combined quadrature error in the fraction is below 5×10⁻²⁰.

Since the coefficients are real, retention is even around midpoint. Check every two time units from midpoint through 256. On the positive branch the spectral bandwidth is Δω=√(m²+.04c²)−m. Subtract the center frequency from the generator. Its norm is then Δω/2 and the twice differentiated expectation of the compressed ball projection has magnitude at most Δω² by the double commutator inequality. Piecewise linear interpolation loses at most Δω²/2 on each gap. That loss is below .001224. This closes the continuous-time claim. A separate finer evaluation (`estimate.log`) using spherical Bessel functions reproduces both sampled minima to 12 decimals.

## Limits and replay

The radius and time are in the units of the compensated model. The result concerns the weak free equations in three dimensions. It gives neither a no-binding theorem for nonlinear matter nor a prediction of clock accuracy for the engineered packets. It establishes an energy threshold test for distinguishing long-lived retention from finite-time focusing.

Run `sh replay.sh` here with the repository NumPy/SciPy environment and cached Python 3.13 with python-flint 0.9.0. [Frozen scope](protocol.md), [interval proof](proof.py), results (`proof.log`) and [independent check](estimate.py) are included. Only the interval proof is needed for the certified claims.
