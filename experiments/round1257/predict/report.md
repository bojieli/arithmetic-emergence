# R1257 · Predicting the second cycle delay at two new equilibrium scales

**Delay the second cycle by 510 at scale .8 and by 266 at scale 1.2.** These settings minimize the predicted sign-odd ordinary age RMS over times 1200–3072. Both predictions were frozen (`forecast.sha256`) before inspecting any new nonlinear outcomes. They are transfer tests of the [R1250 tangent](../../round1250/susceptibility/report.md) in the R1247 reduced model.

## Forecast

Use the same 96-unit quintic rise starting at 112 and fall starting at 368. Superpose two copies starting D time units apart. Both have amplitude +.01 for the positive launch and −.01 for the negative launch. The incident integrated shift has magnitude 5.12 after both cycles, independent of D. Read the first radial node using the forward filter and use each mode's own matched rest calibration. For each sign subtract the integrated incident age, then take half the positive-minus-negative residual. The primary table (`primary.csv`) predicts the RMS of this odd component in ordinary time units.

| Scale | Single .02 | D=360 | D=720 | Original optimum D=354 | Weak-binding estimate | New optimum |
|---|---:|---:|---:|---:|---:|---:|
| .8 | .032501 | .014066 | .018468 | .014589 | .005403 at 562.5 | **.002354 at 510** |
| 1.2 | .038030 | .019923 | .017859 | .018787 | .004129 at 250 | **.002065 at 266** |

The optimum corresponds to 7.24% or 5.43% of the single-cycle RMS. For an independent comparison the weak-binding estimate uses D=360/scale². This scaling would follow from a fixed shape whose characteristic binding energy varies quadratically with the integrated amplitude scale. The exact reduced equilibria depart from that limiting hypothesis.

At the chosen delays the largest absolute errors on 32-unit laboratory intervals over the same window are

| Scale | Ordinary ppm | Central ppm | Central minus ordinary ppm |
|---|---:|---:|---:|
| .8 | 38.08 | 59.18 | 92.88 |
| 1.2 | 59.13 | 108.95 | 167.87 |

The ordinary RMS objective is specific. For example, at scale 1.2 the delay 250 produces *smaller* central and differential RMS than 266, even though the ordinary RMS doubles. The tangent cannot predict the common even shift or certify retention.

## Prediction method

Use [R1249 equilibrium(scale)](../../round1249/exact/exact.py) with the norm integral of **each** mode multiplied by the indicated scale. The resulting ordinary and central angular frequencies are .3995118465 and .3467791968 for .8, and .3846275873 and .3350490244 for 1.2. They fix the co-rotating tangent equations and readout. The undriven equilibrium is stationary in that frame. Let y(t) be the single .02 tangent age residual including the subtraction of the ideal incident age. By time invariance and linearity the two-copy forecast is [y(t)+y(t−D)]/2. Its response to a sinusoid of angular frequency Ω is attenuated by |cos(ΩD/2)|. This motivates the half-period choice.

The start at finite time approximates time-translation invariance of an incoming spherical wave with the leading front initially at 112c. Superposition of recorded responses neglects the weak earlier interaction of a delayed front with the far tail. The [search](scores.py) evaluates every D from 0 to 720 on a half-unit grid. All delays finish both returns before the scoring window. Each scale has a single local RMS minimum on the grid. For the reference scale 1 the same scoring of R1250 selects 354 against the earlier trial 360. The ordinary age residual's Hann-windowed spectral maxima on 512–3072 give approximate half-periods 504 and 269. Only a few cycles fit, so the interpolated spectra should not be treated as accurate normal-mode frequencies.

## Numerical sensitivity

The [solver](cut.cpp) uses h=.25, dt=h/4 and the corrected discrete potential of R1250 only where rA exceeds 10⁻⁸. The exterior scalar has its equilibrium Coulomb continuation. Comparing the default boundary-value domain X=44 with X=60 gives the same delays and RMS changes below 3×10⁻¹⁰. At h=.5 the minima move to 510 and 266.5 respectively. The maximum potential discrepancy (`checks.csv`) at X=44, h=.25 is below 4.4×10⁻⁶. Fractional tangent charge errors stay below 5.3×10⁻¹². All predictions (`predictions.csv`) include those controls.

A post-forecast window check (`window.log`) gives lag ranges 498.5–521 and 262–270 within 10% of the minimum on 1200–3072. Changing the window to 1800–3000 moves the optima to 504.5 and 270. The reported delays are finite-window targets.

Run `sh replay.sh` to verify the [protocol](protocol.md) and score the archived responses. The full version `sh replay.sh full` recomputes the six local CPU trajectories. Use `shasum -a 256 -c forecast.sha256` on the original archive to verify the prospective records.
