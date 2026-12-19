# R929 | Finite-amplitude radial response to source intervention

**Nonlinear source dynamics account for about 41% of the R927 radius-24 rate shortfall.** Including a nonlinear central receiver in the direct scalar plus the return changes that prediction by less than .007 ppm. A systematic residual remains for both receivers. The finite correction makes agreement slightly worse at radius 48. These are diagnostics after viewing the M−W combined interventions, with no coefficients fitted to the measurements.

## Calculation

Let S and R be the isolated source and receiver displacement fields. Use R906 spherical translation of the graph mean of R to define the incident scalar B at the source. The main calculation tapers B at physical radius 80±8. Let g be the finite source mask of radius 24, 48 or 80 with an identical clamped quintic width. A negative radius −10 gives g=0. Use the actual graph force f(X)=½(1+X)M[(1+X)²] in displacement coordinates. Solve from Y=0 and Y_t=0

    (∂tt−Δ)Y = −(1−g)[f(S+Y+λB)−f(S)] − g f(Y+λB).

The graph-constant incident scalar has zero graph force by itself. B is prescribed in the force terms. Its spatial cutoff is an intervention on the drive and does not require B to solve the free equation on the transition shell. The λ derivative at zero recovers the R927 masked tangent with the same cutoff. Compare each masked trajectory to the unmasked one at the same λ. The radial receiver in the main test is the original R927 tangent to the translated scalar mean of Y.

In the finite receiver control translate the scalar mean of S+Y, including the direct incident wave. Call this field C. Evolve the scattered receiver Z via

    (∂tt−Δ)Z = −[f(R+Z+C)−f(R)].

Compute the finite k2 phase from R+Z+C at the center and invert its isolated monotone phase calibration, without extrapolation. This is a one-return prescription. The initial source drive still uses the isolated R, and there is no repeated exchange. The finite oscillation phases and radial propagation are evolved internally. No nonlinear dipole, quadrupole or angular mixing is included. In particular, the spherical mean of a nonlinear force need not equal its value on the spherical mean.

## Rates

All entries below are modified minus unmodified rate shifts in ppm at D200. Each pair gives the 480–720 and 600–720 windows. The stated totals add the R923 linear dipole without refitting. The observations are combined-parity interventions at R36. No individual parity measurement was used to compute these corrections.

| Pair, radius | finite source + tangent receiver | finite source + finite receiver | total with dipole | measured minus total |
|---|---:|---:|---:|---:|
| M−W, 24 | −18.201, −42.324 | −18.204, −42.331 | −16.664, −38.810 | −1.670, −3.854 |
| M−W, 48 | −1.254, −2.478 | −1.254, −2.478 | +5.212, +8.178 | +.318, +.225 |
| M−W, 80 | −.061, −.065 | −.061, −.065 | +6.996, +11.332 | +.626, +.762 |
| P−W, 24 | — | −18.565, −43.135 | −16.995, −39.553 | −1.685, −3.854 |
| P−W, 48 | — | −1.278, −2.520 | +5.302, +8.293 | +.309, +.177 |
| P−W, 80 | — | −.062, −.063 | +7.118, +11.500 | +.623, +.734 |

The original M−W tangent plus dipole residual at radius 24 was −2.673 and −6.588 ppm. With the finite receiver and source the absolute errors decrease by 37.5% and 41.5%. At 48 the original +.213 and −.031 become +.318 and +.225. The residuals are similar across M and P, but they share the W reference, so they are not independent confirmations.

## Numerical and physical checks

* The nonlinear correction to the tangent at radius 24 is mostly even under reversal of the incident scalar amplitude at the source. Its even part is −1.110 and −3.040 ppm. The odd part is −17.092 and −39.285. This sign parity is distinct from the spatial reflection parity of R910. At 48 the even part is −.107 and −.263. At 80 it is below .001 in magnitude.
* At h=2, dt=.125 the normalized finite-source change at radius 24 differs from the matched local tangent by −.03056 ppm at λ=.01 and −.000306 at λ=.0001 over 600–720. This is the expected linear scaling of the correction after division by λ. The small-amplitude control uses the source-driving taper at 80 in both terms. At radius 80 comparing to the untapered R927 scalar tangent would obscure the nonlinear part. Sign and amplitude checks (`small.txt`).
* Changing h from 1 to 2 at fixed dt=.125 shifts the finite-source, tangent-receiver radius-24 result by less than .002 ppm. Halving dt at h=1 in the finite-receiver calculation shifts it by +.019 and +.042 ppm. The remaining radius-24 mismatch is much larger.
* With the finite receiver at h=2 removing the incident cutoff or moving it to 120 changes the two rates by under .00002 ppm relative to each other. The unrestricted 600–720 values are −42.333, −2.471 and −.0766 for 24, 48 and 80. Differences from the h=1 cutoff-80 result remain small on the scale of the discrepancy. These controls do not establish a uniform error bound.

Run `bash replay.sh` to regenerate the source-only (`source.txt`), finite receiver (`final.txt`) and small-amplitude (`small.txt`) summaries. Run `bash replay.sh full` to regenerate the trajectories. Source-only scores divide by λ. Their correction column subtracts the original unrestricted R927 scalar tangent, whereas small.txt uses the matched localized tangent. The final script reads the R927 measurement comparison for residuals.
