# From the checker update to the limiting response

## Units, derivative and forcing convention

Use D ordinary dimensions, a five-state counter and the X,Y twist of the current scalar model. Let n be the refinement, h=.2/n both the spatial spacing and tick duration, N=5nL the even number of sites per direction, K=.20890894205034952 and A=1+K. The source is applied equally to each counter slot. A spatial point source with unit integral has density h^(−D) at one site. The observable uses the counter average of squared displacement, so no factor five is needed for a neutral launch.

At zero amplitude all nonlinear terms in the [R297 update](../../round297/smooth/smooth.cpp) have zero derivative. The neutral subspace removes the twist. Multiplying both spatial couplings by 3/D leaves the upper spectral edge unchanged. For dimensionless site momentum θᵢ=2πjᵢ/N the positive stiffness eigenvalue is

    λₙ(θ)=(12/D) Σᵢ [K sin²(θᵢ/2) + (An²−K) sin²(5θᵢ/2)].

Force is inserted inside the same kick as negative stiffness, before multiplication by g². Set b=1+.04[.2 log(84.79318771573914)−.8], g=(1,b,b,1) repeated. Each Fourier coefficient evolves by

    P ← P + h gⱼ²(f−λu)
    u ← u + h P/(gⱼ gⱼ₊₁).

Here the Fourier transform includes hᴰ in its forward sum. The point pulse therefore has coefficient f=1 in every mode. Its spatial integral is per unit source amplitude. With the derivative taken first, this scaling does not imply that an actual finite force of fixed integral stays perturbatively weak as h→0.

## Exact residual power

Use state (u,hP) at the start of each four-tick period, and write M for the free four-tick matrix. It has determinant one. With x=h²λ, U=1+b−x, V=1+1/b−x, let

    q=1−cos φ=x(b+1/b−x)(UV+U+V)/2
    cos φ=tr M/2,   β=(M₁₁−cos φ)/sin φ,   B=1+β².

These identities follow by multiplying the four kick and drift matrices, or using [the prior transfer calculation](../../round213/response/methods.md). Over 0≤x≤.48A the trace half decreases from 1 to approximately −.999903, since its derivative is (U+V)(2−UV)<0. For x>0 the mode is elliptic. At x=0, β tends to zero because the numerator is O(x) and sin φ is of order √x. Thus B is bounded uniformly across the tested resolutions and dimensions. This also shows why the checker edge cannot create an additional singular band here.

When f=1 and λ>0 the equilibrium is exactly (1/λ,0), so a rectangular pulse of m=n periods leaves (I−Mᵐ)(1/λ,0) at release. Let z=exp(iφ). The displacement ℓ periods after release is

    uℓ = Re[(1−iβ)(1−zᵐ) z^ℓ]/λ.

Averaging the square over ℓ eliminates the oscillatory term since z²≠1. Parseval gives the total integrated squared norm after subtracting the uniform mode,

    Sₙ,ᴸ = L^(−D) Σ_{λ>0} B(1−cos(mφ))/λ².

The free observation is stroboscopic at one prescribed checker phase. The torus mean is not projected out while evolving. Its momentum at release is T(1+b²)/(2 Lᴰ), with T=4hm=.8. Its drift speed at the observed phase is η T/Lᴰ, η=[(1+1/b)/2]²(1+b²)/2. Consequently the raw uncentered infinite-time mean square of a finite torus diverges.

For a periodwise envelope fⱼ replace 1−zᵐ in the amplitude by (1−z)Σⱼ fⱼ z^(m−1−j). The power multiplier before B/λ² is half its squared modulus. With H=m/2, v=1−cos(Hφ), the tested factors are

    rectangle                 2v(2−v)
    opposite half pulses       2v²
    equal-area triangle        4v²/(H² q)
    one period at strength m   m² q.

The triangle is the convolution of two H-period boxes times 2/H. It has m−1 nonzero periods followed by one zero period. Smoothing in space multiplies the power by exp[−.2² Σᵢ 4sin²(θᵢ/2)/h²]. The graph-gradient test weights each power by λ. No claim of conserved energy at a given tick is needed for that diagnostic.

## Simultaneous large-box and fine-grid limit

Center each θᵢ at its nearest 2πaᵢ/5, aᵢ∈{−2,−1,0,1,2}. Write θᵢ=2πaᵢ/5+h pᵢ with |pᵢ|≤πn and assign ties once. Then p has spacing 2π/L. Define C_D=3A/D. For fixed p,

    λₙ → Λₐ(p)=C_D |p|² + (12K/D) Σᵢ sin²(πaᵢ/5),
    φ²=16ηx+O(x²),     mφ → T√(ηΛₐ).

The limiting integral is

    S = Σₐ ∫ [1−cos(T√(ηΛₐ(p)))] / Λₐ(p)² · dᴰp/(2π)ᴰ.

Only a=0 is massless. The numerator behaves as η T²Λ/2 at small Λ. At high momentum, 1−cos is bounded and its average over repeated radial oscillations is nonzero. For divergence, restrict to disjoint intervals on which the cosine is nonpositive. Their widths and spacing approach finite positive constants. Thus the integral diverges at zero for D≤2 and at infinity for D≥4.

