# R829 — Can passive switches exploit freely moving waves?

**The initial motion matters, and the largest energy releases made balance worse.** Uniform prestrain at rest generated waves but zero accepted switches in 40,000 offers. A smooth shared velocity pulse allowed 54 switches, all in the weak leading tails. A pulse on just one label paid for thousands of switches. In all 32 runs it increased both the relaxed energy excess and the spread of clock branch speeds relative to the initial medium, a neutral redraw control and a control with the same switching opportunities.

There is also an exact early obstruction. For the R718 stiffness list and *any* primitive walk started at common unit strain and zero velocity, every change of bond assignment increases the instantaneous energy for 0<t≤.25 in microscopic wave units.

## Evolution and controls

Use the [R819](../../round819/relax/report.md) first 32 closed paths of length 125 and its seeded six-step proposals with endpoints fixed. On each of 125 wires propagate the actual nearest-neighbor spring system

    Fⱼ=bⱼ Sⱼ,    v̇ⱼ=Fⱼ−Fⱼ₋₁,    Ṡⱼ=vⱼ₊₁−vⱼ.

Each bⱼ is a primitive left-offset permutation of the same list in [R718](../../round718/mixing/report.md). Strain is the periodic difference of displacement plus any imposed mean strain. Time is in units of one microscopic spacing. As in [R822](../../round822/local/report.md), this fast-field limit omits the internal mass term, whose coefficient in these units is proportional to spacing squared. It is a model of propagation during switching. No physical clock rate or continuum time has been calibrated for these units.

Keep strain and velocity continuous at a switch. Every .25 units draw a six-step segment and a uniformly random endpoint-compatible replacement. Reject identity proposals. Accept only if mean (b_new−b_old)S² is below −10⁻¹³, averaging over all sites and labels. Only the changed segment contributes. The spring energy decreases and the lost work is credited to an external reservoir. The controller is an imposed random scheduler with a one-way energy sink. It neither borrows kinetic energy nor returns dissipated work.

Use the same twice-energy E=mean(v²+bS²)=.9495 initially in all tests. Inputs were common unit prestrain, a Gaussian velocity of width six sites centered at j=62 on every wire, and the same velocity pulse on the identity label alone. Both pulses start at zero strain and subtract the spatial mean velocity. Unexcited wires remain exactly quiet in this limit. The one-label pulse thus has √125 times the common-pulse peak, within a linear model. Following the first tests, I also checked an alternating velocity on every label with its mean removed. The odd period leaves a seam in this high-frequency control.

The comparison media are the initial unchanged path, R819 neutral accept-all paths, and a second random path offered edits at exactly the positions and times accepted in the wave run. This last control redraws an independent nonidentity endpoint-compatible segment when available. Its proposal schedule inherits information about the wave history. It controls the opportunity to change a segment, not the effect of externally paying for all such edits.

## Results

The two outcomes refer to the frozen final material. K averages the label harmonic stiffnesses, reported as K/.5080384924−1. W RMS is the [R815](../../round815/disorder/report.md) weak profile's projected RMS branch-speed spread relative to the neutral speed. Neither is a direct measurement of a moving clock in a changing medium. All outcome summaries below are medians over 32 histories at Verlet step 1/16 except the pooled switch counts. A sweep gives 125 offers per path.

| Input | Sweeps | Accepted | Raising K | Work released | K excess | W RMS |
|---|---:|---:|---:|---:|---:|---:|
| Initial | 0 | 0 | 0 | 0 | 1.069% | 1.616% |
| Common prestrain | 10 | 0 | 0 | 0 | 1.069% | 1.616% |
| Shared pulse | 1 | 32 | 7 | 5.08×10⁻¹³ | 1.032% | 1.568% |
| Shared pulse | 10 | 54 | 11 | 4.74×10⁻¹¹ | 1.016% | 1.579% |
| One-label pulse | 1 | 547 | 323 | .02803 | 1.144% | 1.823% |
| One-label pulse | 10 | 2,535 | 1,687 | .10222 | 3.625% | 3.741% |
| Alternating velocity | 10 | 1,661 | 935 | .01979 | 1.416% | 1.806% |

In the one-label run, the selected wire's median harmonic stiffness fell from .5010 to .2631 and median distinct offsets fell from 61.5 to 37.5. Favoring a soft path for the loaded wire worsens transport for the ensemble. The ten-sweep matched-opportunity control gives .990% K excess and 1.657% W RMS. The neutral path gives 1.035% and 1.621%. Neither controls the same total extracted energy.

