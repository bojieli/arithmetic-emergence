# Can a clock reject interference using its own earlier measurements?

Yes for this specified single-tone family, with a known launch and high measurement precision. The clock-only intensity estimator correctly classified all 33 initial simulations after adapting to frequency error. It then classified ten held-out runs correctly. The experiment assumes an externally supplied model of the free clock, a shared spatial phase reference, and a prescribed observation time.

## Observations and timing

We ran the R147/spectrum scalar update with d=8, γ=0,.001,.032 and clock radius 19.5. We kept the same RMS 10⁻¹¹ displacement in the tests of coherent interference. The detector reads the complex transverse second-mode projection R at 73 axial sites |X|≤.9 at T=0 and T=29.4. Its intensity-only version receives just |R|². The single fixed window H is the convolution of 18 centered five-site means. Neither sender mode, a clean experimental baseline, an oracle tracker nor any trajectory besides the test itself enters the estimate. The trial's launch, lattice dynamics and phase convention are specified in advance. The solver still evolves all fields to generate a trajectory.

At axial signal speed c=1.099509, even instantaneous local sensing cannot gather the final measurements at X=0 before T=29.4+.9/c≈30.219. This excludes transverse projection, processing, and delivery to a moving observer. T=29.4 is a diagnostic sample, not a demonstrated event trigger. The decision has no frame or aperture selection.

## Single-tone calculation

Write δ=2π/5. For a given real intensity record define
\[
 I_t=\sum_{j=-36}^{36} H_j |R_j(t)|^2 e^{-i\delta j},\quad
 E_t=\sum_j H_j|R_j(t)|^2.
\]
Suppose the coherent displacement in the projected clock is A exp(i(δ+q)j), with unknown complex A and zero added canonical momentum. Let U be the known smooth free envelope computed from the specified preparation. Define
\[
 L_s(q,t)=\sum_j H_j j^s\bar U_j(t)e^{iqj}.
\]
Under free evolution the contaminating term in I is approximately A z_q(t)L₀(q,t), where z_q is the scalar displacement response with initial value one and zero momentum. The opposite sideband and low-frequency terms are suppressed by the window's high-order zeros. The nonlinear field can change the response. We check this approximation using controls and direct simulation. The squared frequency factor for the discrete kick is
\[
 \mu=K[2-2\cos\delta+2-2\cos(\delta+q)]
 +64(1+K-K/64)[2-2\cos(5(\delta+q))].
\]
The predictor uses the same four-step coefficients for momentum kicks and position updates as the scalar law. At q=0, z(29.4)=−.9394807683. Thus the intensity-only correction is
\[
 I_{\rm corr}=I_{29.4}-I_0 z_q(29.4)L_0(q,29.4)/L_0(q,0).
\]
The comparison field estimator at q=0 subtracts the propagated complex matched launch coefficient from R before computing intensity. Both decode 3 round(arg(I_corr²)/δ) modulo five, provided corrected relative contrast exceeds 10⁻¹² for γ=0,.001 or 1.024×10⁻⁹ for .032. The latter is the previously specified higher threshold for a different coupling.

## Fixed frequency result and failure

For a=2 and b=0,…,4, matched phases 0 and π/3, γ=.001, raw intensity correctly labels 2/10. Both corrected versions obtain 10/10. Minimum corrected intensity contrast is about 2.96×10⁻¹². All six omitted-input tests and both γ=0 controls return false raw labels. All eight abstain after correction. Both γ=.032 active b=2 trials recover 4. The matched launch field estimate's absolute error is below 3.5×10⁻¹⁷ in projected units.

At phase .733, detuning by just one ring frequency bin, q=2π/4800, leaves relative interference 3.9×10⁻¹¹ in the uncoupled case. Both estimators report 1 in that control and report 1 instead of 4 for γ=.001. This motivated a separate adaptive test.

## Frequency adaptation and held-out check

Estimate q using the imaginary part of the ratio of first to zeroth launch intensity moments, with the same weights and carrier. The corresponding model ratio is L₁/L₀. Its derivative is i[L₂/L₀−(L₁/L₀)²]. Use three Newton steps starting at zero, clipping to |q|≤.04. Keep q=0 when launch contrast is below 10⁻¹¹. No input label or known interference amplitude is used.

The adaptive intensity estimator gives 33/33 on the initial set. That set informed the repair. We then evaluated ten separate simulations at b=3, phase .41 and signed bin shifts −1,+3,−5,+20,−20, each at γ=0 and .001. The largest inferred frequency error was 1.32×10⁻⁵ of one bin. All five controls abstained with residuals below 4.8×10⁻¹⁵. All five active tests returned 1, with contrast 4.41–4.44×10⁻¹². The five holdout inputs share the same product. These counts describe a deterministic panel, not a statistical accuracy estimate.

## Limits

A follow-up rounded each observed intensity before processing. All 43 adaptive calls survived an absolute step 2⁻⁴⁸. At 2⁻⁴⁴, four of sixteen controls fired and two of 22 ordinary active calls failed. At 2⁻⁴⁰ only 20/43 calls were correct. These are absolute fixed-point steps in the simulated units. We have no general bound on perturbations, rounding or envelope uncertainty.

A launch intensity alone cannot identify an arbitrary extra momentum. Two disturbances with identical displacement and different momentum give the same initial observations and generally predict different later fields. Additional observation times would be necessary to identify that degree of freedom. Multiple tones and uncertain emitter phase are also outside this test. The computation still depends on an externally programmed readout.

## Replay

Run `sh replay.sh scores` for scoring from traces or `sh replay.sh` to regenerate all tests. Python 3 and C++17 are used. The collector reads R147/spectrum and R143/delivery. Hashes are machine-specific. In score.log the columns are a,b,γ,perturbation type,phase,target then three label/contrast/doubled-phase readouts (raw, field, intensity) and launch coefficient error for matched cases or measured magnitude otherwise. Label 5 is abstention. In adaptive.log the last columns are target, label, estimated offset in bins and corrected contrast. In precision.log the three success/failure pairs represent controls, γ=.001 active and γ=.032 active.
