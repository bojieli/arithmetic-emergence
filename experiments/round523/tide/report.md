# R523 · Independent finite-size correction for B in free fall

The retarded field of one moving neutral charge, applied to the original 25-component nonlinear clock, reproduces the nine calibrated rate offsets with **.054 ppm RMS** and the measured comoving quadrupoles within **.24%**. Both the interaction law and the incoming point trajectory are assumptions. The model produces the clock's trajectory, deformation, and phase. Absolute clock slopes have larger errors up to 4.10 ppm when the assumed source orbit supplies the incoming term. The small RMS applies only to the difference after each calculation subtracts its own external and kinematic terms.

## Scope and timing

The primary transfer from R511/tide used even harmonics through ℓ6 centered on B. Their forecast was recorded before reading R523 GPU results. The noninertial ℓ2…6 version adds odd tides as a sensitivity test, and was run during the first measurement sequence. The inertial refinement followed the first BA results. Its BD300 R108 prediction +2.190799 was recorded before reading that score. The measured value was +2.150909 with .0037 ppm phase SD. See ../freefall/forecast_inertial.txt. The nine-case comparison includes cases computed after the axial measurements became available. There was no numerical fit.

## Three predictions

The center model holds a B=.407 native clock initially at scaled amplitude 1−Q/D. Companion charges Q are 1.45258993 (A), 1.67453551 (C), 1.62926401 (D). Use d''=−(Q+B)/d², B=.908592572, both bodies initially at rest and separation D. Compute the retarded companion field on the Newtonian B path and extend regularly as a spherical wave, as in R511/tide. Supply the remaining harmonics −Q min(r,d)^ℓ/max(r,d)^(ℓ+1) in the approximate rest frame. R499 supports cancellation of the leading dipole for matched conformal data. Actual launches need not satisfy that matching. The even model retains ℓ=0,2,4,6 and the odd extension also includes ℓ=3,5. Allowing an induced ℓ1 without direct drive changes A220 by −.021 ppm and D220 by −.024 ppm. Apply the finite-aperture incoming derivative to the modeled self-field.

For the inertial calculation omit the prescribed B path. Keep the initial B origin and an external scalar point charge at D−B(D−d)/(B+Q) along +z. The field is static before release. For propagation distance s, source position a and speed v at t−s, its ℓ coefficient is

    −Q(2ℓ+1)/(2r) ∫ ds Pℓ((r²+a²−s²)/(2ra)) sqrt(1−v²)/a.

Integrate over |r−a|≤s≤r+a, splitting at release. This is the retarded Green function integrated over the sphere. The usual velocity denominator cancels the angular Jacobian. The ℓ0 term includes the imposed static shift, which is removed once to avoid double counting. Project the complete nonlinear polynomial on Legendre ℓ=0…L using 2L+1 nodes, exact for this angular truncation. All 25 field components evolve at each harmonic with the original force. There is no matter field from the companion other than its prescribed neutral scalar field. The readout is computed from the resulting solution, using the axial ±40 aperture with six recentering iterations, 41-point cubic smoothing and the same phase sensor as R523/freefall.

Let r be the instantaneous phase slope divided by the isolated reference, G the freely continued neutral deviation measured by the incoming derivative, and K the integrated rate (1+G)(sqrt(1−v²)−1), using the same integrated slope weights. Subtract the matched uniform value of r−G from r−G−K. The prescribed field's G is known analytically at the computed centroid. The nonlinearly generated self contribution is extracted by angular integration about the fixed centroid at reception with the R511 derivative. The matched uniform control uses the same scale and no companion. Shell radii are 100,108,112. Phase slopes use t=900…1100. Positive error means predicted faster than measured.

| Source, D | Measured | Even | ℓ2…6 | Inertial ℓ≤8 |
|---|---:|---:|---:|---:|
| A220 | 13.698 | 12.533 | 13.335 | 13.745 |
| A260 | 4.361 | 3.979 | 4.173 | 4.415 |
| A300 | 1.680 | 1.518 | 1.575 | 1.714 |
| C220 | 18.863 | 17.164 | 18.264 | 18.929 |
| C260 | 5.942 | 5.431 | 5.694 | 6.007 |
| C300 | 2.282 | 2.071 | 2.149 | 2.324 |
| D220 | 17.721 | 16.147 | 17.181 | 17.783 |
| D260 | 5.598 | 5.116 | 5.364 | 5.661 |
| D300 | 2.151 | 1.950 | 2.024 | 2.191 |
| RMS error | | .911 | .330 | .054 |

