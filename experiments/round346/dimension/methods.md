# R346. Derivation and reproducibility

## Graph and observer

The group has generators X,Y and D−2 further commuting shifts. A unit X,Y rectangle advances the central counter modulo five. All active periods are multiples of ten. One drive writes equally to all counter labels at one vertex of the spatial quotient, and the readout averages those same labels. The resulting neutral operator is the commuting-sector restriction of the [R344 law](../../round344/dimension/methods.md). There is no embedding in the measurement. Fourier labels are used to calculate and interpret the answer.

For per-axis multiplier α, define Y=αΣ y(pᵢ,n) with the same one-axis y as R344. Use P=P₀.₀₀₀₀₄ from that report, Z=z(P(Y)) and θ=acos Z. Primary α=3/D keeps the bandwidth stable. The D=2 control and D=3 law also use α=1. For the finite periods Nᵢ the measure μ is uniform on all choices of pᵢ=2πjᵢ/Nᵢ, pushed forward to θ. It is precisely the normalized spectral measure at the launch vertex. The sums include the constant mode.

At fixed finite refinement n the only zero of θ is p=0. Every other direction on the torus separated from p=0 has a positive lower frequency bound. At that zero the first six matching moments eliminate the low-order one-step contribution, so Y=25αB |p|²+O(|p|⁴) and

    θ = c |p| + O(|p|³),       c²=2m(m−2)αB.

In unbounded volume this implies

    dμ/dθ ∼ A_D θ^(D−1),       A_D = area(S^(D−1))/(2πc)^D.

For anisotropic positive acoustic matrix H defined by θ²∼pᵀHp, replace cᴰ by √det H. With one compact axis of length C, only its zero momentum survives at low frequency. Replace D by D−1 in the density and divide it by C, retaining the original speed. The order of limits is spatial volume first in the extended directions, then long pulses at fixed n. At fixed finite volume the uniform mode eventually dominates. Taking n→∞ at fixed M can also bring additional low-frequency modes into the passband.

## Work and the causal return

Let δ be the unit spatial point. The driven four-tick recurrence from rest is

    q_{j+1}−2Z q_j+q_{j−1}=δ F_j.

Here Z also denotes its self-adjoint real-space operator. In the absence of forcing the nonnegative quadratic form

    E_j = (||q_j||²+||q_{j−1}||²−2⟨q_j,Z q_{j−1}⟩)/2

is constant. The increment E_{j+1}−E_j is exactly F_j times (q_{j+1}(0)−q_{j−1}(0))/2. The causal impulse response is sin(lθ)/sin θ for lag l≥1, taking the value l at θ=0. Substituting the superposed responses in the work sum gives the exact after-pulse expression

    W = Σ F_j [q_{j+1}(0)−q_{j−1}(0)]/2 = ∫ |F̂(θ)|² dμ(θ)/2.

No sink is added. This is energy deposited in the free field, which can return on a finite graph. The static and low-rate susceptibilities follow by applying the same causal kernel to a source proportional to exp(sj) extending into the past for s>0,

    χ(s) = ∫ dμ(θ) / [2(cosh s−cos θ)].

The static integral diverges for D≤2. For D>2 use the difference of resolvents. Away from zero the correction is O(s²), and the leading low-frequency difference is obtained by integrating A_D s² θ^(D−3)/(θ²+s²). In D=3 it is A₃ πs/2=s/(4πc³). In D=4 it is O(s² log(1/s)) and for D>4 it is O(s²). This independently derives the linear-in-rate term. For a stable coordinate coupled through a potential term −Fq(0), the backreaction proportional to −dF/dt would therefore have a finite nonzero coefficient only in D=3 within this class. The coordinate and the requirement of that damping law are additional assumptions.

## Long-pulse limits

For J uniform pulses each supported on 0,…,M−1 and summing to one, convolve all J to form F. Then

    S_M(θ)=|F̂(θ)|²=[sin(Mθ/2)/(M sin(θ/2))]^(2J).

Write I_d=∫₀^∞ u^(d−1) sinc(u/2)^(2J) du with sinc(x)=sin(x)/x. Rescaling u=Mθ in the gapless sector gives 2W∼A_D I_D/Mᴰ. The integrable domination follows from |S_M|≤min(1,(π/u)^(2J)) and 2J>D. The separated modes contribute O(M^(−2J)). The squared pulse differences, including both endpoints, have sum ∫₀^π 4sin²(θ/2)S_M(θ)dθ/π ∼ I₃/(πM³). Hence

    η=W/Σ(ΔF)² ∼ π A_D I_D M^(3−D)/(2 I₃).

