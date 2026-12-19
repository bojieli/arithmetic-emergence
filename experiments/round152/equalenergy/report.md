# Equal launch energy does not imply an equal gravitational response

## A held-out source test

A prospective gravity law should predict a detector's response to a new source. Here we vary the profile and temporal branch of the source. The detector, coupling, distances, exposure times and dynamics stay the same. A single measured normalization comes from the older [round 150](../../round150/universality/rest/protocol.md) lower-source, width-12 trial at distance 30. The [protocol](protocol.md) and numerical predictions were frozen before acquiring any new outcomes.

Use the one/four blended sextic model in [round 131](../../round131/refined/report.md), γ=.032, spacing and tick duration .2. On 600³ spatial positions with five counter values, launch a tapered first-harmonic Gaussian of width 7.5, 9, 12, 15 or 18 on the lower band. Repeat widths 9, 12 and 15 on the upper band. At time 56 inject a lower-band second-harmonic detector with width 5 and amplitude .01 at axial separation 24, 30 or 36. Measure the signed charge centroid, its current and the gradient across its support through time 64. This is an active-source test. The probe does not change between sources.

Set the initial charged quadratic energy to .6422419439333 for every source, in model units. With q,p the initial and preceding slices, L the positive bare Laplacian and f′ evaluated at the initial checkerboard value,

    E₀ = ½ Σₓ mean_z [((q−p)/.2)² + q Lq − f′q²] ΔV.

The positive charged lower-band gap exceeds f′. The interaction vanishes at launch because the mean of the source is zero. This convention compares initial state preparations. It is not an established conserved nonlinear energy. The [next trial](../../round153/branchenergy/protocol.md) changes the convention. Independent direct CUDA and real-space CPU energy calculations agree to within 2.8 × 10⁻¹³ relative.

## Competing forecasts

The simplest forecast scales the old response by (30/d)². The second replaces this factor by the ratio of retarded Gaussian gradients at the two distances. It assumes common source weight at fixed E₀. The third multiplies that ratio by J/Jref. In the blended interaction, let Lᵦ use one-site and four-site edges with coefficients .8κ and .2κ. The frozen source approximation is

    J = γ Σₓ mean_z(q Lᵦq) ΔV · Σₜ eₜ |uₜ|² / Σₜ eₜ².

The four samples uₜ are the normalized free temporal carrier and eₜ the neutral soft-mode vector from the checkerboard recurrence. The approximation uses the measured launch specification, with no fitted source or detector coefficient beyond the older response. The launch bond sum from the independent GPU source calculation agrees to within 2.2 × 10⁻¹³.

For distance r and time t the Gaussian potential used up to common normalization is

    G(r,t) = c ∫₀ᵗ [exp(−(r−h)²/w²)−exp(−(r+h)²/w²)] dτ / (√π r w),
    h=c(t−τ),     w²=s²+(βτ/s)²+5².

Here the factors involving w are inside the integral, s is the launch width, and β is the magnitude of the free dispersion curvature from the temporal transfer. The code adds nearest periodic images and averages the two-sided radial derivative over the forty exposure ticks. This is an approximation of the finite, tapered packet. The midpoint quadrature change upon doubling the panel count is less than .0001 relative for the tested derivative ratios.

## Results and failures

The same reference run repeated exactly. Among the 23 held-out profile-distance combinations the inverse-square energy forecast gives 10 velocity changes within 20% relative error. The finite-profile energy forecast gives 14. Scaling by the interaction bond source gives all 23. Its median and worst velocity errors are 1.97% and 8.11%. Worst displacement and mean-gradient errors are 8.25% and 7.52%. These 23 comparisons include multiple distances at each fixed preparation. They are deterministic samples, not independent draws.

At width 12 and separation 30 the ratio of upper- to lower-source velocity changes is .11575. The microscopic prediction is .11392. Across the nine matched pairs this ratio ranges from .1043 to .1520, so none passes 10% source universality at equal E₀. The lower and upper sources both attract the same lower probe. Their amplitudes differ because their quadratic launch energies per squared amplitude differ.

The worst detector charge drift is below 4.5 × 10⁻¹⁶ and the centroid-current error below 3.6 × 10⁻¹⁵. The stricter source-free control fails. At the smallest responses a free trajectory changes by as much as 4.17% of the active signal, above the 1% target. A retrospective paired subtraction keeps all 23 velocity errors below 7.79%. Retaining only the source's neutral field at injection meets the 5% change criterion in 14 of 24 cases. The largest change is 9.54%. Removing the charged source also removes future emission.

The result identifies an interaction-dependent active source weight in this finite model. A high-frequency upper branch may leave the finite-energy continuum sector under refinement. A separate lower-sector test is necessary before extending this conclusion to physically low-frequency sources.

## Replay

Run sh replay.sh with Python 3, shasum and a C++17 compiler. The script checks the frozen forecast, recomputes the energy integrals and predictions, and evaluates the archived trajectories. New acquisition via launch.py uses cloudml GPU 0. The R150 calibration data are copied in reference.json. The unmodified and instrumented CUDA sources are both included.

For a portable scoring-only replay run python3 score.py with this folder's files. Six of 24 free controls exceed 1% in magnitude, all upper sources at distances 24 and 36. The source-free-subtracted upper/lower velocity ratios still span only .1080 to .1497. Ten of 24 projections onto the neutral field fail the 5% condition.
