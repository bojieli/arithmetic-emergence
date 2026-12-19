# R855 controls before signed volume retrieval

The [scorer](score.py) applies the [R813](../../round813/transfer/score.py) regression identically to all paths. Use the 14-dimensional mass projection, R813 retrospective bandpass (.23–.55 rad/sample) and Hilbert phase with reflected 96-frame padding. With τ=t−120, estimate v and ω by ordinary linear regression of centroid and phase. For each sign and path separately regress the position and phase on 1, τ, τ², cos(2ωτ), sin(2ωτ), τ cos(2ωτ), τ sin(2ωτ). Acceleration uses twice the quadratic coefficient. The phase observable uses the coefficient itself. Difference + and − runs and divide by .0006. Both signs use the same fixed speed u=.713625356 for comparison, with R847 measured velocity v and rest frequency ω₀ from the corresponding zero-gradient path.

## Replication and denominator control

The original R846 .48 axis errors reproduce to better than 10⁻⁷ in both windows. Holding those signed numerators fixed and replacing only the reference v and rest rate by K55 values gives the entries below. This mixed comparison tests how much of a shift could arise in the prediction alone.

| Window | Axis acceleration | K55 denominator only | Axis phase | K55 denominator only |
|---|---:|---:|---:|---:|
|40–200|−5.577%|−1.542%|+1.549%|+.475%|
|60–180|−7.890%|−4.309%|−4.830%|−5.755%|

Here the predicted acceleration per gradient is v²−u² and the predicted quadratic phase coefficient per gradient is ω₀ v sqrt(1−v²/u²). The first interval's apparent acceleration failure would clear if only the denominator changed. The second would still fail. Actual motion and phase on the new trajectory must be measured. Original interim output (`interim.txt`)

## Detector stress tests

Construct known position and phase polynomials with the prescribed odd coefficients and added oscillatory nuisance. Both regressions recover injected positive, negative and zero biases, including the signs and the factor of two, to within 10⁻¹¹. [Tests](tests.py)

For a clean rotating signal, construct 125 real channels from two orthogonal unit mass-block vectors with phase ω₀ r (t−T)+g ω₀ v r (t−T)², r=sqrt(1−v²/u²), ω₀=.407, g=±.0003. Independent ideal position curves have acceleration g(v²−u²). Running the full detector at v=.4577, T=120 recovers the exact acceleration but biases the R813 phase coefficient by +4.08% on 40–200 and −3.48% on 60–180. At v=.4435 the corresponding errors are +2.46% and −5.13%, crossing the 5% criterion on a perfect test. Padding 80, 128 and 192 reproduces the sign change. The R796 causal estimate errs by less than .0013% in these controls. The test measures finite-record estimator sensitivity in the presence of a chirp. The exact numbers depend on the initial rate and onset. All synthetic variants (`chirps.csv`)

A post hoc diagnostic warps each actual R847 zero-gradient waveform via t→t+g v t(t−240), using cubic interpolation and retaining both endpoints. Compare phase extraction after warping the waveform against warping the extracted phase. Normalize their odd difference by the original angular rate times v. For K55 at .48 this commutation discrepancy is +2.660% and −1.828% with Hilbert and −.483% and −.386% with R796 in the two windows. At .40 K55 the respective discrepancies are −.392%, −2.854% and −.003%, −.178%. This tests the response of the detector to changing cadence with the observed internal oscillations present. It cannot simulate a physical acceleration and supplies no universal correction. No scored residual is adjusted by these controls. Injection ledger (`injection.csv`)
