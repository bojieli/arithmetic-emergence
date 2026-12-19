# R483 — Original clock readout before, through and after transverse saturation

Reproduce R470 y-dependent 125-field orig nonlinear radial run ω=.394591845, h=1 dt=.05 ε=1e−6, half dt, half ε, and unperturbed control. Use native 4H seed, 200+200 sponge. Sample every 2 to t=35000. Compare the k_z=2 carrier at x0 y0 and x0 y2 at r=1, coherent average across y, and incremental phase arg(sum conjugate(W_old) W_new), W the vector of k_z=2 components at all 25 x,y cells. The incremental phase is basis invariant under constant unitary changes of labels, but includes geometric phase when the shape moves. Also compare a local radial average. Require adjacent phase steps <π/2, local amplitude or vector norm >50% of initial, normalized adjacent vector overlap >.99 for adaptive phase. Report raw results even for gates that fail.

Use t=3000–9000 for pre-saturation training, predict 9000–12000, 12000–20000 and 20000–35000 without updating the fitted phase line. For a separate recalibrated clock train t=20000–25000 and predict 25000–35000. Assess max unwrapped phase error, tick rate fractional error vs training, amplitude retention, and phase slips. Report <.001 fractional frequency separately from <1 rad prediction. Determine timing of norm >1 and compare with R470 before interpretation. Score event-relative windows too if events shift. Avoid inferring lifetimes. No boosts in this experiment.

## Follow-up after the first large transverse peak

At t=20000 base adaptive phase has positive held-out error 2.73 rad while remaining highly coherent. Test whether a single coefficient learned on base during t=12000–20000 can transfer to later epochs, half seed and half dt. At each instant form f=1−||mean_y W||² / mean_y ||W||² with W the simultaneous 25-component carrier. Fit φ(t)−φ(12000)−ω_pre(t−12000)=b∫f dt from 12000 through 20000 with zero intercept. Freeze b, use each run's own pre-event ω, reset intercept once at 20000, and predict t=20000…35000. Compare to pre-event and post-event fixed calibration. This is contemporaneous shape-informed timing, not a forecast of future shape. No retuning.

## Recalibration follow-up

After shape correction alone left 2.43 radians drift, test simultaneous adjusted phase and late calibration on 20000–25000. Keep b from early saturation fixed across runs. Compare straight-line extrapolation on 25000–35000, no polynomial fits. Evaluate the range of the cumulative difference between the local and adaptive phase increments. This is a consistency test of clock definition. No claim of a unique clock law.
