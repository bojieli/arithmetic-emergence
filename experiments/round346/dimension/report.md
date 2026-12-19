# R346. Can a local observer distinguish three large dimensions by energy loss?

**Three large dimensions give a finite, nonzero radiation coefficient for a slowly varying local source.** In two dimensions the coefficient grows as the source slows down. In four and five it falls toward zero. A single observer can measure this difference by driving and reading one position. The experiment requires no map of the graph.

This is a possible physical criterion for three dimensions. Its status depends on a separate question. Does the microscopic dynamics require any freely evolving subsystem to radiate this way? We have demonstrated the response to a controlled source. We have no derivation that every viable observer or bound state must have that response.

## What the observer measures

Apply a smooth pulse F at one location, identically to the five internal counter values. Return the force to zero. Read the displacement there every four ticks. The work W that the source puts into the wave can be calculated from those readings. A local damping force proportional to the rate of change of F would require work proportional to the sum of squared changes. Measure

    η = W / Σⱼ (Fⱼ₊₁−Fⱼ)².

Here F is the imposed source amplitude. The measured η is the field's contribution to the damping of a hypothetical coordinate coupled linearly through F. Slowing the pulse reduces the absolute energy deposited in **every** dimension. The question is whether the same coefficient still describes the work when the duration or shape changes.

We used the [R344 free scalar law](../../round344/dimension/report.md), keeping total weight fixed as the number D of independent large directions changes. This removes the known short-wavelength instability in four dimensions. The primary pulse is a convolution of twelve uniform pulses of M cycles each, normalized to unit total. The work is computed in the stroboscopic recurrence. A second test uses actual kicks on the first tick of every cycle and checks the exact free energy.

## Why three is distinctive

The frequency θ of a long wave grows linearly with momentum. At a single site the fraction of modes below θ grows as θᴰ. Doubling M reduces the accessible frequencies by half. With this pulse normalization, W therefore falls approximately by 2ᴰ. The squared-change sum always falls by eight. Together they give

    η(M) ∝ M^(3−D).

For D=3 the limit is η=1/(4πc³) for an isotropic branch of speed c in sites per four-tick cycle. The temporal pulse shape cancels out. The same number governs a second experiment in which the observer slowly turns on a force. Writing χ(s) for displacement divided by force during an exponential turn-on of rate s, the response is

    χ(s) = χ(0) − s/(4πc³) + o(s).

In D=2 the static response diverges in infinite volume. In D≥4 the coefficient of s vanishes. The [derivation](methods.md) obtains both results from local spectral weight. It does not use an assumed continuum damping term.

## What happened

Doubling M from 128 to 256 gave the following measured powers of M for η. They were **+1.00002 in 2D, −0.000008 in 3D, −1.00004 in 4D and −2.00007 in 5D**.

In 3D the predicted coefficient was 0.00093543527. The measured value at M=256 was 0.00093543698. Changing the pulse from twelve to ten convolutions gave 0.00093543730. Direct first-tick forcing gave 0.00093543376 from local work and 0.00093543718 from the calibrated free energy. These numbers depend on the source and time units. Their agreement and the scaling with M are the meaningful tests.

A separate check asked whether a pulse left a detectable displacement at the source after it ended. The normalized late return approached 0.1468 in 2D and −0.001634 in 4D. It vanished to numerical resolution in both 3D and 5D on the largest boxes. **Absence of a late return alone cannot distinguish three from five.**

## Three ways to misread the result

**The box can be too small.** In 3D at M=128 the normalized late return was 0.94755 on a torus of side 40M and 0.43757 at 60M. Increasing the side to 160M and 200M reduced both readings below 10⁻¹². Waves had time to return around the periodic boundary of the smaller boxes. Work and late return need different box checks.

**The source can be too fast.** At refinement n=16 and M=32, other branches close to zero frequency raised the apparent coefficient to 0.00980, over ten times the slow limit. At M=256 it recovered the predicted value. Refining the graph without increasing the observation time can worsen the inference.

**The source can couple differently.** Opposite drives on neighboring sites suppress long waves. With this dipole source in 3D, η fell as M⁻². Conversely, with four generators and one compact direction of length ten, η approached a nonzero plateau of 0.00014402. The low-frequency response counted three large directions despite the fourth generator.

## Implication for the unified model

The test identifies a **local spectral property**. It singles out three independent large directions when the dispersion is linear and the source has nonzero long-wave coupling. Anisotropy changes the coefficient. Other dispersions or source couplings can change the inferred dimension. The counter multiplication experiment is unchanged across all these graphs. The neutral drive itself cannot identify the twist.

A stronger test would excite an internal degree of freedom of a self-bound solution and derive its effective source from the microscopic interaction. If a conserved quantity removes its oscillating monopole, the dipole result warns that the three-dimensional plateau may disappear. The [earlier source study](../../round304/source/report.md) already showed why an externally convenient force cannot be assumed to arise autonomously.

[Protocol](protocol.md) · [Follow-up](extension.md) · [Derivation and data key](methods.md) · Results (`results.txt`) · [Replay](replay.sh)
