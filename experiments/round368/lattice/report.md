# Does a prepared three-dimensional packet survive the microscopic evolution?

A prepared rotating packet retained most of its initial signed angular content within twice its initial RMS radius for more than 100 nominal binding times, even when the scalar field had to develop dynamically. The smaller periodic boxes eventually gave a different answer. Mean drift and returning waves significantly changed the observed frequency before they substantially changed concentration.

## What was tested

The microscopic state has one real canonical pair per spatial site and counter label. Five labels and three spatial axes are specified by the rule. The simulation evolves every label in three dimensions. No radial symmetry, spectral projection or explicit binding force is imposed during evolution. The initial shape comes from a separate weak-field radial minimization. Its phase and polarization are specially prepared. A zero-scalar launch tests whether the field can develop around an existing wave. It cannot demonstrate spontaneous matter formation.

Use the canonical angular diagnostic J=J₁+2J₂ with Jᵣ=2 Im(Qᵣ conjugate(Pᵣ)) from the five-point Fourier coefficients. Define retention as the spatial sum of J inside 2R divided by its all-space sum at launch. This ratio need not lie between zero and one because J is signed and has no exact continuous symmetry. We cross-check a positive quadratic proxy V and the bare first harmonic A₁ separately. See methods.md for the complete dynamics, initial data and measurement definitions.

## Long-time result

Over 50–100 tB, at R=16 the mean retention was .97768 for the prepared scalar and .96263 for an initially zero scalar. At R=20 the corresponding results were .98564 and .98033. The positive V values were .98432, .96957, .98814 and .98274 respectively. The bare A₁ proxy gave .93772, .83632, .95671 and .89267. These differences matter. A nonlinear change of canonical coordinates and excitation of the second harmonic can look like loss of the first harmonic. The total signed J still decreased slowly, with slopes per binding time of −5.07×10⁻⁵, −3.75×10⁻⁵, −1.37×10⁻⁵ and −1.20×10⁻⁵ in the same order. These finite-window rates do not determine an asymptotic lifetime.

At R=40 during 3–4 tB the prepared and initially zero cases retained .98828 and .98714, compared with .10367 for the linear evolution. The mean central scalar in the zero launch reached −.03322, close to the prepared launch's −.03834. The comparison tests concentration at an earlier time than the 100 tB studies. The largest simulated packet has the shortest duration in binding units. At R=16 and 20 halving the time step changed the bare first-harmonic means over the last three binding times of the ten-time runs by less than .00021. Increasing each side by 60 changed those means by less than .00035.

A sponge dissipates energy in the exterior while the frozen surface holds its initial scalar value. Cumulative export by 100 tB was .493% and .237% of initial energy in the prepared R=16 and 20 runs. In initially zero runs it was 7.30% and 4.31%, of which 6.42 and 4.05 percentage points were counter-neutral. The dominant early emission accompanies formation of the scalar field. Later loss continues even in prepared runs. The sponge can absorb evanescent tails, so assigning every absorbed component to free radiation would overstate the evidence.

## Does a concentrated initial state suffice?

Perturb only the phase of the unseeded carrier, using Φ=χr²/(2R²). Adjust the initial momentum by the small label alias correction in chirp.md to keep the initial local J profile fixed. At R20 the extra energy in units A/tB was .431, 1.718 and 6.752 for |χ|=1,2,4. The leading kinetic prediction was .429χ². The signs distinguish inward and outward motion. No external field is applied.

At R20 the retention averaged over 7–10 tB was .984 at χ=0, .901 and .863 at −1 and +1, .096 and .156 at −2 and +2, and .035 and .030 at −4 and +4. The most strongly inward launch first put .976 of the initial J inside R during .2–.5 tB. That high transient concentration did not predict long survival. R16 showed the same qualitative separation. The |χ|=1 cases had substantial rebound between 3–4 and 7–10 tB. The data are compatible with a binding energy of order A/tB. They do not locate an exact threshold, characterize a basin of attraction, or test capture from generic initial fields.

An additional deterministic local phase scramble preserves the initial core J profile while greatly increasing momentum content and energy. At R20 the nonlinear run retained .344 of its initial J within 2R during 7–10 tB, versus .00216 for the free scramble. Yet its overlap fidelity |Z|²/(A₁(0)A₁(t)) against the original smooth carrier was only 1.7×10⁻⁶, compared with .987 for the coherent unseeded run. The signed retention alone could therefore misidentify a different excitation as survival of the same packet. The scramble cost 158 nominal binding energies and had a peak energy balance discrepancy of about 1%. This is a high-momentum control with appreciable numerical error.