At D=3 the ratio of integrals cancels. The same cancellation holds for any family of scaled temporal envelopes with the analogous convergent integrals and negligible high-frequency leakage. In spectral terms a measure with density proportional to θ² is what this detects. With dispersion θ∝|p|^z and squared coupling proportional to |p|^(2l), the effective exponent D becomes (D+2l)/z. A dipole δ₀−δ₁ multiplies the power by 4sin²(p₁/2) and adds two to the exponent for z=1. The code averages equivalent extended axes for this control.

The normalized delayed response is

    R = Σ_j F_j q_{j+L}(0)/(2MW),      L=(J+2)M
      = ∫ S_M sin(Lθ)/(M sin θ) dμ / ∫ S_M dμ.

No source support overlaps the readout. Its continuum limit is the integral of u^(D−2) sinc(u/2)^(2J) sin((J+2)u) divided by I_D. For odd D≥3 tested here, extend the integrand using odd powers of u and the sine. The result is proportional to a derivative of the inverse Fourier transform of sinc^(2J), a convolution of 2J unit boxes supported on [−J,J]. That derivative vanishes at J+2. For even dimensions the integral need not vanish. This is a filtered asymptotic statement, with no claim of an exactly sharp finite-lattice wavefront.

## Physical-tick control

The recurrence above supplies a convenient exact work observable. To check that it represents the underlying slow response, drive the actual tick recurrence

    x_{t+1}=(G_{t mod 4}−.04 P(Y))x_t−x_{t−1}+δ F_j 1_{t=4j}.

Use G=(1+e,1+1/e,1+1/e,1+e) with e the alternating coefficient in R344. Put X=1+e−.04 P, H=1+1/e−.04 P. At the strobe times t=4j the impulse transmission gain is g=XH²−X−H, the negative upper-right entry of the four-tick matrix. It follows by multiplying the final three tick transfers on (1,0). Thus the strobe response above is multiplied mode by mode by g. It is positive throughout the tested band and tends to g₀=g(0) near the acoustic zero. Divide local work by g₀ to calibrate the source.

For the [R250 free energy](../../round250/stress/core.py), a unit first-tick impulse is equivalent to changing the prior displacement by −1 just before transfer. Substitution into the invariant gives g θ/(8 h² sin θ), where h is its tick normalization. The mixed terms of two impulses at separation j carry cos(jθ) because the transfer preserves that invariant and has trace 2cos θ. Consequently the final free energy multiplied by 4h²/g₀ is ∫S_M(g/g₀)(θ/sin θ)dμ/2. This has the same leading limit as W. The zero mode uses θ/sin θ=1. The work and energy calibrations depend on the transfer and do not convert the numerical coefficients to SI units.

## Numerical checks

Run `sh replay.sh` with C++17, Python 3 and shasum. The code reads the coefficients and matching weights from the sibling R344 study for the independent Python check. The C++ code defines its own weights. The 20×20 check in check.py operates directly on the real-space neutral stencil using both a group of four ticks and the separate physical-tick recurrence. It compares work and delayed readout against unpruned spectral sums. The largest absolute discrepancy was 1.13×10⁻¹³. The continuum radial integrals use midpoint quadrature out to u=32 at steps .001 and .0005. Beyond 32 the work integral tail is bounded by 2^(2J)32^(D−2J)/(2J−D). The two-dimensional delayed ratio changed by 8.81×10⁻⁷ on step halving. These integration estimates are separate from finite-graph errors.

The C++ calculation counts equal coordinate spectra by permutation and reflection. It enumerates all modes with r=M sin(θ/2)≤5, also including some modes beyond the cutoff. To bound omitted work, divide r≥5 into bins [a,1.2a]. In each bin S_M≤a^(−2J). For the bin's upper r convert to an upper bound on Y by bisection on the increasing branch. If the endpoint or turning value is below the requested threshold, use the full graph bound instead. The function level in run.cpp uses Y=17 before the turn at 17.69, which is conservative. Each nonnegative individual axis contribution must be below this bound. Multiply the individual axis fractions and sum the weighted bounds across bins. The resulting omitted weight divided by the retained mass was at most 2.20×10⁻¹¹. The delayed numerator is bounded using |sin(Lθ)/sin θ|≤L, so its normalized truncation effect is at most twice (J+2) times that relative bound. These estimates concern truncation in exact arithmetic, excluding floating-point summation. The dipole integrand admits an extra absolute factor of four. For the physical-tick control g/g₀≤1 and θ/sin θ<14 in the sampled stability range.

Data columns give D, n, M, J, extended-axis period N, compact period C (1 denotes no compact axis), α, 2W, R, twice dipole work, omitted mass bound, calibrated twice first-tick work, first-tick normalized delay and calibrated twice free energy. Logs in results.txt compare work at M=128 and 256. Periods 40M and 60M are retained because their late responses were contaminated by wrapping. The [follow-up](extension.md) records the change to 160M and 200M. Changing the period is an empirical check. The continuum predictions were derived independently of these periods.
