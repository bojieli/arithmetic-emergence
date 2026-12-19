# Restoring neutral propagation produces two incompatible dispersion relations

In the projected model, a generated field delays the width-3 neutral pulse by about 110×10⁻⁶ physical time units in the leading continuum calculation. A central geometric ray gives 110.41×10⁻⁶. The sign and the close agreement at the center survive a change of numerical mesh. The predicted timing tilt of the same pulse at radius 8 differs from the geometric ray by 19%. A fitted finite pulse and a ray have different experimental meanings.

## Equations and conditions

Use the charged source and initial velocities from original-short-reduction.md, replacing the axial Laplacian by the three-dimensional one and using a radial charged envelope of amplitude .05 and width 12. The pulse is the width-3 sheet initially at W=−20, released at time 40, with zero initial velocity. The measured signal is its disk average at W=20, fitted to a gain and delay over ±5 about the free arrival. The wave equation for the correction changes because the neutral bond weight has a finite smooth second moment. With S=m̂₀B₀ and c²=α₂(1+K₀), retain Z and J and add

    (∂ₜ²−c²Δ)V = −2(1+K₀)α₃ [SΔU + UΔS + ∇S·∇U].

The three terms come from varying both endpoint factors and the squared gradient in the same neutral interaction. Averaging the long bond over the transverse cell preserves the mean projection because it spans a full period. The short-bond part of the neutral energy has coefficient O(ε²) and makes no leading contribution to this smooth mean. Use γ²(V+Z+J) at γ=.032. This is the leading weak response of an infinitesimal pulse. The reduction assumes slowly varying fields and the stated charged eigenvector. It does not bound higher nonlinear orders.

The coefficient of ΔU changes the principal speed to c(1−p), p=γ²(α₃/α₂)S. The first-order ray delay is ∫p dt along the unperturbed line, evaluated separately for every disk sample. Terms with fewer pulse derivatives can distort a finite-width arrival. The ray estimate uses only the central arrival time of each ray.

## Results

Delays in units of 10⁻⁶ at offsets 0,8,16,24 are 109.995,104.391,89.885,72.056 for the pulse and 110.406,103.196,86.711,69.202 for the ray. The tentative expectation of a larger pulse delay holds off axis and fails at the center. The respective inward tilts in microradians at the three nonzero offsets are 1.479,2.353,2.417 and 1.823,2.478,2.236. With only Z+J the central timing estimate would be −.02157 in the same units. The projected law changes the leading process.

At mesh .1, fitting gain and delay leaves 3.28–7.22% of the norm of the waveform change. The numerical check against the analytic free waveform gives a maximum absolute discrepancy .000339 or smaller. The analytic waveform is used directly in the response calculation. Refining from .2 to .1 changes the central delay by .075% and each nonzero tilt by less than .13% of its finer value. These are response meshes independent of the microscopic spacing. No assumption of a convergent microscopic sequence follows from this mesh test.

## Metric comparison

For a common isotropic metric with lapse N and spatial scale B, all locally minimally coupled branches would satisfy Ω²=N²m²+(N/B)²c²|k|² in the same coordinates. In this expansion the charged rest frequencies require N=1−p. The charged gradient coefficient stays fixed at leading order, so N/B=1. But the neutral speed requires N/B=1−p. A universal rescaling of coordinates cannot reconcile these two ratios for p≠0. The calculation explains how a finite, inward neutral shift can coexist with a failure of universal metric coupling. It is specific to the weak, slowly varying, low-band model.

Run sh replay.sh with Python 3 for the archived scores. Run sh run.sh in a copy to integrate both meshes with Clang C++17.
