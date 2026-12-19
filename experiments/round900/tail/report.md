# R900 | Does exterior curvature forcing reach the central clock?

I decomposed the R885 linearized radial source into smooth radial pieces while retaining the full receiver Hessian and graph propagation. The source multiplier is a clamped quintic transition of width 40 centered at radius R. Inner response is computed by subtracting the directly evolved outer response from R885. Independent inner runs for M at s=1,4,32,64 check closure. This is a source decomposition, not two independent physical receivers. Central timing uses the R885 phase and carrier estimator.

## Main split, R=160

At h=4, dt=.125, gate 30000, the outer source is small for short pulses. Values are carrier shift in ppm, phase intercept in microtime, and RMS phase response in microtime.

| state, s | all carrier | outer carrier | inner carrier | all phase | outer phase | outer RMS / all RMS |
|---|---:|---:|---:|---:|---:|---:|
| M, 1 | 1.4547 | .00019 | 1.4545 | 554.82 | .049 | .00284 |
| M, 4 | 1.6255 | −.00449 | 1.6300 | 1303.1 | 2.73 | .00547 |
| M, 12 | −.01155 | .00749 | −.01903 | −1900.7 | 2.76 | .0232 |
| M, 32 | .01693 | −.00409 | .02102 | −159.34 | 13.27 | .351 |
| M, 64 | .00275 | .00479 | −.00204 | −40.83 | −23.31 | .834 |
| P, 32 | −.08513 | −.00009 | −.08504 | −149.2 | 5.18 | .0631 |
| W, 32 | .1134 | −.02370 | .1371 | 268.22 | 12.83 | .0451 |

For M at s=32 the outer source contributes 35% of the RMS timing response while the total response is close to a carrier notch. At s=64 the baseline outer RMS grows from 34.9 to 94.7 microtime while all-source RMS grows from 99.6 to 113.6. Outer phase intercept changes from +13.27 to −23.31 microtime. RMS ratios describe amplitudes. The inner and outer responses can interfere so these ratios can exceed one. P and W retain predominantly inner responses at s=32.

## Cutoff and discretization controls

For M, s=32, the outer RMS fraction is .426 at R=100, .310 at R=240 and .126 at R=480. The outer phase intercepts are 5.29, 25.82 and 2.29 microtime respectively. The all-source values do not change because inner plus outer is an exact source partition. Fine controls give outer fractions .348 at h=2, dt=.125 and .340 at h=4, dt=.0625, compared with .351 at h=4, dt=.125. This s=32 fraction varies by about one percentage point. At s=64 the M outer RMS fraction varies from .806 to 1.210 under the same tests. The all-source and outer carrier shifts both change sign across refinements. Neither sign is resolved. Widening the R=160 transition to 120 gives M outer fractions .337 and .768 at s=32 and 64.

The outer source gate remains at 30000, beyond every endpoint. Increasing the active domain margin from 145 to 300 gives no visible change to five significant figures for M s=32,64. The R885 reference gate of 10000 for s≤32 also exceeds the last time when the drive can overlap the active return cone. Closure residuals of the sum of inner and outer carrier responses are below 4e−9 ppm in saved records and phase reconstruction error is below 7e−9 microradians.

## Interpretation and limit

The exterior tail can materially affect measured phase near transform zeros even when its potential-energy fraction is small. The effect is mediated by propagation and interference. The decomposition does not show that exterior radiation permanently changes the central carrier. It shows that a whole-space moment estimate cannot be replaced by a core energy estimate without controlling the outgoing channel.

For fixed receiver size and increasing pulse duration, a uniform adiabatic conclusion requires a bound on the propagator from exterior source support to the clock readout, or an outgoing-flux estimate that decays with duration. These finite records provide no such asymptotic bound. The graph Hessian remains active everywhere in every run, so the result is not a direct local effect at the center.

## Reproduction

`bash launch.sh` runs the main split. `bash controls.sh` runs cutoff, active margin, width and resolution controls. `measure.py` writes `records.csv`. `protocol.md` specifies the source and windows. All calculations are local CPU runs with the R885 source and R858 folded profiles.
