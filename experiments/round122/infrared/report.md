# A vanishing neutral mass removes the finite-volume obstruction

One additional quadratic term suffices to admit bounded nonzero charge in a growing sequence of finite worlds. It also preserves a growing interval of inverse-square attraction in the weak, static exchange problem. The coefficient depends explicitly on the box size. The examples of indefinitely bounded charge are extended waves. Localized binding, stability under perturbations and an origin for the regulator remain open.

## Which parameter is being changed?

Use the [R119 affine equations](../../round119/affinestability/report.md) with ε=1, γ=.001, h=.2, critical tune, positive spatial Laplacian L and C=12(1+κ₀). The unit and fifth-step weights are K=κ₀ and H=1. P averages over five counters, T=I−L/C, S=TPd and w=(I−P)d for deviation d. Add

    ΔV=½ μ² Σᵢ Sᵢ²,        Δacceleration=−μ²T²Pd,
    D=K+25H=25.208908942,  μ=c√D/N

on periodic N³ boxes with N a multiple of ten. Since T kills the alternating carrier this term can also act directly on the full field. The free charged transfer is unchanged. The linear neutral stiffness at spatial eigenvalue λ becomes λ+μ²(1−λ/C)². It increases from μ² to C whenever μ²<C/2, true for every regulated test here. Thus the high end retains the previous stability margin. The proof assumes exact critical tuning. A fixed error in the vacuum pole eventually competes with any vanishing regulator.

Write mₙ=⟨dₙ⟩ for the spatial mean, gₙ>0 for the four-periodic vacuum solution normalized to mean one, and aₙ for the affine force slope, so δ²gₙ=h²aₙgₙ. In the previous model the mean obeyed a one-sided drift law. Now

    Wₙ=gₙmₙ₊₁−gₙ₊₁mₙ,
    Wₙ−Wₙ₋₁=h²gₙ[Jₙ/N³−μ²mₙ],
    Jₙ=N³γ⟨b′(Sₙ)M(wₙ+Sₙ)⟩ ≥ 0.

Here b(s)=s/√(1+s²), and Mᵢ is half the sum of the weighted squared incident differences. The restoring term permits exact source balance.

## A necessary scaling choice

For a constant projected drive Jₙ=Jgₙ the exact periodic mean is Jgₙ/(μ²N³). For μ proportional to N^(−α), the mean of a fixed total source tends to zero precisely for α<3/2. To retain an expanding unscreened range one needs α>0, since the screening length is √D/μ. The choice α=1 gives range proportional to box size and mean O(1/N). A fixed positive source density instead produces a mean growing as N² under this choice. No finite-density cure follows.

A finite-time result holds for arbitrary time dependence of a bounded total source |Jₙ|≤J*. For zero initial mean the impulse response is bounded by a constant times min(t+1,1/μ) at lag t. Indeed the determinant-one homogeneous four-tick transfer has trace 2cos θ with θ proportional to μ near zero. Its kth power is a linear combination of I and the transfer itself with coefficients bounded by min(k+1,1/|sin θ|), by the sine recurrence. Partial cycles are uniformly bounded. Hence

    |mₙ| ≤ const J* min(n²,n/μ)/N³    for n≥1.

In particular the mean is O(1/N) over O(N) ticks. This bound requires a uniform bound on total source activity. It does not follow solely from the affine guard. A sustained resonant drive can defeat long-time control. The forced recurrence (`uniform.txt`) compares Jₙ=gₙ and gₙ(1+cos(θn/4)). Starting from zero, the first peaks near twice its static value. The second reaches about 14.4, 77.2 and 313 times that value after 5, 25 and 100 periods. These are imposed histories.

## The force and the absolute potential

