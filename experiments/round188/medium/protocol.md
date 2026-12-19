# Can matter alter arrival time after the direct speed shift has vanished?

The uniform field argument of R186 removes the direct scalar speed change in a smooth limit. It excludes any response of the source itself. Here the source is an axially localized charged slab. It can scatter the passing neutral wave through its own degrees of freedom. Test whether this second mechanism survives refinement, and verify the perturbative separation against independent nonlinear evolution.

## Geometry and exact reduction

Use the R129 blend and R150 normalized ε-dependent fields. Restrict X to a periodic five-site cell, repeat it across space, and take Y independent. This retains the counter shift of every Y link. Let u(x,W,z)=n(x,W)+Re[c(x,W) exp(2πiz/5)]. With the affine restoring law, nonlinear weights depend on counter averages only. The counter average of the link difference squared is (ΔS)²+|Δc|²/2 with S=Tn and T=1−L₀/C. The charged difference includes the magnetic phase. The charge sector is invariant. The geometry describes an infinite repeating slab in the transverse directions and a periodic interval length 160 in W. It does not model a localized 3D source.

At t=0 initialize the same lower charged harmonic 1 and amplitude .05 with Gaussian width 12 and smooth taper on W, with its zero-axial-momentum predecessor. At t=40 add the R150 neutral pulse with opposite signs in two trials, amplitude .0002, width 3, at W=−20. The detector at W=20 reads the average over counters and the transverse cell divided by the four-step soft mode. Keep γ=.032 and K=K₀ε², H=1+K₀−K. Vary ε from one through 1/16. Compare the unperturbed, exact nonlinear and perturbative records at ε=1,1/2,1/4. Also cross-check the primary at γ=.016. Change volume to 240 at ε=1/4. The refinement sequence changes the axial speed, so use each vacuum record as its own timing template.

## Perturbative split

Let X be the freely propagating charged source and U the free unit pulse. In powers of γ retain the neutral background γB, the induced charged response γY per unit sender amplitude, and the received neutral variation U+γ²(V+Z). Each coefficient obeys the same free recurrence as its sector, with the following added accelerations. Write S=TB and R=TU, w for each interaction weight and Δ for an oriented difference including the counter phase for charged fields.

    B ← T Σ w |ΔX|² / 4
    Y ← Σ w (R_i+R_j) ΔX
    V ← T Σ w [(S_i+S_j) ΔR + (R_i+R_j) ΔS + ΔS ΔR]
    Z ← T Σ w Re[conj(ΔX) ΔY] / 2

V is a direct propagation correction in the generated scalar background. Z is the signal scattered via a perturbation of the charged field. No measured records enter these sources. The sixth-power potential and saturation first affect higher orders at small signal and coupling. Extract the delay by projecting the trace perturbation onto the negative time derivative of the reference after projecting out the amplitude, in a ±5 interval around the free peak. This is a linear functional and the two contributions add exactly.

## Forecast

* Require the sum of the two predicted trace corrections to match the signed-pulse nonlinear difference within 2% in relative L² norm around arrival, and the fitted delay to match within 5% of the sum of the absolute component delays. Require the volume test to change each coefficient by less than 5% or explain any unresolved discrepancy.
* The direct term on smooth neutral waves should fall as ε². Require a final-halving exponent from 1.6 to 2.4 in its fitted delay. Terms driven by charged transverse differences can remain finite even with no axial carrier momentum. Predict a nonzero limiting scattered trace correction, with the norm changing less than 20% and its fitted delay changing by less than 25% on the last halving. Record signs without assuming that scattering delays the waveform. A timing shift of a distorted pulse is distinct from a new characteristic speed.
* Check the numerical clock and pure propagation controls, the pulse-absent baseline using paired signs, and report residual dependence on the coupling. Preserve failures of the proposed separation.
