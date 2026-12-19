# A common wave speed leaves finite gradients undetermined

In the full interaction two neutral waves traveling in the same direction generate a field at the sum of their wavenumbers. The positive-frequency output is resonant in the smooth limit. Denote the probe and grating wavenumbers by p and Q. The drive predicted by minimal scalar propagation in the inferred metric is proportional to p(p+Q). The measured continuum coefficient is proportional to p(p+Q)+Q². When p=Q this is a 50% increase.

Across the 24 finest full neutral measurements, the excess in Q² units was between .999895 and 1.000000 in magnitude. The extra term has the form of a curvature coupling −c²Rψ in the linear wave equation. With the sign convention in derivation.md its coefficient is ξ=1. For the charged canonical amplitudes the microscopic rule gives ξ=0. Imposing ξ=1 on those charged modes misses by .8780 to 1.0000 in Q² units. All 48 charged full cases had resonance kernels larger than .5. There were no cases below that threshold. The blend has a vanishing scalar curvature at linear order for this free traveling grating. Its neutral response vanishes and its charged drive is proportional to the mass term.

The combined prescription agreed with all 144 complex outputs at refinement 1024 within .000263 in the normalized units. Independently, nonlinear five-counter runs on a smaller grid reproduced all 144 signed complex samples within .000000866 of the larger of one and the predicted magnitude. These are numerical checks of a weak probe model, with no fitted curvature coefficient.

The excess is consistent with the earlier high-frequency response. At fixed probe momentum the predicted fractional difference is Q²/[p(p+Q)]. At time eight the measured difference dropped from .0499995 to .00001483 as the grating length increased from 20 to 1280. The largest error in all 28 long-wavelength comparisons was .00000134.

A local redefinition of the scalar by the factor 1+φ cannot remove the resonant neutral drive. It can change the off-resonant charged vertex and its endpoint data. The charged comparison consequently concerns a specified canonical field. A model of minimal propagation for every canonical scalar fails this test. The result does not contradict a shared characteristic cone, which fixes only the highest derivative terms. The neutral probe and neutral grating are two inputs of the same field, a fact that further constrains their coupling.

Run `sh replay.sh` for the standard-library recurrence and scores, and `sh direct_replay.sh` for nonlinear C++17 checks.
