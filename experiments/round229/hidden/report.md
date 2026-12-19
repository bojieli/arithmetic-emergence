# A counterexample to local inference with an unknown connection

Take X and Y of period twelve and W of period ten. The ten-component counter uses Y adding 2x. The unit loop visits the five even slots or the five odd slots. In world A crossing the W boundary preserves every slot. In B it advances the odd slots by two, with the inverse on the reverse crossing. Other steps and interactions are identical. This is a change to the allowed connection family, which R227 deliberately restricted.

## The graphs are distinct

Unit paths of length ten with zero net W winding have the same endpoint because W commutes with the horizontal moves. To wind at that length takes ten consecutive positive or ten consecutive negative axial steps. Each returns in A. Both fail in B for the 7,200 odd starting states. Thus the traces of the tenth powers of the two unit adjacency matrices differ by 14,400. Direct counts verify 668,766 returns per start except on odd B, where the count is 668,764. The two unit graphs each have two components. Their fields interact through the counter average.

## Why even an adaptive experiment can fail

Assume the odd displacements and momenta start equal to one another within each spatial site. A zero background suffices. At every update odd neighbors remain equal over their five slots. The boundary permutation can only exchange identical values. The mean, smoothing, bond forces, saturation and momentum update preserve this property. Even slots receive identical inputs across both models. By induction every displacement and momentum agrees between A and B. Any intervention selected from the shared history that preserves equality on the odd slots leaves the proof intact.

Three 120-tick comparisons, including distributed time-dependent interventions, gave exactly equal full histories. The initial impulse on one even slot still drove the passive slots up to 4.73×10⁻⁶ in absolute displacement. Interaction with a sector does not ensure sensitivity to its internal connections.

## How to break the ambiguity

Launch amplitude h in a single odd slot at the same position. The linearized normalized difference at that slot after two steps is (.04 J)²/g₂. Two directed fifth-link paths can wrap with the initial half kick. The nonlinear finite-amplitude returns agree within 2×10⁻⁷ relative for both signs of .05, .5 and 1.

An even detector at the launch site also distinguishes the graphs when γ=.032. This is a follow-up prediction for the leading coefficient. The first step puts normalized amplitude u=.02J/r on each signed fifth link and v=.02k/r on each signed unit link, where r=g₁=g₂. At the opposite axial position the fifth contributions coincide in A and occupy distinct slots in B. The difference of the sums of squares is 2u². In a bond to either adjacent-to-origin axial position one subtracts 2uv for the cross term. These two fourth-step bonds have weight .2k. The projected second update therefore gives

    Δu_even / h² → (.04 r γ k/10) ×
        [(2J/C)(6u²−.4uv) + (2k/C) .2(u²−uv)].

Here C=12(k+J). The predicted coefficient is 2.4140453×10⁻¹⁰. Both signs at .05 agree within .00011%. At zero coupling even readings coincide to numerical precision. This intervention requires access to an odd slot. A detector limited to the original preparation does not have it.

Run sh replay.sh for the full simulation and scoring.
