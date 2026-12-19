# R516 — Rolling clocks with all 625 fields

The R501 central-worldline result survives a weak w-dependent disturbance of the three orig preparations. With a fractional 10⁻³ cosine in w and no background driving, the special conformal first variation predicts the carrier's response to infinitesimal rolling to **6.68 ppm or better** in every tested time interval, even measuring a single w slice. In contrast, the actual unscaled readings of different slices show preparation dependence. Those two effects answer different questions.

## Test

Use the three R501 four-harmonic starts, pure and mixed at ω=.394591845, and weak mixed at .407. Extend X to five w values and add a cosine in w of momentum k=1 or 2 times the k_z=±2 component of the initial field and momentum. Compute the concentric radial derivative of the added field consistently. Evolve the physical radial orig equations with all six internal hops, no averaging of forces, pin, sponge, or imposed post-launch rolling. The outer fixed values at radius 400 lie beyond the central time horizon t≤300.

The calibrated first variation with respect to the rolling rate H uses δX=r²P/2 and δP=X+r∂ᵣX+r²(ΔX−∇V)/2. At the center the prediction is δX=tX+t²P/2, and hence δφ=t²φ′/2. This is a consequence of the assumed common kinetic structure and the scaling law in 3+1 dimensions. The measurement addresses sensitivity to internal excitation and finite spacing.

In each w slice, contract the central counter k_z=2 complex amplitude with the unperturbed initial carrier, obtained by averaging the seeded projection over w at t=0. Take phase of that complex contraction. The averaged clock uses phase after averaging the complex readings. Compare the phase response on [10,50], [50,90], [100,200], [200,300]. The residual is the difference of endpoint tangent phase changes divided by the predicted endpoint change, reported in parts per million of the infinitesimal response. We do not fit a clock rate. A second diagnostic compares the actual unrolled phase advance to the corresponding R501 no-seed record.

## Convergence and diagnostics

| ε=.001, k=1 | mixed | pure | weak |
|---|---:|---:|---:|
| maximum response error, h=1 dt=.025, averaged ppm | 22.43 | 24.89 | 26.50 |
| h=.5 dt=.025 | 23.26 | 25.70 | 26.75 |
| h=.5 dt=.0125 | 5.78 | 6.38 | 6.68 |
| worst single slice h=.5 dt=.0125 | 5.79 | 6.39 | 6.68 |
| independent ±H=10⁻⁶ trajectories vs tangent, h=1 dt=.025, ppm | .137 | 2.27 | .019 |
| minimum center carrier magnitude / initial, finest | .9960 | .9944 | .9970 |
| peak center w variation / initial, finest | 1.858 | 2.028 | 1.655 |

Each response error rounded up. Temporal halving produces roughly a factor of four, compatible with leapfrog error. All no-seed averaged phase advances match R501 to within 2×10⁻⁹ ppm. The peak w diagnostic is RMS scatter of the central k_z=2 complex amplitudes about their mean over w, summed over x and y. The phase remains well defined. A short time horizon cannot rule out the slow instabilities of R470.

At h=1, dt=.025, ε=.001, k=1 the largest absolute unrolled phase advance shifts relative to R501 are .0946, .1103 and .0321 ppm in the mean and 30.24, 55.63 and 44.40 ppm on a single slice for mixed, pure and weak. Halving ε reduces these by factors of four and two respectively. With k=2 the largest slice shift reaches 109.90 ppm while the mean stays below .175 ppm. The absence of a linear mean response follows from the zero-mean preparation and w translation symmetry.

## Stress tests

The bare velocity control (δX=0, δP=1) at ε=.001 gives worst averaged errors of 0.886%, 1.318% and 0.471%. A rolling exterior alone does not fix the internal initial data. At ε=.01 and .1, h=1 dt=.025, the calibrated response error stays below 31 ppm on individual slices. However at .1 the largest unrolled phase-advance shift reaches 6421 ppm on a single slice and 1121 ppm on the mean. The smallest normalized amplitude is .7447. Thus the 50% failure threshold did not occur through a 10% modulation over this interval. Nothing about the small signal discrepancy guarantees a common uncalibrated tick rate or long-term survival. No R503 moving-kick test was run here.

## Replay

Run sh go.sh then OPENBLAS_NUM_THREADS=1 python3 stress.py and python3 score.py in cloudml3:/public-tools/r516 using R501's sibling inputs. The original.cpp snapshot is R501 sim.cpp. build.py extends the neighbor list and preparation to five w values. All 36 reduced center records, logs and results.txt are archived locally. To score locally, replace ../r501/ with ../../round501/rolling/ in score.py or use the included automatic lookup.