## Does a neutral signal always measure the slow scalar field?

The five-label mean includes rapid spatial motion. At zero envelope momentum the neutral spatial mode cos(2πx/5) and the lowest second-harmonic transverse eigenvector proportional to (1,c,c,c,c), c=cos(2π/5), have the same rest frequency Ω=√[(2−2c)/8]. This follows by direct substitution into the five-by-five cell matrices. These two modes give nearly proportional momentum time series in a narrow band, with a sign that depends on x modulo five.

An expansion of the original launch predicts the complex neutral-to-second amplitude ratio at positive frequencies near Ω. The leading real ratio is −.36092 at x=0 and +.94490 at x=2 mod 5. The center estimates over 1–4 tB were −.283+.007i, −.357+.042i, −.343+.066i, −.350+.044i for R=16,20,28,40. A least-squares complex ratio left 48%, 6.8%, 3.2% and 2.1% relative residual in the neutral band. R16 was exploratory. At R28 the 4R probes on two axes differed in x residue. The observed ratios were +.922−.052i on x and −.353+.020i on w. The relative sign tests more than equality of frequencies. See fold.md and fold.csv.

A stronger test predicts both signals absolutely. If each mode is a passive mass Ω in the initial static field, the dimensionless radial operator is −∂²−2(Ω/m)²W. Its eigenvalues predict shifts of 3.000, 3.797 and 5.551 in units 1/tB for the carrier, lowest and next higher second-harmonic branches. The measured late shifts corrected for the discrete free time step were 2.743, 3.365, 4.935 at R16 and 3.111, 3.886, 5.555 at R20. These estimates use the prescribed initial field. The evolving mean and changes of the source shape are omitted.

Without amplitude or phase fitting, the complex spectral prediction errors at the center for the neutral and second-harmonic signals were 137% and 130% at R16, 19% and 31% at R20, 74% and 88% at R28, 56% and 66% at R40. At R28 and R40 these beat the free propagation reference of about 99% error in each channel, while remaining too large to claim full phase agreement. The two-channel relation is more accurate than the static prediction of the individual phases. See satellite.md, satellite.csv and frequencies.csv.

## Which excitations account for the observed leakage?

Under a uniform rotation by one label, the first and second harmonics acquire factors exp(2πi/5) and exp(4πi/5). A product of two first harmonics and a conjugate second harmonic is therefore neutral. If the carrier oscillates at ω and a second harmonic at ωⱼ, a neutral field can oscillate at 2ω−ωⱼ. The full nonlinear equation gives nonzero local mixing coefficients −.02548 and −.01684 for the two lowest even second-harmonic transverse modes, including the intermediate quadratic responses. This demonstrates a source term. To radiate, a finite packet must also supply spatial momentum. See mixing.md.

In the R16 prepared evolution the late central frequencies were .324770 for the carrier, .373125 for the lowest second-harmonic branch and .472215 for the next higher branch. The predicted differences were .27642 and .17733. At radius 4R the measured neutral peaks were .27645 and .17735. At R20 the same calculation gave .28436 and .17889. The measured peaks .28440 and .17887 were within .05 Fourier bin. Sub-bin agreement uses the spectral interpolation in data.md. The measurements are deterministic and do not provide independent significance estimates.

The two central modes have different origins from an exactly driven second harmonic at twice the carrier frequency. Starting from the specified q,P data excites additional free transients. To test whether those transients matter, change only the initial canonical second harmonic using its analytically calculated displacements and momenta. Keep the same Hamiltonian, central carrier, mean canonical position and exterior. The following numbers are power relative to the untreated R16 evolution, averaged spectrally over 50–100 tB.

* Removing the higher transient reduced its own power to .00244 and the neutral .177 line to .00218. The lower mode and .276 line remained at .988 and 1.014.
* Removing the lower transient reduced its own power to .0603 and the .276 line to .0647. The higher mode and .177 line remained at .886 and .967.
* Doubling the higher transient gave 4.33 times its original power and 4.17 times the .177 line power. The leading amplitude-mixing prediction was four times. The .276 line changed by a factor of 1.12.

