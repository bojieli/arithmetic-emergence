# A freely evolving source delays a second packet

**An unforced planar source delayed all ten tested standing clock modes under the same nonlinear field equation.** A local detector found 147 delayed crossings in 147 matched measurements. With the interaction switched off, the main detector measured zero delay. The packet center also shifted toward the source, though its value depended more on the detector.

[Earlier gradient tests](../fall/protocol.md) prescribed a spatial background. Here the initial displacement is exactly zero. Both source and probe enter as compact packets of initial velocity. Every label follows the same Hamiltonian. There is no imposed potential, forcing after launch, moving clock preparation or removal of unwanted modes during the evolution.

## Why a delay was expected

The variables q and P obey

    q̇ = c(q) P,       Ṗ = −c(q) Lq,       c(q)=exp(a tanh q).

L is the short interpolation graph in the [derivation](derivation.md). The primary law has a=1. In a canonical coordinate Q with dQ/dq=1/c, the spatially integrated leading nonlinear source is −a Σ Q LQ. Averaged over many oscillations, it is set by the packet's initial energy. The charged oscillation thereby creates a slowly changing component common to the labels.

The source fills a transverse plane and is centered at axial coordinate zero. Its initial energy per transverse site is A=.000035. Write d for the probe location, initially 96. At wavelengths long compared with the graph stencil the plane response approximates a one-dimensional wave. For t greater than |d| the predicted field and accumulated clock shift are

    Q(d,t) ≈ −A(t−|d|)/2,
    Δτ(t) ≈ −A(t−|d|)²/4.

An oscillation running behind has a negative clock shift. Its next upward crossing occurs later. A cold point probe also has an expected displacement sign(d)Δτ. This approximation neglects the widths and dispersion of both packets. It predicts a change in clock shift of −.06048 between times 144 and 192.

## What can a local detector see?

At the probe center take the difference of q on two adjacent labels at the same location. Choose the pair with the largest initial probe velocity difference before evolving. Count upward crossings from launch. Compare the nth crossing with that of the same probe in an isolated calibration run. No source-only trace is subtracted. This test still uses an external time coordinate and a separate calibration.

For the main source we tested two independent real counter harmonics and five transverse bands each. Every crossing whose calibration time lay between 144 and 192 was matched and delayed. The observed delays divided by A(t−96)²/4 ranged from **.982 to 1.042**, with per-band medians from 1.012 to 1.022. These 147 crossings come from ten deterministic packet choices. They are correlated observations. No sampling confidence interval is implied.

For the main probe, nine late crossings were delayed by .02543 to .08115 time units. The median early difference from 16 to 40 was below 4×10⁻¹⁵. Switching to a=0 produced zero measured delay even with the source present. Reversing source velocity, doubling the domain, and switching to the opposite side gave the same late crossing delays at the displayed precision. Halving the time step changed the main median ratio from 1.01364 to 1.01361. Halving and doubling the source velocity gave median ratios of 1.01406 and 1.01060 relative to their own energy predictions. The expected shift scales as velocity squared.

The change of source band mattered. The alternate source produced a larger signal from its own oscillation at the local detector. Delay ratios ranged from .925 to 1.178, with median .948. The sign survived. The local timing test does not establish exact clock universality for arbitrary sources.

## What does a controlled packet comparison add?

We also isolated the probe by subtracting two trajectories with opposite probe velocities while holding the source fixed, and did the same in the calibration. This cancels any response even in the probe amplitude. It needs four trajectories. The main clock phase shift at t=24 was below 4×10⁻¹⁵ in equivalent time units. The source-only mean field at the probe at t=192 was −.001678, close to −.001680 predicted. From 144 to 192 we found

* The main phase change was −.060469, improving to −.060480 at half time step. The alternate source gave −.060601. Halving probe velocity gave −.060470.
* Displacement from the action-weighted centroid changed by −.06321 on the right, and +.06321 on the left. The signs indicate attraction. Changing detector half-width from 32 to 70 moved the displacement ratio from .832 to 1.088. The phase ratio stayed between .9987 and 1.0002.
* A naive overlap of the entire combined field with the raw isolated probe gave the wrong sign for the main case. The generated background contaminates that comparison. Using adjacent-label differences for both fields gave −.06047. Even then, a centroid made from the combined field alone moved appreciably in the linear null control. The evidence for attraction relies on the paired diagnostic. It is weaker than the direct evidence of clock delay.

## What remains open?

The transverse period is five and the fields are independent of one transverse coordinate. This exact invariant sector permits a changing plane potential. It cannot establish a three-dimensional inverse-square force from a compact body. The absolute potential after a plane front grows in time even without a stationary field. The sign and size hold over the tested weak-field interval. The study does not demonstrate a fully internal time standard, moving-clock time dilation, a stable gravitational source or a spacetime equation.

The main run used 512 axial cells and fourth-order Runge–Kutta step 1/16. Doubling the axial period changed the measured paired phase difference by less than 10⁻¹². The maximum relative energy drift of the main comparison was .000827 or less and dropped below .000026 at step 1/32. The preliminary invalid source initialization was detected and all affected jobs were replaced. The local detector runs were extended through 193 to resolve an initially censored crossing at the end of the original 192-unit interval. All 51 local records agree exactly on their shared prefixes. See the [protocol](protocol.md), [initialization check](preflight.md), [local timing plan](extension.md), [endpoint check](endpoint.md), [data key and replay](methods.md), and crossing scores (`cross.log`).
