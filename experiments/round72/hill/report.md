# A prospective check of the magnetic-cell gain prediction

**The reduced oscillator predicted all nine held-out moving pilot gains at t=60 within 14.25%, with a median error of 10.34%.** Both amplitude and timestep controls passed the locked tolerances. Finite-time gain does not establish a sharp instability boundary for the full nonlinear graph.

## Prediction fixed before new simulations

The [R70 calculation](../../round70/robustrings/report.md) fit no parameters but was proposed after seeing tag gain at eight microscopic weights. Here [the protocol](preregister.md) and forecasts (`predicted.json`) were hashed before any of the present GPU runs. All nine weights are new to this pilot sweep. The .20890894205035 sample is also a parameter of interest in a different checkerboard model. The edge sample is fixed by the separable prediction rather than located from these trajectories.

For a Gaussian envelope approximation in proper time the neutral oscillator and the linearized lowest-cell tag obey

$$f''+(1.3-.1\log f^2) f=0,\quad y''+(1.1+κλ-.1\log f^2)y=0,$$

where $λ=1.0335520108566278$ is the computed period-five ground energy. At initial peak $f=1,f'=0$, the first zero is $τ≈1.357960417$. The two edge solutions proportional to $f'$ and f imply an open antiperiodic instability gap $0<κλ<.2$ in this continuous-time reduction. In particular the predicted upper edge is $κ_*=.193507436393294$. The [R70 proof](../../round70/robustrings/report.md) and [independent computation](../topband/pilot.py) refer to the reduction.

