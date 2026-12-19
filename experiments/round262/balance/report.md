# Most of the angular change accumulates during transport

In the weak projected wave calculation, the detector receives an inward transverse stress equivalent to 2.346 microradians. About .739 enters the slab at W=−8. A further 1.608 comes from the direct neutral interaction between that plane and the receiving plane W=20. An independently evaluated volume integral involving the gradient of the generated field accounts for most of the additional momentum. In this approximation the effect cannot be explained solely by how the detector weights amplitudes.

## A balance law

Use the free pulse U and forced response fields V, Z and J of the R260 finite-beam calculation. Let u=U+γ²(V+Z+J) satisfy (∂ₜ²−c²Δ)u=γ²F. Multiplying by −∂ₓu/c² and integrating over X,Y gives a conservation equation for horizontal wave momentum,

    ∂ₜPₓ + ∂_W T_WX = −γ² ∫ F ∂ₓu dX dY / c²,

    Pₓ = −∫ ∂ₜu ∂ₓu dX dY / c²,
    T_WX = ∫ ∂_W u ∂ₓu dX dY.

protocol.md gives the exact discrete version used for this calculation. Compare the flux through each end of the slab, the change in stored momentum and the input from the forcing terms. Divide all contributions by the outgoing time-integrated normal stress. An inward transverse contribution is negative for this beam at X=16. The resulting ratio is a small-angle diagnostic. Each forcing term is evaluated directly during the numerical integration.

At mesh .2, from launch to 10 time units past the nominal arrival, the signed budget in microradians is

    outgoing = incoming + direct + feedback + saturation − stored change
    −2.345789 ≈ −.739379 −1.607887 −.000226 +.000080 +.001624.

Using only the detector's ±10 interval gives almost the same exit but a different budget. The wave is already inside the slab when that interval begins. The momentum present then contributes −1.84631. The direct force over this shorter period contributes −.50074. Dropping stored momentum would lose most of the signal.

## Distributed and boundary terms

To leading order in the pulse correction, the direct contribution separates into an energy-weighted background gradient, a derivative of the background Laplacian, and a boundary term. This follows from integrating ∇·(S∇U)+UΔS against ∂ₓU, with S the leading mean neutral background and the common factor given in protocol.md. The respective contributions for the longer interval are −1.56499, −.01697 and −.00649 microradians at mesh .2. Keeping the order-γ⁴ product of forcing and response gradients contributes another −.000119. Because the ordinary product rule is approximate on this grid, the difference from the directly integrated term is .01933 microradians, .824% of the outgoing angle. At meshes .5 and .25 the differences were .12094 and .03021. The separate exact calculation tests a discrete product rule.

The forced-wave balance itself closes to 2.26×10⁻¹³ relative or better on all three meshes and both intervals. The largest free-wave transverse ratio is 2.45×10⁻¹⁹. The independent detector integral agrees with the archived R260 weak-wave values within 5×10⁻²² in absolute angle. Both calculations use the same initial data and underlying solver. They test internal consistency and the physical origin of the simulated effect. The complete theory would also need the momentum of the emitter and the interacting fields. This experiment concerns a weak forced wave and the specific projected interaction.

Run sh replay.sh to recompute the checks with Python 3. To regenerate the fields, run sh run.sh .5 .25 .2 using the documented remote environment with g++ and OpenMP. The raw data are transverse sums at each time. The equations are reproduced by weak.cpp, moment.cpp and build.py.
