# Radial dynamics of the dilute d=3 sextic profiles

Both profiles from [R125/dilute](../../round125/dilute/radial.py) remain close to standing waves under the coupled Schrödinger and scalar wave equations. With a 10% radial expansion of the initial matter wave, both kept **at least 99.4% of their mass within radius 25** through time 3840 at c=1, about 49 phase cycles. Removing the coupling left less than 13.8% inside by time 160. A stronger outward phase perturbation retained a central core and emitted an extended tail. The evidence supports dynamical localization in the reduced radial system for these launches. It does not establish stability against nonspherical perturbations, exact microscopic dynamics or attraction to a unique final state.

## Equations and an independent energy bound

Use normalized radial integrals without the 4π factor. N=1 or .5 labels the rescaling in R125. In both cases ∫r²|ψ|² dr=1. With u=rψ and v=rφ the equations and energy become

    i u_t = −u_rr − (v/r)u,
    v_tt/c² = v_rr − N⁶v⁵/r⁴ + |u|²/r,
    E = ∫ [ |u_r|² + (v_r²+v_t²/c²)/2 + N⁶v⁶/(6r⁴) − v|u|²/r ] dr.

The stationary convention is ψ(t)=exp(−iμt)ψ(0) with μ<0 and φ at rest. The reference frequencies −μ are .07970696 and .08135660. The reference energies are −.02693607 and −.02712516.

**Total radial dispersion is impossible at these negative energies while the continuum solution conserves mass and energy.** Let q=|u|², T=∫|u_r|² and m_R=∫₀ᴿq. Drop the nonnegative scalar kinetic and sextic terms. Complete the gradient square in v using the inverse of −∂ᵣ² with kernel min(r,s) on the radial half-line. Equivalently, write v(r)=∫₀ʳ v′(s)ds before completing the square. This gives

    E ≥ T − ½ ∬ q(r)q(s)/max(r,s) dr ds.

The portion with both radii below R is at most m_R∫q/r. All other pairs contribute at most (1−m_R²)/R. Expanding the nonnegative integral ∫|u′−u/r+αu|² with real α and integrating by parts gives T+α²−2α∫q/r≥0, hence ∫q/r≤√T. Optimizing over √T gives

    E ≥ −m_R²/16 − (1−m_R²)/(2R).

At R=25 this implies m_R≥.403 and .409 respectively using the reference energies, rounded down. These floors use approximate initial energies and conditional conservation in the infinite-domain model. They are much weaker than the measured retention. The bound permits radiation and profile oscillations.

## Numerical design

[profiles.py](profiles.py) uses the existing R125 logarithmic-grid solve at step .005, log bounds −10 and 9. It exports samples through r<2000, beyond all interpolation requests. Cubic interpolation on log radius supplies the uniform initial grid. After transformation the wave is normalized without further relaxation. The first attempted export included subnormal far-tail entries which interrupted C++ input. The failed run was discarded, export truncated outside the working range and input and diagnostic checks added before repeating every case.

[evolve.cpp](evolve.cpp) uses a potential half step, a Crank–Nicolson step for the free radial kinetic operator, and the final potential half step using the updated field. The scalar update is centered leapfrog, sourced by the initial wave density of that step. The previous scalar slice uses the initial acceleration to encode zero initial velocity. Baseline radial spacing is .2, time step .8 times spacing divided by c, with c=1 and 4. The radial boundary conditions are u=v=0 at the origin and u=0 at the outer radius R. For v compare a first-order outgoing condition with a reflecting derivative condition v_r=0. The outgoing update uses σ=cΔt/Δr and

    v_J^(n+1)=v_(J−1)^n + (σ−1)/(σ+1) [v_(J−1)^(n+1)−v_J^n].

This absorbs free outgoing scalar waves. Matter waves can reflect from the boundary in every run. The monitored energy is the displayed transformed integral up to R. Its outgoing flux is −v_t v_r at R. We integrate this flux in time with the trapezoid rule, using centered temporal velocity and the backward spatial derivative with a half-cell curvature correction from the wave equation. The transformed finite-radius integral includes the static continuation contribution v(R)²/(2R) relative to the untransformed interior radial gradient integral. Energy errors refer to this consistent transformed convention.

