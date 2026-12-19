# R641 • Which instability first drains the native mixed core?

**For the R629 seed 620 at dt=.05, two inversion-odd neutral bound modes account for an estimated 99.3% of the radiative loss near 1% depletion.** The odd fundamental orientation mode grows faster, yet radiates very weakly. Its initial growth redistributes the internal orientation. The two neutral modes grow more slowly and emit into the j=2 channel. The earlier counterrotating j=1 modes remain observable but contribute little to the first percent of loss for this preparation.

## Timing and boundaries

The first 1% loss of E100 uses the median t=5000…20000 baseline. The R623 and R630 times were known when developing this explanation. The R646 predictions are blind.

|Trace|Outer treatment|h|dt|Estimated crossing|Observed crossing|
|---|---|---:|---:|---:|---:|
|R642 replicating R623|R400 zero exterior|1|.1|911468|914500|
|R642 replicating R623|R400 zero exterior|1|.05|922387|930500|
|R642 replicating R630|R400 zero exterior|.5|.05|922387 at h=1|930500|
|R644 replicating R629|R800 even reflection|1|.05|925529|934000|

R642 evolves r(X−1) with a zero exterior beyond R400 and damping from r=200. R644 uses an even-reflected extension at R800 with damping from 400, preserving a constant transformed neutral tail. The initial monopole has mean X−1≈−.0036146 at R400. Forcing a zero value there raises the effective background seen by the core. The leading estimate scales the discrete carrier by 1.00361. At dt=.05 this gives .3960314 compared with .396030 measured in R642. The wider R644 trace gives .394607 versus .3946069 predicted at the original vacuum. The upper and lower sidebands shift with the carrier. The approximate scale correction was introduced after inspecting the R642 line frequencies. The two domains have different boundary conditions and absorber widths as well as different radii.

## Blind forecasts

The frozen forecast.txt has SHA256 78a350d1e2736221ce253061436d76d83626858ab633e7ba7b22490f33a47c04. The first 1% loss estimates for seeds 646, 647, 648 and 649 are 1019930, 994526, 996993 and 932400. For seed 646 with even and odd projected random noise, estimates are 1199705 and 1020432. Projections use (f±inversion f)/2 without variance rescaling. The target error is 5%. Forecast columns after the seed and sector are 0.01%, 0.1%, 1% and 10% depletion times and seven power fractions at 1%. The 10% forecast extrapolates the small-amplitude law beyond its expected accuracy.

### Which forecasts worked?

* R646, R647 and R651 (`holdout.txt`) comprise 18 held-out starts at the original resolution. Their mean absolute percentage error in timing is **0.700%**, with a 2.944% maximum. Repeating seed 620's 934000 for every start would yield 13.63% mean error. R651 tests three fast and three slow forecasts selected from a scan of 10000 seeds. Every fast case preceded every slow one. The model misordered two slow cases. These are deliberately selected trials, and the mean gives each trial equal weight.
* R652 and R653 (`transfercheck.txt`) repeat six starts from R647. Halving h changes the calculated times by less than .02%, and mean error stays near .51%. Halving dt matters. The unchanged forecast gives 2.79% mean error, while recalculating the discrete equilibrium and projections gives .51%. For seed 650 the latter predicts a change in the 1% energy share carried by the even j=2 mode from 74% to 9%, and an increase in the two odd neutral modes' share from 20% to 91%. Its timing error drops from 6.39% to .34%. This tests timing directly. The percentages assigned to each mode remain predictions.
* [R650](../../round650/engineered/report.md) intentionally changes the Gaussian perturbation vector. At equal total norm the observed 1% loss times for enhancement and cancellation are .737M and 1.3575M. The even-only controls give 1.1185M and 1.4715M, with zero external seed at 1.209M. A linear cancellation leaves residuals on the scale of neglected terms. The linear model cannot forecast an infinite lifetime.
* [R644](../../round644/centers) with seed 620 at dt=.1 reaches 1% at 918500 versus 914564 predicted. At dt=.05 and zero applied seed the estimated 1% crossing is 1207570 versus 1209000 observed. The latter is dominated by the even j=2 launch, accounting for about 94%. At dt=.05 with the seed, extrapolation to 10% gives 1045318 versus 1184000 observed. Saturation, changes in core parameters and neglected channels limit the method well before dissolution.

The additional SHA256 checksums are 1a20213b329a3560e87690c3f05ce484f1387c0212085f4c8e447119f9b70337 for second.txt and 60442a72fe5cca0c05e737a0fa6c898684031b48bbbb29a85117b272dcea7d0d for transforecast.txt. The first contains R647 and the extremes for R651, the second contains R653 and R652.

## Launch calculation and independent tests

Starting with the R494 profiles, solve the discrete stationary problem at the original integrated carrier action using the R571 equations. Work with the midpoint radial variable r(X−1), centered velocities and the fourth-order positive spatial Laplacian T+h²T²/12, with T the second-order stencil. For each temporal harmonic j from −4 to 4, use 25 internal sites and separate simultaneous x,y inversion into 13 even and 12 odd components. Perturbations vary as

    exp[(z−ijω)t + 4πijZ/5],     z = γ+iΩ.

