# R470 — An internal instability of orig matter without immediate dispersal

The dressed R466 core at ω=.394591845 has a **slow transverse y=1 instability**. Elapsed time for one e-fold is about 990 in the smooth-limit units used here. A millionfold amplification of a small disturbance leaves almost all the core energy inside radius 100 through t=35000. The standing pattern loses its internal uniformity. The object remains localized over that test.

## Preparation and measurements

Each evolution uses 125 real fields, all x,z cells and either the five y or five w cells, with physical radial symmetry. These are invariant slices of 625-component orig. In the w test the y step still twists z by x. We propagate r(X−1) with a fourth-order centered radial stencil, odd inner continuation, second-order leapfrog, and cubic sponge between r=200 and 400. The outer derivative of r(X−1) vanishes to preserve the static neutral monopole. The default mesh has h=1 and dt=.05. R466's four-harmonic outgoing-core preparations already taper the higher harmonics between radii 200 and 280. They are approximate solutions to orig. No external forcing is present in the nonlinear runs.

Perturb X by ε=10⁻⁶ times the initial central k=2 cosine component multiplied by cos(2π y/5) or cos(2π w/5), holding P fixed. The diagnostic is the root integrated mean-square nearest-transverse-neighbor difference in (rX,rP/.4), summed over r≤100 with weight h. Reported amplification is relative to the initial diagnostic. The core field norm printed by test.cpp includes neutral displacement and excludes momentum. Neither diagnostic is a charge. Energy is computed independently with the R466 radial quadrature, summing kinetic, gradient and primitive potential terms over the full 125 fields.

## Reproducible exponential regime

| Test at ω=.394591845 | log slope t=3000–9000 | First observed norm >1 |
|---|---:|---:|
| orig prepared and evolved, y | .001010812 | 13724 |
| dt=.025 | .001008667 | 13752 |
| h=.5 | .001010808 | 13724 |
| ε=5×10⁻⁷ | .001010812 | 14408 |
| sponge onset 400 | .001010812 | shorter run |

On the base grid the two halves give .001009752 and .001011290. Halving the seed delays threshold by 684, against ln(2)/.001010812 ≈686. A different initial counter phase in k=1 gives .00101099 over t=6000–9000 after a slower transient. In contrast y=2 at the same preparation stays within 1.60 times the seed through 10000. The w=1 test peaks at 1.40 or less through 15000. These are finite-time controls. They do not exclude slower modes.

The rev-prepared N=1 profile evolved under orig at the same ω gives 7140-fold amplification through 15000. The same-energy N=1 preparation at ω=.38444938243 yields 2680-fold amplification. The two initial profiles differ from the dressed core in their oscillations and mean fields, so a transient slope here cannot be directly identified with a stationary rate. In contrast, rev evolution of the N=1 state at the original ω stays within 1.25 times the seed through 10000. The rev positive control at ω=.34 gives .04580 and .04756 growth in y and w on t=60–140, consistent with the faster R448 instabilities.

## Which channel grows?

For j_y=1 Fourier-analyze the perturbation over z. During t=6000–9000 the k_z=±2 sectors carry 96.46% of the squared diagnostic in this y block. Of those components 99.96% lie in the respective lowest Harper modes. The weighted projection on k_z=2 rotates at .394603. This identifies a nearly synchronous transfer into a distinct internal pattern. The measured fractions count both position and scaled velocity. The projection uses the eigenvectors of [diag(4−2cos(2π(1+k_z x)/5))−U−Uᵀ]/8.

An independent variational test prescribes the periodic R466 four-harmonic field, computes the orig Hessian diag(X) Mⱼ diag(X)+diag(M₀ X²)/2 at each time, and propagates a complex y perturbation for a full period before normalizing. After 850 cycles the two successive normalized states have real overlap .999999999993 and orthogonal residual below 4×10⁻⁶. The log multiplier divided by period is .001005486 with 320 steps per period and .001007678 with 640. Removing the second harmonic from the prescribed background fails to converge to this mode, as do j_y=2 and k_w=1. The latter runs have substantial non-collinear residuals, so their final single-cycle slopes are meaningless. The prescribed periodic core has a small residual in the actual equations. The Floquet test explains the nonlinear instability to within about a percent without implying an exact time-periodic solution.

