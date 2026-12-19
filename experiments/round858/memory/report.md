# R858 | Long response to a closed neutral pulse

**The clock difference rings and also has a smaller drift.** The original +17 ppm M−W rate is a short segment of a changing signal. In the radial theory, it reverses sign twice by t=1260. The oscillation periods track the breathing of the isolated receivers. A smaller rate difference of order 1–2 ppm remains on average through t=8640, with significant dependence on the measurement interval. Persistence at infinite time is unresolved.

![Individual receiver ages and rates](memory.svg)

Top curves show excess age after removing the common time shift, with a 65-sample Savitzky–Golay smooth for display. Bottom curves show successive unsmoothed least-squares rates. Calculations are homogeneous continuum predictions using the R843 radial curvature identity. The finite-amplitude spherical tests below are separate from the planar experiments.

## Two frozen predictions

The R850 pulse is a neutral quintic down-step of magnitude .0031655 at 300 and an equal return at 420, both 60 units wide. Its center trace is zero from 450 on. The common first-order time displacement remains −.37986. This cancels from differential age. Rates in ppm are straight-line fits with both endpoints included. Differential ages below are in microtime.

| Receiver difference | interval | frozen rate | purpose |
|---|---|---:|---|
| M−W | 720–900 | −25.3850 | R860 |
| M−W | 900–1080 | −17.7723 | R860 |
| P−W | 720–900 | −20.7785 | third profile |
| P−W | 900–1080 | −29.8006 | third profile |
| M−W | 420–600 | +12.1614 | R864 earlier pulse |
| M−W | 540–720 | −18.0590 | R864 earlier pulse |

The first four use h=1, dt=.125. M−W ages at 720, 900 and 1080 are +4744, +262 and −2849. The frozen files are listed in freeze.sha256. The last two use an earlier pulse centered at 180 and 300, leaving the initial support clear of the receiver. early.sha256 records the complete trajectory in early_trajectory.txt. At t=420, 540, 600 and 720 the predicted differences are +1494, +3839, +3632 and +746. Simply translating the response of the original pulse gives +16.626 and −14.097 ppm. Its trajectory differs from recomputing the earlier pulse by 981 RMS over 420–720. The launch preparation is nonstationary, so the two operations are physically different. Time-step halving gives +12.184 and −17.992.

The R850 record later gave +17.258 ppm over 540–720 and +9.301 over 600–720. The original R843 curvature predictions were +16.623 and +8.574. Using the longer record here gives +16.626 for the first slope. A short spline endpoint can perturb the final samples. R860 and R864 scores belong to their own rounds.

## Mechanism and stability

Use the same 125-component profiles as R791. Let F denote the isolated solution including vacuum, f(F)=F M(F²)/2 with M the native graph Laplacian divided by 8. In radial coordinate r=physical radius/c solve

    (∂tt − Δ + Df(F))ψ = [b(t+r)+b(t−r)−2B(t,r)] f(F),
    B(t,r) = [a(t+r)−a(t−r)]/(2r),   a′=b.

Here b is the analytic pulse. The R843 monopole identity leaves this driving term after extracting conformal dilation and time shift. Start ψ and its time derivative at zero. Use the variation of the counter-k2 phase from consecutive unit-spaced complex vector overlaps and invert the isolated phase using its spline derivative. The response is evaluated only at the center. Correlated finite-time curves are used directly, without interpreting successive samples as independent observations.

The longest integrations run to t=8640 at h=2, dt=.125 and .0625. The 180-unit rate changes sign 9, 23 and 22 times for W, M and P at both time steps. Fit the 81-sample smoothed isolated center norm over 540–4320 by a constant, a linear term and one sinusoid, searching periods near 450–2300. Fix that period for each receiver and regress its unsmoothed age over 540–8640. This uses an independent observable to determine the period. Below, the first number uses dt=.125 and the second dt=.0625.

| Receiver | isolated period | amplitude in microtime | drift in ppm | residual RMS / age SD |
|---|---:|---:|---:|---:|
| W | 1734 / 1734 | 1514 / 1513 | −.199 / −.194 | .080 / .080 |
| M | 704 / 704 | 3157 / 3060 | +1.633 / +1.510 | .169 / .141 |
| P | 725 / 727 | 4458 / 4431 | +1.416 / +1.368 | .167 / .153 |

Allowing the age periods to vary freely gives 1725, 705 and 727 at dt=.125. In a retrospective time split, fitting amplitudes and drifts through 4320 and evaluating from 4320 through 8640 gives RMS errors 188, 1733 and 976, versus 1583, 2953 and 3248 with a linear fit alone. M's drift is less stable than its period. Its raw slope over the full interval is +1.63 ppm and over 4320–8640 is +2.41 ppm. A steady nonzero asymptotic shift cannot be inferred from these fits.

