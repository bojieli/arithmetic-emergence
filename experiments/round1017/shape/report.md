# R1017 · Can one clock infer its even age shift from shape?

**The cumulative quadratic shape correction failed on both R1008 preparations.** It cut cross-validation RMS from 852 to 127 microtime on earlier pulse families. On restored W and P the even error instead rose from 543 to 882. Adding the central scalar mean helped, reaching 401, still above the target of 271. The experiments distinguish a measurable shape change from a transferable calibration of absolute age.

## Signal and noise prior to fitting

At each center observation project k2 on the launch vector, unwrap its phase and invert the matching isolated trajectory. A local 16-knot polynomial on the independent isolation table returns both raw age A and the five reference features. Subtract these from the measured shape. R939's five channels are the across-label variation of the k0 component, the norms of k2 and k1, k2 circularity and concentration, all after normalizing fields by their channel mean. A diagnostic sixth feature is the unnormalized mean deviation. No cadence or clock rate enters the accumulator beyond the precomputed isolated reference. Data here are dense, regular one-unit records. Matching isolation and the launch projection are material assumptions.

For a sign pair, stack the final 81 scored samples by five shape coordinates to give residual vectors d₊ and d₋ against phase-matched rest. Define u=(d₊+d₋)/2 and v=(d₊−d₋)/2. An ideal linear estimator constrained to return zero at rest and the same correct scalar shift e on both exposures must have w·v=0 and w·u=e. Its smallest possible L2 norm is |e|/‖u⊥‖, with u⊥ the component perpendicular to v. Under independent equal-variance additive feature noise of SD σ, the smallest possible output SD for this exact interpolation is σ|e|/‖u⊥‖. This optimistic bound allows weights tailored to each sign pair and uses an entire late block. It does not apply to nonlinear or biased detectors.

|Drive|Clock|‖d₊‖|‖d₋‖|‖v‖|‖u⊥‖|Noise SD at σ=10⁻⁷|
|---|---|---:|---:|---:|---:|---:|
|R999 restored|W|175|180|177|14.62|1.74|
|R999 restored|M|2126|2062|2093|60.56|2.23|
|R999 restored|P|3602|3606|3604|55.90|1.46|
|R1008 restored|W|184|178|181|5.35|10.35|
|R1008 restored|P|1596|1569|1580|84.15|.63|

Norm columns are multiplied by 10⁶. SD is in microtime. Training diagnostics (`projection.txt`) preceded the fit. R1008 rows come from post-test analysis (`audit.txt`). The nonzero even components motivate a fit. They do not guarantee that one set of coefficients can predict e.

## Single-history estimator

For feature deviations dᵢ, subtract Σ βᵢⱼ ∫ dᵢ dⱼ dA from raw age using trapezoids from launch. The coefficient units in the saved model give corrections in microtime. With five features this gives 15 distinct products. Each polarity is estimated on its own, with no sign, external clock, drive history or pulse endpoint supplied. Prefix invariance was checked at 1500 samples, and the corrected histories remained monotone in these tests.

Training uses 24 sign pairs. Four waveform groups are R981/R982 stretches, R989 cancellation and its delay, R989 maximum differential and R999 including R1002 restoration. Each spans W/M/P. Grouped validation excludes all species of a held-out waveform together. The label is mean even launch-relative age error over the final 81 samples ending eight before the record ends. Every drive has zero area and has cleared the center. Both individual predictors target the same even label, penalizing odd leakage. Selection uses this RMS error, testing shared versus species-specific coefficients, individual squares, all squares and all products. Ridge scales columns by training RMS and uses no intercept. Both primary and six-feature fits selected shared full products with λ=.001. These are selection scores, with no nested validation.

[Protocol and method](protocol.md) and hashes (`freeze.sha256`) were set before R1008 scoring for this fit. Previous aggregate R1008 results were known. A discarded preliminary draft failed during matrix assembly before producing a model. The scored implementation uses phase-matched exposed features and both training preparations. The R1008 isolation table is used only to deploy the matching clock.

## Transfer

Values are RMS of window means in microtime. Even averages opposite polarities. Signed pools the two individual corrected readings against the isolated clock. The primary R1008 window is 2096–2176. Cross-validation (`training.txt`) and holdout (`holdout.txt`) also show odd leakage, earlier windows and signal noise tests.

|Panel|Raw even|Shape even|With mean even|Raw signed|Shape signed|With mean signed|
|---|---:|---:|---:|---:|---:|---:|
|Grouped validation|852|127|119|4603|4525|4527|
|R1008 restored|543|882|401|591|913|464|
|R1008 stripped|566|869|434|619|905|501|
|Restored dt=.04|543|881|400|589|911|461|
|Stripped dt=.04|565|869|433|618|904|500|
|Restored half strength|136|221|100|179|250|154|
|Stripped half strength|141|217|108|189|251|166|

Restored W actual even age +553 receives only +67 predicted correction. Restored P actual +532 receives +1681. The correction is almost independent of sign, with only 1.84 microtime RMS odd leakage. Halving pulse amplitude divides the discrepancy by about four. Injecting independent Gaussian noise after feature extraction over 40 repeats per sign changes late predicted corrections by at most .079 RMS microtime for σ=10⁻⁷ and 16.5 for σ=10⁻⁵. This check omits correlated calibration, raw-field and phase errors.

The extrapolation check (`audit.txt`) finds a maximum training ridge leverage of .442 using the RMS-normalized 15-column design. The mean R1008 restored P input has leverage 57.0 and one product 3.45 times the training maximum. Concentration squared alone contributes +1233 to its prediction. Conversely restored W has leverage .014 and every product lies below 2.4% of the corresponding training maximum. Even in this low-signal regime its actual error exceeds 550. Removing individual training groups moves the six-feature P prediction from −197 to +1394. Neither model warrants a universal correction claim. A further test should vary pulse spectrum and measure missing local dynamics, including time-lagged shape or scalar derivative responses.

Run `bash round1017/shape/replay.sh` from the repository root. The compact files depend on the archived R981/R982/R989/R999/R1002/R1008 records. No new trajectories were generated.
