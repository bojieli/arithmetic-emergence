# R774 · What remains after the scalar front?

At axial spacing .04 the late acceleration of two weak bodies follows the inverse square of their shrinking separation to about 2.5% RMS. The initial front accounts for much of the shrinking separation. Its velocity impulse alone does not account for late acceleration. The residual in normalization is larger than several fitting effects, but depends on the axial grid and the centroid aperture. It cannot yet establish a composition dependence of passive coupling.

Retrospective audit using [R766](../../round766/late/protocol.md), [R767](../../round767/late/protocol.md), [R769](../../round769/distances/protocol.md) and the earlier [R765 prediction](../../round765/front/report.md). All records are local. No additional evolution. The original fit remains the primary score of those rounds. The sensitivity fits here use observations already available.

## How much comes from launch?

Let D be initial distance, Y closure, τ=D/c with c=.71276819, and G=c³ times the sum of profile Q values (.88796364 for W, 1.44584252 for M). The outgoing field −cQ f(t−r/c)/r gives a point force proportional to f+τf′ at initial D. For a sharp front set Y=0 before τ and solve

    Y′(τ+) = G τ/D²
    Y″ = G/(D−Y)² for t>τ.

Five iterations of trapezoidal integration at unit time resolution approximate this trajectory. The step is sampled at integer frames. A second calculation removes the impulse and retains the same post-front force. Individual displacements are weighted by the partner Q fraction. Apply the same quadratic estimator to position predictions as to observations. For any window wholly after the sharp front, a constant velocity impulse contributes exactly zero to the fitted second derivative. It still changes the separation. In [fit.py](fit.py), integrating the estimated post-arrival acceleration from time zero merely adds a line over these windows. The column measured instead inserts the actual closure history into the force law.

The earlier forecast extrapolated the W-only field as constant after 440. At 720 the predicted closures 3.55012 and 2.27353 compare with smoothed R766 endpoints 3.59020 and 2.29129. A front-only extrapolation gave 1.98735 and 1.44587. Raw endpoints 3.66090 and 2.34395 contain a fast carrier. Removing a sinusoid at .814 with quadratic envelope and retaining a cubic slow trend over the last 101, 161 or 201 samples changes the reconstructed endpoints by less than .00013. Applying the R765 .814 nuisance fit on 520–720 gives accelerations 16.939 and 11.585 in units 10⁻⁶ against fixed-D forecasts 16.077 and 11.165. R766 and the larger-box R769 trajectories at the two overlapping distances agree to 9×10⁻¹³ in closure through 720. These are effectively duplicate tracks for this comparison.

## Acceleration and exponent

R769, .04, aperture 36, 560–760. Units 10⁻⁶. Here p2 fits a quadratic plus sine and cosine of twice the actual pair phase, each with a quadratic envelope. For identical pairs use the mean phase of the two bodies. Residual is relative to the evolving prediction with impulse. The last column changes the observation and model window together.

| D | Fixed D | Evolving without impulse | Evolving with impulse | Observed p2 | Residual | 600–760 |
|---:|---:|---:|---:|---:|---:|---:|
|200|16.077|16.267|16.552|17.013|+2.78%|+2.72%|
|220|13.287|13.388|13.566|13.831|+1.95%|+1.72%|
|240|11.165|11.220|11.335|11.601|+2.34%|+2.32%|
|260|9.513|9.544|9.620|9.799|+1.86%|+2.01%|
|280|8.203|8.220|8.271|8.453|+2.19%|+1.84%|
|300|7.145|7.155|7.190|7.355|+2.30%|+1.59%|
|320|6.280|6.286|6.309|6.525|+3.42%|+2.62%|

The observed closure substituted into the force changes any prediction by at most .036%. The log slope exponent against initial D is 2.04166. The model gives 2.05087. Dividing out its predicted enhancement over fixed D gives an effective exponent 1.99079, or 2.00570 on 600–760. This checks consistency with a specified force law. The calculation does not derive the exponent from the graph. Fractional RMS error falls from 3.93% at fixed D to 2.46% using the moving point model. The observed midpoint velocities exceed model velocities by .66–.89%. Equality of velocity and acceleration residuals is unnecessary because much of the velocity was acquired during passage.

