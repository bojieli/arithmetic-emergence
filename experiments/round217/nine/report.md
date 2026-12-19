# Equal fields do not imply equal arithmetic

Take nine counter labels z=3u+v with 0≤u,v<3. Addition modulo nine allows a carry. Componentwise addition of (u,v) modulo three has no carry. In the first group 1 has order nine. In the second every element has order dividing three. The groups cannot be isomorphic.

## What the original rule can distinguish

Choose the Y step to add 3x modulo nine in the first model, or (x,0) in the second. As permutations on these nine slots the two moves are identical. X and W are unchanged. Averaging over the counter uses the same slots. All site calculations, forces and periodic factors consequently agree. The two proposals make the same predictions for arbitrary initial conditions and any external interventions specified in terms of field amplitudes on those slots. This is an ambiguity in assigning unused addition operations to the same dynamics. It is distinct from R205’s different graphs which agree only on particular launches.

The numerical check compares all directed unit, fourth and fifth neighbors at 29,160 states and evolves displacement and momentum for 60 ticks from a pseudorandom initial state. All neighbor and state comparisons match. The proof establishes the all-time statement in the regime of the update. The experiment checks the implementation.

## Which additional operation would be informative?

Add an operation on crossing the W seam. Increase z by one in the first model and v by one in the second. After three crossings the first advances u and the second returns exactly. This changes the rule. The original data cannot choose this extension.

Place and read a single impulse at (7,8,4,0). In the derivative at zero amplitude a power of the graph Laplacian can contribute a different local return only if a path closes in one graph but fails in the other. A W winding not divisible by three changes v. A nonzero multiple of three needs 30 axial steps. At six updates exactly two paths of six signed fifth links can accomplish this. Both close only in the split group. The factor of two cancels the first half kick. The periodic ratios telescope to g₀/g₆=1/r, giving

    Δu₆ / amplitude = (.04 J)⁶/r = 1.2535720622 × 10⁻⁸.

The two zero-coupling tests agree within 4×10⁻⁹ relative. At coupling .032 the largest observed relative correction is .0247%. This calculation only predicts the derivative at zero amplitude.

## Earlier nonlinear return

At three ticks the field can reach both +15 and −15 by successive fifth links. Their relative counter labels differ between models. At the next update the squared bond differences can register interference there. The mean filter connects that region five sites away to the origin. At earlier updates even the two combined paths and one fourth link span at most 24 axial steps. A common counter shift cannot change a squared sum over counter values.

To leading order in amplitude A the difference is γA² times a coefficient. Compute the two free fields f₃ for unit launch. Since their counter averages agree, the difference of their averaged bond powers is unchanged by removing or smoothing that average. Only the quadratic scalar source distinguishes the cases at this order. Write L for the Laplacian with weights k,J and P for the counter average. At site i form

    Dᵢ(f) = k/2 Σⱼ wᵢⱼ P[(fᵢ−fⱼ)²],    w₁=.8, w₄=.2.
    Δu₄/(γA²) → .04 [(I−L/C)(D(split)−D(cyclic))] at the origin.

The 55-digit sparse calculation gives 4.54820530925×10⁻¹⁴. Ordinary long double on the test machine missed by up to 22.1%. With double-double field arithmetic eight fresh runs at A=±.25,±.50 and γ=.016,.064 agree within .00984%. The first three differences were zero at this precision. Fixed coefficients still use double values. This is a convergence check, without certified error intervals. The fourth-tick signal for A=1, γ=.032 is only about 1.46×10⁻¹⁵. A practical detector might first respond at tick six or later.

Run sh replay.sh to rebuild both tests. The follow-up was designed after the initial observation.