A weak static source conjugate to S with the profile g excites the exact separated response g times a spatial amplitude. A matched receiver gives the following spatial Green function after division by the common temporal overlap. For qⱼ=2πkⱼ/N,

    λ(q)=4Σⱼ [K sin²(qⱼ/2)+H sin²(5qⱼ/2)],
    t(q)=1−λ(q)/C,
    G(r)=N⁻³ Σ_q cos(q·r) |F(q)|² t(q)² / [λ(q)+μ² t(q)²].

F is one for a point, or the Fourier transform of the convolution of two normalized 5³ blocks. Both source and receiver use this profile. Weak exchange gives a negative cross-energy −J₁J₂G for like signed sources. The force magnitude along the x axis is the centered difference [G(r−1)−G(r+1)]/2 times J₁J₂. This calculation tests the static kernel. It does not evolve two self-bound bodies.

At small q, λ=D|q|²+O(|q|⁴). The leading continuum periodic kernel is a sum over images of exp(−c|r+Nj|/N)/(4πD|r+Nj|). For 1≪r≪N, its expansion is

    4πD G_cont(r) = 1/r + [Σ_{j≠0} exp(−c|j|)/|j|−c]/N + O(r/N²).

The constant term affects clocks sensitive to absolute potential. Its derivative vanishes. Setting it to zero gives a unique positive c since the bracket is strictly decreasing from +∞ to −∞. Truncating at max |jᵢ| of 8,16,24 gives 1.9457667100, 1.94576685434 and 1.94576685434. This choice followed the first c=1 test, and was [specified](cancel.md) before running the corrected lattice sums.

**Control of lattice corrections.** Subtract a smooth cutoff near q=0 times 1/[D(|q|²+c²/N²)] from the even lattice multiplier. The residual has derivatives of order j bounded by const (|q|+1/N)^(−j) for fixed c>0. This follows by differentiating the quotient after using t=1+O(|q|²), |F|²=1+O(|q|²), and the fourth-order remainder in λ. Away from the origin the lattice denominator has a uniform lower bound because K>0. Multiplication by sin q₁ for the centered difference improves the exponent by one. Four integrations by parts along a largest component of the image displacement R therefore bound the residual potential coefficient by O(N/|R|⁴) and the force coefficient by O(log N/|R|⁴). Both bounds are summable over images. Removing the continuum cutoff contributes O(|R|⁻⁴) away from the source by the same integrations applied to the high-frequency tail. Thus uniformly on r between 2√N and 4√N the relative potential error from the lattice vanishes at least as O(N^(−1/2)) and the force error as O(log N/N). The continuum force itself has relative correction O((r/N)²), by symmetry of the image pairs and differentiation of the screened central term. These estimates concern the large-N limit at fixed positive K. The constants can be large for a point source.

Exact lattice sums (`summary.txt`) covered every integer r in that interval. With compact profiles and c=1, worst relative force errors at N=160,320,640,1280 were 17.74%, 6.25%, 2.43%, 1.00%. At N=1280 the worst potential error still reached 108.1%. With the predicted c=1.94576685434, the force errors were 22.55%, 9.89%, 4.72%, 2.31% and potential errors 20.22%, 9.75%, 4.84%, 2.41%. The last interval is r=72 through 143. Point sources still gave a worst 9.17% force error there. With μ fixed at √D/32 the compact force error grew to 93.67%. With μ=√D/N² it fell to .51% while the unit-source zero mode reached 50.78. A good gradient alone can conceal an unusable background. The massless comparison omits the zero mode explicitly.

## Direct unforced compact charge test

Full evolution (`full.txt`) changes the R119 integrator only by the new acceleration and cubic box size. It starts with opposite .4 displacements on two counters at one site at equal consecutive slices. On N=10 the massless run leaves |d|≤1 at tick 13817. Both μ=√D/N and μ=√D/N² stay inside for 30000 ticks, with respective maximum absolute means 2.09×10⁻⁶ and 2.07×10⁻⁴. On N=20 the massless run stays inside through the cap but reaches mean .560. The same regulated runs peak at 1.02×10⁻⁶ and 4.06×10⁻⁴. The latter mean grows when the box doubles.

