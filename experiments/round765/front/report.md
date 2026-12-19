# R765 · The scalar front gives a kick, followed by measurable acceleration

**The passing front accounts for most of the expected closure through t=440, but the bodies continue to gain speed after the central field has leveled off.** At separation 200, the fitted late relative acceleration is 15.93×10⁻⁶. The outgoing point model predicts 16.09×10⁻⁶ including only .005×10⁻⁶ from the remaining front. At 240 the measured 13.30×10⁻⁶ exceeds the prediction 11.35×10⁻⁶. That shorter record is more sensitive to the response of an extended body. The two empty probes independently detect a persistent spatial difference through the measured window. None of these observations proves the field is permanent.

## What was measured

[R759](../../round759/zero/protocol.md) removes both the mean scalar displacement and velocity at launch, including omission of the gradient corrector. The two truncated, initially separated receivers generate their own scalar fields. [R762](../../round762/emission/protocol.md) omits the right body. It records the scalar and internal variation at the empty location where that body would have been. The sources for D=200 and 240 are translated by 20, an integer number of material periods, and their center scalar histories agree within 1.7×10⁻¹⁵ for the two layered meshes.

Use the axial k=2 internal counter power centroid of each receiver as reduced by [R759](../../round759/zero/reduce.py), with windows recentered six times. Closure y is the left position shift minus the right position shift. This cancels common drift. R36 is primary and R28 and R42 probe aperture effects. It is an axial detector of a field pattern, not a three-dimensional center of energy. The same counter content can change even without rigid translation. All measurements below are retrospective. Initial closure outcomes were known, and the nuisance model was chosen after inspecting the spectra.

## Point prediction using a separate source run

Write c=.712768189824, Q=.887963636781, A=cQ. A is a scale from the original prepared profile. Define f_D(t)=−D δρ_empty(t)/A. For the .04 layered medium, mean f over 390–440 is 1.00046 and .99956 at 200 and 240. The corresponding changes measured inside a body relative to its isolated control are .97897 and .98251. Using the empty trace avoids calibrating a force from the responding clock. The absolute scale A cancels in the force when the measured f is used.

Assume a leading outgoing spherical contribution δρ(r,t)=−A f(t−r/c)/r. For point motion at nominal separation D, acceleration of one body is −c²∇ρ to first order. The model for the closure of two identical bodies gives

    y″=a₀[f_D+(D/c) f_D′],     a₀=2c²A/D².
    F(t)=∫₀ᵗ f_D(s) ds,     G(t)=∫₀ᵗ F(s) ds,
    y′=a₀[(D/c) f_D + F],     y=a₀[(D/c)F + G].

The first term of the predicted displacement is the impulse from the rising front. Its velocity becomes constant when f_D plateaus. The second term is the accumulated effect of the 1/D² gradient. This distinction presumes radial dilution and an effective propagation speed. There is no fitted coupling, amplitude or arrival time. The model ignores changes in D, source motion, anisotropic waves, finite receiver extent, internal distortion, and late changes to the scalar source. The .04 R759 and R762 traces use the same axial spacing. The transverse mesh remains fixed at 2.

| D | Measured y(440) | Front contribution | Continued gradient | Total predicted | Fraction from front |
|---:|---:|---:|---:|---:|---:|
| 200 | .96091 | .72422 | .20987 | .93408 | .775 |
| 240 | .47823 | .39325 | .06300 | .45625 | .862 |

The raw endpoints include fast oscillations. A static force assumed present since launch would instead give 1.556 and 1.081, with the wrong timing. A field switched on at arrival without the derivative term would give only the small continued-gradient column. At 390–440 the front-only velocity is short by .00217 and .000825, even though the receiver is already moving largely from that impulse.

## Time-domain fits

The largest oscillatory residual has period about 7.74, close to the second harmonic of the .407 launch. For each time window fit y by a quadratic in centered scaled time and nuisance columns cos(.814t), sin(.814t) multiplied independently by powers 0, 1 and 2 of that time coordinate. Report the slope at the midpoint and second derivative of the slow polynomial. Apply the same linear estimators to both integrated predictions. The fitted accelerations during passage are window averages in this sense. They are not direct instantaneous forces.

| D | Interval | Measured velocity ×10³ | Point prediction ×10³ | Measured acceleration ×10⁶ | Predicted front ×10⁶ | Predicted gradient ×10⁶ |
|---:|---|---:|---:|---:|---:|---:|
| 200 | 121–181 | .00013 | .000001 | −.006 | .00014 | .000003 |
| 200 | 241–321 | 2.706 | 2.538 | 50.30 | 75.00 | 8.45 |
| 200 | 331–440 | 6.186 | 6.216 | 17.21 | .075 | 16.08 |
| 200 | 390–440 | 6.687 | 6.692 | 15.93 | .005 | 16.09 |
| 240 | 177–237 | .00008 | .000001 | .006 | .00011 | .000002 |
| 240 | 297–377 | 2.195 | 2.096 | 40.51 | 62.49 | 5.88 |
| 240 | 387–440 | 4.561 | 4.630 | 13.75 | .226 | 11.16 |
| 240 | 390–440 | 4.583 | 4.647 | 13.30 | .188 | 11.16 |

