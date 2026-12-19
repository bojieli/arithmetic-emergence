# Can a delayed clock probe detect the scalar field before charged tails dominate?

R109/pair found source leakage when two small lower packets overlapped. R110 showed that a wider upper carrier remains spatially concentrated for a finite interval. Here we first evolve that upper source freely, then inject a weak resting lower probe into the already perturbed field. No external source, trap, neutral support, relaxation or prescribed potential acts in the equations. The second launch is an intentional change of initial data on two consecutive slices. It does not model a self-assembled clock.

## Source and probe

Use the R110 full nonlinear log residual including the cubic interaction and the guard at absolute residual 2. The positive coupling is γ=.001. Preserve the x,y joint inversion but evolve both signs of W. Use an upper harmonic-1 standing packet of width 7.5 and amplitude .09246185779340476, ten times the equal-E₂ weak source in R110. This is to raise the field relative to odd-in-source charged contamination. Evolve to tick 320 (t=64) before adding the probe. The default box is N800. Inject a harmonic-2 lower standing packet of width 5 and amplitude .01, at W distance d=40. Both envelopes use the same 2.5-to-3-width cosine taper as R109. Both slices of each packet use their own resting Floquet phase. Observe 40 further updates, with no other adjustment. Repeat at d=32 and 48. The initial source support stops at radius 22.5. The central detector is outside it even at d=32.

## Observables

Over a spatial ball of radius 1 centered on the original probe, sum the complex second-harmonic projection of the field against the unmodulated magnetic cell. Compare to an identical probe in the absence of the source and subtract the phase difference at injection. Define a positive phase advance by minus the argument of the ratio. Report this simple positive-probe readout and a second readout based on the difference of opposite probe signs, which removes an additive source-only projection. The latter is a paired diagnostic. The primary endpoint is the mean phase shift over updates 33–40 after injection. Also report all ticks, a central spatial phase slope using additional apertures at ±2 length units, and the shift of a broad harmonic-intensity centroid within a fixed ball of radius 15. The latter two are exploratory and do not count as proof of trajectory acceleration.

Use the leading strength J₀ of R111/gaussian.md from the initial upper magnetic eigenvalue, amplitude, envelope and temporal factor. No fitted normalization. Predict mean phase shift

−ω₂ γ J₀ × .2 × 36.5 / (4π c² d)

using the resting lower harmonic-2 frequency ω₂. The approximation ignores the quench of the probe into the existing field, gradient across the packet, finite travel time, dispersion and deviations of the source from its initial Gaussian. Expect the paired shift at d=40 to have this sign, be within 25% of the prediction, and agree within 5% with the positive-probe readout. Expect decreasing absolute shift at d=32,40,48 and d times the shift to vary by at most 25% relative to d=40. Require a nonvanishing probe readout at the endpoint.

## Controls

For each coupling compare paired probe signs with a no-source pair at the same injection phase and location up to an even periodic translation. At γ=0 test direct leakage from the charged source and log dynamics. At γ=−.001 test the part even in coupling, half of positive plus negative responses minus zero. Expect the γ=0 paired phase and the deviation of the positive phase from the even component to be below 10% of the positive paired signal at d=40.

At d=40 project the full positive-source snapshots onto their neutral or charged part globally just before injecting the probe. Both slices receive the same intervention. This is a diagnostic, distinct from the unmodified source-plus-probe path. Predict retaining neutral data alone preserves the measured shift within 10%. Expect the charged-only shift below 10% of the main one. Also record the no-probe source leakage in the detector.

Repeat the positive test at N1000 to quantify sensitivity to periodic copies. Expect a relative phase change below 1%. The nominal continuum propagation distance is less than the nearest source-image distance. The stencil cone is much wider, so this is an empirical test. Also change source sign, halve source amplitude, halve probe amplitude and change launch times to ticks 280 and 360 at d=40. Expect sign and probe amplitude changes below 10%, and half source amplitude to give one quarter of the original shift within 15% relative. Expect the earlier and later windows to agree within 20%. Failures will be reported individually.

This tests a scalar phase response under one intentionally prepared source. Even a successful phase test would not by itself establish gravity, binding, a universal clock or an acceleration law.