## Nonlinear saturation

The y norm reaches 5.912 from 2.41×10⁻⁶. Peak norm changes by .02% or less with half dt, h or ε. At t≤35000 E100 never falls below 18.12046 from 18.12122, a relative excursion of 4.2×10⁻⁵. E50 falls from 17.9165 to a minimum 17.7783. Some energy thus moves out of the inner core. At the emission dip ω=.388 the instability also appears, with slopes .00106380 and .00106004 at dt=.05 and .025. The y norm peaks at 6.375 while E100 stays above 20.85847 from 20.85882 through 24000. Its w control stays below 1.365 times the seed through 16000.

These are radial numerical observations. In particular, localization through strong transverse motion does not demonstrate nonlinear stability of the initial symmetric solution. The two invariant slices exclude mixed disturbances and physical nonspherical perturbations. The same energy concentration may contain several internal modes.

## Weaker binding, slower response

At ω=.407 the late transverse slope over 15000–30000 is .000349 to three significant figures, and .4089 gives .000238. These agree with the independently calculated R482 estimates. At .412 the 60000–75000 slope reaches .00008470. Over t≤1600 these three examples amplify the original diagnostic by less than a factor 1.33. Short runs would have missed all three instabilities. These weak cases have fewer control runs and less spatial margin to the sponge. Treat the measured slopes as exploratory.

## Replay

Use replay.sh in /public-tools/r470 with sibling r466 and r478 data or arrange the corresponding local folders there. Scripts assume Python with NumPy/SciPy and g++ with native vectorization. Use up to six CPU cores, no GPUs. All seeds are deterministic. The native input files come from R466. test.cpp runs the nonlinear evolution, project.py generates project.cpp with extra diagnostics, and bg.py and floquet.cpp run the prescribed-background comparison. File prefix n denotes native four-harmonic orig, q denotes N=1 quench to orig, r denotes N=1 evolving under rev, s denotes more strongly bound orig. The y and w suffix indicates which internal direction is resolved. Numerics are archived in rates.log, peaks.log, post.log, fl*.dat and series. series contains every tenth sample plus full energy series and the projection windows. post.py recomputes metrics from the complete raw project output on cloudml3.

## Extension through 100000

For .394591845, averaging t=95000–100000 gives E100 = 18.11767, 18.11743 for half the seed and 18.11821 for half the time step. All started at 18.12122. Each retains over 99.97% of its initial E100. E50 is less converged at 17.6972, 17.6966, 17.8338 against initial 17.9165. The y modulation remains large and time-dependent. This test rejects a 5% E100 loss over the interval, subject to the shared absorber and radial approximation. An accurate small secular slope needs more convergence tests.

At .407 the modulation also reaches order one and last E100 mean is 11.32443 through 75000 against initial 11.35923. The weakest .414 test grows only 4.04 times through 150000, with final 15000 log slope .00001299. R482's estimate .00001955 is higher. That mismatch is unresolved. Very weak binding puts appreciable initial energy beyond 100 and the starting perturbation contains multiple frequencies. See extended.log for the individual intervals and series/ext*.npz for the traces. Run extended_score.py in the R470 folder following extended.sh to reproduce these summaries.

## Final weak-mode boundary control

For the pure .414 projected eigenvector, sponge onset 600 gives E200=4.75897, unchanged through 60000. The dt=.025 run gives 1.95607×10⁻⁵ over 5000–15000 against γ=1.95515×10⁻⁵. A generic y seed has almost no mode overlap, growing only 1.45× by 60000. The earlier onset-200 runs reduce E200 by roughly 2.4% over the same interval, so their lower late slopes are boundary contamination. A far sponge is required for this weak channel.