The 52-run summary (`summary.txt`) records diagnostics sampled every four time units up to t=960, or 160 for free controls. The mode codes are

* 0 — unperturbed log-grid solution.
* 1 and 2 — change ψ alone to s^(−3/2)ψ(r/s), s=1.1 and .9.
* 3 — multiply ψ by exp(.00375 i r²), giving an outward velocity.
* 4 — turn off the coupling in both equations and in the energy.
* 5 — increase initial φ by 5% at fixed ψ.

The quantities dm and de are maximum absolute mass drift and maximum absolute deviation of energy plus exported flux divided by |E(0)|. The quantity dw is relative error of the mean phase rate against −μ, estimated from the unwrapped phase of the complex overlap with the unperturbed initial profile. This is a standing-wave diagnostic only for mode 0. Fidelity is the squared magnitude of that overlap. The core measure is the absolute mass through radius 25.

## Main results

* Unperturbed waves retained squared overlap ≥.9999987 and core mass ≥.99867. Their mean frequencies differed from the reference by at most .052%. The rms radii varied by less than .11% from the reference. Both speeds passed the initial forecasts.
* Dilation and compression retained core mass ≥.99515 and ≥.99216. The largest rms radius observed was 10.68. Increasing only the initial scalar field by 5% gave core ≥.99859.
* The phase perturbation passed the 90% forecast narrowly. The lowest sampled fraction was .900995, for N=1 and c=4. Fidelity fell to .776. On the largest main box the rms radius reached 32.43. The persistence of a core is a weaker property than preservation of the whole profile.
* Removing coupling gave core .1343 to .1374 at t=160. The free real initial wave should have rms radius √(rms₀²+4T₀t²) on the half-line. The four measured radii differed from that prediction by less than .08%.

Across all main records sampled mass drift was below 1.9×10⁻¹¹. Flux-corrected relative energy drift was below 8.4×10⁻⁵ including controls and below 2.1×10⁻⁵ for coupled cases. Initial spatial discretization error is separate. For example the N=1 baseline starts at −.02694390 on spacing .2, compared with −.02693607 on the reference logarithmic grid.

## Refinement and return from the boundary

For N=1 and c=1 the unperturbed frequency errors at spacings .2, .1, .05 were 4.76×10⁻⁴, 1.17×10⁻⁴ and 2.70×10⁻⁵. Halving only the time step at spacing .2 gave 4.67×10⁻⁴. The dominant error is spatial. For the 10% dilation the energy discrepancies were 7.07×10⁻⁶, 1.77×10⁻⁶ and 4.43×10⁻⁷. Reducing only the time step lowered this metric to 1.77×10⁻⁶.

Paired differences (`compare.txt`) measure the largest absolute separation at matching sample times relative to each corresponding baseline. For N=1, c=1 and dilation, switching the scalar outer condition changed the core by at most .000062 and moving R=160 to 640 changed it by .000045. Across all main chirp tests, the maximum matched core difference was .00423 and rms differences reached 12.14. No long-time rms convergence is inferred for that perturbation.

Six longer records (`long_summary.txt`) at c=1 extended the observation to 3840. The N=1, .5 baseline minimum core masses were .99867 and .99881. For the expanded initial states the first-quarter minima were .99539 and .99577, and the final-quarter minima were .99402 and .99600. For the N=1 chirp the largest rms radii on R=320 and 1280 were 39.29 and 123.72. The corresponding final-quarter core minima were .91628 and .92257, compared with .90454 during the first quarter. No sample fell below .90. The matched core difference (`long_compare.txt`) reached .01022. The sharp box dependence of rms is consistent with a dispersing tail returning from the smaller boundary. The free and perturbed controls exclude a simple explanation by numerical freezing.

## Replay

Run `sh replay.sh` in this directory with a C++17 compiler and Python 3. The [initial protocol](protocol.md), [chirp follow-up](follow.md) and [longer-run plan](long.md) distinguish prior forecasts from subsequent checks. The raw main (`traces.txt`) and long (`long_traces.txt`) traces contain energy components as well as the summarized observables. Hashes check local replay and can vary across compilers.
