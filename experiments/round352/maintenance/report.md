# What does it take to restore a localized wave after repeated losses?

**A controller that replaced missing matter action maintained the wave through seven of eight assessment windows. Adding positive energy to the binding field passed none.** These resources are physically different in the radial model. In a stronger follow-up the controller restored the wave in all four windows, even though every loss had put it outside the prescribed tolerances. The controller and reservoir were external.

## The system and the test

Use the [R126 stationary radial wave](../../round126/dynamic/report.md) with N=c=1 and the [R346 radial evolution](../../round346/matter/README.md). Write u=rψ and v=rΦ. In dimensionless units,

    i u_t = −u_rr − vu/r,
    v_tt = v_rr − v⁵/r⁴ + |u|²/r.

The initial wave u₀ has unit action A=∫|u|² dr. Its accompanying scalar field is initially at rest. At times 0,100,…,700 multiply the matter **density** by 1−0.25 exp[−(r/6)²]. This hollows out the center while preserving matter phase and instantaneous scalar position and velocity. The fixed loss rule removes different amounts in different runs because the central densities change.

Sixteen units later either do nothing, supply 0.001 kinetic energy to the scalar, or multiply all matter amplitudes by one real gain factor. The scalar pulse adds velocity proportional to r exp[−(r/6)²]. The coefficient solves the kinetic-energy quadratic including the preexisting velocity. The gain controller observes only A. It adds the lesser of the missing action and remaining reservoir, multiplying u by √[(A+ΔA)/A]. It has no reference profile, spatial shaping or phase correction. It acts instantly over the entire simulated domain. A physically local implementation is an open problem.

The [primary protocol](protocol.md) requires three conditions on every four-unit sample in the last 20 units of a cycle, including the endpoint before the next loss.

* Core action ∫₀²⁵|u|² dr is at least 0.90.
* Squared overlap |∫u₀* u dr|² is at least 0.90. Overall phase is ignored.
* Density error D=∫||u|²−|u₀|²| dr is at most 0.10.

No quantity is normalized by the remaining action. We also apply this criterion throughout times 800–1000. A pass is a finite sampled outcome, with no claim of exact restoration.

## An obstruction from conservation

In the absence of a matter source the real scalar potential changes phase and redistributes density while conserving A. Scalar velocity kicks also preserve A. Core action and squared overlap cannot exceed A, by positivity and Cauchy–Schwarz. The density error is at least |1−A|. Once the remaining action falls below 0.90, even unlimited energy supplied solely through a real binding potential cannot restore all three absolute criteria without a source of matter action. This does not rule out redistribution that protects the wave against later losses.

## Primary results

The undisturbed wave passed every window. With no support between losses the wave passed zero of eight. It still had at least 0.662 core action in the final 200 units, so failure to restore the original profile need not imply disappearance. The scalar kicks supplied 0.008 total energy, also gave zero passes, and left 0.685 total action at time 1000. Both arms fell below 0.90 action at the second loss.

With an action budget of 0.12 the wave passed the first two windows. With a budget of 0.50 it passed the first seven. Its density error immediately after the first seven losses was already below 0.075. This is evidence for maintenance under the protocol. On the eighth cycle the budget ran out. Total action ended at 0.97446 and the core and overlap remained above 0.966 during the final 200, but density error peaked at 0.12366. Even the eighth assessment window missed the cutoff at 0.1088.

At the separately scheduled interval of 80 units, the same 0.50 budget passed all eight cycles and the unsupported final window. Its last-window density error reached 0.08661. Both the depletion history and the phase of the ongoing oscillation can depend on timing. The cadence comparison cannot identify which effect dominates. After a single loss the unsupported wave missed the last window with density error 0.18732, while one gain of 0.06499 action kept the last-window maximum at 0.05186.

## Stronger losses force a recovery test

After the maintenance result we froze an [additional test](extension.md) doubling the local loss coefficient to 0.50 for four cycles and setting the available action budget to 0.65. The first hit removed 0.12999 action. Just before each of the four gains, all three criteria failed. The gains used **0.52389 units of action** in total. Three brought the state within tolerance immediately. After the third gain, density error was still 0.10527. Free evolution then lowered it to at most 0.03281 over that cycle's assessment window. All four windows passed.

No further support was supplied after time 316. From 800 to 1000, core action stayed above 0.9859, squared overlap above 0.9888 and density error below 0.0727. Runs with no assistance or positive scalar energy alone failed all four windows. The active result demonstrates recovery with supplied action in a prepared radial state. There is no internal damage detector or autonomous reservoir in these equations.

## Where the energy went

The reduced energy is

    E = ∫ [ |u_r|² + (v_r²+v_t²)/2 + v⁶/(6r⁴) − v|u|²/r ] dr.

Every intervention is charged its signed instantaneous ΔE. We check E plus outward scalar flux against initial energy plus cumulative event work. In the primary 0.50 arm the losses removed 0.52554 action and raised reduced energy by 0.04308. Gain added 0.50 action and increased matter gradient energy by 0.01299. It also made the attractive interaction more negative by 0.04920. The net energy change due to assistance was therefore **−0.03621**. In the stronger four-cycle arm gain added 0.01330 gradient energy and changed reduced energy by −0.03386 overall.

These numbers cannot price the controller. Adding a constant times A to the energy changes the assigned work of each matter transfer while preserving the undriven density dynamics up to a uniform phase. The reduced model lacks a chemical potential for the reservoir, a cost of measurement and an implementation of distributed gain. Neither the scalar pulses nor gain constitute an equal-work comparison.

## Checks and replay

The solver uses the earlier potential splitting, Crank–Nicolson matter step and scalar leapfrog with a corrected previous slice at each instantaneous change, keeping centered velocity continuous except at declared kicks. The origin is regular, the outer matter boundary is zero and the scalar boundary outgoing. Default radius 900, spacing 0.25 and timestep 0.125. All primary and strong pass counts survived the coarser mesh. For the stronger gain run, halving the time step alone and increasing radius to 1500 changed the density-error history by at most 0.00026. The maximum action residual over 26 trajectories was below 3.4 × 10⁻¹² and the maximum absolute energy residual below 5.6 × 10⁻⁶. Grid comparisons are empirical. The test excludes nonspherical disturbances and the full microscopic dynamics.

Run `sh replay.sh scores` to rescore the stored trajectories or `sh replay.sh` to regenerate them with one CPU, Python 3 and a C++17 compiler. The [columns](columns.md), summary (`summary.log`) and event ledger (`results.json`) describe the raw archives. The initial profile is the first record from R126 and is included here.
