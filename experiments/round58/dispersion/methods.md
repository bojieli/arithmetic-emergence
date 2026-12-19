# Model, forecasts and diagnostics

## Field and experiment

The [test plan](protocol.md) follows the [three-dimensional writer](../../round57/jointclock/report.md). The moving carrier is a real field on a periodic 500 by 150 by 500 grid with five residue components at each site. A Y link shifts the residue by the X coordinate modulo five. Other ordinary links preserve the residue. The centered acceleration equals
$$
\sum_{h\in\{0.2,1\}}g_h\sum_{j=1}^3
[u(x+h e_j)+u(x-h e_j)-2u(x)] -u+0.1u\log u^2,
$$
where the displayed shifts represent graph transports, $g_{0.2}=0.25$ and $g_1=1$. Time tick is 0.2. The nominal neutral long-wave speed is $c=\sqrt{1.01}$.

A neutral Gaussian and an independent pilot with a tag of amplitude 0.004 start in boosted coordinates. At time 60, within radius R of the measured neutral center, copy plus or minus half the first residue Fourier component of the pilot into the neutral field on both time slices. Evolve each resulting field for 120 further units. The apparatus knows the motion for preparing the pilot. The neutral carrier trajectory is independently measured and supplies the position to the receiver.

The carrier reading is the argument of $\bar u-i\partial_t\bar u/\sqrt{1.3}$, with residue average and centered derivative, interpolated at the neutral center. The tag reading is the argument of the complex first residue Fourier coefficient, projected across five adjacent X sites at that center. A sign is detected by the real part of its product with the conjugate reference. Both magnitude and sign must pass in both arms simultaneously. All time series in this experiment are sampled every simulation tick.

## Forecasts frozen before moving writes

We acquired a stationary experiment with the same laboratory trigger time, plus the neutral center up to the trigger on each moving trajectory. No moving tag or post-write carrier phase was used in the rate forecast. Each rest rate $\omega_0$ is a least-squares slope over the full 120-unit stationary record. Both rate forecasts use the same speed v, the norm of the slopes of the neutral center over 20 through 60. A common kinematic prediction is $p\omega_0$, where $p=\sqrt{1-v^2/c^2}$.

The primary lattice calculation is unchanged from [the earlier exploratory derivation](../../round57/jointclock/dispersion_notes.md). Let n be one for W or X and two for the diagonal, $b=0.1/(4c^2)$ and $G=p^{-2}$. The following factors represent overlaps of a Gaussian with a shift by one lattice link at rest, in motion and from one time frame to the next.
$$
r_h=e^{-b h^2},\qquad s_h=e^{-b h^2(1+(G-1)/n)},\qquad
r_t=e^{-bG(v\tau)^2}.
$$
For wave number k parallel to the measured motion and tick $\tau$, solve
$$
r_t\cos(\omega\tau)=\cos(\omega_0\tau)-\tau^2 n
\sum_h g_h[r_h-s_h\cos(kh/\sqrt n)].
$$
Choose the root of $\partial\omega/\partial k=v$ in $[0,1]$, holding the overlaps fixed. The observer at the moving center reads $\omega-kv$. This calculation assumes the Gaussian shape, Lorentz contraction and a single effective frequency even for an anharmonic signal. It does not derive these assumptions. The plane-wave alternative sets b to zero. The fixed-width calculation sets G to one in the overlap factors. None of these coefficients were fitted in this sweep.

## Twist-sensitive supplement

The principal projection treats both frequencies as scalar. A [supplement](bands.md) specified after the primary forecasts but before inspecting moving writes examines a distinction between W and X. A first residue harmonic evolves on an X-dependent five-site linear operator. Its positive lowest transverse mode q gives a normalized one-step correlation
$$
\chi=\sum_j q_j q_{j+1}/\sum_j q_j^2=0.7416119973.
$$
Keeping q fixed multiplies only the ordinary X hopping weight by this factor. W and five-step links are unchanged.

A second alternative allows the profile to vary with wave number. With $B=2\pi/5$, $h=0.2$, phase $\theta=kh/\sqrt n$ and overlaps $s,r$, use the Hermitian five-site operator
$$
(Mu)_j=2r\cos(Bj)u_j+s[e^{i\theta}u_{j+1}+e^{-i\theta}u_{j-1}].
$$
For a direction involving X, replace the ordinary X term inside the frequency equation's weighted sum by
$$
\tfrac12g_h[\lambda_{\max}(M(0,r_h,r_h))-\lambda_{\max}(M(\theta,s_h,r_h))].
$$
Here the operator arguments are phase, X overlap and Y overlap. We evaluate its largest eigenvalue by shifted power iteration and its derivative by the expectation of the derivative of M in the converged state. The label exact in the data means this small linear band calculation. The Gaussian envelope, effective frequency and applicability to the nonlinear written state are still approximations.

## Screening and phase references

The primary success condition requires both observed rates within 0.1% of prediction and closer than using the rest rate directly. All eligible samples of each rest and moving carrier and tag must remain above magnitude 0.2 and 0.0002 respectively, and the largest wrapped phase increment must be at most $0.9\pi$. For a pilot reference the minimum magnitude is 0.0004. The phase-loss diagnostic compares the accumulated tag turns with the continuously evolved pilot, at rest and in motion separately. The stricter count requires both differences at most a quarter turn. Whole turns leave a sign unchanged.

A stationary template triggered at simulation tick 300 matches laboratory age. A second template is written at the nearest tick to $300p$ to match inferred internal age. We replay their positive written tags using either p or the frozen contracted-to-rest frequency ratio of the positive tag. This uses no moving pilot phase for decoding. The moving pilot remains part of the apparatus for the write. The original stationary pilot is replayed from launch with p. We also compare the actual moving pilot, which directly supplies a moving phase reference. Cubic interpolation acts on the complex field. Scores are reported at +96, +108 and +120 and over all 121 ticks from +96 through +120.
