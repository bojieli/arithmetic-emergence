# Periodic images change both the apparent angle and the inferred displacement

At the matched physical side of 90, enlarging the detector time window from ±5 to ±10 changes the signal more than refining the grid. At side 80 the detector is exactly antipodal to the standing launch. The vacuum axial flux cancels and a normalized centroid is undefined. This failure cannot be corrected by increasing resolution alone.

## Matched volume

Keep the projected nonlinear law and R260 signed finite beam. The pulse starts at W=−20 and the detector is at +20. Measure integrated quantities near the free group arrival. Use θ for transverse shear divided by normal stress, η for transverse divided by longitudinal flux, and the X centroid weighted by longitudinal flux. Report the active minus source-free change. The y controls remain very small. These are field diagnostics for a particular pulse. They are not geodesic measurements.

On side 90 at d=2 and 3, the vacuum longitudinal flux in the ±10 window is 59.0% and 48.2% of the side-120 d=2 reference after accounting for cell area and time spacing. The normal stress rises to 139% and 145%. The two directions of travel overlap. The stress angle shifts are −1.176 and −1.023 microradians, compared with flux-angle shifts −3.371 and −4.037 microradians. The centroid shifts are −70.27 and −74.99 millionths.

In the ±5 window the flux fractions recover to 98.8% and 97.5%. The stress angles become −1.800 and −1.723 microradians, the flux angles −1.809 and −1.790, and the centroid shifts −45.42 and −43.76 millionths. Refinement changes the stress-angle magnitude by 4.3% at this gate. Narrowing the window at fixed d=3 changes it by 68% relative to the wide-window value. The ±7 interval and early half-window results are also preserved in gates.txt. Narrow gates discard some direct pulse energy as well. They cannot by themselves certify isolation.

## Volume dependence

The side-80 d=2 rerun reproduced the R306 device-resident record byte for byte after moving positive receiver history into host memory. The signed vacuum axial flux is below 10⁻¹⁶ of the side-120 reference. The previous d=3 side-80 axial-to-normal ratio is also below 10⁻¹⁶ in magnitude. Normal stress remains nonzero, so a reported shear-to-normal ratio on this geometry cannot be interpreted as a unique direction of travel. Gates with absolute net flux below 10% of the reference omit the normalized centroid and flux angle.

The additional d=3 side 93⅓ and d=2 side 95 cases have ±10 stress shifts −1.734 and −1.967 microradians, with centroid changes −49.56 and −50.49 millionths. These physical sides are unmatched and do not establish a convergence rate. The largest direct run used 1400 sites along each axis. The memory requirement in its log was 134.10 GB on device and 171.27 GB on host. The history was streamed to host memory while preserving full-state precision.

The prior side-110 d=2 R272 local stress and centroid shifts are −2.354 microradians and −54.79 millionths. The corresponding R260 side-120 and 130 values are −2.436 and −2.452 microradians, and −55.45 and −55.58 millionths. Thus larger sides show diminishing sensitivity at this resolution. No side-120 d=3 comparison is available here. The residual discrepancy at side 95 despite nearly restored vacuum flux suggests that vacuum overlap alone does not settle the finite-size question. The source and its periodic images evolve as well.

Run sh replay.sh to check archived records and recompute all gates and comparisons. R260, R272 and the previous R306 d=3 are imported summaries. The original R306 d=2 binary is included for the byte comparison. A disconnected d=3 attempt was replaced by a fresh complete run. All analyzed signs and time records pass the expected-length and finite-value checks.
