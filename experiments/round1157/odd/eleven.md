# Eleven-site homogeneous check

**The pure first-mode fractional error fell by a factor of 511.9923 or 511.9962 on the final amplitude halving.** Both support the predicted ninth power. The independently seeded second and fifth modes gave fourth and first powers respectively.

This separate [protocol](eleven-protocol.md) was frozen after learning the R1160 radial ratios (`../../round1160/cycles/score.log`). The [site solver](eleven.py) uses real homogeneous fields and direct adjacent-step charge differences. It shares the [primary R1157](report.md) method, launch convention and T=100. For exact spectral matching to R1160, the h=1 and h=2 graph Laplacians have weights

    sₕ = 4 m² pₕ / [1−cos(2πh/11)],   m² = (5−√5)/16,
    (p₁,p₂) = (1−α,α).

Their sum with these weights, divided by eight, gives M. The resulting ωₖ² are nonnegative with no extra zeros, so the positivity and grading arguments of R1157 apply. The 35% mixture changes the graph by adding bonds. The fifth harmonic when present has equal amplitude to the first, the second harmonic one tenth. All ratios are peak ε at A/2ʲ divided by that at A/2ʲ⁺¹. The baseline A=.009208151015845567.

| α | Added mode | ε at j=12 | j=4 | j=10 | j=11 | j=11 at half dt |
|---:|:---|---:|---:|---:|---:|---:|
| 0 | None | 5.1722×10⁻⁴⁴ | 512.66347 | 511.98453 | 511.99229 | 511.99232 |
| .35 | None | 2.3506×10⁻⁴⁶ | 511.68932 | 511.99251 | 511.99624 | 511.99625 |
| 0 | Fifth | 2.1307×10⁻⁶ | 2.00202 | 2.00000 | 2.00000 | 2.00000 |
| .35 | Fifth | 2.0863×10⁻⁶ | 2.00150 | 2.00000 | 2.00000 | 2.00000 |
| 0 | Second | 2.7724×10⁻²⁵ | 16.34657 | 16.00244 | 16.00123 | 16.00182 |
| .35 | Second | 5.1119×10⁻²⁶ | 15.51311 | 15.98236 | 15.99118 | 15.99128 |

At j=4 the R1160 radial pure ratios were 512.96863 and 511.58733, with the same signs of deviation from 512. Radial gradients and spatial averaging can change the coefficients. Even within the homogeneous test the .35 bond mixture suppresses the pure peak by about 220-fold at j=12. The exponent alone therefore provides little information about the error at a particular amplitude.

All 54 trajectories passed the preregistered checks. The largest relative change in ε for the last two amplitudes was 2.94×10⁻²⁶ when increasing precision from 80 to 110 decimal digits and .703% when halving dt=.05. Run `sh eleven.sh` to check the protocol hash and recreate the results (`eleven.log`) and full extrema (`eleven.csv`). This replay is separate from the primary experiment.
