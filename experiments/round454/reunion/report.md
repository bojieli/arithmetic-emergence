# R454 — Two accelerated waves reunite with their resting counterparts

This extends the radar work in R450 to continuous wave evolution, with readouts from one packet per path evolving independently. The one-dimensional sheets use the lowest Fourier masses of the k=1,2 counter sectors in the 25-cell common linearization of orig and rev. The time-dependent fields that accelerate the packets are supplied externally. No source backreaction, transverse structure, nonlinear binding, packet collisions or internal relay hardware is included. The outcome tests transfer of inertial clock timing to accelerated linear waves under a specified drive.

## Phase impulses

For each counter pair, the Harper matrix has diagonal [4−2 cos(2πkx/5)]/8 and cyclic neighbors −1/8. Its lowest rest frequencies are .35943567 and .41562694. The wave solver keeps both field and velocity in a Fourier Gaussian envelope with time-varying carrier. Each impulse changes the common carrier wave number, leaving the field phase at the instantaneous charge center unchanged. Between impulses each mode evolves as an independent oscillator with fourth-order spatial stencil dispersion. A common phase is tracked separately, and the first circular moment of charge gives the path. The velocity for timing comes from successive measured center positions. The spatial carrier shift gives an effective twisted boundary during the drive. Tails at the seam are negligible in the volume comparison.

44 runs including rest controls produced 24 accelerated paths. Of these 23 met all qualification gates. The k=1 width-130 packet reached 1.506 times initial width and was excluded. For accepted paths the minimum center amplitude exceeded .82, charge drift was below 1e−13 at output precision and the largest observed per-step phase advance was .104 rad. The endpoint displacement was below 3e−12. Packets return because the momentum schedule is symmetric. This does not count as a dynamical prediction of reconvergence.

For width 200, T=8000, h=.25 and dt=.25 the results are

| k | maximum displacement | moving phase / rest phase | path integral / T | difference |
|---|---|---|---|---|
| 1 | 988.58 | .94576806 | .94577430 | −6.24e−6 |
| 2 | 988.61 | .94576668 | .94577173 | −5.06e−6 |

Halving dt changes the differences by less than 4e−11 and doubling L by less than 3e−13. Mirror symmetry reproduces the measured rate to quoted precision. Two journeys in the same time change k=1's residual by about 4e−8. Using the calibrated R450 link speed instead of unity gives −6.19e−6 and −5.01e−6. Comparing phase to the actual resting phase at the inferred proper duration gives −6.97e−6 and −5.50e−6 of the full rest phase. The limiting error varies with packet width and does not vanish by refining space alone.

**Driving the internal phase can fake a clock law.** Choose the impulse's zero phase at the stationary origin instead. Every impulse then adds the spatially uniform phase Δp X compared with the center prescription. The centroid trajectory, charge and free energy are identical, yet the phase ratio exceeds the path prediction by .1159. This is another applied phase operation, not a relabeling of the same oscillator. It motivated a second family of drives without explicit phase kicks.

## Driving with a real potential

The second experiment evolves the actual two-component wave field on a periodic spatial grid with a real scalar addition V(x,t) to mass squared. It enters only the second derivative equation. The two components feel the same real potential. No field phase is rotated by hand. The controller reads the charge centroid and sets V=0 there. It applies an external, species-dependent field. The time-dependent field strength and spatial shape were specified with the expected relativistic dispersion law, so this cannot independently establish Lorentz symmetry.

For r=.5 sin³(2πt/T), m the rest frequency, E₀=m sqrt(1+r²) and d distance from the measured center, first try V=−2E₀ m r' d. For the corrected drive add (m r' d)². Both are clipped at ±.75m². A locally constant carrier p=mr then has frequency sqrt(m²+p²+V)=E₀−m r' d over the central unclipped region for the corrected drive. This suppresses unwanted curvature across the packet. No integrated trajectory or phase prediction enters the score. Initial rest packets use a positive-frequency expansion to second order in momentum. Both driven and resting trajectories use velocity Verlet and fourth-order spatial differences. The speed estimate uses adjacent one-unit position samples.

**All four linear-potential trials failed.** The width grew by factors 4.73–5.15 and the energy fraction within 400 units ended at .426–.452. Some timing ratios still looked accurate at 10⁻⁵. This demonstrates why a timing residual on its own cannot establish an adequate clock.

Adding the spatial quadratic correction restored a resolved reunion. At h=1, dt=.125, T=16000, the packets reached 1585.78 and 1586.12 units from their starting point and returned within .385 and .288 units. The initial charge RMS width was 141.42. Final retained energy was .960 and .971 of initial energy. Reversing the direction and doubling the volume separately preserved the timing ratios to the printed digits. Halving the spacing at fixed dt changed timing residuals by 2.31×10⁻⁷ and 4.12×10⁻⁷. The clock slows by about 3.46% over the round trip.

| dt | k=1 measured minus path | k=2 measured minus path |
|---|---|---|
| .125 | +8.6324e−6 | +1.3305e−5 |
| .0625 | −1.3204e−6 | +3.3067e−8 |
| .03125 | −3.8097e−6 | −3.2839e−6 |

The differences between successive time steps decrease by ≈4 for both species. The very small k=2 result at the intermediate step is a cancellation. At the finest time step the two phase ratios are .96542696 and .96542712 compared with trajectory predictions .96543077 and .96543041. Their differences are below the screening cutoff .001. A remaining few parts in a million is compatible with finite packet effects and discretization. This is a near-coincidence at reunion of finite-width fields. Timings compare each packet at its own centroid and the residual distance was not extrapolated away.

## Replay

Run `sh go.sh` here. The lightweight C++ simulations used two concurrent local CPU tasks when the remote relay requested interactive login. The 44 impulse evolutions and 30 real-potential evolutions include undriven reference runs. metrics.csv and real.csv retain every driven trial, including disqualified rows. Width, endpoint, charge, phase and retention gates are specified in protocol.md. Link speeds are from R450 only for the impulse diagnostic. The primary comparisons use c=1 and the measured centroid velocity. Gaussian width denotes field width, with initial charge RMS width smaller by sqrt(2).

The result is an accelerated reunion test of the common linear equations with engineered forces. A nonlinear object in the original force law, accelerated by other dynamical packets with no trajectory controller, remains a distinct open experiment.
For archived raw traces without rerunning, unzip traces.zip before using score.py and force_run.score().
