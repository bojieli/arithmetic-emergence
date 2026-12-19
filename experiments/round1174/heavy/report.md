# R1174 · A pure phase gradient drives motion and fails the nominal clock test

Changing only the initial spatial phase of the stationary W70 k2 Gaussian produces a moving concentration. The late median energy fraction inside radius 100 on the linear group trajectory is 65.54%. Optimizing the center separately at each energy read gives 66.66%. The axial centroid of the energy inside radius 150 moves at .44933 during 2000…8000. The mode-intensity centroid moves at .44959, versus the output prediction 1/√5 ≈ .44721. At 8000 the intensity centroid is 20.24 units ahead of that trajectory. The maximum along the sensor array never reaches its edge.

The **nominal phase fails both usability and timing**. On 7685–7686 the phase reverses by .07553 radians. At 7686 the carrier amplitude falls to 4.66% of launch, the only sample below the 5% gate. All 21 scheduled late chirality readings pass, yet 8 unit-cadence readings are nonpositive between 6644 and 7691. The nominal path crosses regions where the local carrier is weak. These observations are local and do not diagnose a reversal of total rotation.

Because the reference is monotone, the inverse-age diagnostic is still computable despite this failure of the moving trace. Every one of 11,919,403 qualifying intervals errs high by at least 10,141 ppm after rounding. The largest is +49,504 ppm on 6682–8000. For proper durations ≥3000 the maximum is +29,723 ppm. The full-span error is +22,666 ppm and matched-age slope +19,118 ppm. Windows ending before the reversal already fail.

The launch keeps temporal derivative m₂ F sin θ at k=m₂/2. The free positive carrier would have angular frequency √(m₂²+k²), so the launch contains both frequency signs. It is a particular preparation and preserves neither the energy nor the invariant mass of an exact boost of the stationary state. This experiment shows a moving, localized signal over a finite interval. It does not identify an asymptotic bound state or establish the response on other receiver paths. The independent recentered comparison belongs to the companion light arm.

## Checks

The R1148 reference uses ±6000 axial walls. The moving arm uses ±7000 for propagation clearance. The field equations and spatial discretization match. Independent separable sums of the initial kinetic, graph and gradient terms give 41.209263086758, versus 41.209263086718 from the solver. Sensor interpolation agrees within 6.9×10⁻¹⁵. E100 weighted about the nearest grid node agrees within 2.3×10⁻¹³, giving 65.52% late retention. The corrected 65.54% centers the spherical weight at the exact moving position, since this irrational speed makes the stored center slightly different. All timing data use the interpolated exact detector.

Reproduce with bash replay.sh. See results.log, diagnostics.log and plan.audit. The raw heavy.bin was preserved on cloudml in /dev/shm/r1174.
