# Does an off-axis beam carry an inward transverse signal?

Yes in the projected model, at two finite spacings. A detector centered at W=20 registers both a change of direction and a shift of the arriving beam. The experiment uses a charged source evolving freely during propagation. Its initialization, the rule distinguishing the label mean and the remainder, and the three spatial axes are inputs.

## Measurement and predictions

Two signed pulses at W=−20 isolate a neutral response in the same evolving source background. We subtract matching source-free observations. For a transverse offset X=+16, the primary angular statistic is the ratio of integrated transverse to normal free scalar stresses. The second observable is the X centroid of axial energy flux. See protocol.md for each derivative, gate and preparation.

The ray estimate averages the transverse gradient of the independently predicted potential over the aperture. The weak wave calculation includes finite-beam evolution. The two predict −2.300 and −2.346 microradians, with centroid changes −49.00 and −51.50 in millionths of model length. At refinement d=2 the measured values are −2.436 and −55.45. Relative to the measurement, the ray errors are 5.58% and 11.63% and the weak wave errors are 3.70% and 7.13%. Both meet the declared targets. Keeping only the direct term in the weak wave gives −2.34590 and −51.5105.

At d=1 the values are −2.9445 and −74.786. Changing spacing affects both measurements more than enlarging the box. Increasing the side from 120 to 160 at d=1 changes the angle by 1.09% and the centroid by .264% of the larger-box value. At d=2 increasing the side from 120 to 130 changes them by .650% and .234%. Two resolutions cannot establish the continuum limit and the second volume test covers a small range.

## Checks on interpretation

The first implementation mistakenly truncated the source at X=0. Mirroring the offset revealed unequal deflections. We corrected the radial coordinate, archived the invalid trials under interrupted-halfsource and repeated the runs using the same forecasts and thresholds. See correction.md. Opposite offsets now give equal and opposite d=1 changes within 4×10⁻¹² relative. Halving the coupling reduces the magnitudes by factors 4.00010 and 4.00008. In the positive-offset runs the largest transverse Y changes are below 1.3×10⁻⁶ times the corresponding X signals. Absolute vacuum offsets are below 1.1×10⁻¹⁸ in angle and 1.2×10⁻¹⁶ in position.

At d=2 the energy-flow angle is −2.423 microradians. Using a medium-dependent stress changes the primary values to −2.407 and −53.32. Narrowing the free gate from ±10 to ±5 gives −2.415 and −52.99. The two free transverse widths are 6.43572 to five decimals in vacuum and change by −4.01 and −16.14 millionths. Integrated axial flux changes by −6.03×10⁻⁸ fractionally. The weak wave predicts +7.37×10⁻⁸, so the sign of this smaller observable is unresolved.

The local stress is a diagnostic. The exact signed-wave balance in R272 checks its accuracy separately. An inward neutral response alone cannot establish universal free fall or infer a spacetime metric.

Run sh replay.sh to score all archived records and python3 summary.py for the comparisons. The full replay option also checks source generation, indices and ray calculation. Reproducing the raw nonlinear and weak-wave trajectories requires separate large simulations.