For convergence in D=3, use sin y ≥ 2|y|/π in magnitude for |y|≤π/2. The fifth link gives a uniform lower bound by a constant times |p|². On a nonzero branch the short link also gives a fixed gap, because one |θᵢ|≥π/5. Since φ²/x is bounded and m²h² is fixed, the lattice integrand is bounded by a constant times min(λ⁻¹,λ⁻²). Counting momentum shells of grid points bounds the total low-momentum mass in |p|<δ by O(δ) after the zero mode is omitted. The tail |p|>R is O(1/R), uniformly as L,n grow. On every compact annulus the ordinary Riemann sums converge. Conversely a divergent limiting integral supplies arbitrarily large positive mass on some compact annulus. This annulus alone proves divergence of the joint limit. No assumption of a special ratio L/n enters the criterion.

The bipolar envelope cancels the small-Λ singularity. The triangle supplies an additional inverse power of Λ at large Λ in the squared response, allowing D=4 and 5. A fixed-width spatial smoothing suppresses the ultraviolet modes exponentially. The one-period impulse has power proportional to 1/Λ at large continuum Λ. The gradient-weighted rectangular response has this same scaling up to oscillation. Both fail ultraviolet integrability in D≥2.

## Coefficients and numerical checks

At fixed n the massless stiffness near zero is C_D(n)|p|² with C_D(n)=(3/D)[A−24K/(25n²)]. The predicted two-dimensional increment per doubling of L is ηT² log(2)/(4π C₂(n)). In four dimensions the continuum integral with large radial cutoff R has a log R term with coefficient 5⁴/(8π² C₄²). Its per-doubling value 6.674305 is compared with refinement at finite L as a reference. This comparison is not an exact formula for finite-size increments.

In D=3 write Λ=A(p²+μ²). Each radial contribution is

    [1/(2π²A²)] ∫₀^∞ p²[1−cos(ω√(p²+μ²))]/(p²+μ²)² dp,
    ω=T√(ηA).

The μ=0 integral before normalization is πω/2, obtained by one integration by parts and the zero-damping limit of ∫e^(−ap) sin(ωp)/p dp=arctan(ω/a). [continuum.py](continuum.py) groups equal nonzero masses, uses Simpson meshes .04 and .02 through P=5000, and adds the exact nonoscillatory tail. Changing variable to u=√(p²+μ²) leaves a cosine times a decreasing weight √(u²−μ²)/u³ in the tail. Integration by parts bounds the omitted oscillatory tail by 2/[ω(P²+μ²)] per band before normalization. The summed bound is 3.91×10⁻⁷. The two meshes agreed numerically. This tail bound does not certify quadrature roundoff or the finite-mesh error.

[lattice.cpp](lattice.cpp) sorts absolute Fourier indices and restores the exact permutation and sign multiplicities, checking that the count equals Nᴰ. The results use compensated sums and a doubling recurrence for 1−cos(mφ). [test.cpp](test.cpp) separately steps 168 driven modes and reconstructs the free orbit mean from two samples and the independently stepped trace. The maximum relative difference was 3.28×10⁻¹⁰. Direct real-space updates on 20² and 20³ grids for 66 periods agreed with the full finite-time Fourier norm to relative error below 10⁻¹³, including the uniform mode.

## Controls that change the assumptions

The charged check uses only the first harmonic of a five-counter source, normalized to unit mean squared counter amplitude. The X,Y commutator produces phase exp(2πi/5). The unitary commutator bound of [R219](../../round219/localorder/methods.md) implies λ≥(3/D) K sin²(π/5)/2 for that harmonic. The fifth shifts commute and are unchanged. Hence the infrared singularity is absent, while the ultraviolet bound is the same. [charged.py](charged.py) computes the D=2 magnetic bands with [the five-component solver](../../round117/species/eig.py). At n=2 the minimum stiffness was .323877. The charged control does not test nonlinear production of a neutral field at finite amplitude.

[transient.cpp](transient.cpp) retains the uniform mode and uses the exact complex uℓ expression above before squaring. It averages the free samples ℓ=j,…,2j−1 by geometric-series doubling. At n=2 each period lasts .4. The greatest propagation speed of the stencil is five in measured units, so L>10[.8+.4(2j−1)] prevents overlap with any image. The uniform mode is stepped separately. At D=2 a finite observation time cuts off the low-momentum logarithm near |p| of order inverse time. For example the leading time-dependent integrand in a radial shell is proportional to sin²(c|p|t) dp/|p|. The constant part of sin² gives the same logarithmic coefficient while its oscillatory remainder stays bounded. The finite no-return windows are empirical checks, not an exchange of the fixed-torus and infinite-time limits.

## Files

[Protocol](protocol.md), [extra controls](followup.md), [transient test](transient.md), summary (`summary.txt`) and checks (`test.txt`) record the design and outcomes. lattice.txt (`lattice.txt`) and extra.txt (`extra.txt`) columns are D,n,L,N, rectangular S, bipolar S, triangle S, impulse S, gradient norm squared and spatially smoothed S. charged.txt (`charged.txt`) columns are L,minimum λ,S. transient.txt (`transient.txt`) columns are D,L,j,raw window average. Run `./replay.sh` with C++17, Python 3 and LAPACK. Local hashes verify protocol contents, without an independent registration time.