The timing of the front matters more for the farthest pairs. Using windows from round(τ)+125 to round(τ)+305 gives residuals 1.86, 2.30, 2.69, 2.78, 3.24, 3.24, 3.23 percent. Starting at +180 instead gives 2.13, 2.38, 2.59, 1.72, 2.76, 2.04, 2.53 percent. At D320 the rolling 110-time residual falls from +15.1% on 500–610 to +2.13% on 650–760. Such windows overlap and have coherent errors.

### A retarded monopole sensitivity check

[returnwave.py](returnwave.py) smooths the velocity kick with Gaussian widths 18.52, 30 and 45 and samples each source's motion on the past cone. Assume an outgoing scalar potential proportional to 1/[γR(1−β)] at the observer, with β the retarded source velocity toward it in units c, R the retarded distance. The retarded time changes by −1/[c(1−β)] per unit increase of observer coordinate away from the source at fixed time. Differentiating yields the gradient magnitude relative to the fixed-D static value

    (D/R)² [1+γ² R a_source/c²] / [γ(1−β)²].

Here a_source is positive toward the receiver. This tests prescribed source motion in a linear scalar propagator. It omits source restructuring, nonlinear response and the full moving-receiver force. The trajectories used for this test come from the smoothed point prescription, without refitting. At width 30 the retarded correction to the instantaneous gradient on 560–760 spans −.392 to +.338 percent. The direct acceleration from the Gaussian kick alone contributes at most .00154% of the nominal acceleration (.31% at width 45). A broader non-Gaussian response remains possible.

## Readout and mesh controls

The isolated-frequency fit with constant nuisance amplitude (i0) gives RMS relative error 5.13% against fixed D and 3.73% against the moving model. At D200 its displacement residual RMS .00966 drops to .000236 for p2. Two checks separate this result from possible endogeneity of the measured phase.

* Using the isolated frequency with a quadratic envelope instead (i2) changes accelerations by at most .020% of model on 560–760. The exponent becomes 2.04107.
* Gaussian smoothing of position with σ=5 followed by a plain quadratic on the interior 580–740 agrees with p2 on that same interior to .035% of model. Agreement worsens on shorter windows. The p2 comparisons use no temporal smoothing.

The moving-model RMS residual changes from 1.90% to 2.46% to 2.82% over apertures 28,36,42. At .08 aperture 36 it is 3.34%, with individual signed errors from −1.36% to +5.88%. The aperture is an axial moving centroid of internal k=2 power. Systematic redistribution of that power can mimic acceleration even after carrier removal. No independent whole-volume momentum measurement is present. Transverse spacing stays 2 throughout. Axial refinement changes resolution and the material period together.

## Mixed receivers and independent field probes

For a second predictor integrate the signed empty-site gradient from R767 times c² and [D/(D−Y)]² twice, then apply the same estimator. This weights the force consistently with a quadratic position fit. It assumes an inverse-square correction for displacement and omits the actual partner's backreaction. The probe uses the mean-field slope sampled at offsets ±2 and ±4 around the missing body. The R766 comparison uses twice the W-only gradient assuming reflection. The mixed case subtracts matched isolated drifts. The table gives percentage errors on 480–720, aperture 36, p2.

| Receiver | D | .04 moving point | .04 empty gradient | .08 moving point |
|---|---:|---:|---:|---:|
|WW closure|200|+2.64|+2.46|+.86|
|WW closure|240|+2.54|+2.52|+5.41|
|M facing W|200|−.52|−.70|−9.08|
|M facing W|240|−3.29|−3.31|+6.61|
|W facing M|200|+3.21|+2.75|+3.61|
|W facing M|240|+2.71|+2.74|+3.52|

On .04 shifting the start to 540 gives M errors +.64%, −2.30% and W errors +2.34%, +2.84%. Replacing the nominal force with the empty gradient leaves most of the discrepancy intact. The two bodies have different internal phases, and sensitivity to the mesh is especially strong for M. Inferring a violation of universal response from this difference would require independent inertia and position readouts and convergence of both material and field dynamics.

Replay with `sh replay.sh`. See [protocol](protocol.md), model fits (`data.txt`), timing and detector checks (`audit.txt`), exponents and gradients (`compare.txt`), retardation (`returnwave.txt`). A zero in the empty column for WW in data.txt or audit.txt marks an unavailable direct probe in the pair record. The cross-round WW comparison is in compare.txt. The fixed .814 column applies only to W.
