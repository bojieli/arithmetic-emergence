# R1101 | A commuting four-neighbor memory in the smooth field

**The positive Z₂₅ × Z₅ graph supports a localized rotating bit in the three-dimensional smooth field at the speed from [R1099](../../round1099/commute/report.md).** The 125-component experiment read both polarities correctly at all 101 late samples. Median energy within radius 100 was .818 of initial energy. The corresponding free wave had no reads above the fixed floor. The equations already assume smooth transport. The experiment leaves open convergence and long-time memory on the finite-spacing arithmetic walk.

## What is matched

Let g=(x,y) with x modulo 25 and y modulo 5. The graph has exactly four unit edges from each vertex, with steps ±(1,0), ±(0,1). Use K=(Δₓ+Δᵧ)/8 where each Δ is twice the identity minus the two translations. In physical space take

    X_tt = c² ∇² X − X K(X²)/2,     c = .712768189823743.

All field products are pointwise and the exterior vacuum is one. In radial coordinate r=physical distance/c the wave term is X_rr+2X_r/r. This uses the common smooth coefficient permitted by R1099. We neither simulate the microscopic assignment nor test a finite-h speed here. In physical units the nominal width 70, readout radius 10 and aperture radius 100 become 49.894, 7.128 and 71.277. The internal interaction has only positive graph weights. Its spectrum differs from native, unlike the signed [R1098](../../round1098/memory/report.md) controls.

No regular Heisenberg group acts by permutations of this graph. An order-five automorphism fixing a vertex must fix all four neighbors. Propagation along paths makes it the identity. The stabilizer therefore has order prime to five, and translations are a Sylow 5-subgroup. All regular subgroups are conjugate to these Abelian translations. This concerns the graph as a whole. The simplest launch only needs an order-five character, also available in noncommuting groups.

For the character Y=exp(2πiy/5) the squared mass is (2−2cos(2π/5))/8. Its frequency m=.41562693777745 matches the [R1091](../../round1091/memory/report.md) rotating carrier, despite a different lowest gap on the full graph. The positive and negative writes have

    X−1 = A exp(−r²/(2W²)) [Re Y + n₁],
    X_t = m A exp(−r²/(2W²)) [b Im Y + n₂],

with b=±1, A=.009208151015845567, W=70. Both signs use the same independent normal perturbations of standard deviation .001 on each of 125 labels, with the same radial envelope. We used one draw, seed 1101. The zero-noise family depends only on y and therefore evolves exactly in a closed five-component subspace. We also tested independent y perturbations repeated over x, a narrower W50, and Y replaced by the equal normalized mixture of characters (0,1) and (5,0). The latter also has mass m and excites both generator directions, but factors through x modulo five. A [separate follow-up](../faithful/report.md) uses a faithful pair.

At r=10 obtain q,p for each x as the normalized y Fourier coefficients of X−1 and X_t with phase exp(−2πiy/5). Set J=−4 meanₓ Im(conjugate(q)p)/m, the same normalization as the native central-frequency-two readout. J₀=A² exp(−1/49)=.00008307717 is the reference. A correct read requires bJ>.1J₀. Require at least 96 of 101 correct, no opposite reads above threshold, plus median energy inside radius 100 above half of launch energy for each sign. Times are 30,000 through 40,000 every 100. The mixture starts at half the stated signal because the y detector ignores the second carrier. The output is a calibrated finite-margin bit. No time fit, inference of geometry or spatial integration enters the sign decoder. The localization condition additionally uses the prescribed radial measure.

## Results

All nonlinear rows below pass all 101 reads of each sign, even at .5J₀. Both free controls have 101 erasures per sign at the main floor. Without a floor the free signs would also pass. Numbers are late medians for each sign, with equal results combined.

| Launch | bJ/J₀ | E100 / initial E |
|---|---:|---:|
| Full 125 perturbed | 14.508, 14.616 | .81830, .81783 |
| Full 125 mixture perturbed | 7.681, 7.628 | .81429, .81439 |
| Repeated perturbation | 14.574, 14.676 | .81835, .81745 |
| Exact five-component | 14.702 | .81819 |
| Exact W50 | .925 | .88748 |
| Linear W70 | .001992 | .001868 |
| Exact W70 refined | 14.491 | .81736 |
| Linear W70 refined | .00020024 | .000428 |
| R1098 native W70 | 16.826, 16.750 | .80768, .80766 |

The native comparison uses the same peak, gap, width, local read margin, domain and times. Internal orientation, Fourier coordinates and perturbation draws differ. The present decoder requires knowledge of a cyclic direction. Equal read decisions do not imply identical clocks or identical responses to arbitrary inputs.

## Numerical checks

The [CPU implementation](bit.cpp) uses cell-centered spherical fluxes, centered leapfrog, a reflecting outer face and cubic velocity damping outside half the domain as R1091. Default h=1, dt=.1 and outer radius 1600. Halving h alone, halving dt alone and doubling radius alone give .81809, .81830 and .81754 in the ideal W70 energy test. Combining all three gives .81736. A short full-125 run of the ideal state matches the reduced launch through t=1000 to 4×10⁻¹² in normalized current. These checks refine the ideal invariant solution. The noisy full trajectories were tested at the main spacing only.

Independent [free radial Fourier integration](check.py) predicts late median .00020005. The maximum normalized absolute discrepancy over the full run falls from .00618 to .0000184 upon joint refinement. The ideal continuum initial energy from spatial integration is 13.999963 in speed-one normalization, versus 14.000438 on the main mesh. The physical total carries an additional factor c³, which cancels in fractions. Numerical results (`check.log`).

[Protocol](protocol.md) and input hashes (`freeze.sha256`) were frozen before scoring. Run `sh replay.sh` to rescore, `sh replay.sh full` for the CPU experiment, and run check.py in the same environment for the independent checks. Scores (`scores.csv`) include individual signs, floors and neutral means. The saved time series have columns t, J, normalized local amplitude squared, mean deviation, total energy and inner energy. These are deterministic spherical launches and no statement about generic perturbations or unbounded storage time follows.
