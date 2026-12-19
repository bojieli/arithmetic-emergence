# R463 — Changing only the nonlinear rule disperses the screened rotating starts

Take the two R456 rev rotating states at ω=.33 and evolve identical initial data under orig. **Both lose almost all their initial energy from the core.** The localized energy itself drops, independently of the charge proxy. This is a prepared-state quench. It cannot establish the fate of an unknown orig equilibrium, the impossibility of cold matter in orig, or a generic lifetime.

## Setup

The R445 local potential depends on s=⟨X²⟩, averaged over the whole internal cell. The choices are μ²(√s−1)²/2 and μ²[s²(log s−1/2)+1/2]/8, called mass and CW. μ=.2536√.1291940014. They have identical curvature along the vacuum ray and different extrapolations away from that ray. Neither is a calculation of the complete quantum effective potential. R445 branch continuation and R456 stability checks apply to rev only.

Radial finite volume, d=3, h=.25, leapfrog dt=.05, no pin, vacuum exterior, unseeded y,w-independent 25-component sector unless specified. The two initial pairs have J=108.447, E=41.9765 for mass and J=104.973, E=40.6983 for CW. J is matched between rules for each lift. The initial energies also match because the pure pair plus neutral mean has the same quartic potential under both laws. The force toward the other counter pair differs. With a nonzero transverse and T-odd seed, the initial energies can differ by about 5×10⁻⁷ relative.

For each sphere we integrate kinetic, gradient, quartic cell and local lift energies with no peak threshold. Each interior radial bond contributes half its energy to each neighboring shell. The homogeneous quartic energy equals a quarter of the field dot product with its gradient. Kinetic energy uses synchronized velocities. Absorption uses half-step damping exp(−dt ξ³/4) on each side of a leapfrog step, where ξ is the fractional distance into the layer. Work is the removed kinetic energy accumulated at each damping operation. The primary domain has vacuum Dirichlet radius 300 and damping onset 150. The long-range control moves the boundary to 600 and onset to 450. Another control has no absorption and radius 800 through t=1200, before a light-speed pulse from the core could return.

## Core energy as a fraction of initial total

All entries average the indicated interval (left endpoint excluded) using samples every two time units. No exponential fits. Values below use the primary domain unless specified.

| rule and grid | window | mass E25/E0 | CW E25/E0 |
|---|---|---:|---:|
| rev baseline | 800–1200 | .99670 | .99603 |
| orig baseline | 100–200 | .83354 | .85071 |
| orig baseline | 800–1200 | .17996 | .12134 |
| orig dt=.025 | 800–1200 | .18011 | .12113 |
| orig h=.125, dt=.025 | 800–1200 | .18132 | .12393 |
| orig baseline | 3000–4000 | .00814 | .00559 |
| orig R=600 | 3000–4000 | .00733 | .00405 |

At 800–1200 the baseline mass energy fractions inside 25, 50, 100 are .1800, .4295, .6041. For CW they are .1213, .3616, .6224. Over 3000–4000 mass has .0081, .0447, .1575 and CW .0056, .0306, .1173. There is no evidence for a persistent core of comparable size and energy to the starting object. The surviving small residual is sensitive to boundary location. We cannot infer exact disappearance or its asymptotic scaling.

The no-damping R=800 averages at 800–1200 are .17997 and .12134. They agree within .00002 of the baseline. Under h=.125, dt=.025 the 3000–4000 averages are .00810 and .00565. Maximum relative deviation of total energy plus removed work is .000113 over the coarse long runs, .0000282 on refinement. The unseeded rev control stays within 2×10⁻⁹ over 1200. Under orig the total charge proxy already averages just 14.89 and 17.83 over t=100–200, while >83% of the initial energy remains inside radius 25. Charge loss and local energy loss are plainly distinct.

## Full cell

R=300, h=.25, dt=.05 with all 625 components and perturbation ε=10⁻⁶ in the charged amplitude times cosines of y and w, plus the T-odd counter cosine. Full orig yields mean E25 fractions .17996 and .12133 at 800–1200. This agrees with 25 despite temporary amplification of transverse differences. The volume-weighted w-neighbor difference in mass peaked at .00155, about 103 times its seed. This is time-dependent growth about a relaxing state. It does not establish an asymptotic eigenvalue. An R=150, absorber onset 110 comparison through t=200 reproduced the early core response. Halving ε halved peak transverse differences to four significant digits. Seeded rev controls through t=200 at R=150 retained .99670 and .99603 at 100–200. All calculations use physical spherical symmetry. The experiment does not address spatial fragmentation into separated objects.

## Replay

Run sh replay.sh with g++, numpy and scipy. Inputs from R445 binding-edge npz are included. initial.py continues these to ω=.33. initial.txt lists starting solutions. evolve.cpp is compiled for each sector and mesh. Output columns are t, three sphere energies, total energy, cumulative damping work, charge proxy, y and w difference norms and T difference norm. score.py regenerates score.log. Its rows give right endpoint, fractions E25, E50, E100, work relative to initial total, mean charge and peak transverse norms. The first reduced build failed due to a hardcoded 625-cell index. This was corrected and the reduced series rerun. Full and reduced sector energy agreement above provides an additional normalization check.
