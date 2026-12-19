# What survives refinement in the five-site arithmetic experiment?

At a fixed elapsed time, the mean field retains a measurable harmonic in exact simulation units if both launchers can prepare fixed contrast across five sites. The physical period of those sites shrinks as the grid is refined. Bounding the initial gradients by reducing both amplitudes suppresses the harmonic approximately as the cube of the grid spacing in the tested example. This distinguishes the exact phase identity from the resources needed to observe it.

## Observable and controls

Write δ = 2π/5. Prepare the field as A(x) + d(x) cos[δ(z + by)], with A(x) = α cos[δ(ax − j)], d(x) = β and zero initial scaled velocity. The index z is a counter. For each j from 0 to 4 measure the final uniform mean M and form

    H(b) = Σ_j M(j,b) exp(−iδj) / 5.

A translation by b times the modular inverse of the twist q converts one launch to the zero-b reference with shifted j. Consequently H(b) = exp(iδab/q) H(0), with division modulo five. The experiment tests whether H(0) remains nonzero. The phase alone says nothing about the strength. Data use α = 0.06, β = 0.2 and coupling 0.032 unless specified. Setting b to zero retains the counter oscillation.

## Refinement and independent time integration

The initial state occupies an invariant subspace of the scalar rule with long step five. All long differences vanish. Five values each of A and d suffice at any refinement. This is a repeated periodic pattern, not an independent simulation of a billion sites. The direct full-field reference at refinement one agrees to 2.7 × 10⁻¹⁶ in the two reference launches including all five phases.

Take h = 0.2/n and divide the field by the tuned four-step background e = (1,η,η,1), with η specified in test.cpp. In these variables the exact reduced update is

    v' = v + h e_t G_n(e_t X)
    X' = X + h v' / (e_t e_{t+1}).

Here X contains the ten real amplitudes. G_n is Rule::force with its second argument 1/n². On bounded sets the filter tends to the identity and the quintic term vanishes at order 1/n². Summing four steps while holding X and v at the start of the block gives a local error O(h²) by smoothness. The finite-time averaged equation on a bounded trajectory is therefore

    X'' = mean[1/(e_t e_{t+1})] mean[e_t G_∞(e_t X)].

We integrated this equation separately with fourth-order Runge–Kutta, sharing the force implementation. Doubling from 256 to 512 steps changed the reference harmonics by at most 1.14 × 10⁻⁷ relatively. This checks time integration and does not independently verify the force law.

At time 6.4, across q in {1,2,−1}, a from 1 through 4 and b = 3, all 132 discrete phase comparisons decoded correctly at eleven dyadic refinements. These are symmetry-related deterministic checks. The limiting baseline magnitudes ranged from 9.62 × 10⁻⁸ to 1.324 × 10⁻⁶. Maximum relative complex discrepancy at n = 1024 was 0.0147% rounded up. With coupling disabled at n = 256 baseline harmonics were below 10⁻¹².

## Follow-up on preparation cost

The following comparisons were added after the initial protocol. For q = a = 2 and b = 3 the decoded residue is 3. At n = 1 the baseline magnitude was 1.320 × 10⁻⁶. At n = 128 we obtained

- 4.31 × 10⁻¹³ after only 32 ticks, when elapsed time shrinks to 0.05.
- 1.324 × 10⁻⁶ after 4096 ticks at fixed amplitudes.
- 1.039 × 10⁻⁸ after 4096 ticks with only α divided by n.
- 6.38 × 10⁻¹³ after 4096 ticks with both amplitudes divided by n.

For this launch family the fixed-time harmonic vanishes at α = 0 because j disappears. At β = 0 all j are translations of the neutral field, so it also vanishes. The equations preserve d → −d with unchanged A. Smooth dependence near zero therefore gives H = O(αβ²) for bounded times with uniformly bounded derivatives. The leading coefficient could vanish. In this example n³|H| stayed within 1% of 1.338 × 10⁻⁶ from n = 32 through 1024 when both amplitudes were reduced. The numerical tolerance is descriptive, selected after inspection. The smallest values approach floating-point precision. The symmetry argument and intermediate refinements carry more weight than those endpoints.

A bounded gradient does not impose a fixed spatial bandwidth. Even the attenuated launch retains its microscopic period. A stronger next test would start with a fixed band of physical wave numbers and ask whether nonlinear evolution generates a detectable residue at a local receiver. Enlarging the physical box at fixed spacing is a separate control.

## Replay

Run `sh replay.sh` with C++17 and Python 3. The saved full-field means are in example.json. Negative n in table.txt denotes the separate Runge–Kutta step count. In profile.txt the four conditions indexed 0 through 3 are fixed ticks, fixed time, both amplitudes reduced, and only α reduced. scores.json holds complex relative errors and decoded residues.
