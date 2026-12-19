# R346. Does an initially empty center acquire a persistent concentration?

**Two separated spherical shells formed an oscillating central concentration without a prepared attracting field.** At low launch energy, 41.5% to 48.9% of the initial action remained within radius 50 at the sampled times from 11,200 through 12,800. The same free waves retained 0.14% to 0.23%. Changing the relative arrival times produced a different and less variable concentration. A single shell also left a long-lived concentration. At higher energy a bright peak could disappear almost entirely.

The evidence concerns a three-dimensional spherically symmetric **reduced equation**. The two shells share one center. This test addresses radial collapse, relative phase and survival of a concentration. It cannot establish a mobile particle, stability in nonspherical directions or a stationary solution of the original microscopic model.

## Launch and diagnostics

The [R126 comparison](../../round126/dynamic/report.md) started from numerically solved stationary waves with an accompanying binding field. Here the matter starts in two compact annuli, and both the field and its derivative vanish. In the same dimensionless units let u=rψ and v=rΦ. Use c=1 and

    i u_t = −u_rr − g v u/r,
    v_tt = v_rr − N⁶ v⁵/r⁴ + g |u|²/r.

The coupled and free settings use g=1 and g=0 respectively. The primary screen used N=.25, with repeat tests at the earlier N=.5 and 1. Action is ∫|u|²dr, normalized without 4π. Two shells carry half the action each. On |r−d|<w/2 define

    u(r,0)=√[4/(3w)] cos²(π(r−d)/w) exp[iδ−iαr²/4].

Use (d,w)=(78,96) and (210,156), giving supports [30,126] and [132,288]. The inner phase δ is zero. Omission controls retain their original half action. No forcing, profile relaxation, energy minimization or post-launch intervention occurs.

Initially the action inside radius 25 is zero and that inside 50 is .00832. Each shell contributes kinetic energy

    ½ [4π²/(3w²) + α²(d²+w²(1/12−5/(8π²)))/4].

The two initial energies in matched comparisons coincide in the continuum. Small discrete differences are reported in summary.json. We monitored m_R=∫₀ᴿ |u|²dr and the total energy plus boundary export. The records are sampled every 8 units. Reported minima and maxima refer to that grid. Time 12,800 is a finite horizon.

## Lower-energy panel

Both initial inverse chirps were 1/3200 with δ=0, giving positive energy .00160511. Label sync in the files denotes these equal nominal chirps. Diffraction matters. The actual two free center peaks arrived at 536 and 1712 in isolation. An alternative lag used outer inverse chirp 1/4800 with the inner one increased to match the total energy. Its free peaks occurred at 480 and 1944. The common-chirp case should not be described as a simultaneous collision.

For N=.25 the common-chirp and lag runs had radius-50 fractions .355–.450 and .478–.553 over 4800–6400. Reversing only the outer chirp at the same energy left .210–.323. The free common-chirp control gave .023–.071. Even the no-chirp case formed a concentration, with .456–.543 at the lower initial energy .000984.

Over 11,200–12,800 the radius-50 results were

* Common chirp, N=.25, .41536–.48942. The matched free reading was .00137–.00233.
* Common chirp, N=.5, .41536–.48942. At N=1 the range was .41520–.48913.
* Staggered chirp, N=.25, .48881–.51114.

The inner core was more variable. At N=1 the common chirp retained .042–.460 within 25 over this final window. The staggered N=.25 run gave .398–.451 there. The distinction between a persistent concentration and a rigid wave shape is substantial. Initial shell geometry and phase continue to affect the result.

## Actual arrival-time comparison

A second design matched **actual free center peaks**. The half-line free propagator gives |ψ(0,t)|² proportional to

    t⁻³ | ∫ r u(r,0) exp[i r²/(4t)] dr |².

Solving its stationarity condition at t=560 separately for each shell and aligning the complex integrals gave inverse chirps .000191778 and .001691877 and relative phase 1.605807. Both single-shell free maxima occurred at 560 on the simulated time grid. For a staggered comparison use outer inverse chirp 1/1200 and increase the inner one to .003931634, holding relative phase, supports and initial energy fixed. The individual free maxima moved to 216 and 1000. The coupled trajectories can shift the peaks. Matching energy while changing arrival time also redistributes energy between the shells. We therefore ran the individual shell controls.

