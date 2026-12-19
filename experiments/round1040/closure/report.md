# R1040 · Motion-only compensation of the three-pulse return

**Recommend weights (1, −1.974, .991) at the original 240, 450 and 660, width 120, both signs of .008, screened incident field and the same site B P clock.** The [frozen proposal](protocol.md) changes only the last two pulse strengths. It uses an earlier trial's motion and no age fit. It should restore the relative position and velocity within the specified tolerances in this medium. It deliberately spoils closure in the uniform medium. It also changes the predicted scalar exposure.

## Measurements and choice of weights

The trajectory calculations (`motion.txt`) use displacements in units of c=.71276819 and speeds as fractions of c. R36 axial tracking is primary. Subtract the matching no-pulse trajectory first. Velocities are straight-line fits over 800–960. The reported values for R947 use the positive branch. The arithmetic odd and even terms are half difference and half sum.

| P record | x450 | x960 | velocity ×10⁶ |
|---|---:|---:|---:|
| Uniform R947 homogeneous point | 1.529768 | .002389 | 4.684 |
| Uniform R947 full body | 1.502197 | .005766 | 14.593 |
| Arithmetic R998 original plus | 1.475831 | −.074904 | −114.247 |
| Arithmetic R1006 screened plus | 1.476010 | −.074815 | −114.151 |
| R1006 minus | −1.475210 | .089042 | 148.222 |
| R1006 odd | 1.475610 | −.081929 | −131.187 |
| R1006 even | .000400 | .007114 | 17.036 |
| R1006 volume odd | 1.456660 | −.083354 | −101.825 |

The original return miss is much larger than the shift predicted by a scalar point moving in the arithmetic free wave. Its fitted odd velocity is +4.225×10⁻⁶ and endpoint +.001992. The screened and original plus launches differ in endpoint by .000089 and in speed by only .096×10⁻⁶. This disfavors a large direct contribution from choosing that incident corrector.

For small changes a,b to weights two and three, normalized gradient kicks give

    Δv = .008(a+b),    Δx960 = .008(510a+300b).

The determinant is nonzero because the kicks arrive 210 apart. To cancel the odd residual exactly in this linear design would take a≈.02534 and b≈−.00895. Use the frozen rounded proposal a=.026 and b=−.009. It adds .000136 to velocity and .08448 to position on the positive branch, with opposite changes on the negative branch. The R1006 even residual is already below thresholds. At leading order retiming alone preserves the sum of kicks, hence cannot repair both defects. An adjustment of one weight alone cannot satisfy both equalities here either.

| R1041 motion prediction | x960 plus | x960 minus | speed plus ×10⁶ | speed minus ×10⁶ |
|---|---:|---:|---:|---:|
| Frozen kick estimate | +.009665 | +.004562 | +21.85 | +12.22 |
| Single-pulse response applied to change | +.007303 | +.006925 | +11.23 | +22.85 |
| Free-wave point response applied to change | +.008788 | +.005464 | +19.86 | +14.28 |

The R36 requirements are |x960|<.03, |v|<.00005 and x450 within 5% of signed 1.529768. Expected x450 change is about .002 signed. The volume plus velocity is marginal, +51.91×10⁻⁶ in the simplest estimate and +41.29×10⁻⁶ using the axial single-pulse response to the change. Numeric tolerance at one observation time and a fitted relative speed leave open the actual late force and the position of the rest clock. Absolute return to the launch site is a different question.

## Can the original miss be predicted without the three-pulse measurements?

[Retrospective model](mechanism.md). Estimate a local restoring coefficient with the R990 single-pulse displacement relative to rest and the matching uniform R945 single impulse. For a uniform displacement trace u, use the analytic pulse integral S to add the acoustic advance to the ideal part of the motion. For a pulse of weight w, center τ, width d,

    S(t;τ,d)=.008 [d s⁴(2.5−3s+s²) + max(0,t−τ−d/2)],
    s=clip(.5+(t−τ)/d,0,1),
    U=u+Σ w [S(t;λτ,λd)−S(t;τ,d)],   λ=c/.718650126.

This preserves the measured uniform body's departure from the point model. Write J for two integrations from zero. A reduced model of relative position is x=gU−κJx. Fit the R990 odd track to gU−gκJU over 400–680, then predict the three-pulse track using the analogous R947 U with iterations through (−κJ)³. No three-pulse outcome enters the two fitted coefficients. The data were already known when choosing this diagnostic.