The observed acceleration while the front passes is only about 60% of the point prediction. The velocity later approaches the combined result, consistent with a broad response. The earlier windows are relative to round(D/c) at offsets −160…−100 and −40…+40. The first late window begins 50 after that nominal arrival. The data do not demonstrate a universal ratio between local acceleration and point force across the transient.

### A direct spatial check

Use the two translated empty-field runs to estimate the mean slope across the segment from 200 to 240. Multiply by 2c² to express it in nominal two-body acceleration units. This comparison does not differentiate a temporal signal or assume the radial wave form.

    2c² [δρ_empty(240)−δρ_empty(200)] / 40.

The .04 tour averages in units 10⁻⁶ are .315 at 200–240 in time, 52.89 at 270–350, and 13.464 at 390–440. The late range is 13.313–13.675. A static 1/r field with coefficient A gives 13.398. At .08 the late average is 13.452 and the uniform control gives 13.474. This measures a finite spatial difference after the pulse and gives a separate reason to expect continued acceleration. It does not by itself measure the force at either centroid.

## Finite-size hypothesis and detector checks

As a first receiver correction average the incident gradient on each sphere and then over the initial three-dimensional k=2 intensity. For a free incident wave smooth on a ball the spherical average of each gradient component on radius r equals its value at the center averaged uniformly from t−r/c to t+r/c. This follows from the one-dimensional wave equation for r times its spherical mean. For the initial R759 tapered carrier, the weighted RMS radius is 22.86, giving an RMS time spread of 18.52. This model is an approximation to a rigid receiver with a proxy for its scalar response density. It ignores nonlinearity and ongoing restructuring. In this calculation f is padded by zero before launch and one after 440 for the receiver convolution. Late finite-size results therefore assume a continued plateau.

Estimate velocities on overlapping 33-frame windows every four frames from round(D/c)−70 through the last available full window. Compare them with velocities from the same estimator on the two displacement basis functions. RMS is across this time history in units of 10⁻³. Joint gains below are exploratory least-squares coefficients of the front and gradient basis. Only the first RMS column is the full model prediction with fixed gains. The front-only RMS is after freely adjusting its amplitude.

| D | Input | RMS at unit gains | Best front-only RMS | Fitted front gain | Fitted gradient gain | Two-term fit RMS |
|---:|---|---:|---:|---:|---:|---:|
| 200 | Point | .405 | .679 | .929 | 1.154 | .386 |
| 200 | Initial intensity | .235 | .520 | .983 | 1.021 | .232 |
| 200 | Gaussian σ=30 | .084 | .394 | 1.031 | .916 | .073 |
| 240 | Point | .390 | .415 | .915 | 1.200 | .361 |
| 240 | Initial intensity | .224 | .253 | .993 | .882 | .213 |
| 240 | Gaussian σ=30 | .070 | .130 | 1.036 | .823 | .064 |

The initial-intensity estimate gives front-window accelerations 68.28 and 55.75 in units of 10⁻⁶. The broader exploratory Gaussian gives 55.20 and 44.86. Its width was a sensitivity choice, not predicted by the intensity. It leaves a late front acceleration of .066 at 200 and 3.73 at 240. The two basis functions have condition numbers around 8 and 17 respectively for the initial intensity. The windows overlap and the residuals are coherent. Treating each time as an independent trial would exaggerate precision. The evidence for an additional gradient is cleaner at 200.

The following checks illustrate how much detector treatment matters.

* Omitting the oscillatory nuisance columns produces apparent late accelerations −25.84 and −12.13 instead of +15.93 and +13.30. Changing the nuisance-envelope polynomial between degrees 1 and 3 gives +15.83…16.16 and +13.30…13.41. An eight-frame box average followed by a quadratic away from the padded endpoint gives +16.31 and +14.03. Computing slopes on the two separate 24-frame end subwindows gives +16.58 and +13.70 from their difference.
* The 390–440 acceleration ranges over apertures 28,36,42 are +15.93…16.79 and +13.14…13.46. R36 velocities at .08 are 6.688 and 4.643 in units 10⁻³, with accelerations +16.39 and +13.07. The R758 uniform control gives +16.11 and +13.62. In the R760 linearized .08 control these accelerations are +2.16 and +1.25 but its local norm falls to .318, so that control has lost much of the original clock.
* Shifting the start of the late window to 360 at 200 and 380 at 240 gives +16.55 and +15.07. The latter suggests incomplete separation of the front from the gradient. Aperture agreement measures robustness of one detector family. It cannot certify that this axial centroid is the inertial center.

## Forecast and replay

Before receiving any longer-run data I fixed a point forecast by extending the .04 empty trace at unit plateau after t=440. At t=720, the predicted closures are 3.55012 and 2.27353, velocities .011594 and .008053, late accelerations 16.077 and 11.165 in units 10⁻⁶. The front-only closures are 1.98735 and 1.44587. A late fit over 520–720 with the same oscillatory nuisance should separate a residual front more cleanly. This forecast ignores separation change and subsequent changes in source amplitude.

Use `sh replay.sh` in this directory. See [protocol](protocol.md), windows (`fits.txt`), finite receiver (`finite.txt`), controls (`control.txt`), prediction (`prediction.txt`) and forecast hash (`forecast.sha256`). No GPU jobs were launched. The run uses local archives from R758, R759, R760 and R762.
