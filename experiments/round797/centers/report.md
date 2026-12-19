# R797 · Which position observable survives the carrier oscillation?

Including projected velocity power makes the recovered centroid much less sensitive to the fit. A second way to remove most of the discrepancy is available from the position-only data. Average the first moment and total power separately before taking their ratio. This matters because the total power and centroid oscillate together.

## Independent audit

[Design](protocol.md). I used the archived moments and trajectory tables, without rerunning the field. The audit starts after seeing the initial XY scores. [R789](../../round789/volume/protocol.md) integrates cylindrical volume with a 4-unit taper ending at R32, R40 or R44. Denote position-only counter power by P and the combined power by B=P+|δₜX₂|²/.407² with the same internal normalization. The derivative is a backward difference at dt=.02 after the initial frame. The axial detector in [R786](../../round786/speeds/report.md) instead integrates only the center line within a recentered R36 window. A further control is the full recorded center line on the fixed ±48 interval. It is column 10 of the volume record and is available at both radial resolutions.

[compare.py](compare.py) fits closure, the left centroid minus the right centroid, with Legendre polynomials on each stated interval using QR. The second derivative of P₂ over a window of length T is 12/T². The measured-phase fit includes sine and cosine of twice the archived pair phase with quadratic envelopes. All fits divide the estimated acceleration by the same estimator applied to two time integrals of 2c³Q/(D−closure)². Denote this inferred ratio by K, normalized to 1 for the point model with constant charge Q=.88796364 and c=.71276819. The reported percentages comparing centroids use the acceleration itself. Overlapping fits and apertures supply sensitivity checks, with no independent-trial error bars.

I verified the initial masses and widths for both observables independently. In the five-site counter projection the +1 and −4 harmonics coincide up to a convention for conjugation. The complex initial amplitude is proportional to a₁+conj(a₄) and its derivative to −iω[a₁−4conj(a₄)]. Reconstructing these directly from the 13 radial coefficients accounts for both contributions without a sitewise DFT. Initial moments agree within 6×10⁻¹⁵. A rigid profile displaced by 2 gives R40 relative bias −.00140% after five recentering iterations. With the profile expanded by 7% this becomes −.00548% at R40 and −.203% at R32. The R36 axial bias stays below .000006% in both examples. The R40 bias of rigid translations is too small to explain percent-level acceleration differences on its own. Deformation and variation of aperture losses over time can still bias the fit. See rigid tests (`rigid.txt`).

## XY detector comparison at dr=2

| D | Window | R36 axial | R40 volume P | R40 volume B | P vs axial | B vs P | K with B |
|---|---|---:|---:|---:|---:|---:|---:|
|200|560–760|17.73679|17.29940|17.45804|−2.47%|+.92%|1.05219|
|200|600–760|17.84577|17.36632|17.49894|−2.69%|+.76%|1.05224|
|320|560–760|6.76366|6.64146|6.72402|−1.81%|+1.24%|1.06508|
|320|600–760|6.72661|6.63766|6.72442|−1.32%|+1.31%|1.06456|

Accelerations are in units of 10⁻⁶. The change on adding velocity is .76–1.31% in the table. The 5.22–6.51% excess in K compares the combined measurement to the point prediction. The full fixed axial box gives 17.89078 and 6.76578 on the first window. Moving from R32 to R44 changes the direction of the aperture trend between D200 and D320. Peak-to-peak spread divided by R40 is .60–2.74% over both B windows and distances. A larger aperture does not select a unique coefficient.

Adding velocity reduces the fitted twice-carrier displacement amplitude at the midpoint by factors of 130–145. At D200 and R40, dropping the harmonic fit entirely gives P accelerations 16.198 and 20.285 over the two windows compared with 17.452 and 17.459 for B. Replacing pair phase with a cubic trend and including 2ω and 4ω gives B/P differences of +.227% and +.356% at D200 and D320 on 560–760. The inferred B acceleration changes by under .005% across these modulated phase models and the fixed frequency model on this interval. At t=760 the projected B power retained at R40 is .9703 and .9715 for D200 and D320 and width ratios are 1.0418 and 1.0406. P-only endpoint power ratios are .9414 and .9943, much more sensitive to the fast oscillation.

## Can the same result be obtained without velocity?

This exploratory comparison uses two ways to isolate the slow center. For power W and measured center x the reconstruction Wx is the first moment on the recorded aperture. In general smooth(Wx)/smooth(W)−smooth(x) equals the local weighted covariance of W and x divided by smooth(W). The numerator and denominator vary together in these data.

1. [moments.py](moments.py) applies a centered Gaussian of width 6 with radius 27 to each body separately and then fits on 560–732 and 600–732 to avoid padding. At R40, D200 the smoothed P centroid alone gives K=1.046675, smoothing both moments before division gives 1.050837, and the smoothed B centroid gives 1.050842. At D320 the corresponding estimates are 1.057656, 1.063202 and 1.064021. Across twelve XY contrasts, separate moment smoothing reduces the worst difference from .642% to .161%. At widths 5 and 7 the latter maxima are .142% and .163%.
2. [leakage.py](leakage.py) retains both original windows through 760. Let L map a time series to its three fitted quadratic coefficients after removing fixed .814 and 1.628 oscillations with fourth-degree envelopes. For each side solve L(WX)β=L(Wx), where X contains the three slow polynomial columns. This estimates the polynomial center that makes the first moment residual vanish after removing fast terms. Apply the same extraction to the integrated prediction split equally between the two sides. At R40 with start 560, P recovers K=1.05190 and 1.06386 versus B's 1.05220 and 1.06509. Across the twelve contrasts the maximum discrepancy is .161%.

