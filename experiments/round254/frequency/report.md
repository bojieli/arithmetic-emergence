# Carrier dependence of the generated neutral delay

At the finest tested spacing the nonlinear simulations agree with the weak continuum pulse prediction within 3% at both carrier frequencies. The fitted delay of a modulated signal tracks its phase more closely than its envelope in a uniform field. These measurements do not establish a universal propagation speed.

## Frozen comparison

Use the projected five-state law in model.cu with γ=.032 and side 120. A localized source of width 12 evolves for 40 model units. Inject the signed standing neutral wave of width 3 at W=−20 and read at W=20. Its envelope carries a cosine with wavenumber .5 or 1. Divide the difference of positive and negative launches by twice the amplitude and by the known free period-four factor. This removes the common evolving source at leading order. A source-only signal is present. At coarse resolution its positive peak at the central detector reaches 0.466 times the launch amplitude, so using a single unsigned history could confuse background with transmission.

Fit the change of the free waveform v over a window of ±5 about the central group arrival to g v − τ ∂ₜv by least squares. The fitted coefficient τ estimates how much the waveform shifts after accounting for gain. The tilt estimate is the long-wave speed times the centered transverse derivative of τ. It has units of angle for a weakly tilted phase surface. No energy-flux direction or signal front is measured here.

Predictions for the central delay at k=.5 and 1 were +110.106 and +110.323 millionths of a model time unit. The measurements as d rises from 1 to 3 were +150.077, +118.082, +113.491 for k=.5 and +150.227, +117.409, +113.215 for k=1. Both carriers produce inward tilt at radii 8,16,24 on both axes. At d=3 the first transverse cut gives −1.741, −2.521, −2.335 microradians for k=.5 and −1.827, −2.527, −2.260 for k=1.

Using the measured magnitude as denominator, the worst relative forecast errors across both axes and all four observables fall from 26.63% to 6.76% to 2.98% for k=.5 and from 26.56% to 6.04% to 2.55% for k=1. The finest 3D grid, 1800 positions on each side, passes the specified 15% criterion. The coarsest grid would have failed it. At d=3 using ±4 changes the primary results by at most 0.247%. Centering the window on the long-wave arrival changes them by at most 0.061%. The ratio of the residual norm to the entire change at these points is about 2.8–4.9%. This is a fixed-volume refinement test.

## Phase and group controls

In a uniform bias .0001, a separate Fourier response prediction agreed with each fitted delay to within 0.0003% relative. At d=1 the full GPU controls reproduce one-dimensional vacuum and bias traces within 3.2×10⁻¹⁴ in normalized amplitude and uniform delays within 1.1×10⁻¹¹ relative. Finer-level vacuum and uniform controls are one-dimensional, exploiting translation symmetry. The generated-source measurements are all three-dimensional.

After d=1 we distinguished two monochromatic estimates as specified in separation.md. For k=1 at d=2 the measured shift was +118.009 millionths, compared with phase +118.115 and group +108.924. At d=3 the values were +117.136, +117.198 and +113.043 respectively. Both held-out tests favor the phase estimate. For a nonuniform source, distortion can change this interpretation.

Comparing the separate continuum pulse calculation with the frequency-independent ray, the inner tilt discrepancy relative to the ray falls from 18.87% at k=0 to 7.08% at .5 and 1.87% at 1. Outer radii also improve. At d=3 and k=1 the worst ray and pulse discrepancies relative to the measured values are similar, 2.48% and 2.55%. These modest carriers do not resolve a high-frequency limit. The estimator cannot demonstrate that a causal signal is delayed by these amounts.

## Replay

Run sh portable.sh in an unpacked directory with Python 3. This verifies input digests and reanalyzes the archived GPU records. Exact text digests of derived outputs can be platform sensitive. The original launch scripts are archival and unused by the replay. The k=0 comparison uses R252 summaries included here. Two interrupted high-resolution attempts produced no usable complete record. The analyzed record is a fresh complete run, with all four trial labels, lengths and finite-value checks verified.
