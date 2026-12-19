# Recovering internal arithmetic on a running clock

A controlled probe at one physical grid point recovered the 125-label graph from a moving packet at time 30. It used 16 repeatable interventions with independently set field offsets and persistent, randomly permuted channel identities. The observer knows the force formula, the grid spacing and the promise of four equal-weight neighbors. This is a stronger measurement apparatus than the original vacuum experiment. It neither extracts arithmetic from a passive clock reading nor preserves the clock in each trial.

## Removing the unknown background

Use the [completed square](../../round1183/response/report.md) with M=DᵀD equal to the graph Laplacian divided by eight. Offset the field at one physical site by t b. Hold all velocities, neighboring positions and edge variables at their pre-intervention values. The instantaneous acceleration at that site is a polynomial of degree at most three in t. Its cubic coefficient from the site potential is −b M(b²)/2. On an incident spatial bond the offset contributes ±tb/h to strain. The quartic part of the completed square contributes −b M(b²)/(2h⁴) to the cubic acceleration at the probe site, independent of the orientation of that bond. With two spatial neighbors this gives

    C₃ = −(1+2/h⁴) b M(b²)/2.

Products outside M are componentwise. For the [initial control](protocol.md) offset every physical site identically, so the spatial factor becomes one. In the [local test](local.md) the additional factor is known. At offsets t=−2a,−a,a,2a the weights (−1,2,−2,1)/(12a³) recover C₃ exactly. No background subtraction or time-independent linearization is required.

## Four coded vectors

Give the scrambled channels arbitrary distinct IDs i from 1 to 125. For k=1,2,3,4 let pᵢ be the least nonnegative residue of iᵏ modulo 127 and bᵢ=√(1+pᵢ/127). Write F for the spatial factor. With the assumed four-neighbor law,

    16·127 C₃ᵢ/(F bᵢ) + 4pᵢ = Σ over neighbors j of pⱼ.

Round to the nearest integer and reduce modulo 127. The four power sums give the four elementary symmetric coefficients by Newton's identities because 1 through 4 are invertible in this field. The roots of the resulting monic polynomial recover the neighbor IDs. Check four distinct roots per row, symmetry and absence of self-loops. This recovers all 250 undirected edges. From that graph the first positive spectral projector is computable. The [existing identification theorem](../../manuscripts/01-arithmetic.md) applies with its regularity and rank assumptions. The observer supplies the arithmetic of the coding procedure. It is the hidden group of interactions being identified.

If each acceleration has absolute error at most ε the power-sum error is at most 1016 ε/(F a³), using bᵢ≥1. An error strictly below 1/2 guarantees exact rounding. This bound is conservative. For a=.125 and F=1 the guarantee requires ε below 9.61 × 10⁻⁷. The simulated global control (`scores.log`) passed 100 random permutations at 10⁻⁶ and none at 3 × 10⁻⁶. The dense Abelian isospectral control failed the adjacency checks. Its failure alone is not evidence distinguishing arbitrary nonsparse models.

## Forward measurements after the clock has evolved

The [active test](active.md) evolves the first harmonic at rest or with the rigid carrier of [R1202](../../round1202/edgeclock/protocol.md), using B=.95 and Ωh=.8. At t=30 lift the fields and bonds to all labels. The detector is at the closest node to the nominal center. Set h=.5 and a=.125. Each trial uses five position samples from 0 through .04 relative to intervention, with weights (35,−104,114,−56,11)/(12 Δt²) and Δt=.01. This estimates acceleration using only future data. The 81-site patch around the detector is wider than the domain of dependence of the 16 four-stage numerical steps. It is a short-time approximation, not a rigorous temporal truncation certificate.

In each arm (`active.log`) all 20 noise draws at absolute position error 10⁻¹⁰ or less recovered every edge. At 10⁻⁹ none passed the forward test. Halving the step used to evolve the prior clock history preserved these decisions. The pre-probe center amplitudes were .00879 and .00881. The interventions can exceed the clock amplitude many times over. The four settings share the same random seed, so there are 20 noise patterns, not 80 independent patterns. Separate launch checks (`local.log`) compare one and four integration steps per observation interval, three spatial spacings and smaller offsets. At very short sampling intervals, differencing amplifies position errors.

Run sh replay.sh to reproduce the [decoder](probe.py), [local dynamics](local.py) and [evolved-state experiments](active.py).
