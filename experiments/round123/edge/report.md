# Two clocks slow down and bend in opposite directions

**A positive source slowed both waves. The lower-frequency packet moved toward the source and the upper-frequency packet moved away. Swapping which internal harmonic occupied each band reversed their motion.** This is a failure of universal attraction across the tested bands of this lattice model, with a quantitative explanation in its dispersion relation.

![Two angular waves in the same three-dimensional field separate in opposite directions when their frequency bands are exchanged](edge.png)

## What changed between the two clocks?

The model has five real values at every visible site. Two angular harmonics can be observed independently in the same evolving field. We first prepared stationary Gaussian packets in the lower part of each harmonic's frequency band. Multiplying a packet by a spatial checkerboard and changing the preceding time slice moves it to the other end of the spectrum. The sign alternates between every neighboring site because all the spatial bonds have odd lengths.

A higher frequency at the same amplitude would carry more energy. We reduced each upper packet's amplitude until its positive linear energy matched that of **the same harmonic in the lower band**, including the envelope's range of wave numbers. The two simultaneous harmonics need not have equal individual energies. The total linear launch energy at each size is the same across band substitutions. This comparison uses the chosen branch of the linear four-step evolution. It makes no claim that this quantity stays constant in the full nonlinear evolution.

We retained the same added potential, $-0.001\sum S\psi L\psi$, including its entire force and backreaction. Here $S$ is a filtered ordinary field, $\psi$ is the angular variation around the local mean and $L$ is the positive spatial Laplacian. An external source was held in place during each encounter. At each of three box sizes we launched both waves in the upper band, then one upper and one lower, then swapped their bands. The previous lower-pair results provided the controls for the band change. The [protocol](protocol.md) specified the predictions before these upper launches.

## What the field did

In the smallest mixed case, harmonic 1 in the upper band lagged by 5.792 milliradians and harmonic 2 in the lower band lagged by 0.700 milliradians. Their transverse velocity changes were $-13.636\times10^{-5}$ and $+9.198\times10^{-5}$. After swapping the bands the changes became $+8.927\times10^{-5}$ and $-13.526\times10^{-5}$. Positive is toward the source. These changes are half differences under source reversal. The reported bend compares late and early slopes of the action center.

Across nine primary pairs, **all 12 upper packets bent away and all six lower packets bent toward the source**. All 18 broad detector phases lagged. The sign result persisted after subtracting the measured response without the additional potential. Checking the positive and negative drives separately, all 48 phase-and-bend sign comparisons passed, including the three control pairs. These are dependent measurements in deterministic simulations.

## Why phase and bending can disagree

The field shifts the local angular frequency by $\chi\phi$, where $\phi$ is the ordinary perturbation and $\chi$ is negative at both band edges. The direction of the resulting velocity change depends on a second quantity, the curvature $D_X$ of frequency as a function of transverse wave number. For a slowly varying field the prediction is

$$
 \delta\Omega=\chi\phi,\qquad
 \ddot X\simeq-D_X\chi\,\partial_X\phi.
$$

The curvature is positive at the lower edge and negative at the upper edge. The two clocks therefore have the same sign of frequency shift and opposite signs of acceleration. The elementary attraction rule $+0.001\,\partial_X\phi$ predicts the wrong sign for every upper packet. The prediction using the vacuum dispersion and the circular center's gradient weighting had worst errors of 10.44% for phase and 8.27% for bending. Both met the prescribed 20% threshold. For upper packets alone these errors were 3.11% and 0.64%. The largest final displacement error was 1.93%.

This mechanism also explains why a change of scalar coupling strength alone cannot repair the sign mismatch. If the two frequency shifts remain negative while the two curvatures have opposite signs, the predicted accelerations still have opposite signs. This conclusion assumes both bands are admissible probes and the weak-field ray approximation applies. The [methods](methods.md) give its derivation and scope.

## What equal energy does and does not imply

The spatial density in the ordinary source is quadratic in the angular fields. Compared at equal linear energy, the upper packets produced **6.15–6.83% more weighted source** than their own lower references. This is a spatial sum averaged over time against the ordinary zero mode. It measures the leading source term from the tangent wave. It does not measure the far field generated by an isolated object. The spatial pairing is exact, whereas equality of source strength per unit energy fails.

We adjusted the launch energies before measuring the driven response. The relative matching discrepancy in the spectral calculation was below $1.74\times10^{-14}$. Changing the Fourier cutoff from twelve to nine offsets changed the checked quantities by less than $8.36\times10^{-13}$. The independently evolved linear wave reproduced the predicted weighted source and action to within $2.36\times10^{-12}$ and $4.48\times10^{-13}$ relative error. These are numerical consistency checks on the specified energy convention.

## Checks on the measurement

* Reflecting the source preserved the phase and reversed the bend to within $1.28\times10^{-10}$ relative error. Halving the applied source halved the phase and bend within 0.00186% and 0.00056%. Omitting the energy adjustment and restoring both initial amplitudes to 0.075 changed the upper bends by at most 0.081%.
* The zero-coupling signed bend was at most 0.0301% of the active bend. The minimum detector signal was 39.8% of its initial magnitude and the largest excess angle was 0.0128 radians. The unforced transverse center stayed within $4.45\times10^{-13}$ of zero.
* An independent linearized wave calculation predicted the direct broad phase and bend within 0.095% and 0.070%. The whole-volume overlap phase and translation impulse after subtracting zero coupling met the 1% threshold, with worst primary errors 0.0123% and 0.0091%. The underlying linear identities closed to within $1.84\times10^{-15}$ relative trace error.
* For the five-site centered translation derivative, the raw momentum reverses sign under checkerboard modulation. Momentum measured relative to each carrier points toward the positive source in all 18 primary observations. This second convention reverses the upper momentum axis before interpreting the residual wave number. Neither convention enters the real-space bend. Comparing summed phase and oriented impulse to the unforced packet's spatial density gave worst primary errors of 0.00575% and 0.0487%.

## Could sampling or the choice of center explain the sign?

We [repeated the mixed launches at full cadence](dense.md) in the two smaller boxes, recording every tick at both couplings. The upper wave completed exactly one extra turn per eight ticks relative to the apparent sampled phase increment in every block. The lower one had zero extra turns. The unwrapped upper vacuum rates agreed with the prescribed frequency branch within 0.110%. The excess phase from unwrapping each history agreed with the direct ratio to within $2.88\times10^{-13}$ radians.

All eight components retained the bend sign with the original action center and with a nonnegative squared-amplitude center. This held for both cadences and for both the direct and coupling-subtracted contrasts. The magnitude was more sensitive. At full cadence the action bends differed by at most 0.246% from the original sampled result. At full cadence the squared-amplitude bends differed from the original by up to 13.3%. Reading squared amplitude only every eight ticks produced a discrepancy as large as 104.3%. Any stronger quantitative claim must specify the detector and its sampling.

## Scope

These packets spread and the ordinary field is driven. The high modes are short-wavelength excitations near the edge of a lattice spectrum. The counterexample concerns an unrestricted claim that all these waves define one geometry through their clock rates and motion. It leaves open tests restricted to low-frequency, slowly varying excitations or to stable localized matter. It provides no evidence of repulsive gravity in the physical universe.

[Reproduction](replay.md) · Numerical results (`results.json`) · Controls and traces (`check.json`) · Every-tick results (`dense.json`)