The shared pulse improves K and W relative to the initial paths in 26 and 21 cases, and relative to neutral redraws in 19 and 18. Against matched opportunities these counts are 20 and 14, with some ties. This is weak evidence for an improvement in W. The event log (`events.txt`) at higher integration order places all 54 events between times 7.25 and 41.25. All occur at segment centers at least 18.82 sites ahead of the distance .712768 t from the packet origin. This reference is the balanced effective speed, not a causal frontier. Median released work per event is 1.90×10⁻¹¹. Gaussian tails and the tiny acceptance threshold matter.

### Sensitivities

* Raising the required release to 10⁻⁹ and 10⁻⁶ gives 16 and two shared-pulse edits respectively. In the latter case both median outcomes revert to the initial values. The one-label runs retain 2,504 and 2,516 switches and still worsen both metrics in 32/32 relative to baseline and matched opportunities.
* Longer intervals (`cadence.txt`) of 1, 4 and 8 wave units use Verlet step 1/8 and 1250, 312 and 156 offers, for final times 1250, 1248 and 1248. No prestrain run accepts. Shared pulse counts fall to 18, three and zero. The one-label K excess is 3.251%, 1.796%, 1.357%. Fewer switches shorten the path to the worse material. These trials change elapsed time and proposal count relative to the primary experiment.
* The high-frequency input supports appreciable switching on every label. Its 10-sweep K and W outcomes are worse than matched opportunities in 28 and 21 trials. This control was exploratory.

## Exact early barrier for moving, prestrained fields

This extends the [R826](../../round826/transition/report.md) equilibrium obstruction to the beginning of the undamped motion. Until an edit occurs, S″=Δ(bS) where Δ denotes the ordinary second difference. At a particular bond, write the current stiffness vector as b and its two neighbors as b₋ and b₊. For S(0)=1, v(0)=0,

    S(t)=1+t²(b₋−2b+b₊)/2+r,
    ‖r‖∞≤cosh(√8.41 t)−1−8.41t²/2.

The Taylor bound follows from the maximum-row norm of Δb ≤4 max b=8.41. Reindex labels by the bond's old offset. Each neighbor is then one of four primitive permutations and any distinct replacement b′ is one of 124 offsets. All assignments have the same sum. [early.py](early.py) evaluates the coefficient of t² in the switch cost, in integer units using b in multiples of 1/400,

    mean_g [(b′−b)(b₋−2b+b₊)] ≥ .6251886

over 4×4×124=1984 cases. Also mean_g |b′−b|≤.8636. Put q=8.41t², R=q²/[24(1−q/30)] and d=1.9t². On the time interval considered, R bounds the remainder above by summing a geometric majorant. The energy cost per changed bond is bounded below by

    .6251886 t² − .8636 [2R+(R+d)²].

At t=.25 the exact rational lower bound is .0041367455. Dividing the negative term by t² gives an increasing function, so the sign holds throughout the open interval back to zero. A multi-bond proposal adds positive costs. There can be no first strictly downhill switch in that interval. At exactly zero the assignments tie. The later absence of switches is a finite numerical finding.

## Energy and numerical controls

In a fixed medium the continuous E is conserved by periodic summation by parts. The velocity Verlet update used here preserves exactly in real arithmetic

    E_shadow = E − dt² mean[(Fⱼ−Fⱼ₋₁)²]/4.

This quadratic is positive for the tested steps since dt·1.45<1. The code charges each jump to both the physical and shadow accounts using the actual fields before and after. Maximum shadow ledger error is 1.25×10⁻¹³ across recorded primary checkpoints. Mean strain per wire changes by at most 1.2×10⁻¹⁴. The physical ledger error oscillates. For the one-label pulse at one sweep its maximum drops from .000218 at dt=1/8 to .000055 at 1/16 and .00000344 at 1/64. All three agree on every final path at that time for the first three input classes. At ten sweeps only 3/32 one-label paths agree between 1/8 and 1/16. Discrete decisions amplify timing errors.

A sixth-order symmetric composition (`extra.txt`) at step 1/8 reduced ten-sweep physical work residuals below 2.3×10⁻⁸ on the two smooth pulse cases. The single-label ensemble still worsened both metrics on every path with medians 3.453% and 3.632%. It matched 12/32 one-label paths from step 1/16 and every shared-pulse path. In the shared run the physical ledger residual can exceed the entire tiny release. The work is measured directly at each switch, with agreement of path choices across integrators. It cannot be extracted reliably by subtracting initial and final total energies.

An independent event tally exposed double counting of accepted events and uphill decisions in the first analysis wrapper. The counts in this report use the corrected wrapper. [extra.py](extra.py) now verifies all higher-order checkpoint totals against the separate event log. The wrapper counters did not enter field or switching decisions.

Run sh run.sh, sh extra.sh and sh cadence.sh sequentially from this folder. [Protocol](protocol.md), [follow-up](extra.md), main results (`results.txt`), early certificate (`early.txt`) and [source](wave.cpp). All simulations used local CPU only.
