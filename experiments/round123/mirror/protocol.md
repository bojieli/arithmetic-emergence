# Can one trajectory compare two clocks without changing the source?

R119/delayed compared a probe with a separate source-free trajectory. Phase responses at short separation included direct overlap. This experiment uses eight probes in one realization to compare two distances, retaining a source-free run only as a diagnostic. No changed-coupling run enters the primary observable.

## Design

Prepare the R119/delayed source at the origin, at its original amplitude .09246185779340476. Evolve the complete N800 lattice to tick 320 and inject resting lower harmonic-2 probes at amplitude .01, width 5 with support radius 15. Keep the two-slice initialization, 40-step observation, radius-one detector and average over steps 33–40. Use a full box, with no inversion reduction, for this asymmetric set of phases. Use the original cubic coupling .001, then compare the R121 saturated edge laws with full log and affine increments, at ε = 1. Guard residual magnitudes at 1.

Near centers in physical units are (±24,0,±22). Far centers are (±20,±40,±22), where the signs of x and y agree. At each radius order the signs of (x,W) as (++),(+−),(−+),(−−). Assign phases θ = 0, π/2, π, 3π/2 in that order. In the absence of probes the source and carrier respect simultaneous x,y inversion and W reflection, so the four source fields are related by symmetry. Centers are at multiples of five micro steps with common checkerboard parity and the same local magnetic cell. The radii are √1060 and √2484. The closest two centers are at least 40 apart, leaving a gap larger than the nominal continuum travel distance of 8 during the readout. This does not rule out a weak lattice interaction. Explicit overlap controls are required.

If a local complex harmonic signal can be written as Z(θ)=C+A exp(iθ)+B exp(−iθ), then the mean of exp(−iθ) Z(θ) over the four phases is A. A two-phase pair at 0 and π/2 cancels B but retains part of C. The decomposition is expected for additive leakage and real-linear response of otherwise independent weak probes. Nonlinear harmonics separated by multiples of four are aliased, and inter-probe influence may break the symmetry.

Let Zₙ and Z𝒻 be the four-clock demodulated signals at the near and far radii. The observable is minus the argument of [Zₙ(t) Z𝒻(0)]/[Z𝒻(t) Zₙ(0)]. It compares phase changes within one trajectory. Score one probe per radius, the two-probe pair, the alternate pair and the full four-probe combination separately. The primary uses the full four-probe combination and double precision. Repeat using actual scalar readings rounded to 32, 36 and 40 fixed-range bits over width 256, including the background before rounding. No counter-independent offset need be estimated at the receiver. It still requires known spatial and counter coordinates, weights, injection time and synchronization. No signal-delivery delays are modeled.

## Prediction and tests

Use the R122 continuum forecast for width 5, fixed before new width trials. The analytic differential phase is −2.08644199706468 × 10⁻⁷ radians, the d=48 forecast multiplied by 48(1/√1060−1/√2484). Expect the primary coupled signal within 15% and the 40-bit signal within 10% of the unrounded value. Lower precisions are stress tests. Record the minimum retained clock magnitude relative to injection. Compare the same forecast for all three laws, since the initial charged source amplitudes coincide. R121 assesses possible differences in integrated strength.

For each law perform the following independent diagnostic trajectories.

1. Run all clocks without the source. Expect absolute differential phase below 1% of the estimate.
2. Keep the source but disable the coupling. Require absolute residual below 10% of the estimate in the four-phase readout and compare to single and pair controls.
3. At probe injection project both source slices onto the neutral and charged parts separately. Expect neutral-only response within 10% of intact and charged-only below 10% of the estimate.
4. Repeat with just one of the eight probes present at a time. Build the same phase comparison from these isolated recordings. Require agreement with the simultaneous readout within 1% of the estimate. Also log the source alone. Neither control is used to correct the primary reading.
5. Repeat the full positive case on N720. Expect <1% phase discrepancy. The periodic check varies the box while keeping each input location fixed.
6. Repeat the full case with all probe phases zero, as a control for direct leakage. Measure relative improvement without assuming that cancellation always helps. Include a second launch with every phase rotated by π/4 and a half-amplitude probe test. Expect both adjusted four-clock values within 5% of the original.

Passing these criteria would support an internally referenced relative phase in this controlled geometry. It would not establish a detector constructed by the lattice, universality across matter or autonomous clock formation.
