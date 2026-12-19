# Why reversing a clock can fail to return it to rest

The radiation pulse accelerated a localized clock from rest. At t=40, its center was 4.886 units from the starting point and its core momentum divided by energy was .2474 in units of wave speed. Reversing both fields retraced the path and restored the resting clock at t=80. **Reversing every clock velocity while letting radiation escape sent the clock past the start to −4.964.** Its final core momentum divided by energy was −.2454. Reversing the launch requires a second momentum transfer. During full reversal, scattered waves reconverge to supply it.

The two runs start the return with nearly identical core momentum, −102.64 and −102.54. They finish with core momentum 0 and −101.63. The core here is a sharp radius-10 sphere including both fields around the previously sampled charge center. The intervention itself changes total momentum. Fixed walls can exchange momentum as well.

## Experiment

This continuum positive control adopts the corrected launch in R346/kick. In three dimensions with axial symmetry, write u=|ψ|² and □=∂ₜ²−∇². Evolve

    □ψ+(1−2u+.9u²+gχ²)ψ=0
    □χ+guχ=0

with complex clock ψ and real wave χ at g=4. A spherical rest profile solves fʺ+2fʹ/r=.64f−2f³+.9f⁵ with fʹ(0)=0 and f approaching zero. Initially ψ=f, ∂ₜψ=−.6if. Set B(s)=cos⁴(πs/2) on |s|<1 and zero outside. The incoming pulse has χ=.9 B((z+22)/10) B(r/20) cos(.8(z+22)) in cylindrical coordinates and ∂ₜχ=−∂zχ. Only the radiation carries directed initial momentum. No Lorentz transformation prepares the target.

A finite-volume radial operator and centered leapfrog step evolve the fields on r=0…44 and z=−48…98, using fixed zero outer walls and no damping. The whole forward leg is shared. At the turn, for the selected components only, swap the neighboring time levels Uₙ₋₁ and Uₙ₊₁ while keeping Uₙ. This changes the sign of the centered velocity exactly because their sum is 2Uₙ+Δt²F(Uₙ). Each branch then evolves normally without using the old trajectory. Exact full retracing in exact arithmetic follows by induction. The full run tests numerical implementation. Partial reversals probe a dynamical question.

## Which information must be reversed?

The finest grid has spacing .125 and time step .05. Final relative errors compare each component's field and velocity to its initial field and negative initial velocity in a cylindrical volume-weighted Euclidean norm with unit mass scale. Values above one are possible. For the conjugated run the target is conjugated too.

* Full reversal gave clock and radiation errors 2.36×10⁻¹⁴ and 2.10×10⁻¹⁴. The largest center discrepancy anywhere along the retraced trajectory was 1.35×10⁻¹¹.
* Clock-only reversal gave errors 1.080 and 1.408. Reversing only radiation gave 1.424 and 1.077 and the center continued to +14.811. With no intervention it reached +14.792.
* Reversing the clock plus radiation velocities inside radius 10 captured .030% of the instantaneous radiation kinetic energy. The clock ended at −4.966. Radius 20 captured 38.03% and ended at −4.906. Neither intervention restored the clock. These tests leave open what smaller set of scattered waves might suffice.
* At g=0 the unaccelerated clock returned to its reversed initial state under clock-only reversal with error 8.61×10⁻¹⁵, despite radiation error 1.41. This tests the independence of the two field updates when uncoupled.

## Retracing a path and reversing a clock reading are distinct

The charge is Q=∫−Im(ψ*∂ₜψ)dV. Simple reversal flips Q. The negative unwrapped phase measured at the tapered charge center advanced 24.18168 radians and then unwound by the same amount. A second intervention conjugates ψ and reverses its velocity with conjugation. This preserves Q while reversing flow. The exact return solution for elapsed return time s is

    ψ₂(T+s)=exp(2iα) ψ*(T−s),   χ₂(T+s)=χ(T−s).

The simulation uses α=0. A constant rotation α=arg ψ at the center at the turn makes the observed phase continuous, by the exact global rotation symmetry. Equivalently sum the unwrapped phase changes within each leg and discard the intervention jump. With this convention the reading advances 48.36335 radians across both legs while the center retraces the identical path. This is an additional choice of intervention on the internal state. Neither manipulation is a passive observer changing coordinates. Neither establishes a thermodynamic arrow or a naturally available reversal mechanism.

## Accuracy and replay

The measured energy integrates ½(|∂ₜψ|²+|∇ψ|²+(∂ₜχ)²+|∇χ|²+u−u²+.3u³+guχ²) with bond weights. No intervention changed it above 10⁻¹² relative. Peak relative drift in the fully reversed case fell from 7.74×10⁻⁵ to 3.09×10⁻⁵ and 2.00×10⁻⁵ as spacing decreased from 1/4 to 1/6 and 1/8. Halving the coarse time step alone gave 1.94×10⁻⁵. The worst drift across all branches and grids was below .057%. The initial energy diagnostic omitted one axial wall bond. The reported values include it. Running wallcheck.py compares the earlier record with the corrected run and verifies identical trajectory, phase and charge results. The enlarged-box run at coarse spacing changed the clock-only endpoint from −4.97737 to −4.97743. The three spacing values yielded −4.97737, −4.96795, −4.96425. Across all cases the relative charge error accounting for the planned sign change was below 1.1×10⁻¹². At least 98.65% of initial signed charge remained near the center using a radius 9–10 cosine taper.

Run `sh replay.sh` with Python 3 and C++17, or `sh replay.sh --score` to rescore existing traces. The script generates reverse.cpp from the local copy of the launch solver and make.py. Results are in results.json. Each TSV line contains branch index (−1 forward, then 0–6 in score.py order), two final relative errors, reversed radiation kinetic fraction at the intervention, time, center, wrapped phase, modulus, total and tapered charge, tapered rms radius, global charge center, energy, axial momentum, beam energy including interaction, core energy and core momentum. These are deterministic tests of an assumed reversible wave law with externally imposed velocity flips.