All ppm at R108, h=2 dt=.05. Measured values average reversed j=0,±1 trials. The highest error .0661 ppm is comparable to grid effects. At D220 increasing L from 8 to 10 changes A +13.745→13.714, C +18.929→18.884 and D +17.783→17.742. Halving h at fixed L8 changes D220 to +17.707. Halving dt at fixed h2 gives A220 +13.781, D300 +2.197. Doubling dt gives +13.572, +2.160. No sub-ppm continuum precision claim follows.

## Angular test

For lab sampling, center a sphere at the model's own centroid. For boosted sampling compute the simultaneous comoving sphere by applying the inverse Lorentz boost to lab coordinates. Its lab time differs by γvru and axis coordinate by γru for direction cosine u. Reverse the axis to compare with the negative-z partner used in ../freefall. Demodulate the common internal phase before interpolating in t and r and restore it at the transformed event. Each solver supplies its own center and velocity. Project the resulting W on Legendre harmonics. Neither the observed carrier nor its trajectory enters the prediction.

Relative RMS errors below use the measured norm of complex Wℓ/W₀, all integer t=400…1080 and radii 20,40,60.

| Case | lab ℓ2 | boosted ℓ1 | boosted ℓ2 | boosted ℓ3 | boosted ℓ4 |
|---|---:|---:|---:|---:|---:|
| BA220 | .176% | 4.51% | .236% | 1.95% | 5.96% |
| BA300 | .057% | .83% | .068% | .57% | 3.09% |
| BC220 | .113% | 3.69% | .206% | 1.56% | 4.06% |
| BD300 | .047% | .78% | .062% | .46% | 2.40% |

The weakest modes ℓ5,6 differ by 12–72%. Same-coordinate and boosted comparisons are both useful because the huge motion-induced lab dipole can mask errors in smaller modes. Simultaneity is an input here. The test establishes transfer of a nonlinear shape under the assumed continuum dynamics.

## Absolute prediction controls

The independently prescribed Newtonian companion trajectory underestimates the magnitude of the measured incoming field change by .67–3.50 ppm. Replacing the trajectory by two retarded scalar point worldlines improves absolute rate deviations at A220 from 3.096 to 1.704, C220 from 4.098 to 2.461, D300 from .878 to .665 ppm. This changes the R108 residual by less than .002 ppm in those three cases. For each particle the companion's retarded charge potential f is negative, and the acceleration along its inward axis is −(1−u²)(∂x f+u ∂t f)/(1+f). point.py uses the partner's inward velocity v and acceleration at retarded time and zero motion before release. It omits self radiation reaction.

As a separate diagnostic, evolve the companion profile in the prescribed moving B field, then sample its generated neutral field at the independently predicted B position. The local received deviations from the point estimate are −.707, −.750 and −.299 ppm respectively. These sample the center and do not yet include any extra extended-source bias of the incoming estimator. They are not propagated into B again. Thus a plausible portion of the remaining absolute discrepancy comes from finite source structure. A first attempt at this diagnostic with outer radius 1160 was invalid because the far-side measurement at r≈300 was inside the domain reached by a boundary disturbance. Discard source.txt. Corrected radius 1500 outputs are in source2.txt. Repeating the original receiver test at the larger radius changes R108 by +.000205 ppm for A220, −.000037 for D300. The original receiver region is much closer to its own origin.

## Reproduction

Use ../../round408/clocks/.venv/bin/python from this directory. Compile gal.cpp, odd.cpp, inertial.cpp, source.cpp with clang++ -O3 -std=c++17 and corresponding stem for the executable. make.py regenerates inertial.cpp from odd.cpp. Run single.py, odd.py, angular.py, windows.py and windows_odd.py for the centered forecasts and historical time windows. Run inertial.py then boost_run.py, controls.py, fine.py and extendedboost.py. For point-source checks run point.py and source.py. diagnose.py and compare.py require the measured ../freefall data, including scores.csv and angular files. Text outputs with the same script stems include the individual results, except boost_run.py writes boost.txt, extendedboost.py writes extended.txt and source.py writes source2.txt. The internal mode count M in output is L+1 for a complete expansion.
