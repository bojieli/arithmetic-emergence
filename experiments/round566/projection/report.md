# R566 · One counter and the scope of its calibration

With the location, source types, clock, time and translation all specified, one labeled counter measured over one sphere was sufficient to recover the two incident waves and forecast the matched timing shift in five new blind cases. Enlarging the odd response model resolved the two-frame failure seen in R563. Predicting later calibration waveforms from earlier ones by a generic time series model failed.

## Data and model

Use the five new D260 j0 trials described in ../compact. The target gives fixed-origin angular dipole and quadrupole of one real field component at internal row zero and counter zero. For two controls it gives the corresponding angular coefficients of the variance across the five counters or of the k2 intensity, normalized by the spatial monopole. The primary test uses r20 at integer t800…807, with no target timing or motion disclosed. All amplitudes and timings are hidden until the forecasts are hashed. Timings below are the single j0 matched ppm at R88, t900…1100. The zero control +.38282158 changes the selected exterior launch only.

Train separately at each time, radius and observable using R563's six calibration histories and five previously revealed random pairs. For u=(L+R)/2 and v=(R−L)/2, exchange of the two sources sends v to −v. The most general real quadratic allowed by reflection is

    quadrupole = constant + linear(u) + A |u|² + B |v|² + linear(u²) + linear(v²)
    dipole = linear(v) + linear(uv) + linear(u conj(v)).

Each linear term has separate real and imaginary coefficients. The even and odd regressions have nine and six parameters respectively. Earlier short-window fits omitted the odd quadratic terms. Fit first temporal differences with unweighted nonlinear least squares initialized at zero, then use the R561 j0 timing function. Inputs are 14 real differences for four unknowns in the primary test. This is a calibrated spherical readout requiring spatial quadrature and a known axis. No single point measurement or independent material detector has been established.

## D260 blind outcomes

Each entry is the worst of five independent pairs. Passing requires both complex errors below .02 and timing and bias errors below .025 ppm.

| Input | Times and radii | Pass | Amplitude error | Timing error, ppm |
|---|---|---:|---:|---:|
| Single counter | 800…807, r20 | 5 | .000872 | .000545 |
| Variance | 800…807, r20 | 5 | .002115 | .001359 |
| Intensity | 800…807, r20 | 5 | .001680 | .000643 |
| Single counter | 1050…1057, r20 | 5 | .001158 | .000593 |
| Single counter | 800…802, r20 | 5 | .001283 | .000675 |
| Single counter | 800,801, r20,40 | 5 | .000957 | .000240 |
| Single counter | 800, r20,40 | 5 | .018335 | .006390 |
| Variance | 800, r20,40 | 4 | 2.112 | 2.399 |
| Intensity | 800, r20,40 | 2 | 2.885 | 3.164 |

The single snapshot uses both radii unfiltered. Four real numbers can match the four real unknowns when the response has full local rank. A nonlinear map can have multiple solutions, and even the successful raw snapshots approach the error limit. Three measured frames at one radius also give four first differences. The primary eight frames left additional consistency checks and achieved timing RMS .000292 ppm. With the five-term even model and all six odd terms the primary test passed with worst amplitude error .000690. These results support the importance of the extra odd directions, with no need inferred here for every even term.

Matched tests at t800 and t1050 use the numerical calibration responses at exactly those times. For an explicit extrapolation control we fit one autoregression using 112 lagged samples on the preceding 350 calibration frames, pooled across standardized channels for each observable. Replacing the known calibrations by eight recursive predictions broke all five cases in both time intervals for every observable. The raw counter worst errors were .370 in amplitude and .181 ppm at t800, and .129 and .069 ppm at t1050. This rejects that extrapolator. It leaves open transfer with a dynamical model that accounts for the geometry, initial state and field propagation.

## D300 blind transfer

The next five hidden pairs used a different separation. The frozen far.py changed only the input path in run.py. All other numerical templates and timing coefficients were those of D260. All three primary t800…807 estimators failed every case at D300.

| Input | Worst amplitude error | Worst timing error, ppm |
|---|---:|---:|
| Raw counter | 2.658 | 4.868 |
| Variance | 1.709 | 1.176 |
| Intensity | 1.531 | .689 |

The primary raw fits were visibly incompatible with the assumed family before reveal. Their dimensionless residual norms, after multiplying observations by 10⁷, were 108…149 versus .030… .114 at D260. They also exceeded the amplitude prior. We report the unconstrained failures. Even supplying the exact hidden amplitudes after reveal, the D260 timing equation missed the D300 measurements by as much as .495 ppm. Replacing only its zero by the previously observed D300 R540 j0 zero of +.185736 changed those errors to −.184 through −.692 ppm. Both the angular inversion and the timing response require geometry dependence. The independent delay and scale controls are recorded in ../compact/far.

This sharply limits the interpretation. At fixed preparation and geometry a labeled component carries information on incident amplitudes. An invariant variance retains usable information too. A local calibration in the measured field does not supply a gravity-independent clock standard, and the inverse problem assumes two particular external sources. The receiver response changes with separation even after the incoming monopole is removed. A next step would predict the calibration responses from propagated source histories at a new geometry before examining measurements there, and separately test how to obtain shell moments and timestamps using matter governed by the same equations.

## Replay

From this directory use ../../round408/clocks/.venv/bin/python. Check method.sha256 and forecast.sha256 with shasum -a 256 -c. Run run.py and score.py for the D260 blind prediction and scores. For the D300 trial the executable far.py remains as hashed in far_method.sha256. The other entry in that hash file is the first version of the experiment agent's protocol, copied exactly to far_initial.md. The agent added a paragraph covering their separate controls before reveal. Use the command below for the original two hashes, then check far_forecast.sha256 against the final version. Run far.py and far_score.py. The launch commitments and source arrays are in ../compact and ../compact/far. Development fits are separate in develop.py and development_notes.md.

    sed 's|../compact/far/protocol.md|far_initial.md|' far_method.sha256 | shasum -a 256 -c

The initial R566 design considered data before t400. The available R563 templates begin at t400, so the freeze specified later intervals instead. No test of t<400 was performed. Development and score calculations use the same matched reference as the earlier rounds.
