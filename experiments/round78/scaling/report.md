# Testing nonlinear finite-volume scaling

In R77 at N=400 and 600, the mean lost 10% agreement with the driven linear model at 3824 and 5680 ticks. A weak cubic restoring force acting on the mean predicts that a drive per volume J=q/L³ will produce departure at physical time proportional to J^(−1/3) = L q^(−1/3). It also predicts that U L/q^(1/3) should collapse as a function of (t−ramp delay) q^(1/3)/L. Freeze the N=400 unit drive reference crossing for the 1% and 10% thresholds. Predict crossings at N=300,500,800 for unit drive, and N=400 for strengths .125 and 8. No fit of the exponent or origin. Include both signs, sample every 16 ticks and use (tick−16) for the ramp correction. Run through scaled tick ~8200. Retain spatial averages and cycle-sampled axial observations. Score worst relative crossing error, normalized curve mismatch to R77 (N=400) at scaled ticks 1000 to 8000 by 1000, and report non-collapse to assess if a uniform approximation misses spatial dynamics. This tests the mechanism of finite-box failure and does not establish the large-volume limit.

## Measurements and limitations

The worst prediction errors across five new runs were 5.46% at the 1% threshold and 4.17% at the 10% threshold. The normalized curve mismatch reached 32.6% at drive eight. Thus the approximate scaling predicts a time better than it predicts the whole curve.

A subsequent check in homogeneous.py evolves two alternating amplitudes with uniform drive equal to the mean of the localized drive. It omits spatial fluctuations. The full-record relative L2 discrepancies of the mean stayed below 0.021% in all five cases. This explains the failure of simple rescaling without requiring large contributions from spatial modes. It is a post hoc comparison limited to the spatial average. Run python3 homogeneous.py after run.py with the R77 secular results in place.

Run python3 run.py in this folder. The parent verify.py replays the archived analysis in a temporary directory. The separate launch.sh script and test.cu contain the CUDA acquisition procedure.