This changes the initial energy and J as well as the targeted excitation. For the first experiment the changes were +.77% and +.57%, respectively. The crossed response of the two frequencies is stronger evidence for the branch identification than overall retention alone. The second peak assignment was developed after seeing the first selective result. The later checks are distinguished in select.md and combined.md. At the same time, the neutral energy absorbed per binding time fell to .190 of its original rate after removing just the higher branch. Total absorbed energy per binding time fell to .277. A residual rate remains. A preparation-dependent component cannot define a universal lifetime.

At R20, from 3R to 4R the .179 neutral signal was consistent with an approximately spherical outgoing wave. The relative complex discrepancy was .106 using the local long-wave speed in the static potential, 1.28 for an incoming wave, and 1.85 for constant phase. At R16 the two probes are almost half a wavelength apart so direction from this pair is ambiguous. The estimate from three axes is insufficient to integrate radiated flux over all angles. See radiation.md, radiation.csv, beat.csv and contrast.csv.

### Test at a larger radius

The R20 targeted change was designed after the R16 selective result. The forecast was at least a tenfold reduction in the two targeted bands. The central excited-mode power fell to .000534 of its unmodified value and the corresponding 4R neutral power to .000213. The lower-mode power and the second neutral line instead remained at .991 and 1.011 of their original values. The largest residual central peak within [.44,.52] moved to .45876. It no longer gave a frequency match to the remaining .179 signal. That mismatch is retained in beat.csv.

The initial J and energy increased .240% and .326%. The mean late retention was .98775 versus .98564. The neutral and total normalized export slopes remained .248 and .477 of their original values. Even a large suppression of one spectral line does not suppress the entire loss by that factor.

## Can a better preparation eliminate the leakage?

Removing both predicted free second-harmonic components at R16 reduced the two neutral band powers to .0325 and .0656 of the unmodified values. The signed mean retention over 50–100 tB rose to .98943. The positive proxy gave .99505 and the bare harmonic .97204. Total signed J averaged 1.00196 times its launch value. The last number shows why interpreting J as an exactly conserved probability would be incorrect.

The combined change increased the initial J by 1.67% and the energy by 3.03%. The late neutral export slope, normalized to initial energy, fell to .0482 of the unmodified value. The late total export slope fell to .110. The integrated export was initially larger, .194% versus .145% by 10 tB. By 100 tB it had reached .259% versus .493%. A lower late slope does not imply a proportionate reduction in energy lost during preparation or prove an arbitrarily long lifetime. The remaining loss has several channels, including the first harmonic, whose normalized loss rate increased.

The combined R20 repeat gave .98973 retention versus .98564 initially untreated. The two neutral band powers fell to .00624 and .01238 of the original. The neutral rate fell to .0425 of the original and the total rate to .385. First-harmonic export increased by 11.8%. The initial J and energy rose .70% and 1.22%. The remaining channels still matter even after the two leading neutral lines are substantially reduced.

The experiment isolates a substantial preparation-dependent contribution. Establishing an intrinsically stable object would require a controlled limit of the flux through distant surfaces, without external pinning, and persistence under a neighborhood of initial conditions. The chirp test already shows the response to an appreciable nonstationary perturbation. See combined.md and contrast.csv.

## Two different box effects

A static scalar tail of the isolated packet extends beyond any finite grid. At fixed N/R its missing energy is a nonvanishing fraction of the nominal binding energy, even as the packet grows. The leading omitted cube energy in binding units is

    ΔE tB/A = f ℓ/(b N/2),   f=(3√2/π)atan(1/√2).

At R=40 the raw dimensionless (mJ−E)tB/A varied by .12573 between N=420 and 700. The correction reduced the span to .00018. A linear extrapolation in 1/R² of the largest volume at each R≥32 gave an intercept of 1.007 after correction and 1.272 before correction. The zero-field launches gave −.9996. The leading weak-field predictions are +1 and −1. These are initial energy checks. J could change during evolution, so a positive value cannot prove stability. See tail.md and tail.log.

A second effect concerns time evolution. In a closed periodic box an initially absent scalar develops a drifting spatial mean. Summing the microscopic equation predicts mean(Q(t))−mean(Q(0))≈−mAt²/(2N³). During 3–4 tB, smaller boxes N=230 and 280 gave −.08894 and −.09548, compared with predictions −.08880 and −.09646. The first approximation eventually overpredicts the drift. At fixed N/R the leading mean at fixed t/tB stays of order one while the target core potential scales as 1/R². Suppressing this ratio suggests N much larger than R^(5/3) in scaling. Delaying speed-one returns throughout an interval proportional to tB instead suggests N of order R². See periodic.md.