Corrected c (`full_corrected.txt`) lowers the N=10 and N=20 maximum means to 5.38×10⁻⁷ and 2.70×10⁻⁷. The largest absolute deviations are .328 and .353 after launch. A .25g initial lift on N=10 remains inside under all three regulators through the cap. Its unregulated control exits at 12346. Wronskian balance errors across all runs are below 7×10⁻¹⁴. These small simulations do not demonstrate binding.

## Exact existence of extended charged waves

Consider the invariant sector independent of y and axial position, with x periodic modulo five. A shift in y acts by z↦z+x on the counter. Write

    dₙ(x,z)=mₙ(x)+A Re[qₙ(x) exp(2πiz/5)],
    mₙ₊₄=mₙ,       qₙ₊₄=exp(iθ)qₙ.

The charge equation is linear for a given m. In the neutral equation the counter average kills the cross term and twice the counter frequency. In particular the projected density is

    M(S)+A² [½ Re(q* L₁q)−¼ L₀|q|²],

where L₀ is the neutral five-column Laplacian and L₁ adds 2K(1−cos(2πx/5)) on the diagonal. This expression repeats after four ticks. The ansatz thus solves the full nonlinear recurrence if its finite equations hold.

For a uniform large-box construction put s=1/N, A=15s^(3/2), μ²=c²Ds², and write m=s b₀g+s³u with u orthogonal to the spatially constant g on the four-tick cell. Divide the neutral equation by s³. All terms extend smoothly to s=0 since the differences of S are O(s³), the charged quadratic source is O(s³), and the homogeneous g lies in the vacuum kernel. Divide the charged equation by A. At s=0 it is the free Hermitian temporal Bloch problem at the lowest charged spatial eigenvalue λ₀=.21591825714. The spatial ground state is simple by positivity of the nearest-neighbor hopping. Its phase θ₀ is strictly between zero and π. No other spatial eigenvalue has the same phase because the four-tick trace decreases strictly throughout this band. The phase root is simple since the characteristic determinant is proportional to tr₄(λ₀)−2cos θ.

To see invertibility, fix q₀(0)=1 complex, omit the imaginary equation at that site and retain θ as an unknown. Hermiticity makes the omitted equation redundant. Projecting the differential on q fixes δθ by the nonzero phase derivative. The remaining equation fixes δq up to a complex multiple removed by normalization. The neutral differential in (b₀,u) sends the scalar to c²Dg and acts on u by the periodic vacuum operator on the orthogonal complement. That operator is nonsingular since the temporal gap exceeds C. The limiting Jacobian is block triangular. The implicit-function theorem supplies exact solutions for all sufficiently small positive s, with an affine deviation tending uniformly to zero. Their spatially and temporally averaged mean has leading coefficient

    lim N⟨m⟩ = γ 15² λ₀ ⟨g |q_vac|²⟩ / (2 c² D ⟨g²⟩) = 7.679796599×10⁻⁵.

Nonlinear solves (`rotating.txt`) at N=10,20,40,80,160, c=1.94576685434 gave full residuals below 1.25×10⁻¹⁵ and maximum tube bound .477. N times the mean ran from 7.67979707×10⁻⁵ to 7.67979660×10⁻⁵. These floating-point roots are checks of the continuation, not certified existence radii at small N. The result is a family of bounded extended solutions at fixed total squared amplitude scale. It does not imply stability, a three-dimensional particle, or a universal law of gravity.

## Reproduction

Run `sh replay.sh` in this directory with Python 3 and a C++17 compiler. The [protocol](protocol.md), [offset follow-up](cancel.md) and [wave follow-up](rotating.md) distinguish initial forecasts from later tests. [full.py](full.py) reads the existing R119 source without modifying it. Hash comparisons check local replay and may depend on floating-point implementation.