- g=.997494, κ=5.833×10⁻⁷. Predicted odd x450=1.476533, x960=−.095207, velocity −175.797×10⁻⁶. Over 800–960 the trajectory RMS error (`local.txt`) falls from .07646 for gain alone to .00988. Omitting the acoustic advance gives x960=−.17167. Replacing R990 by the recentered R1004 gives −.09542. R969 at A gives opposite κ=−2.177×10⁻⁷ and predicts +.04490, motivating a separate test at A.
- Alternative estimate (`curvature.txt`). Fit quadratic positions to R945 and R990 over 480–680, then set κ=(a_uniform−a_arithmetic)/x_arithmetic using the midpoint position. This gives 4.805×10⁻⁷. Keeping the original gain, x450=1.477890, x960=−.077818 and velocity −143.884×10⁻⁶. Across 400–560 and 560–720 κ varies from 5.14 to 3.86×10⁻⁷. A rigid restoring coefficient is a useful approximation and does not identify a microscopic pinning force.
- R943 phase demodulation is used only for estimating position. No phase rate or clock error drives the design. Phase-free checks (`checks.txt`) use polynomial smoothing of raw positions over 33–97 frames, giving B κ=(5.21–5.31)×10⁻⁷ and A κ≈−2.13×10⁻⁷. The 33-frame endpoint estimate alone would slightly miss the negative-branch position criterion (.0311), illustrating detector sensitivity.

## Exposure changes

The sum of weights is +.017. The far axial plateaus have magnitude .000068 with opposite signs. In the R969 boundary convention these are constant initial end values. The compensated train is no longer compact in its displacement. It still has compact gradients, and the two sides cancel exactly at the center in a homogeneous medium. A small plateau cannot simply be added to the late center shift.

Scalar calculation (`scalar.txt`). I recomputed the incident-only nonlinear 125-label solution through 960 using the R1003 screened setup at h=.04, dt=.02 and radius 1430, preserving the original preparation box and retaining only the label means at 13 probes. Mean age is the average cumulative excess over 880–960 in microtime. For each launch the matched diagnostic samples the arithmetic free field on that launch's own uniform point trajectory, with its speed factor. The arithmetic point ODE uses five spatial probes at stride 2 and evolving velocity.

| Quantity | Original | Compensated | Change |
|---|---:|---:|---:|
| Uniform point age | 10943.14 | 10640.06 | −303.08 |
| Rest free scalar even | −2537.50 | −2486.33 | +51.18 |
| Rest free scalar odd | 1144.82 | 1147.09 | +2.26 |
| Matched scalar even | 18913.30 | 18381.20 | −532.10 |
| Matched total even | 7976.67 | 7736.11 | −240.57 |
| Matched total odd | 1148.70 | 1150.89 | +2.19 |
| Arithmetic point ODE even | 8002.88 | 7762.07 | −240.81 |
| Arithmetic point ODE odd | 1145.63 | 1147.94 | +2.31 |

In the uniform point model the corrected x450=1.531720, x960=.086823 and late velocity .000140605. The incident-wave arithmetic point also misses closure in isolation. The change counters the finite body's existing miss.

A secondary calculation (`along.txt`) uses the earlier R1006 motion plus the predicted trajectory increment and includes the measured motion of the unforced reference clock. Integrating (1+m)√[(1−v²)/(1−v_rest²)]−1 yields prospective changes −141.81 and −320.53 microtime, or −231.17 even and +89.36 odd. Varying the derivative smoothing from 41 to 101 moves either change by under one microtime. These calculations neglect clock deformation and self fields. They predict a differential exposure, with no absolute clock calibration.

Preparation transfer (`cross.txt`) applies free-field trajectory differences to R1006. It forecasts R998 minus x450=−1.475043, x960=.089000, speed +148.338×10⁻⁶. This branch and the new R1041 trial were unavailable at the forecast freeze (`forecast.sha256`). Run sh replay.sh here to update available motion scores (`verified.txt`), or sh replay.sh full to regenerate both free waves first. The primary protocol and estimates are separate from later mechanistic checks.

### Follow-up on original R998

The previously unseen minus P record arrived after the forecast. Measured x450=−1.475007, x960=.089039 and fitted speed +148.420×10⁻⁶, versus −1.475043, .089000 and +148.338×10⁻⁶. The screened preparation changed the large miss by less than .0001 in position and .2×10⁻⁶ in fitted speed on both branches.
