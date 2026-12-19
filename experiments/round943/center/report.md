# R943 | Which displacement measures receiver motion?

**Most of the discrepancy in the charged centroid at D200 is an oscillation at twice the internal phase.** At t=1072 the raw M−W difference is .15184. Removing that oscillation gives .02298 against the R937 prediction .02272. The slow velocity difference remains harder to measure. This is a retrospective analysis on the W-source R902 records. The [transfer test](transfer.md) was frozen before consulting the additional R920 and R928 outcomes.

## What is available

R902's text summaries give the k2 axial intensity centroid over three moving apertures, the local phase, the graph mean and an axial derivative at the original launch site. The binary arrays retain all 125 field coordinates at the receiver's launch site and the R36 moving centroid. They contain no time sequence of full spatial profiles. R902's second detector position is a placeholder. R791, R811 and R836 give the W source centroid and phase through t=720. Positions here are inward displacements divided by c=.712768189823743. Measured M−W is the MW trajectory minus the WW trajectory.

An energy center or momentum integral requires the spatial distributions of field values and derivatives. Two samples and the stored intensity moments do not determine them. For example, neutral perturbations supported away from the sampled sites leave k2 intensity unchanged and can change the instantaneous energy moment. The results below concern observable centers and conditional boost estimates. They do not reconstruct an exact stress tensor.

## Removing the oscillation

The k2 projection is complex, but it can contain both frequency signs. If a local signal contains A exp(iφ)+B exp(−iφ), its power contains a term at 2φ. Spatial variation of this term can move an intensity centroid without translating the whole field. Indeed the Hann-windowed centroid minus R937 trajectory over 700–1072 has angular-frequency peaks .809 (W) and .792 (M), near twice the isolated frequencies .407 and .394. This is evidence for the harmonic and does not by itself determine its origin.

At each target time fit a quadratic polynomial trend plus quadratic envelopes multiplying cos(2φ) and sin(2φ), separately for each recorded centroid using its measured phase. Use 65 samples centered when possible and shift the whole window inside the available interval at its ends. Read position and velocity from the trend and its derivative. This procedure uses no R937 positions or phase-age residuals in the fit. It is offline and uses future samples within each window.

| D | raw gap at 1072 | trend gap | R937 | raw RMS error | trend RMS error | plain smoothing RMS |
|---|---:|---:|---:|---:|---:|---:|
| 200 | .15184 | .02298 | .02272 | .06017 | .00213 | .00332 |
| 240 | .10598 | .00494 | .00710 | .04149 | .00175 | .00267 |
| 300 | .05816 | .00104 | .00136 | .02642 | .00070 | .00161 |

Errors compare displacement differences to R937 over 900–1072. Plain smoothing uses a quadratic Savitzky–Golay filter of the same width. At D200, changing the harmonic window to 41 or 91, adding a fourth harmonic, or allowing cubic envelopes yields a terminal difference between .0228 and .0230 at R36. R28 and R42 give .02429 and .02171. At D240 the terminal discrepancy of .00216 remains substantial relative to the prediction. Harmonic sensitivity (`demod.txt`) and smoothing comparison (`source.txt`).

## Independent checks

**Phase velocity.** Let x be the inward centroid displacement, a₀ and aₓ the simultaneous k2 vectors at launch and centroid, and θ=arg⟨aₓ,a₀⟩. For the isolated profile estimate θᵣ(τ,p), the same overlap phase between its center and radius p at common age τ. Under a local boost, the backward site is later in rest-frame time by approximately vp. Thus v≈(θ−θᵣ)/(pω), where ω is the isolated local phase rate. The main calculation uses the measured moving phase to select isolated age and p=(1+b)x with b the isolated W scalar at the detector. The velocity comes from a simultaneous two-point phase comparison, without differentiating a centroid.

At D200 the raw phase estimate overstates the late kinetic penalty at 2.351 ppm. Subtracting the radial phase gives .991. Replacing phase age with the independent integral of 1+b gives .990, halving both radial spacings gives .992 with that integral, and ignoring the time delay entirely gives 1.809. A finite boost correction with changed radius and local phase gives .996. These are consistent with an important radial phase correction. The profiles are still approximate because the body can deform and accelerate. Calibration controls (`controls.txt`) and delay controls (`delay.txt`).

**Neutral center.** Given the mean slope g at launch and the moving-minus-fixed mean δ, subtract the isolated incident contribution from both. The vertex of a parabola through those data is −gx²/[2(δ−gx)]. Evaluate the same estimator on an isolated profile centered at x with its age and scale matched as above, subtract its bias from the first estimate and compare with R937. This curvature correction reduces D200 late differential RMS to .0142, D240 to .00495 and D300 to .00303. The uncorrected parabolic estimate fails at D200 with RMS .131. This method shares the moving sample and depends on the assumed shape. It does not outperform the harmonic trend.

## Independent source and velocity tests

At D200 the W source M−W displacement at 720 is 1.58911 after demodulation versus 1.58654 predicted. Over 560–720 the source differential RMS errors fall from .03307 to .00266. At D240 they fall from .01903 to .00104 and at D300 from .01033 to .000091. Replacing the modeled source trajectory by the demodulated one when retarded samples are available changes the predicted D200 timing rate by +.033 ppm on 751–976. Source replacement is not supported through the full D200 late interval. The required emission times extend to about 803.

The kinematic rate penalty is the slope of the integrated difference of 1−√(1−v²) for M and W, in ppm. The timing columns below replace only the detector trajectory in the R937 retarded point calculation, leaving the predicted source unchanged.

| D | R937 penalty | trend penalty | phase penalty | R937 excess | trend excess | phase excess | observed excess |
|---|---:|---:|---:|---:|---:|---:|---:|
| 200 | .916 | 1.250 | .991 | 37.481 | 37.800 | 37.544 | 37.906 |
| 240 | .214 | .182 | .300 | 15.544 | 15.499 | 15.618 | 15.807 |
| 300 | .033 | .043 | .059 | 5.081 | 5.087 | 5.103 | 4.755 |

The phase penalty includes a 1+b factor, changing the D200 point estimate by about .003 ppm. The phase excess uses the independent direct delay calibration and the trend position. Calculations are on 900–1072. Replacing position alone changes D200 by −.014 ppm. On 720–900 the trend penalty is .125 ppm versus .352 from the point model and .440 from phase. At D300 both estimates can go negative on that earlier window. Neither method precisely identifies the kinetic contribution independently of internal shape. Their agreement on the scale of the late D200 effect is stronger than an estimate based on the original endpoint discrepancy. Replacement calculations (`replace.txt`).

## Reproduction and transfer

Run `bash replay.sh` to rescore the local records and verify the frozen files (`freeze.sha256`), or `bash replay.sh full` to regenerate the isolated templates as well. Transfer predictions (`transfer.txt`) and evaluation (`evaluate.txt`) use only the phase and intensity summaries on both probes. R928 right probes do not retain the full binary k2 vectors. All ten transfer cases are now available and all three frozen checks pass at each aperture. At R36 demodulation reduces pooled displacement RMS from .06537 to .00246 in wave units, versus .00398 with smoothing alone. The corresponding kinetic rate errors are .060 and .170 ppm. These checks constrain trajectory errors without testing the effect of changed exposure to charged radiation.
