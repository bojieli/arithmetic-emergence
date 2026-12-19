# Predicting the motion and phase of a finite clock from a resting one

For the free Gaussian family studied here, **one spatially resolved rest evolution determines the entire family of moving clocks**. The prediction needs the complex field spectrum and adjacent-momentum charge correlations. A single resting phase trace or a momentum probability distribution alone does not contain those observables.

The exact prediction agrees with 12 newly launched waves and seven archived cases to within 3 × 10⁻¹⁴ radians over the flight. This precision follows from a linear identity. A more useful test is how little rest information still works. A reduced calculation using 35 real moment values per time step predicted the final delay to within 0.513% in all 19 cases. Four derivatives of a logarithm were sufficient for a useful prediction of the focused packet, but that approximation failed for the broader spectrum.

## What is being predicted?

The observer follows the circular center of the projected signed charge of a three-dimensional wave. The reading is the unwrapped negative change in phase of the complex clock projection at that center. As in [R149](../../round149/competition/report.md), we invert a measured stationary angle curve to convert the moving angle to indicated age A. At laboratory time 30 the indicated delay is D = 30 − A. We report both |D̂ − D|/|D| and |Â − A|/A. The numerators are equal. The denominators can differ by orders of magnitude.

For a new launch at axial wave number .175, the focused packet registered a delay of .905770. Its measured path gave the ideal relativistic delay .942310. A fourth-order formula using only resting data predicted .902407. Its error was **.371% of delay and .0116% of elapsed time**. The same wave number on the broader packet produced a delay of .480276 against a path prediction of .619083. The fourth-order approximation failed there, predicting 4.60692. Retaining the full rest spectrum recovered both delays.

The clock's deviation from ideal proper time and the error in our prediction are different quantities. A successful prediction includes any wave-packet bias. It does not remove that bias.

## Why a rest measurement suffices

The simulations use the d = 8 free lattice, time and spatial step .025, period L = 120 and axial momenta p = 2πj/L for −24 ≤ j ≤ 24. The preparation has Gaussian spectral amplitude exp[−p²/(4s²)] at rest. Moving it to wave number k changes the amplitude to exp[−(p−k)²/(4s²)] and adds a known linear phase ℓ(k)p. It keeps the focusing chirp and the canonical position-to-momentum relation fixed. Thus each initial Fourier mode, in every transverse band, is multiplied by

    Bₖ(p) = exp[kp/(2s²) − k²/(4s²) + iℓ(k)p].

The launch convention uses ℓ(k) = 30c²k [(m²+c²k²)^(−1/2) − (μ²+c²k²)^(−1/2)] with gap m and axial chirp parameter μ. The equations are linear and preserve axial momentum. Consequently Bₖ multiplies that mode at **every** time, including its canonical momentum. No explicit frequency formula, measured moving velocity or moving phase appears in the prediction. Different transverse momenta and all five magnetic bands can interfere.

Let Uₚ(t) be the resting projected complex amplitude at the transverse origin, resolved by axial momentum. Write Δ = 2π/L. Let Jₚ(t) denote the resting contribution to the first circular moment of charge from adjacent axial momenta p and p−Δ. More explicitly, if u and P are the projected displacement and canonical momentum at each transverse momentum,

    Jₚ = Σ transverse (i/2) [conj(uₚ) Pₚ₋Δ − conj(Pₚ) uₚ₋Δ].

The first mode with no retained lower neighbor contributes zero. The moving moment multiplies each term by conj(Bₖ(p)) Bₖ(p−Δ). Its common real factor drops out of the argument. Define two finite complex sums

    H(v,t) = Σₚ Jₚ(t) exp[v(p−Δ/2)]
    F(z,t) = Σₚ Uₚ(t) exp[zp].

The predicted centroid and field there are

    ξₖ(t) = arg H(k/s²,t) / Δ
    Xₖ(t) = ξₖ(t) − ℓ(k)                 modulo L
    field(Xₖ,t) = exp[−k²/(4s²)] F(k/(2s²) + iξₖ(t),t).

This also explains why the choice of initial position has no effect on the ideal continuous center phase. The linear phase translates both the packet and the observer. In the stored detector the field is interpolated between the nearest two sites. We evaluate F at each neighbor instead, using X_site + ℓ(k) in place of ξₖ and the same interpolation weights. The continuous and sampled phase predictions differed by at most 5.9 × 10⁻⁶ radians in these tests. Circular positions must be unwrapped for a trajectory that crosses a boundary. Here the moment argument stayed on a single branch.

