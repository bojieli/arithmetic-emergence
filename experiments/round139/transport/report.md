# Concurrent arithmetic and elapsed time

A focused receiver can travel through the region where two independent operand waves interact. The arithmetic and elapsed-time measurements use different functions of one state. The calculation follows a packet over a short interval and does not make a stable particle.

## Dynamics and measurement

The solver imports the R134 encounter and its R129 revised scalar interaction. The two operand pulses have disjoint axial support at launch. They occupy the first counter harmonic. The clock occupies the second. The interaction depends on the counter mean and summed quadratic differences. The independent continuous phase symmetries of the two nonzero harmonics thus conserve separate charges. See R138/worldline for the derivation. For the second Fourier component A of the transformed field and its canonical momentum P, we measure

    Q = Σ ρ(w),   ρ(w) = −Im Σₓᵧ conjugate(A)P
    X = ΔX Σ (w − center index) ρ(w) / Q.

The momentum at the measurement is the one before the next kick. Its total charge is unaffected by a complete kick. The local charge at a site can change by flux from other sites. It can be negative. This estimator uses the entire ring and a cut far from the pulse.

At the nearest site to X apply the R137/aperture detector separately at radii 1, 2 and 4. Each uses a cos¹⁶ taper. Combine the first axial harmonic of the mean with two reference phases from the first counter mode. An answer requires unanimous detection above the fixed thresholds and the same answer at three successive samples spaced .1 apart. See read.inc for the exact projection constants. Independently interpolate the second counter mode at X, unwrap its phase, and use linear interpolation of the measured rest history to find its age. Compare with Σ .1 √(1−β²) using measured segment velocities in units of the limiting wave speed c. The reported error is the maximum absolute age discrepancy up to detection divided by the predicted duration at detection. The trajectory must be subluminal, the unwrapped phase monotone, and the aperture of radius four must contain at least half the net charge and half the projected intensity at detection. These are operational criteria chosen for this study.

## Iteration and failures

1. The compact launch gave 25 correct charge-centered answers at 6.4 and 25 first triples. All 47 omission and zero-interaction controls were quiet. At 6.4 only about 14.25% of the net charge and 21.37% of the intensity were in the aperture. The peak tracked a different part of the wave and gave no answers.
2. The broader launch at distance 18 still missed both the concentration and timing targets when moving. The five forward products were readable, but the radius-four neighborhood held 43–45% of charge and the timing discrepancy reached 1.25%.
3. For distance 30 we changed the radius to 18 and k to .10. The quadratic phase gradient was chosen from the curvature of the limiting dispersion relation using the known travel distance, before reading products. See focus.md. The five exploratory focused cases passed all criteria. Without the quadratic phase, all five missed the concentration requirement. Both preparations produced correct neutral labels.

## Checks beyond the initial five

The remaining twenty forward pairs passed using identical conditions. The primary and extension together cover all eleven missing-input combinations. The extension also checks reversed velocity, reversed twist, and doubled resolution separately on five cases each. All passed. The fine cases used a separate rest calibration. The inverse twist changes the predicted arithmetic sign. Numerical trigger times vary with resolution, so the output tests do not establish a continuum limit. For example, a=3,b=2 was first accepted at time 28.1 on the finer grid. Rest calibration is matched to the launch shape and grid. These are deterministic checks on finite inputs.

The five rows reuse many transformed copies. The tests do not establish statistically independent evidence. Time is read from second-mode phase, while arithmetic uses the neutral wave and first-mode references. The separate R140/modal and R140/localpath tests examine the role of the clock and whether tracking requires the full field. R140/imprint checks what the second harmonic itself contains.

## Reproduction

Run sh replay.sh with Python 3 and a C++17 compiler. The first four Python generators use the checked-in R134 source. All studies use double precision for the time evolution. Timing diagnostic columns with index −1 denote a missing trigger, and their fallback final-sample enclosure values must not be scored as detections. Each comparison uses the matched calibration including zero clock momentum and its own dispersion curvature. The primary compact stage had no enclosure cutoff. That criterion was introduced in wide.md.