The global mean alone does not specify the local response. The differences in central scalar between small and larger periodic controls stayed below 9×10⁻⁸ before N−4.5R. During 3–4 tB, the small versus large periodic retentions were .96771 versus .96893 at R16 and .98316 versus .98364 at R20. Yet the central scalar and phase had already changed. At 7–10 tB the small periodic retentions had dropped to .755 and .773, compared with .971 and .984 with exterior damping. The larger periodic runs ended near 4 tB. They test the first return, leaving the late-time isolated limit unresolved.

A zero scalar fixed at a spherical exterior also shifts the late potential relative to the isolated tail. The leading dimensionless phase-rate correction for a static source is 2ℓ/(b R_b), about .64 in the primary boxes. See offset.md. Concentration and clock rates therefore require separate tests.

## Can the delay of the first return be predicted?

Two unseeded periodic volumes give almost identical central mean fields until radiation from the nearest periodic copies arrives. Their difference lets us time the first return. In a linear continuum approximation each of six neighbors contributes an eventual change −α/N where α=mA/(4π). Define the delay as the first crossing of the half-step −3α/N minus the vacuum time N. Evaluate the waveform around the first arrival as well as this one crossing. No measured time shift is used in generating the predictions.

A slowly varying scalar background changes the low-frequency neutral speed to c(s)√v(s)≈1+2s. Integrating this correction along a vacuum ray through the time-dependent leading field yields a first-order travel estimate. For a spherical source switched on at launch its large-box form is

    Δt ≈ 3α [1+log(N/(2R))−⟨log(ρ/R)⟩].

The average uses the initial density and equals −.22209 for this family. The factor three follows from the retarded field at the emitter and the nearly static field near the receiver. The numerical prediction uses the full retarded linear field and includes nearby images. See images.md, travel.md and delaylaw.md. No motion of the source profile is included.

After inspecting two exploratory cases, the six new volume pairs, forecasts and error measures were frozen in hold.sha256. At R16, N=270 and 300, measured delays were 19.52 and 20.43 lattice time units against 22.84 and 23.52 predicted. At R20, N=340 and 400, the delays were 15.27 and 15.45 against 18.31 and 19.15. At R28, N=390 and R40, N=460 they were 9.78 and 6.00 against 12.35 and 8.15. The larger reference boxes reached N=730. Before N−4.5R, absolute central differences never exceeded 1.12×10⁻⁷ in the six comparisons.

The first-order model reduced the RMS error of the six crossing times from 15.29 to 3.01 time units. A model with half the speed correction gave 6.19, and using the unexpanded inverse speed in the same straight-ray calculation gave 3.44. All six measured delays were smaller than the leading predictions. In the waveform comparison every first-order prediction improved over no delay. However, half the correction performed better at R28 and R40. The R40 predicted carrier phase difference also had 9.5% larger RMS error than the no-delay model. The broad pulse is sensitive to source dynamics, impedance and dispersion. The results support a delay on the predicted scale while leaving its physical decomposition and precise coefficient unresolved.

At R20, N=280, changing the initial field amplitude multiplier to .6, 1 and 1.2 gave delays of 3.42, 15.16 and 23.69 versus predicted 6.23, 17.30 and 24.92. The prediction scales the profile by the squared amplitude and holds its shape fixed. In the weakest case the first-order waveform discrepancy was 20% larger than that of the no-delay comparison. The simple speed model does not isolate the propagation rate from dynamics at the source and receiver. At unit amplitude the half-step timing check gave 15.155 versus 15.160. The comparison used a larger reference side of 460 instead of 610. Both reference fronts lie outside the scoring window. See holdmetrics.csv and validation.log.

## Numerical scope

The long R16 control results and quadrature checks are given in control.md. The mean retention over 50–100 tB ranged from .97768 to .97840 across precision, step, volume and damping controls.

A separate NumPy implementation generates primitive coefficients by polynomial interpolation and evaluates shifts by array permutations. On a periodic N=50 test after eight steps, the largest discrepancy divided by max(1, absolute reference) over the first eleven integrated diagnostics at t=0 and 2 was 9.79×10⁻¹⁵ in double precision and 1.31×10⁻⁸ in single precision. This checks the implemented motion and original diagnostics. It does not independently verify every later diagnostic or the boundary. Archive files audit.py, check.py, audit.log and data.md describe the checks.
