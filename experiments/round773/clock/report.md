# R773 · Clock shifts from the measured neutral signal

**The independently emitted neutral field accounts for most of the unequal shifts.** In the four short mixed-pair comparisons the fixed empty probe predicts raw phase-rate shifts with 26 ppm RMS error. Over 480–720 the error rises to 73 ppm. Including motion and evaluating each isolated clock at its predicted age reduces those errors to 15 and 16 ppm. There is a remaining receiver-dependent pattern. At the longer interval M is less slowed than predicted and W more slowed. Axial grid sensitivity is comparable to this residual.

These are retrospective CPU diagnostics using [R764](../../round764/composition/report.md), the longer [R767](../../round767/late/protocol.md) records and the weak-only [R759](../../round759/zero/report.md) and [R762](../../round762/emission/report.md) controls. The R767 prefix repeats R764 to 4×10⁻¹³ in the paired reduced columns and does not add independent early observations.

## Independent estimate

At the original receiver location use the recorded scalar in the run containing only the opposite source. Write H=−mean displacement, positive for a lowering of the background. Use the measured axial derivative with sign chosen inward to get G=∂in H. Treat the detector as an ideal point clock with leading rate factor 1−H. For an observed fractional rate shift, the consistent prediction is minus the linear-fit slope of ∫H, which need not equal the average of H in a window.

The [passive model](passive.py) uses no pair trajectory until scoring. Integrate v=c²∫G, x=∫v for each body with zero initial motion. Its source partner has its own predicted motion x_s,v_s evaluated at t−D/c, zero for negative argument. Use c=.71276819, the same effective speed as in R764. The predicted rate deficit is

    C = H + G x + v²/(2c²) + (H/D+Ḣ/c) x_s + H v_s/c .

The receiver displacement term samples the incident wave closer to the source. The velocity term is leading kinetic dilation. The last terms approximate first-order retarded source motion for a spherical signal, from radial dilution, pulse advance and the moving-source denominator. They do not include deformations, recoil feedback, finite receiver extent or changes in the source's own emission. This model uses [R765](../../round765/front/report.md)'s front response and a proposed scalar clock law. The motion terms are a diagnostic approximation with extra physical assumptions.

To predict the actual R764 rate measurement, let Φᵢ be the recorded, unwrapped isolated phase and τ=t−∫C. Compare the least-squares slopes of Φᵢ(τ) and Φᵢ(t). Their ratio minus one is the raw prediction. Independently, invert the isolated phase at the paired phase values to assign an age to each paired sample. Its slope minus one is the age shift. All single and paired phases were monotone with adequate recorded coverage. Both calculations use cubic interpolation and no fitted coupling or delay.

## Results

R36, layered medium, axial spacing .04. Signs are changes in parts per million of the isolated rate. Negative is slower. M sees W's emission and W sees M's.

| Interval | D | Receiver | Empty probe | Raw observed | Raw prediction | Raw residual | Inferred age shift | Predicted age shift |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| 390–440 | 200 | M | −3166 | −3128 | −3121 | −8 | −3191 | −3183 |
| 390–440 | 200 | W | −5167 | −5200 | −5179 | −21 | −5233 | −5212 |
| 390–440 | 240 | M | −2636 | −2626 | −2610 | −16 | −2659 | −2644 |
| 390–440 | 240 | W | −4306 | −4316 | −4305 | −11 | −4336 | −4326 |
| 480–720 | 200 | M | −3166 | −3194 | −3215 | +22 | −3204 | −3225 |
| 480–720 | 200 | W | −5165 | −5297 | −5283 | −14 | −5307 | −5293 |
| 480–720 | 240 | M | −2638 | −2639 | −2653 | +14 | −2644 | −2659 |
| 480–720 | 240 | W | −4304 | −4363 | −4349 | −14 | −4370 | −4356 |

Columns are independently rounded. All predictions (`passive.csv`) and summary (`summary.txt`). At D200 over 480–720, the corrections to the probe for M and W are −18 and −48 ppm from receiving position, −23 and −62 ppm from kinetic dilation, and −18 ppm for each from source motion. These terms have the correct scale to matter. They do not independently resolve the residual. Removing the source correction improves the M prediction but worsens W. Using the paired centroid tracks in place of the inferred displacements changes the corresponding residuals by only a few ppm.

Observed W/M raw shift ratios at D200 and D240 are 1.6623 and 1.6435 in the short window. The isolated-input prediction gives 1.6597 and 1.6494. In the longer window the observed ratios are 1.6585 and 1.6535 versus 1.6431 and 1.6391 predicted. The measured empty signal alone gives about 1.632 throughout. No single number serves as a universal charge ratio at this precision.

## What biases the clock comparison?

* **Breathing clock versus uniform ticking.** At D200 the short-window age shifts differ from the raw shifts by −62.6 ppm on M and −33.3 ppm on W. A regression including sinusoidal nuisance terms at twice the isolated rate and quadratic modulation agrees with inferred age shifts within 4 ppm in that interval, .31 ppm over 480–720. This is a consistency check on phase inversion, not another observation. At D200, M under a W source differs from the left W under a W source by +44.95 ppm in raw slope and only +3.81 ppm in age slope. At D240 this comparison changes from +11.14 to −9.17 ppm. The weak-only left and right detectors differ by about 1 ppm. There is no stable sign for a species-specific coupling inferred from these short-window differences.
* **Central field is contaminated by the receiver.** Over 480–720 at D200, the pair-minus-isolated fixed-site scalar predicts −2404 and −4835 ppm, short of the inferred age slowdowns by 800 and 472 ppm. A [post hoc recentering](center.md) attributes some of this to measuring the self field off its translating center. With signed displacement x, approximate the missing central positive H by −x times the excess axial gradient divided by two. Dividing by the isolated local background as a quasistatic scaling check gives −3036 and −5216 ppm. Neither the curvature estimate nor that scaling is a clean measure of incident field. Correction comparisons (`correction.csv`)
* **Controls and sensitivity.** R28–42 changes the primary age residual by less than .15 ppm on .04. Replacing the measured gradient with H/D+Ḣ/c changes the predictions by less than .27 ppm. Varying the velocity smoothing span in the separate measured-motion diagnostic from 25 to 61 changes age residuals by less than 1 ppm. Uniform .04 raw residuals agree with the short layered results within 4 ppm. But the .08 late D200 residuals are +53 and −27 ppm, differing from .04 by 31 and 13 ppm. For D200 over 660–720 the raw observed W shift is −5176 ppm whereas age inversion gives −5341 ppm. A short raw slope alone can change the interpretation. Alternative phase estimators (`ledger.csv`) and window details (`correction.txt`)

The leading neutral-field prediction is useful even through the 80-unit windows centered on arrival. Raw deviations from the integrated fixed probe are within 26 ppm for both D values. Such broad-window agreement does not resolve the causal front or the instantaneous finite-body response. Mixed launches have one clock of each type, so incident source, receiver structure and displacement differ together. The longer residual signs cannot isolate an equivalence violation from these data.

## Replay

Run `sh replay.sh` with NumPy and SciPy from this directory. The [initial plan](protocol.md), [passive extension](passive.md), [primary timing and trajectory diagnostics](ledger.py), [passive model](passive.py), [recentring code](correction.py) and archive checks (`validity.txt`) are local. Phase shifts in the tables are slope ratios, not endpoint phase differences. No additional propagation or remote access was used.