The energy in this panel was .016967, roughly ten times the lower-energy value. At N=.25 the late radius-50 fractions over 11,200–12,800 were .05582–.14404 for the simultaneous pair and .00039–.00054 for the staggered pair. Adding π to the outer phase with both timings fixed gave .00037–.00058. That phase reversal actually increased peak radius-25 action from .405 to .586. A larger peak was a poor indicator of persistent localization.

The simultaneous pair's inner shell alone retained .241–.306 of the original two-shell action within 50, more than the two shells together. Its outer shell alone left about .000001. Each of the two staggered half-shell controls left below .00003. The free simultaneous pair left .00029–.00044. These controls reject the proposed inference that coincident arrival caused the observed binding. At these parameters the collision can deplete a remnant that forms from a single converging shell. Neither the near coincidence of center peaks nor the choice of relative phase guarantees formation.

## Beyond finite-time persistence

The [analytic argument](theorem.md) retains the energy of an outgoing scalar disturbance in the radial energy inequality. In the low-energy panel a field initially set to zero builds up and emits a positive outgoing pulse. The energy carried by that pulse can exceed the positive total energy because the interaction energy becomes negative.

At t=640 and N=1, the measured scalar displacement sup and integrated absolute time derivative over radii 300 to 2000 both stayed within .002 of 1 for the four tested lower-energy launches and three grids. The outgoing lower estimate over radii 300 to 980 exceeded .003245 on every grid. The finest common-chirp estimate was .003249418. The criterion only requires .003 and launch energy ≤.00161. **If the continuum data meet the stated conservative inequalities, then at least 7.9% of the action must remain within radius 500 at every later time.** This assumes a regular global energy- and action-conserving solution on the unbounded domain. The numerical continuum error is not rigorously enclosed. The criterion gives no eternal radius-50 guarantee or comparable conclusion in the high-energy panel.

A separate constructive example with much wider shells proves that the same equations admit positive-energy initial data with zero scalar field for which complete dispersion is impossible, conditional on global regular evolution. It uses no finite-time simulation data. The proven fraction is very small and the radius very large. It gives no proof of a compact core at the center.

## Accuracy and replay

The numerical method follows R126. It uses a potential half step and a Crank–Nicolson kinetic update followed by the new scalar potential half step. The scalar evolves by leapfrog with an acceleration-corrected previous slice encoding zero initial derivative. At the origin u=v=0. The outer matter condition is u=0. For v the default boundary is first-order outgoing, compared to a reflecting derivative condition. The default mesh is .5 and the time step .4. We track v's outward flux −v_t v_r at the boundary in the transformed energy convention. The matter wave can reflect. Doubling the domain checks this effect without assuming a finite propagation speed for the matter.

* Through 6400 the common-chirp radius-50 time series changed by at most .00158 on halving the spacing, .000034 on halving time step alone, .00281 when reflecting the scalar at the outer boundary, and .000032 on doubling the radius from 2400 to 4800. The lag mesh discrepancy was .00251 or less. The simultaneous high-energy mesh and domain comparison differed by at most .00430.
* Through 12,800 increasing the outer radius from 4800 to 9600 changed radius-50 fractions by at most .000032 for common chirp N=1, .000008 for lag N=.25 and .000059 for the simultaneous high-energy launch. No long-interval spatial mesh convergence claim is made beyond 6400.
* Across 53 ordinary runs the maximum absolute action drift was 1.48×10⁻¹¹ or less. Maximum absolute discrepancy of energy plus exported flux was below 1.46×10⁻⁶. The extra 12 scalar-front tests used spacings .5, .25 and .125 through t=640. The outgoing estimator changed by less than 1.8×10⁻⁸ from coarsest to finest for each launch.

Run sh replay.sh scores for archive verification and recomputation of statistics. Run sh replay.sh in a copy for all 65 trajectories with a C++17 compiler and standard Python 3. Tests use one CPU. Design notes precede each major stage. The later volume repeats followed the timing controls. Timeseries files contain compressed JSON with launch parameters and rows. See columns.md, summary.json, summary.log, front.json and bounds.json. The scripts test a radial approximation of the earlier model, with no tensor coupling or microscopic box simulated.