The central site coordinate is Z. The measured temporal frequency after spatial projection is Ω−jω. The wave equation uses the discrete frequency squared [2 sin((jω+iz)dt/2)/dt]² and the full linearized potential in this truncated basis. At the outer edge approximate the remaining medium by its local asymptotic masses and impose outgoing or decaying solutions with the matching dispersion. The original core calculation uses R150. The more extended weak core requires R350…395. [pencil.py](pencil.py) and its variants locate poles through zeros of the reciprocal of a projected resolvent. The targets are selective, and some initial guesses miss or duplicate roots.

For a simple pole let x be the right null vector and y the transpose-left vector. Set the norm of the targeted harmonic of x/r to one at the first midpoint. Let δX,δP be the projected launch data minus the discrete solution in the transformed variables. Repeated j mod 5 use the same initial site projection. With d_j=sinh[(z−ijω)dt]/dt the initial coefficient is approximately

    c = Σ y_jᵀ (δP_j + d_j δX_j) / (2 Σ y_jᵀ d_j x_j).

This is the residue of the discrete resolvent with the centered velocity initial condition. It neglects the frequency derivative at the outgoing boundary and interpolates launch data from the R494 profiles. [basis.py](basis.py) applies it to the unperturbed launch and each of 250 independent real site coefficients. All Gaussian perturbations then use the affine map c=c₀+Ma, where a scales displacement and velocity by 1 and .4 respectively and the common radial envelope is exp(−r²/288).

The neutral pair was identified after the first R642 spectrum revealed an omitted growing line. The two counterrotations, odd orientation and higher Ω j=2 pole were initial targets. R644 checks both sets under a new outer treatment. The following central fits (`compare.txt`) use seed 620, dt=.05, R800 and 20k Hann windows centered at 30k…210k. Rates and launch magnitudes are in units of 10⁻⁶, with the computed value first and fitted value second.

|Parity and dominant harmonic|Signed frequency|γ|Launch|
|---|---:|---:|---:|
|odd j=1 orientation|−.394607|24.33 / 25.26|13.68 / 11.85|
|even j=1|.393011|5.882 / 6.071|4.815 / 5.096|
|even j=1|.394080|2.448 / 2.519|5.714 / 5.280|
|even j=2|−.340542|1.982 / 1.984|2.065 / 2.085|
|odd j=0|.394644|9.574 / 9.567|3.174 / 3.172|
|odd j=0|.406040|9.841 / 9.843|.823 / .821|
|even j=0|.393398|6.063 / 6.064|3.396 / 3.072|
|even j=2|−.755125|7.790 / 7.795|1.719 / 1.633|

The two neutral modes are bound below the first massive neutral threshold. Odd parity excludes the spatially uniform massless eigenvector. A neutral perturbation of the carrier can still couple to the j=2 outgoing sideband at 2ω−Ω. The signed action S and its outward flux F obey

    S = h Σ(−Im d_j) |x_j|²,     2γ S + F = 0.

For a cut at radius 100 the exact discrete F is the sum of Im(x_inside* x_outside) over links crossing the cut, with weights 4/(3h) and −1/(12h) for one- and two-step links. The balance test (`balance.txt`) finds S=−733.53 and −1560.74 for the two odd j=0 modes, with F=.014045 and .030718. Both grow by emitting positive signed action. The even j=2 mode has S=345.89 and F=−.005389. It emits negative signed action through j=−1. Relative balance errors are below 6×10⁻¹⁰ across these and the weak checks. The balance is an identity of the linearized equations, giving a check of signs and discretization.

For real fields both a pole and its conjugate enter. The time-averaged outward energy per squared launch coefficient is estimated at radius 100 as

    P = (8π/25) Σ(−Im d_j) Im(x_j* ∂r x_j).

The j=2 channel carries over 99.6% of P for each odd neutral mode. The j=−1 channel carries over 99.4% for the even j=2 mode. Equation [loss.py](loss.py) integrates the independent powers, ΣP |c|² expm1(2γt)/(2γ), equating the sum to .01 × 18.038. The fast odd orientation has negligible linear radiation and saturates, so it is excluded from this estimate. Interference between nearby lines and nonlinear mode conversion can matter. For example, at zero external seed the tiny even neutral launch estimate of .078×10⁻⁶ misses the fitted .487×10⁻⁶, and odd amplitudes originate near the numerical noise floor. Such errors could control trials that deliberately suppress the leading lines. The earlier [R609 calculation](../../round609/commuting/report.md) tested the same projection in the swapped operator with zero and .001 seeds. Those timings and mode assignments refer to a different operator.

## Weak mixed core at .407

**R655 resolves exponentially growing radiative satellites at both time steps.** The leading measured rate is about 2.45×10⁻⁷ at dt=.05 and 2.55×10⁻⁷ at dt=.025. These rates give only 2.45…2.55 amplitude e-folds by 10M. The long lifetime is consistent with suppressed radiative growth. It does not establish exact stability.