Additional controls:

* The rate of excess age anticorrelates with the perturbation of the center k2 norm. Using 201-sample, cubic Savitzky–Golay derivative and smoothing gives correlations −.976, −.936 and −.946. Smoothing widths 81 and 361 retain correlations below −.93. A coefficient estimated from each isolated receiver's own frequency versus norm in 720–4140 predicts late rate variations from perturbed norm alone with RMS error 26%, 38%, 34% of the true rate RMS. This is evidence of breathing dynamics and does not uniquely determine an eigenmode.
* The instantaneous complex phase variation Im⟨Z,δZ⟩/‖Z‖² converted to age gives drifts −.197, +1.657 and +1.292 ppm and similar amplitudes. Thus the ringing survives a change away from cumulative phase readout.
* Stopping the drive everywhere at t=540 changes M−W by just 19.73 RMS over 540–8640. Distant parts of the wave that are still propagating do little to sustain the effect. At h=1, dt=.125 the analogous 540–4320 error is 17.05.
* At dt=.125 changing h from 2 to 1 over 540–4320 changes W, M and P by 1.01, 4.84 and 14.31 RMS. Halving dt at h=1 gives 12.36, 31.46 and 330.07. For P the coarsest dt=.25 gives 2794 RMS error, so it should not be used to estimate secular growth. Halving dt at h=2 through 8640 changes W, M and P by 29, 437 and 535 RMS. Detailed late waveforms have appreciable numerical uncertainty.
* The solver truncates work outside an enlarged incoming and outgoing cone with speed 1.16 in r units. Increasing its padding from 145 to 400 changes RMS by under 2×10⁻⁸ microtime over 540–4320 at h=2, dt=.125. Doubling the time horizon at this mesh changes prefix RMS by less than .6 microtime, including a changed endpoint spline. The original frozen ages up to 1080 match the same mesh run to 4320 within 10⁻¹⁰ microtime.
* Long runs economize by identifying the two opposite (x,y) labels at each counter value. fold.py asserts equality of their initial profiles and of the multisets of neighbor classes for all 125 labels. Dynamics then closes exactly on 65 classes, expanded back to 125 for readout. Shorter unfurled controls use all labels. The maximum center k2 perturbation norm divided by the isolated norm at dt=.125 through 8640 remains under .008 in all three cases. This is a local scale check, without a global perturbative bound.

## Nonlinear radial check

As a separate experiment launch the actual spherical mean B and its derivative in the full nonlinear radial equations with multipliers 0, ±1 and ±.25. This tests the finite-amplitude monopole. Angular couplings, recoil, and a planar wave's higher multipoles are absent. The incoming data have a radial 1/r tail, so this solver uses the full initial causal region. Measure ages with the same isolated inverse spline. For a pulse multiplier ε form the odd and even responses [D(+ε)∓D(−ε)]/(2ε), where D is M−W age.

At h=2 and dt=.125, the curvature M−W signal has RMS 4790 microtime from 540 to 4319. The odd part at full amplitude differs by 29.1 RMS and the actual positive pulse by 423.7. At dt=.0625 the figures are 4756, 28.9 and 420.2. The normalized even RMS falls from 419 to 107 on reducing amplitude to one quarter. This is consistent with a leading quadratic correction. The raw positive pulse predicts rates +16.85, −25.08, −17.58, +19.00 in consecutive 180-unit windows starting at 540. The odd part gives +16.60, −25.39, −17.79, +18.99. The h=1, dt=.0625 run through 1260 yields +16.86, −25.03, −17.67 for the first three full pulse windows.

For the early pulse the h=1 positive monopole gives +12.37 and −17.77, RMS difference 97 from the curvature response over 420–720. The odd part gives +12.13 and −18.07, RMS 35.2. These supplementary calculations leave the original predictions unchanged.

## Reproduction

Run `bash replay.sh` here to check hashes, rebuild the CPU solvers and recompute summaries from the saved trajectories. Use `bash replay.sh full` to regenerate the simulations. The script uses the R408 virtual environment unless PYTHON is supplied. The main frozen input uses R843 wave.cpp and run.py plus the R791 init module and its local profile and graph files. score.txt gives all fit results and window slopes, modes.txt records the split forecasts and phase control, check.txt and baseline.txt quantify numerical and norm checks, and nlscore.txt, early.txt and earlyn.txt record the finite-amplitude and arrival-time tests.