Forecasts use $y(0)=1,y'(0)=i\sqrt{1.3+.25λ}$ and evaluate $(|y|^2+|y'|^2)/(1+|y'(0)|^2)$ at proper time $t\sqrt{1-v^2/1.01}$. The same moving forecast is used for both amplitudes and timesteps. The model predicts a finite-time curve and a separate asymptotic spectral statement. In particular the predicted moving gain at the edge is about 13.88 at 60 and 52.88 at 120. Growth of a finite-time norm is possible for a marginal multiplier. Observed gain at a few times alone cannot locate a Floquet edge.

## Full nonlinear trajectories

Use the [R70 graph](../../round70/robustrings/report.md) of 150³ visible positions, 125 internal states, microscopic spacing .2 and physical side 30. Each microscopic right hop adds an axial unit to x and $3 x×e$ modulo five to the internal counter, while its fifth power leaves the counter unchanged. The scalar acceleration uses paired differences of weights κ and one respectively, plus $u(-1+.1\log\max(u^2,10^{-100}))$. All fields are free of routing and coupling switches.

The initial signal is the R70 neutral Gaussian oscillator plus three equal first magnetic harmonics at amplitude ε divided by $\sqrt{3}$. The launch uses κ=.25 for frequency, envelope and velocity preparation throughout. Velocity Verlet advances with the tested constant weight from the initial state. The half-step controls retain the same initial positions and velocities. The primary series uses v=.35, ε=.004. The smaller-amplitude controls use ε=.00004 at v=.35 and at rest. The time-step controls repeat five moving small-amplitude cases at .1. The smaller ε and different timestep are distinct perturbations. They need not diagnose the same source of error.

The measured tag power is the volume-weighted sum of the squared field and velocity after subtracting internal means at each visible site. Divide by its own launch value. The first-harmonic projection retains the six characters $±e_j$ on the internal vector. For a real field one may sum the three positive Fourier powers and double them. The fraction discarded, axial shares, signed quadrature area, aperture fraction, centroid motion and relative energy drift are separately recorded in results.json (`results.json`). No waveform fit enters the gain measurements.

## Locked decisions

At 60 the prediction passes only with median and maximum absolute relative error no larger than 20% and 50%, strictly decreasing measured gain as κ increases, and gain at the edge divided by gain at .20890894205035 exceeding 1.3. Relative error divides by measured power. At 120 only the two error thresholds apply to the accuracy test. At 30 and 90 they are descriptive. The table's “Accuracy pass” column always denotes the two error thresholds alone. The finite-time growth diagnostic, amplitude and timestep tolerances are separate.

κ | Pred 60 | Measured 60 | Small 60 | Pred 120 | Measured 120 | Small 120 | Small 120/60 | Half-step change at 60
---|---:|---:|---:|---:|---:|---:|---:|---:
0.1 | 74.356 | 67.387 | 67.527 | 7228.3 | 8787.1 | 9114.2 | 134.97 | 3.40%
0.16 | 38.135 | 33.38 | 33.401 | 1257 | 1393.9 | 1395 | 41.766 | —
0.18 | 22.339 | 19.769 | 19.771 | 267.53 | 283.78 | 282.83 | 14.305 | —
0.19 | 15.861 | 14.241 | 14.251 | 86.32 | 89.454 | 89.245 | 6.2621 | 1.44%
0.193507436 | 13.878 | 12.545 | 12.545 | 52.879 | 54.395 | 54.211 | 4.3212 | —
0.197 | 12.059 | 10.988 | 10.985 | 30.289 | 30.979 | 30.872 | 2.8102 | 0.89%
0.208908942 | 7.038 | 6.6682 | 6.6668 | 1.9751 | 2.1061 | 2.1009 | 0.31514 | 0.29%
0.22 | 3.9175 | 3.9271 | 3.9267 | 2.0841 | 1.9082 | 1.9107 | 0.48658 | 0.41%
0.27 | 1.2172 | 1.1061 | 1.1075 | 1.3933 | 1.3765 | 1.3791 | 1.2453 | —

### Forecast errors across the nine held-out couplings

Speed | Tag | Time | Median % | Worst % | Strict decline | Edge ratio | Accuracy pass
---:|---:|---:|---:|---:|---:|---:|---:
0.35 | 0.004 | 30 | 4.700 | 16.442 | True | 1.134 | True
0.35 | 0.004 | 60 | 10.341 | 14.247 | True | 1.8813 | True
0.35 | 0.004 | 90 | 17.231 | 19.341 | False | 4.7931 | True
0.35 | 0.004 | 120 | 5.727 | 17.739 | True | 25.827 | True
0.35 | 4e-05 | 30 | 4.718 | 16.301 | True | 1.1342 | True
0.35 | 4e-05 | 60 | 10.113 | 14.175 | True | 1.8818 | True
0.35 | 4e-05 | 90 | 17.205 | 19.276 | False | 4.7945 | True
0.35 | 4e-05 | 120 | 5.411 | 20.691 | True | 25.803 | True
0.0 | 4e-05 | 30 | 0.608 | 3.135 | True | 1.1659 | True
0.0 | 4e-05 | 60 | 4.814 | 6.493 | True | 2.0207 | True
0.0 | 4e-05 | 90 | 8.846 | 10.282 | False | 6.0754 | True
0.0 | 4e-05 | 120 | 10.835 | 15.623 | False | 42.326 | True

### Outcomes against the frozen criteria

All three t=60 groups passed all four criteria. The moving primary median and maximum errors were 10.34% and 14.25%. At the predicted edge the measured gain was 12.54, versus 6.67 at .20890894205035. The two smaller-amplitude groups passed independently. At 120 the accuracy criteria also passed in all three groups. At rest the measured gains were no longer strictly decreasing by then, which was not required at 120.

Across the nine moving cases a hundredfold reduction in amplitude changed measured gain by at most .207% at 60, relative to the smaller tag. Across five moving controls halving the timestep changed gain by at most 3.402%, relative to the half-step result. Both are below the specified 10% threshold. For the small moving tags, the ratios of power gain at 120 to gain at 60 exceed two at the first four weights and fall below one at .20890894205035 and .22 as predicted. At .27 the ratio rises to 1.245 even though the corresponding reduced mode is beyond the primary instability interval. A finite-time ratio does not itself classify asymptotic stability.

The maximum fraction outside the first harmonics up through 60 was .0252% for the primary launch, .000116% for the smaller moving launch and .000159% at rest. Up through 120 those numbers rise to 1.905%, .00124% and .00594%. Maximum relative energy drift sampled every five units over the full runs was .331%, .339% and 2.017% respectively. Every case is retained. The initial field is a pure first-harmonic tag plus neutral component. Its numerical velocity includes a nonlinear centering correction. This leaves an initial off-triple fraction around $2.11×10^{-9}$ for the primary launch. A preliminary replay assertion expected the full initial state to be pure. It was corrected to check the field component. All original data and locked score definitions are unchanged.

The held-out agreement supports the separable model as a predictor of this particular finite-time gain curve. The nine weights were chosen around a predicted feature. They are not a random sample of all weights. The perturbative model describes no routing, and these results alone say nothing about product recovery. The asymptotic gap of the full nonlinear graph remains unestablished.

## Why increasing gain can weaken a signed reading

The following diagnostic was added after the first power traces. It uses the separately archived Fourier quadrature areas and does not affect the locked tests. The argument concerns the whole box. A spatial aperture can exchange current with its exterior.

Use the complex coefficients a and b of field and velocity for the three first axial harmonics, with Fourier convention $e^{+2πi z_j/5}$ in the coefficient sum. In the linearization about any internally neutral time-dependent field, each harmonic sees an independent operator made of a Hermitian magnetic stencil and a real diagonal potential. A velocity kick $b\to b+sHa$ does not change $\operatorname{Im}\langle a,b\rangle$, since $\langle a,Ha\rangle$ is real. A drift $a\to a+sb$ preserves it as well. Thus the summed area Q of these modes, including the factor of two for real conjugate modes, is invariant under linearized Verlet even for changing H. This proof requires a defined derivative along the neutral trajectory. The log force at its cutoff may instead be treated as a chosen real diagonal in the linear surrogate.

For the exact nonlinear state let T be total non-neutral phase-space power, $T_1$ the power in these first harmonics, and $S$ a simultaneous positive unit shift of the three internal counters in the argument. The normalized ideal temporal pairing is $J=\sum (u S p-p S u)/T$ after removing the mean. Its first-mode contribution is $2\sin(2π/5)Q/T$. Orthogonal Fourier projections commute with S, and S and a phase-plane quarter turn are norm preserving. The absolute contribution from all other harmonics is bounded by $(T-T_1)/T$. In particular,

$$\left|J(t)-\frac{2\sin(2π/5)Q(0)}{T(t)}\right|
\;≤\; \frac{2\sin(2π/5)|Q(t)-Q(0)|}{T(t)}+1-\frac{T_1(t)}{T(t)}.$$

A large power gain with conserved Q makes the sign-sensitive channel small, even if phase coherence within the triple remains good. This controls the ideal shifted pilot only. It is not a bound on actual command errors. [area.py](area.py) evaluates the bound in the nonlinear data, where mode coupling can change Q.

At 60 the largest relative area drift for the primary moving trials is .0752% and all nine negative ideal signs are certified by the leakage bound on recorded data. With the smaller amplitude the drift falls below .00041%. At 120 the primary drift reaches 72.5% and only seven signs retain a certificate. This does not imply a reversal in the other two. All nine smaller-amplitude cases retain a negative-sign certificate at 120, but the weakest lower bound on magnitude is only about .000087. The area diagnostic uses double-precision observations rather than interval arithmetic.

## Supplementary timestep check

The 2% sampled energy drift at rest prompted [four additional trajectories](followup.md) outside the original score. Both rows preserve the exact initial state across timesteps. Compare the drift magnitudes and the tag gains at both times.

Case | dt | Max energy drift | Gain 60 | Gain 120
---|---:|---:|---:|---:
Rest, .208908942 | .2 | 2.016% | 6.231 | 1.337
Rest, .208908942 | .1 | .515% | 6.039 | 1.351
Rest, .208908942 | .05 | .083% | 6.015 | 1.340
Moving primary, .10 | .2 | .247% | 67.39 | 8,787
Moving primary, .10 | .1 | .063% | 65.22 | 8,306
Moving primary, .10 | .05 | .014% | 65.67 | 8,295

The sampled drift drops under refinement. Both gains change by less than 1% between the two finest steps in these selected cases. This does not establish a uniform error bound at every weight or remove the remaining spatial discretization. The [secondary replay](secondary.py) uses the same kernels. Its optional GPU argument regenerates only the extra trajectories.

## Reproduction

From this directory with Python 3 and the standard library, verify the locked forecast before recomputing it.

```sh
shasum -a 256 -c forecasts.sha256
python3 predictions.py
python3 run.py
python3 area.py
python3 secondary.py
python3 tabulate.py
shasum -a 256 -c checksums.txt
```

The archived measurements (`samples.txt`) include one row every five units per trajectory. The columns are index, κ, speed, amplitude, timestep, time, doubled Hamiltonian, non-neutral field and velocity powers, projected first-harmonic field and velocity powers, signed Fourier quadrature area, neutral power, radius-six tag power, axial cosine and sine first moments and three individual axial first-harmonic powers. The forecast script uses quarter-cycle quadrature with 1,024 and 4,096 substeps and checks agreement of predicted gains. [hill.py](hill.py) is the R70 integrator and the new prediction grid is defined by [predictions.py](predictions.py).

The standalone [wave.cu](wave.cu) includes all kernels. A fresh run via [gpu.py](gpu.py) requires the authorized SSH alias cloudml, GPU index 3 with over 24,000 MiB free and CUDA SM90 support. It replaces the measurement archive on success. Replaying archived diagnostics is distinct from regenerating the full fields. The finite periodic grid, classical external initialization, finite duration and selected first harmonics constrain what can be inferred.