These approaches use no measured carrier phase and only the original position moment histories for the P estimate. They do use the moving aperture already selected by the original instantaneous centroid. The B detector and both P constructions share that field projection and can share systematic errors. None measures conserved momentum or the centroid of the total energy.

## All completed layouts

The following measurements use R40, 560–760. The six dr=2 cases share measured phase with the matched axial run. All dr=1 cases use the fixed .407 frequency and have only a fixed-window axial comparison. The aperture column gives peak-to-peak B acceleration across R32,40,44 divided by the R40 value.

| Layout | D | Axial R36 | Fixed axial ±48 | Volume P | Volume B | K with B | Aperture spread |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tour |200|17.01254|16.96863|16.71442|16.71086|1.00927|1.23%|
| Tour |320|6.52521|6.54724|6.38564|6.38532|1.01198|.58%|
| Rotor |200|16.73825|16.71946|16.45484|16.44973|.99357|1.63%|
| Rotor |320|6.36037|6.39762|6.25541|6.25281|.99101|.16%|
| XY |200|17.73679|17.89078|17.29940|17.45804|1.05219|1.29%|
| XY |320|6.76366|6.76578|6.64146|6.72402|1.06508|.89%|
| Tour dr=1 |200|—|16.96467|16.71202|16.71126|1.00929|1.23%|
| XY dr=1 |200|—|17.96556|17.37178|17.45913|1.05226|1.29%|
| Uniform dr=1 |200|—|16.86700|16.61441|16.61898|1.00392|1.21%|

All six dr=2 cases pass both R789 discrepancy thresholds in both windows. Across all 12 comparisons volume P is lower than axial by .79–2.69%. B differs from P by at most .042% for the tour and rotor at R40. Their maximum discrepancy after the separate-moment smoothing check at σ=6 is .071% across all apertures and windows. The uniform R40 K for P and B is 1.00359 and 1.00392, falling to 1.00321 and 1.00337 on 600–760. Uniform acceleration is also lower in volume than on the fixed axial interval. At uniform R40 the absolute difference between the two volume observables is small compared with the R32–44 spread.

On the first interval the XY/tour acceleration ratio from B is 1.04471 at D200 and 1.05304 at D320. After correcting each track for separation change, the ratios of K are 1.04252 and 1.05248. Across both intervals and all three apertures this second comparison ranges from 1.04252 to 1.05486. [R786](../../round786/speeds/report.md) predicted 1.05407 from independent branch inertias and 1.06313 from the coherent profile, assuming unchanged monopole strength. The former lies near the upper end of this sensitivity range. Comparing only two distances, without an independent measurement of source and detector biases, cannot establish that inertia model.

[carrier.py](carrier.py) checks the expected suppression of twice-carrier power for a harmonic of frequency ω. Backward differencing on a fixed aperture would multiply its oscillating power by −β exp(−iωdt), with β=[2 sin(ωdt/2)/(.407 dt)]². Relative to the constant power the combined harmonic has multiplier [1−β exp(−iωdt)]/(1+β). The predicted imaginary part is about .004. For XY at D200, the observed complex ratio for integrated power is .00229+.00546i, versus .00330+.00404i in this simple calculation. Recentring, nonlinear harmonics and a changing envelope can all modify it. This explains the scale of the cancellation without making the combined centroid exact.

All six coarse histories and all three fine histories are included in the completed audit. Run `sh replay.sh` in this directory to include newly completed local histories. Full fit table (`full.txt`), summary (`summary.txt`), checks (`matrix.txt`), moment smoothing (`moments6.txt`), full-window reweighting (`leakage.txt`), carrier check (`carrier.txt`) and layout ratios (`transfer.txt`).

## Matched fixed frequency across radial grids

[R790](../../round790/volume/report.md) independently refits the D200 volume tracks with a common .407 angular frequency and quadratic envelopes at twice that frequency. On the coarse grid at R40 the XY/tour acceleration ratios are 1.03947 and 1.03056 for P, 1.04475 and 1.04559 for B, using starts 560 and 600 respectively. The matched-frequency K ratios are 1.03728 and 1.02827 for P, 1.04257 and 1.04328 for B. The B ratios of K differ by less than .00005 from the measured-phase values. The P ratios depend more strongly on phase treatment. This is why changing both the fit and grid together could confound the radial comparison.


At dr=1 the matched P ratios are 1.039478 and 1.030574, B ratios 1.044752 and 1.045597. The largest matched change on refinement is .00110% across starts, apertures and observables. Both readouts pass the 2% criterion. The R40 discrepancy between B and P for XY remains +.503% and +1.412%, while for tour it is −.0046% and −.0448%. Aperture spread at start 600 is 2.73% for XY B and 2.01% for tour B. Separate-moment smoothing at σ=6 recovers the fine XY combined result to .097% and tour to .072% across the two windows and three radii. These within-grid detector differences dominate radial resolution sensitivity. Fine-grid axial comparisons use the fixed ±48 line only. No R36 recentered axial archive is assumed at dr=1.