The calculation uses a **rest history through the observation time**. It converts that history to another preparation. Forecasting before any flight would require preparing, measuring or calculating that reference first. A nonlinear interaction that couples axial momenta generally destroys the identity.

## A low-order prediction and its failure

For a reflection-symmetric launch define hⱼ and fⱼ as the coefficients of vʲ and zʲ in log[H(v)/H(0)] and log[F(z)/F(0)]. These coefficients are normalized complex cumulants divided by j factorial. They are calculable from the corresponding first j resting moments. At each time put

    a = 1/(2s²) + i Im(h₁)/(s²Δ)
    b = i Im(h₃)/(s⁶Δ).

Then ξₖ = Im(a) k + Im(b) k³ + O(k⁵). The angle lag of the moving clock relative to rest is the value at observation time minus its value at launch of

    Im[ f₂ a² k² + (2 f₂ a b + f₄ a⁴) k⁴ ] + O(k⁶).

The even powers follow from reflection. This equation is for the Fourier-interpolated center, so comparison with archived records also includes the small site-interpolation discrepancy. It requires a nonvanishing charge moment and complex field, and a log expansion valid over the sampled displacement.

* The focused preparation uses axial (s,μ) = (.20,.90), transverse (.30,.65) and canonical momentum −.90i times the initial field. The fourth-order prediction missed the delay by at most .194% through k = .15, .637% through .20 and 2.18% through .275.
* The [R148 broad preparation](../../round148/age/report.md) uses (.40,.75) on all axes and the same polarization. At k = .15 its fourth-order relative error was 548%. Raising the retained index bound from 24 to 36 and then 48 at fixed period reduced this to 119% and 3.24%. The exact relation still held at both higher cutoffs. These cutoff changes also change the preparation.
* Higher truncation order did not always help. At k = .275 on the focused launch, the sixth-order delay error was 1.01%, the eighth-order error 8.64%. The approximate center can remain accurate while the phase approximation fails. A series of the logarithm can become unreliable when a complex sum is small or has a nearby zero. We did not locate such zeros or prove a convergence radius.

## A compact alternative that keeps the complex interference

We approximated the exponentials in H and F on their respective bounded real momentum intervals using Chebyshev interpolation at n+1 cosine nodes. Each interpolant can be summed from n+1 Chebyshev moments of the resting weights. We take the phase **after** summing. With reflection symmetry the field needs only the even complex moments. For the charge correlation the even moments are real and odd ones imaginary. At degree 16 the predictor uses nine complex field moments and 17 real charge numbers per time, or 35 real numbers total. The rest phase follows from the zeroth field moment. A known time grid and launch parameters are additional inputs.

Across the original M = 24 data, the worst endpoint delay errors on the focused and broad shapes were respectively

* Degree 12 gave 8.03% and 13.01%.
* Degree 16 gave .355% and .513%. The worst elapsed-age errors were .0268% and .0219%.
* Degree 20 gave .00330% and .01185%.
* Degree 24 gave .0000111% and .0000540%.

This was a follow-up after inspecting the failed cumulant prediction. It demonstrates a reduction for this finite family. Without reflection symmetry more coefficients would be needed. We have not tested measurement noise or a finite local sensor. A small charge moment or a nearly vanishing center field can amplify errors.

## Validation and replay

[rest.cpp](rest.cpp) emits no moving samples. [predict.py](predict.py) reads only its two records and fixed preparation metadata. [launch.cpp](launch.cpp) independently applies the shifted initial Gaussian before advancing each mode. Both programs share the R149 free update, so agreement checks the transformation and implementation rather than validating the underlying physical law.

We checked new k = .075, .125, .175, .225, .275 and −.175 for both shapes, plus archived k = .10, .15, .20 for both and .05 for the broad case. The largest full-spectrum endpoint delay error was below 8 × 10⁻¹³ relative, including the small broad .05 delay. The results (`results.json`) distinguish the archived rows. Unavailable ages outside the rest range are null in the data. The moment comparison (`moments.json`) and cutoff study (`refined.json`) retain failures.

Use `sh replay.sh` with Python, C++17 and LAPACK for the serial CPU replay. `sh replay.sh --score` rechecks the main predictions and moment scores from saved records. The [protocol](protocol.md) and [follow-up](reduction.md) specify which tests were chosen before and after the first results.
