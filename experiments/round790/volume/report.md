# R790 · Fixed-frequency comparison across radial grids

**Both readouts pass the 2% refinement test.** At D200 and R40 over 560–760, halving radial spacing changes the XY/tour acceleration ratio from 1.039467 to 1.039478 using position power, and from 1.044746 to 1.044752 with velocity power. Across both time windows, all three apertures and both readouts the largest fractional change is .00110% (11 parts per million). The XY enhancement survives this change in discretization. Detector choice and fit window have much larger effects.

## Matched estimator

The [protocol](protocol.md) fixes the angular frequency at .407. Fit relative closure to a quadratic in time with sine and cosine at .814 and a quadratic envelope on each. Both grids use the same frequencies, intervals and aperture definition. The bare diagnostic omits both oscillatory terms. P uses position power only. B adds projected velocity power divided by .407². K is the fitted acceleration divided by the same estimator applied to the double integral of 2c³Q/(200−closure)². The model parameters c=.71276819 and Q=.88796364 are unchanged across runs.

| Radial spacing | Layout | Interval | P acceleration | B acceleration | K from P | K from B |
|---:|---|---|---:|---:|---:|---:|
|2|Tour|560–760|16.71159|16.71083|1.00925|1.00927|
|2|XY|560–760|17.37115|17.45858|1.04687|1.05223|
|1|Tour|560–760|16.71202|16.71126|1.00928|1.00929|
|1|XY|560–760|17.37178|17.45913|1.04691|1.05226|
|1|Uniform|560–760|16.61441|16.61898|1.00359|1.00392|
|2|Tour|600–760|16.74399|16.73653|1.00901|1.00862|
|2|XY|600–760|17.25573|17.49950|1.03753|1.05228|
|1|Tour|600–760|16.74447|16.73697|1.00904|1.00865|
|1|XY|600–760|17.25642|17.50012|1.03757|1.05231|
|1|Uniform|600–760|16.64411|16.64590|1.00321|1.00337|

These are R40 accelerations in units of 10⁻⁶. The RMS fractional departures from the point model over the two intervals are .913% and .895% for coarse tour P and B, 4.246% and 5.225% for coarse XY. At spacing 1 the corresponding RMS departures are .916% and .898% for tour, 4.250% and 5.229% for XY and .341% and .366% for uniform. The windows overlap and do not provide independent uncertainty samples.

At coarse spacing the XY/tour acceleration ratio on 600–760 is 1.03056 for P and 1.04559 for B. Across both windows and R32, R40 and R44 those ratios span 1.03056–1.04381 and 1.04475–1.05352. Raw unmodulated R40 P instead changes from .96054 to 1.16736, illustrating carrier leakage. The B bare ratios are 1.04428 and 1.04255. XY broadening and finite aperture remain sources of uncertainty even when the fast oscillation is suppressed.

On the finer grid the R40 acceleration ratios on 600–760 are 1.030574 and 1.045597. For both grids the B acceleration ratio changes by less than .001 between time windows. After correcting each measurement for separation change, the fine-grid B ratios of K are 1.042574 and 1.043290. A common source strength remains an assumption. At one separation and one axial grid, radial agreement cannot settle changes in the force law, clock inertia or emitted scalar charge.

[matched.py](matched.py) recomputes both resolutions directly from the volume archives. Its fitted accelerations and ratios agree with the independent [R797 implementation](../../round797/centers/report.md) to within 10⁻⁸ on all matched records. See results (`results.log`). Replay with `../../round408/clocks/.venv/bin/python matched.py`. All three R790 production histories and their short launch checks are present.
