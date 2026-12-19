# Does an earlier concentration assemble a larger one?

**The central wave retained a strong dependence on preparation. No tested case passed the full assembly criterion.** In the equal-action comparison, the earlier core led to more late central action than the sum of the two isolated runs. Yet the part traced back to the early core sometimes fell below the required minimum. A heavier core kept both components concentrated but left less central action than the sum of the isolated runs. These two outcomes distinguish growth, incorporation and retention.

## A continuous test under the same interaction

Use the spherical three-dimensional reduction from R346, with u=rψ, v=rΦ, g=N=1,

$$
i u_t=-u_{rr}-vu/r,\qquad v_{tt}=v_{rr}-v^5/r^4+|u|^2/r.
$$

Start with v and its velocity zero. Two initially disjoint annuli have amplitudes proportional to cos²(π(r−d)/w) on |r−d|<w/2 and vanish elsewhere. Normalize ∫|u|²dr to one. The inner launch A has a quadratic phase −αr²/4. The outer B is at d=550 with w=500 and constant phase δ. There is no external intervention. A concentration forms before appreciable B reaches the center in the successful early regimes. The scalar field is already coupled during this stage. The test concerns radial accretion around one center, without independently translating bodies.

For each run write u=a+b and evolve the two initial components separately under the same instantaneous v, sourced by the coherent total. This decomposition is exact because the matter equation at fixed v is linear. Each component norm and the global inner product are conserved. For a radius-50 projection P,

$$
m=\|Pu\|^2=m_A+m_B+2\operatorname{Re}\langle Pa,Pb\rangle .
$$

The final term can be large locally despite global orthogonality. The components trace contributions of the launch supports to the realized wave. They are not separately measurable particle populations. Omitting a launch changes v and gives a different trajectory.

The protocol requires m_A>.15 and m_B<.01 throughout t=2400 to 4000, with m_A<.05 in the dispersed comparison. Over t=20000 to 24000 require m_A>.10 and m_B>.03 throughout and mean m greater than the sum of the isolated means by .03. The broader comparisons also require a mean m advantage over the dispersed control above .03. These are finite-window tests at intervals of 20, with no claim between samples. The sum of omission means tests excess localization over two uncoupled histories. It is a deliberately strong condition that ordinary accretion need not meet.

## Failed preparations

The original equal-action launch at d=78, w=96, α=1/560 was compared to its exact velocity reversal. At δ=0 the inward A left .030–.038 in the early window, versus .005–.008 outward. Neither produced the required early core. The late totals averaged .174 and .164. Changing δ to π raised those to .268 and .186, again without the required early core.

An A-only screen of six slower inward speeds and their reversals found no matched pair meeting both early thresholds. The registered fallback α=1/800 gave an inward minimum .1444 and outgoing maximum .1282 in isolation. The later joint trials also failed. Extending the zero-phase comparison to 40000 on twice the domain left late means .361 and .338 in the last 4000 units. Such a long-lived concentration alone does not demonstrate preservation of a previous aggregate.

## Equal action with an early concentration

The screen showed a stronger inward remnant for α=1/3200. Use this inner launch and compare a broader outgoing annulus at d=170, w=220. Its outward chirp is set by bisection to give the same discrete initial kinetic energy after matching action. On the standard mesh its magnitude is .0004186324. Both runs have the same total initial energy since the mediator is zero and the shells do not overlap. The comparison changes initial density and velocity together. The four phases 0, π/2, π, 3π/2 are controlled settings, not independent random draws.

Across phases the early inner contribution ranged from .182 to .311, against .00084–.00123 in the broader comparison. Early B was below .0001. With zero phase A stayed above .15 from t=1760 to 8120, just before B first reached .01 in the central region at 8140.

Late mean total action in the core was .391–.414 versus .168–.264 dispersed, a paired advantage of .151–.241. The isolated means were .2701 for inward A and .08344 for B. Their joint excess was .0371–.0610. But the smallest late A contribution varied by phase from .0229 to .0930. It failed the .10 threshold on every phase. At δ=0 the mean was

$$
.39059 \simeq .10542 + .16075 + .12441 .
$$

The local interference term exceeds the mean contribution attributed to A. The broad dispersed comparison at the same phase had B contribution .16613, slightly larger than the core preparation. A larger total need not mean more captured B.

A separate control reversed the broad outgoing launch while preserving the exact initial density, energy and action. The inward mean was .324–.385 against .168–.264 outward, an advantage of .121–.167. This supports a role for velocity history independent of initial density. The early core criterion failed. At phase zero it stayed above .15 from 1180 to 3260 but dropped to .039 during the prescribed early window.

## A heavier early core

Repeat the compact inward versus broad outgoing comparison with actions .70 and .30. Early inward A now held .401–.514 across phases, compared with at most .00172 dispersed. In the late window its smallest A reading was .219 and smallest B reading .0771. Both components stayed appreciable on every sampled phase. At zero phase the late mean was

$$
.46984 \simeq .25474 + .09968 + .11543 .
$$

The late means .469–.486 exceeded the dispersed means .197–.306 and the A-only value .44986. But A and B in isolation gave .44986+.03959=.48945. The joint shortfall was .00395–.02021. A late contribution from B coexisted with a decrease in the part attributable to A. The experiment supports partial retention and incorporation without establishing excess growth over the independent remnants.

## Numerical checks and replay

The matter step uses the same centered Crank–Nicolson kinetic solve and potential half steps as R346. Both tags undergo the same unitary maps. The mediator uses leapfrog, a half-acceleration initial slice and the outgoing scalar boundary. Matter has zero outer boundary values and can reflect. Standard h=1.25 and Δt=1 on [0,6000] were checked at h=.8 and Δt=.625, and separately on [0,12000]. The phase-zero compact inward mean changed by .00214 on refinement and less than 10⁻⁷ on doubling the box for equal actions. The heavier mean changed by .00017 and less than 2×10⁻⁷ respectively. The corresponding maximum pointwise changes under refinement were .0126 and .0104. Equal-action excess remained .03521 on the refined grid and the heavier shortfall .01914. The distinct failed criteria persisted. The original fast inward case was more time-sensitive, with a .0467 pointwise change despite only .00365 shift in mean. These are sensitivity checks without validated continuum error bounds.

Across 76 production trajectories maximum tag-norm-squared drift was 1.62×10⁻¹¹ or less, global overlap magnitude stayed below 5.61×10⁻¹³ and the energy plus exported flux drift stayed below 3.66×10⁻⁷. Twelve shorter selection trajectories are archived separately. The largest action in the outermost tenth of the domain was .02142 on an original omission run. The box comparison matters because action conservation alone cannot rule out reflections.

Run `sh replay.sh` to verify the archives and recompute scores or `sh replay.sh --fresh` for all serial CPU runs with C++17, Python 3 and gzip. Each design was frozen separately before its respective runs. See protocol.md, follow.md, broad.md, reverse.md and heavy.md. Later comparisons were motivated by earlier failures. Each compressed record begins with time, energy, scalar export and outermost-tenth matter action. Four groups follow for the entire domain and radii 50, 100 and 200. Each group gives the two squared norms followed by the real and imaginary parts of the component overlap. In summary.json each window array is minimum, mean, maximum. The compare.txt file includes omission gains and resolution checks.
