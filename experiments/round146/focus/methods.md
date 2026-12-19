# Free 3D spectral test

The exact linear R129 evolution uses the [R144 five-band reduction](../../round144/dimension/methods.md). We retain a cube of spatial harmonics −M,…,M in a torus of period L. Both positions and momenta are band-limited at launch. The spatial sampling step is .025, the projected tile spacing .125 in the transverse directions. M in these tests stays far below tile Nyquist. No unresolved part of an infinite-band launch is assumed in the final tests. Varying M changes the prepared state.

For wave number k define m=.537315… using [common.hpp](common.hpp), E=√(m²+c²k²) and v=c²k/E. Multiply the axial launch by

    exp[i T p (v − c² k/√(μ²+c²k²))].

This fixes the phase derivative at central wave number k to Tv, so the nominal ray begins at −Tv and arrives at zero. In the R141 comparison we translate the emission to −Tv as well, preserving its original axial chirp and shape. The difference from the original −30v/c is a translation of the intended focus.

## Exploration and controls

screen.txt (`screen.txt`) covers the original launch with transverse Gaussians and quadratic phase, the proposed spectral phase with exact lowest-band polarization, and an ideal full-dispersion phase cancelling propagation jointly. The latter two specify projected initial amplitudes on the lowest branch. Their displacement normalization divides by the corresponding tile projection, while their momentum is the exact stable forward eigenvector of the four-tick matrix. The joint phase control uses the analytic transfer alone. The strict test subsequently removes both spectral polarization and tile normalization.

verify.txt (`verify.txt`) retests selected cases with full sampling. Columns are L, M, transverse and axial sampling strides in sites, family (0 axial R141, 1 independent phase, 2 joint phase), k, width, chirp or μ, projected final fraction, initial fraction about nominal launch location, final and initial center phase. Initial diagnostics are disabled in the coarse screen. At L=120, M=24, the moving R141, independent and joint cases give projected fractions .3121, .5990 and .9836. For the latter two the initial fractions were .00246 and .00101. The joint case supplies a focusing control only.

The [stricter test](strict.md) retains the original χ magnetic cell vector and uses pointwise momentum −iα times displacement, with no phase coupling between axes beyond the fixed magnetic pattern. We compared α=.54,.90,1.20 with exact lowest-band polarization. α=.90 had the highest moving intensity lower bound among the constant choices. In the real harmonic convention u=Re(U exp(4πiz/5)), p=Re(P exp(4πiz/5)), the normalized signed charge is −Im(U*P).

## Bounding the full ball

[Strict propagation](strict.cpp) evolves every magnetic band of the launch. On each tile normalize χ with the inner product divided by its squared norm. Orthogonal projection onto this mode defines a scalar displacement U and momentum P per tile. The sum of squared projections over all tile centers and axial sites follows exactly from Parseval. The full spatial norm follows independently by summing each band's squared amplitude weighted by its χ overlap. Cross terms vanish after the spatial sum by tile Fourier orthogonality and by the five orthogonal magnetic eigenvectors. The conserved charge was checked per mode at the endpoint. Constant factors cancel in fractions.

Let rᵤ,rₚ be total full powers minus projected powers. Let I,Q be projected intensity and charge summed over tile centers within 3.925 of the chosen site. Let Bᵤ,Bₚ be projected powers over the boundary shell out to 4.075. Every transverse site is within .05√2 of its tile center. Inner tiles lie entirely inside the ball, outer omitted tiles lie entirely outside. Orthogonality and Cauchy give

    I ≤ I_ball ≤ I+Bᵤ+rᵤ
    |Q_ball−Q| ≤ √(rᵤrₚ) + √[(Bᵤ+rᵤ)(Bₚ+rₚ)].

Divide each by its corresponding full total. Signed charge need not be a positive density. The shell term allows either sign. We round the ball center to the nearest axial site and use the origin transversely. The inequalities are exact for the finite-mode problem. The numerical evaluations use double precision with no interval arithmetic.

strict.txt (`strict.txt`), held.txt (`held.txt`), centroid-ball.txt (`centroid-ball.txt`) and predict.txt (`predict.txt`) columns are L, M, k, s, μ, α (zero denotes exact lowest-branch polarization), intensity lower and upper fractions, signed charge lower and upper fractions, negative projected inner charge magnitude over total charge, unresolved displacement and momentum power fractions, initial and final projected charge centers, nominal starting point and actual ball center. Prediction rows add maximum relative age error, smallest phase increment and minimum-to-maximum amplitude ratio. Each file uses a separately specified observation path.

## Timing and trajectory checks

A sample every .1 comprises four microscopic ticks. We linearly interpolate the complex tile signal at adjacent axial sites and unwrap its negative phase relative to launch. The stationary calibration uses the identical launch protocol at k=0. We invert its monotonically increasing phase using linear interpolation. The comparison age sums Δt√(1−v²/c²) for the current receiver, including the measured displacements for [the global observer](centroid.md). Timing compares the maximum absolute discrepancy from t=0 through 30 with the final predicted age. Rest calibration extends to 32 to avoid endpoint extrapolation.

The [nominal-path test](timing.md) uses speed v. [Held-out nominal tests](held.md) expose velocity dependence. The global charge audit (`centroid.json`) instead uses the argument of the first spatial Fourier moment of projected charge times L/(2π). Its modulus divided by total projected charge remained above .736, and projected charge changed by under 2.6×10⁻⁵ relative to launch. This observable uses the entire box.

For the [prediction test](prediction.md), set δ=v−c²k/√(μ²+c²k²) and average over the retained axial weights exp[−(p−k)²/(2s²)]. Use

    x₀=−T[δ+mean(c²p/√(μ²+c²p²))],
    x(t)=x₀ + t c²k/α.

In the long-wave approximation the initial axial current is c²k times squared amplitude, whereas charge density is α times squared amplitude. This gives a velocity estimate. Finite bandwidth, spectral truncation, multiple branches and subsequent dispersive evolution prevent interpreting it as an exact transport velocity. The line is defined entirely by the launch parameters. A center signal is available locally apart from interpolation and gathering one tile. We have not simulated measurement latency, environmental noise or the energy required by the receiver.

The scripts run with C++17, Python 3 and LAPACK via [eig.py](../../round117/species/eig.py). Run `./replay.sh` in this folder. Each follow-up was specified after the preceding evidence. Local SHA-256 files detect accidental edits to protocols. They do not constitute independent registration.
