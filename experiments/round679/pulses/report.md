# R679 · Does a propagated signal synchronize native clocks?

**A two-way exchange works, with a measurable clock limitation.** The primary localized clocks miss the preset .01-cycle midpoint accuracy target at separation 60 despite nearly equal flight times. The wave packets chirp as they disperse. A broader packet passes. Three repeated physical exchanges demonstrate that a single offset calibration drifts.

## Dynamics and apparatus

Use scalar X on a periodic axial ring n, transverse x and central z mod 5. There is no y dependence, and transverse x repeats every five microscopic steps. On this invariant sector the original field law is

    X″ = −G X − X M(X²)/2
    G = [16(2−T⁵−T⁻⁵) − (2−T¹⁰−T⁻¹⁰)]/(300h²)
    M = (4−U−U⁻¹−V−V⁻¹)/8 + Σ wᵣ(2−Tʳ−T⁻ʳ)/625000.

T shifts n by one. U shifts x by one and V shifts z by x. Every hop is ±1 mod 5, so transverse weighted pairs collapse exactly. The seven r,w pairs are in [pulse.cpp](pulse.cpp) and [R404](../../round404/geometry/check.py). Checks (`checks.txt`) lift a random field to the full 625-residue chain and verify M and G to 4.5×10⁻¹⁶. This tests the reduction algebra. Velocity Verlet advances the reduced nonlinear equations including neutral and charged channels together.

Local clocks read arg Σₓ𝓏 (X−1) vₓ exp(−2πikz/5) in cycles. With k=2, v is proportional to (1,.309,.309,.309,.309). Each initial deviation is a Gaussian in distance of width 10 and peak 10⁻⁵ times vₓ cos(2πkz/5+θ), initial velocity from phase rotation at ω=.41562694. Phases are 0 and 1.17 radians. All recorded phase increments were positive and below half a turn. This is a finite-duration wave readout at fixed sites.

The [primary protocol](protocol.md) places a compact neutral pulse on A and uses a mirrored opposite-sign reply on B when B observes its first positive peak above .0004. A seeks a negative peak below −.0004. At confirmation, the code uses a one-sample-late transducer. The stored three samples refine the receive event at each detector. B's receive and send phases are distinct. The state machine tracks the expected detector, and an independent scan of both raw traces confirms the same turns for the primary and repeated trials. No path delay gates the search. Neither no launch nor a .0002 pulse yields a detection. Disabling B's reply leaves one outbound event.

Let A₀,A₃ and B₁,B₂ be local unwrapped send and receive readings in event order. The estimate (B₁+B₂−A₀−A₃)/2 needs event association and later access to those readings. It assigns the midpoint of A's two readings to B's mean event phase. For evaluation only, replace A₀,A₃ with A's simultaneous phases at the two B events to form the true local offset. This measures phase assignment at one pair of events. An offset is neither a frequency ratio nor a guarantee of later agreement.

## Measurements

At D=60 the event record (`events.csv`) gives outbound 60.018523, turnaround .081477 and inbound 60.018526 coordinate units. The estimate .2035455 cycles exceeds the simultaneous .1861889 by .0173567. The no-launch A curve evaluated on the same events accounts for .0170144 cycles beyond a linear phase. Flight asymmetry at the observed average rate contributes −.0000001 cycles and the remaining pulse-induced change +.0003424. Halving and tripling pulse height give +.0001712 and +.0010265 in this last term. This decomposition uses a separate no-launch trajectory for diagnosis alone.

| Setting | Midpoint error in cycles |
|---|---:|
| h=.25, dt=.1 | .017357 |
| h=.25, dt=.05 | .017345 |
| h=.125, dt=.05 | .017339 |
| Twice the ring length | .017357 |
| D=45, D=80 | .024781, .038570 |
| Clock width 16 | .008742 |
| Uniform coherent mode | .000340 |
| Narrow reply W=6 | −.002684 |

The narrow reply's apparent success includes −.020106 cycles from its longer flight, canceling clock curvature. With three round trips and immediate relaunch upon detection, localized true offsets are .18619, .25934 and .39204 cycles. An early successful synchronization would not ensure a persistent shared rate.

[Follow-up](extension.md) uses the free Gaussian envelope to correct A phase. At D=60 the original same-mode residual is still −.01059. For B prepared in the distinct k1 mode at frequency .35943567, A's k2 projection avoids linear interference from B. The corrected errors (`corrected.csv`) become −.00208, −.00151 and +.000144 for D=45,60,80. The prediction uses A's measured elapsed cycles and supplied width and dispersion, with no fitted coefficients. For unequal species the result compares raw cycle counts at specific events. Equal rates are neither required nor observed.

## Local launch test and false echoes

A [strictly local drive](point.md) replaces the 40-unit-wide launch by a momentum impulse sequence controlled solely by local clock phase. It emits both ways, with its center at 1.3 elapsed cycles. Driving one microscopic n fails the independent detector test. At D=60 with no reply, A registers negative peaks at steps 253 and 404 from its own disturbance. The alternation state machine masks these peaks, so the single-site timing rows in local.csv (`local.csv`) are invalid for independent synchronization.

After seeing this, I distributed the same total drive across five adjacent microscopic sites. Every five-site run yields one independently identifiable positive B peak and exactly one negative A peak if a reply is enabled, zero if disabled. See independent scans (`checks.txt`). For the uniform clock at D=60, A and B measure an exchange with outgoing and return flights 60.06998 and 60.07068 and a 19.73119 turnaround. The offset error is .000384 cycles and remains within .000409 over D=45,60,80 and both refinement checks. The localized D=60 error is .02047 cycles and .01823 on the finest grid. The coherent reference shares an initial phase field. It tests transport, while localized clocks supply the more demanding synchronization test.

## Scope and replay

Wave transport, coupling, false echoes and phase evolution follow from the scalar dynamics. Fixed accessible sites, a shared polarity convention, source power, threshold and reply logic, sufficiently frequent ordered observations, reading exchange and a symmetric midpoint convention are supplied. An additional channel or later encounter is needed to compare stored readings. The experiment does not derive temporal order, recover absolute time, produce self-assembled transducers, prove a sharp signal cone or demonstrate stable isolated matter clocks.

Run `sh replay.sh` in this directory using clang++ and NumPy. Set PYTHON if the project virtual environment is unavailable. [run.py](run.py) produces the compact and separated-mode trials and [local.py](local.py) drives both finite apertures. Generated traces in data have step, neutral A, real and imaginary A projection, corresponding three B values and event code. Regeneration needs only a CPU.
