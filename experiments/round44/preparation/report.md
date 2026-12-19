# Can better initial data make these two clocks agree?

The same two clocks still disagree after boosting their entire simulated rest history and tuning the launch to achieve the desired measured speed. At speed 0.4 the resulting carrier and tag rates are 0.91275 and 0.91142 relative to rest. The relativistic benchmark is 0.91651. The residuals survive these particular preparation controls. Their exact size depends on the time window.

## What changed

The experiment reuses the full real-field integrator and clock readout from round 43. One periodic graph has lengths 20, 20, 121 and 5 along x, y, w and residue r. The y step adds x to r. The field obeys the centered step-0.2 equation u'' = Δu − u + 0.1 u log(u²) using the six graph neighbors, with log argument floored at 1e−100. A localized real oscillation has a 1% internal modulation in the first residue harmonic. Both phases come from this field.

The original launch samples a continuum Gaussian multiplied by a real nonlinear oscillator, plus a modulated Gaussian with a prescribed sinusoidal phase. That form neglects how the tag responds to the carrier before the initial time. Here we first evolve the identical stationary initial data both forward and backward using the nonlinear graph recurrence. For each moving slice t = 0 and −0.2, interpolate all five residues of this rest solution at

    W = γ(w − vt),    S = γ(t − vw),    γ = 1/√(1 − v²).

Use tensor-product Lagrange interpolation with four, six or eight samples per axis in w and time. Set the remote tail beyond |W| = 55 to zero. The map assumes a continuum boost only for initialization. The subsequent 600 steps are free. A boost of a lattice history need not solve the lattice equation exactly.

The circular centroid X comes from the sum of squared centered velocities, (1.1 − 0.1 log u²)u² and half the sum of squared differences to neighbors. Record it once per time unit. At this moving center on the w axis, interpolate the field cubically and unwrap the angles of the mean of u − i u'/√1.3 and of the first Fourier coefficient across r. Fit each phase against time by least squares and divide by its own stationary slope over the same window. The comparison P averages √(1 − ΔX²) over unit intervals taking wave speed one. The differential is the tag ratio minus the carrier ratio. It uses no predicted P.

## Results over 120 time units

| Initial data | Launch | Measured speed | P | Carrier | Tag | Differential |
|---|---:|---:|---:|---:|---:|---:|
| Analytic | .400000 | .372982 | .927828 | .924954 | .924155 | −.000799 |
| Rest history 4 | .400000 | .373636 | .927564 | .924618 | .923761 | −.000858 |
| Rest history 6 | .400000 | .373626 | .927569 | .924629 | .923775 | −.000854 |
| Rest history 8 | .400000 | .373625 | .927569 | .924630 | .923776 | −.000854 |
| Analytic | .434445 | .400000 | .916506 | .912806 | .911420 | −.001386 |
| Rest history 6 | .433634 | .400000 | .916506 | .912752 | .911424 | −.001329 |

The last two launches use two secant steps starting at 0.4 and 0.435 to target the endpoint speed (X(120) − X(0))/120. Only positions enter calibration. The six-to-eight sample change in the tag ratio at launch 0.4 is below 0.000002. This checks interpolation sensitivity on the same lattice.

At matched speed the tag retains at least 95.5% of its nonuniform squared field and velocity weight inside radius five in both runs. Fitting only times 60 through 120 gives differentials −0.003663 and −0.003752. The two readouts share the tracker and can respond differently to waveform change. Their separation is a finite-window observation. A constant asymptotic difference remains unestablished.

## Energy check

The summed tracking weight H is twice the continuous-time energy discretized in space. Its maximum sampled change relative to its starting value reaches 1.98% at rest, 0.56% and 0.55% for the original and six-sample launches at 0.4, and 0.29% and 0.28% at matched speed. At matched speed H(0) divided by the resting H(0) exceeds the measured-speed Lorentz factor by 0.24% and 0.39%. Using the ratio of time averages gives 1.10% and 1.26%. The step scheme does not exactly conserve this diagnostic. These shifts limit claims about energy transformation and cannot be interpreted directly as phase error bounds.

Run python3 run.py with a C++17 compiler. The 13 configurations in results.json give transverse length, launch parameter, inverse step, tag amplitude, tag frequency multiplier, carrier flag and interpolation sample count (zero for the analytic launch). The script includes every calibration trial, late-window fits and alternate centroids. A repeated run reproduced the JSON byte for byte.