The R634 energy variation contains a substantial reversible component. A low-frequency even j=2 mode calculated after seeing the energy peaks accounts for the dominant E100 oscillation. Its computed |γ| is below 10⁻¹³ at this truncation. Linearizing the integrated energy gives the following amplitude comparison (`modulation.txt`) with the R634 spectra (`weakfft.txt`). All amplitudes are fractional.

|dt|Computed Ω / observed|Computed E100 / observed|
|---|---:|---:|
|.1|.00003691 / .00004461|.000717 / .000655|
|.05|.00006012 / .00006095|.000219 / .000206|
|.025|.00008315 / .00008294|.00002463 / .00002200|

The .1 waveform has multiple drifting peaks. At .05 E50 and E150 give .000344 and .000168 compared to .000322 and .000157 measured. These oscillations dominate the early E100 diagnostic. The model's integrated loss due to growing radiative satellites at 10M is only about 5×10⁻⁹ with seed 620. Direct carrier radiation, averaging effects and initial transients are separate contributions.

### Targeted checks and an omitted faster mode

[Registered weak predictions](protocol.md) used a cluster near Ω=.012. The central fits (`weakcompare.txt`) use fifty Hann windows of length 200000 sampled at intervals of 20 on each R655 trace. At 1…10M the even j=2 line near .01185 has γ in 10⁻⁶ units of .136120 vs .134449 predicted at dt=.05 with seed 620 and .136191 vs .134449 without seed. At dt=.025 it has .143209 vs .142089 with seed 620. All three launch magnitudes agree to within 1%. At .05 the seeded odd j=0 line gives .019638 vs .019797, while the zero-seed odd projection remains at roundoff. Other odd j=2 lines (`oddcompare.txt`) include a close neighbor near .01205 at .070526 vs .069237.

Crucially, targeted agreement did not establish which mode dominates. Searching the aliased spectra (`spectral_summary.txt`) in 1M Hann windows revealed an even j=2 line growing nearly twice as fast. In the j=−2 projection its alias has frequency −.14976. Its frequency and simultaneous j=1 line pointed to Ω≈.021306. The corresponding pole was then calculated from the core. This is an exploratory discovery. Relative amplitudes in the internal space and the growth rates agree closely in all three datasets (`fastverify.txt`). The 1M FFT bin amplitudes have a window-dependent bias when the line falls between bins.

|dt and seed|Computed γ ×10⁶|Fitted γ ×10⁶|Computed launch ×10⁶|Bin-based launch ×10⁶|
|---|---:|---:|---:|---:|
|.05 zero|.243114|.244672|.06068|.06137|
|.05 seed 620|.243114|.244631|.80868|.79776|
|.025 seed 620|.254611|.254750|.76547|.70378|

The dominant power leaves through j=−1. Varying h and R (`fasttest.txt`) gives γ ×10⁶ of .243229 at h=1 R395 and .243223 at h=.5 R350 for dt=.05. The corresponding .025 values are .254735 and .254711. At dt=.001 the value is .257113. At dt=.1 the pole is sensitive to detuning, giving .325835. An odd partner at Ω=.021821 has γ ×10⁶ of .10817 predicted and .10893 fitted at .05. Another even mode near Ω=.15994 grows at .10265 and emits mainly in j=0. An initial alias guess for this line yielded unrelated roots. Its corrected frequency and rate were subsequently checked in fasttest.py.

**The earlier 78…82M weak extrapolation from weakproject.txt is superseded.** With the faster mode included, fastproject.txt (`fastproject.txt`) predicts first 1% loss at **40.407M** for dt=.05 and **38.799M** for dt=.025 at seed 620, or **51.060M** and **54.737M** for zero external seed. These are conditional fixed-core estimates. Unseen modes, nonlinear saturation, leakage from the carrier and accumulated changes in the core can alter the timing. R662 tests enhanced and suppressed launches of the newly identified modes. Including the additional .15994 mode in the R662 model (`../../round662/engineered/forecast.txt`) shifts the .05 seed 620 prediction by 41 time units.

## Reproduction

Run `bash replay.sh` here to verify the frozen forecasts and regenerate fits from compact archives. `STATIC=1 bash replay.sh` additionally rebuilds the pole and projection calculations. Several variants adapt earlier solvers by text substitution and depend on those files in this workspace. R642 and R644 central data were reduced remotely by refine.sh with arguments r642 and r644. R655 used weakraw.sh, oddraw.sh and spectrum.sh. The stored summaries suffice for replay and do not require the large raw files. The fitted frequency convention for spectral_summary.txt is modulo 2π/20. Its columns within each tuple are alias frequency, final amplitude, slope times 10⁶, and log-fit R². The targeted comparisons use the signed representative near the predicted frequency. The search is limited by radial symmetry, N=4 harmonic truncation and the finite set of initial shifts.
