# Can one trajectory correct an unknown source offset?

R184 data were inspected before this test. Results on those trajectories are retrospective. A new experiment uses different distance, denser receivers, opposite shifts and only the original law. R190 and R200 have priority on GPU 2. No new nonlinear records enter the choice of estimator.

Let h(y,t) be the emitter-only detector profile for a centered source, even in Y on the detector line. If the source is translated by s, write E=[h(b−s)+h(b+s)]/2 and O=[h(b−s)−h(b+s)]/2 at each radius. In a smooth translation model

    O = −tanh(s ∂_b) E = −s E′ + s³ E‴/3 − 2 s⁵ E⁽⁵⁾/15 + …

Use the readout's own even samples to estimate the contaminating odd signal at each time. Determine s from a least-squares fit of O to minus the first spatial derivative, then iterate this scalar fit with the higher derivatives. Use samples 0 through 8 after insertion. At the new distance 36 and pulse width 3, the nearest nonzero sender site is 136 grid steps away and the exact update travels at most 14 in W per tick. Before update 10 there can be no signal at the receiver. No post-arrival timing estimate, sender-absent record or true source offset enters the fit. The method assumes a pure rigid translation of the emitter-only profile. Smooth interpolation at fractional lattice translations, nonlinear sender contamination of E and an unknown detector baseline can all violate this assumption.

## Retrospective experiment

Reuse R184 N600 at the original six radii 4,8,…,24. Estimate derivatives by interpolation in the twelve signed sample positions. Use all pre-arrival samples at b=8,12,16 for the common s. Correct the active trace at b=8 and 16 before the standard normalization. Compare with the separate sign-paired reference and the uncorrected shift. Record failures without using the results to tune the held-out primary.

## Held-out experiment

At N600, t=40, use sender W=−18, detector W=+18, width 3, amplitude .0002 and the same Y sine. Sample disks centered at every integer Y from −24 to +24. Use centered eleven-point derivative estimates at b=6,8,10,12,14,16,18 for estimating s and at primary b=10 and 14 for readout. Prespecified source offsets 0, −.0027, −.4 and +1.3. The last is a stress test. Use one positive pulse as primary and a separate reversed pulse to measure the reference. Include sender-absent and vacuum checks. First verify the new reduced code at the original D=40 on the known offset .2. Require timing agreement with R184 to 1% on the signed pair before interpreting held-out records. Keep uniform and skew controls from R184 separate.

Require the corrected single-pulse fitted shifts at the two primary radii to recover their own signed-pair reference within 10% at 0, −.0027, −.4. For the nonzero primary cases require at least a 100-fold reduction of absolute timing bias. Also check whether the threshold ever triggers without the sender in the shifted experiment. The complete apparatus still assumes simultaneous access to multiple detectors and a calibrated vacuum template. This protocol tests only positional robustness.
