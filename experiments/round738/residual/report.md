# R738 · Velocity changes do not explain the amplitude shift

**The moving packet slows in phase, but the resting packet slows more.** At amplitude .03, matching the measured speed makes the discrepancy from the weak prediction larger. A two-field model retaining the nonlinear feedback of the neutral scalar on the charged packet accounts for most of the shift. These results compare different preparations of dispersing fields. They do not establish an intrinsic change in proper time.

## Kinematic and detector checks

I applied the [R735](../../round735/local/report.md) detectors to all 64 [R732](../../round732/amplitude/report.md) projections. Each calibrated moving rate f is divided by that species' measured stationary rate g, with f₀,g₀ from finite-width weak Fourier theory. For each detector there are two velocity checks. The plane correction is the change in sqrt(1−v²/c²) between observed and weak speed. The finite-width check solves for a nearby weak winding giving exactly the measured speed, with the same width, initial rotation, temporal filter and detector. The latter uses speed as input and does not fit frequency or phase. All detector states and local root solves returned valid estimates. No claim of unique global winding inversion is needed.

At A=.03 and h=.004, the balanced centroid speed increases from .533725 to .537775 in species 1 and .533701 to .537838 in species 2. The measured ratio changes, plane-only predictions and residuals after finite velocity matching are

| Detector | Observed change 1 / 2 | Plane speed change 1 / 2 | Residual at matched weak speed 1 / 2 |
|---|---:|---:|---:|
| Centroid | +.011938 / +.010446 | −.006476 / −.006615 | +.018433 / +.017080 |
| Moving peak | +.012278 / +.011596 | −.006252 / −.005607 | +.018432 / +.017089 |
| Stationary gates | +.027968 / +.028092 | +.002208 / +.003334 | +.025814 / +.024903 |

The first two matched residuals differ by less than .000009. Their stationary-gate counterparts use different event times and are more sensitive to local intensity maxima. For the weak .001 case the gate residual can differ by .00296 between matched uniform and tour records. At .03 the uniform centroid matched residuals are .018413 and .017072. The amplitude shift is shared by both media. See all measurements (`shift.csv`).

## Same path and rest controls

Sample the weak packet phase along the **observed nonlinear centroid path**, giving rate f*. Then the original shift is exactly

    f/g − f₀/g₀ = (f*−f₀)/g₀ + (f−f*)/g₀ + f(1/g−1/g₀).

| A=.03, balanced h=.004 | Path alone | Moving field at same path | Rest denominator | Total |
|---|---:|---:|---:|---:|
| Species 1 | −.006410 | −.016505 | +.034853 | +.011938 |
| Species 2 | −.006547 | −.017616 | +.034609 | +.010446 |

The actual stationary rates fell from .362237 and .418795 to .343451 and .397184. Conversely, tracking the nonlinear field along the weak trajectory leaves positive residuals .018540 and .017151. The window check (`paths.csv`) gives total shifts .006760 and .006596 in the first half, .017358 and .014471 in the second. The packets evolve appreciably, so the time window matters.

## Independent feedback test

In the homogeneous medium the y-independent 25-channel sector is invariant. The [CPU solver](feedback.cpp) repeats the native nonlinear force with fourth-order spatial derivatives and leapfrog time steps. It also tests the [reduced system](feedback.md) for displacement s + Re(U Z) where U is the unit RMS eigenvector, m² its eigenvalue, and s the mean over internal labels.

    s_tt = c² s_xx − (1+s)m² |Z|²/2
    Z_tt = c² Z_xx − (1+s)² m² Z

The mean force at lowest charged order follows from averaging −(1+X)M(2X+X²)/2 over internal labels. Here X denotes displacement and M the internal Laplacian divided by eight. The mean-square of Re(U Z) is |Z|²/2. Terms linear in that charged field acquire the factor (1+s)². This truncation omits other harmonics and direct charged cubic forces. A separate perturbative version drives s by the linear Z, then adds only the first charged correction forced by −2m²sZ. Another control projects the mean acceleration out of the full 25-channel force. These are diagnostic changes to the equations.

| A=.03, homogeneous | Species 1 ratio shift | Species 2 ratio shift |
|---|---:|---:|
| Archived R732, h=.004 | .01189656 | .01040422 |
| Full CPU, h=.08 dt=.008 | .01189526 | .01040250 |
| Suppress scalar | −.00004887 | −.00029891 |
| Scalar feedback only | .01188579 | .01059629 |
| First charged correction only | .01901273 | .02032985 |

The full CPU shifts agree within .00000173. Halving the CPU step at h=.08 changes them by less than .0000042. The full scalar minima over the domain and time samples are −.1281 and −.1248 at rest, −.0751 and −.0777 in motion. Scalar feedback alone leaves a differential residual about .000203 out of .001492. It explains most of the effect but does not identify the missing channels separately. The first perturbative correction already overpredicts the shift at .03. See CPU series (`feedback.csv`) and refinement summary (`summary.txt`).

These were independent rest and moving Gaussian launches with a shared coordinate-time window, not Lorentz-related initial data or matched proper ages. The next discriminating test is a boosted slice of a single evolving nonlinear solution including its scalar. Run `sh run.sh` here with the R732 projections, project Python environment and clang++. The submodels here use only CPU.
