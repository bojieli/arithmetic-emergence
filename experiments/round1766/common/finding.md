# Why might clocks agree?

Section 7 contains two different problems. In the spatially uniform continuum theory the kinetic operator is the same for every label. A boost maps an entire resting solution to a moving one, giving the same time dilation to any internal process on that trajectory. The boost argument alone says nothing about the internal state left by a physical kick. A passing scalar wave at rest is also a different test from a boost.

## A sufficient condition in the equations

In the [unit-coupling code](../../round1758/scale/coupling.cu), write the local field as φᵢ = ρ + yᵢ with label mean ρ and zero-mean deviations. The internal force on field i is φᵢ times the sum of neighboring differences φⱼ² − φᵢ² divided by 16. It is cubic. In the uniform spatial continuum this gives an exact similarity. If φ(t,x) is a solution, so is a φ(at,ax) for positive constant a, with the background and boundary data scaled too. A localized periodic solution on this branch gets smaller by 1/a and faster by a. Ratios of its frequencies are unchanged. This is a prediction about a family of solutions. It does not imply that a wave moves an existing object along the family.

For small deviations on a uniform positive background the squared mode frequency is B|k|² + ρ²λ/8, with λ a graph Laplacian eigenvalue. At zero spatial momentum every nonzero internal frequency is proportional to ρ. At fixed nonzero momentum its logarithmic response to ρ is ρ²λ/(8B|k|² + ρ²λ), which can depend on the mode. Spatial contraction, binding and excitation therefore matter.

## Evidence from the two scales

The first five coarse preparations in the comparison (`snapshot.txt`) used an unforced phase reference for each rhythm. No response coefficients were fitted. The reported shift is half the difference between opposite launches. Its projection onto the incident prediction during 11350–12650 was 1.00022–1.00339. This measures the projected component, not the full waveform error.

After the incident shift vanished, the maximum spread among four signed rate responses over 600-unit intervals inside 17800–19176 was 1550–1552 ppm at the core for alternating pulses and 144–146 ppm when the last pair was reversed. At radius ten the ranges were 1767–1771 and 138–142 ppm. The calculation uses two rhythms at two sizes of one material. A common time change alone cannot account for the observed phase response. These numbers concern coarse simulations and a particular phase readout.

## Decisive comparison

First check the similarity transformation with a globally rescaled solution and scaled detector positions and grid. Then drive an initially resting object with successively slower smooth changes at fixed peak background change. Measure size, phase ratios, internal mode energy and outgoing radiation. Compare against a second binding mechanism using the same equations. A universal slow limit predicts convergence of fractional rates and vanishing residual differential rate after return. Repeat at smaller spatial spacing and compare the order of the slow and continuum limits. For motion, separately compare identical final velocities reached through different accelerations with a boosted reference. Keep thresholds fixed and report failures of survival as well as timing.
