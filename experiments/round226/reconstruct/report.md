# Two readings can identify the uniform preparation locally

R224 showed that a single final counter reading can hide a shift of either sign in phase and RMS frequency. Within the same two-parameter family of uniform undriven backgrounds, two observations at distinct times suffice locally. Their timing determines the noise sensitivity. The detector still requires a known interval and an extended synchronized launch.

## Exact rank and design

Write the launch as initial displacement a and scaled initial drift u=20db. Let J contain the derivatives with respect to (a,u) of the detector at the chosen times. Using the exact rational recurrence of R224, the two rows at times 2 and 4 have nonzero determinant at vacuum for d=1,2,3. This proves local identifiability by the inverse function theorem for the stated two-dimensional family. It does not imply global uniqueness.

The physical conditioning of this inference depends on the parameter scale. The stated u estimates the displacement over the measurement interval from the initial increment alone. The condition number of J in these units is 608–621 for times 2 and 4. The early reading carries little signal. Among all pairs separated by multiples of .2 within (.0,4], minimizing the predicted variance of the reconstructed response P selects times 3.4 and 4 at every resolution. The condition number is then 58–60. Taking all twenty readings reduces it to 44.8–45.5. Selection used the vacuum Jacobian alone.

## Error propagation

The target P is the average of the interaction p weighted by the checker factors eₜ². For independent errors of standard deviation σ in each raw counter, in units of launch amplitude, using a separate equally noisy vacuum gives an error variance 8σ²/5 in each detector sample. With the linear inverse J⁺ and target gradient G, the RMS error of P is

    σ √(8/5) ‖G J⁺‖₂.

At d=3, to keep this error at 10⁻⁶ the allowable σ is 1.94×10⁻⁹ at times 2 and 4, 1.87×10⁻⁸ at times 3.4 and 4, and 2.78×10⁻⁸ with all twenty readings. At d=1 the corresponding limits are 2.41×10⁻⁹, 2.27×10⁻⁸ and 3.31×10⁻⁸. More samples help under independent noise. For a common additive bias on all detector differences, the d=3 gains are 392, 9.57 and 29.2 respectively. On this systematic error the selected pair performs best.

## Held-out runs

We tested twelve examples from the equal-reading curves in R224 and 96 new random states, with |a| and |u| bounded by .004. The estimate used the vacuum linear inverse followed by two corrections from the full nonlinear neutral evolution and charged tangent measurements. Across all three designs the largest absolute P error without noise was 4.66×10⁻¹². The two reconstructed phase shifts on the R224 states agreed to 4.38×10⁻¹². These last digits are numerical comparisons within the model.

Random noise trials used three amplitudes and 16,384 linearized draws per design, resolution and amplitude. The RMS errors were within 1.3% of prediction. With full nonlinear corrections, 128 draws at each of nine settings gave errors from .882×10⁻⁶ to 1.080×10⁻⁶ at the predicted noise for 10⁻⁶ RMS. No reconstruction crossed the failure bounds. The errors exclude timing and spatial preparation uncertainty. A spatially variable or otherwise unknown field brings extra degrees of freedom, so this test cannot establish observability there.

Run `sh replay.sh` in this directory using Python 3.
