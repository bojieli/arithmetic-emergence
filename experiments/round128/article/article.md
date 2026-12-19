---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** One field can register multiplication and support waves with a common limiting speed, yet our calculation predicts that motion changes their binding phase in a way that violates universal time dilation.

## 1. What would count as an explanation?

The [physics paper that prompted this investigation](https://zenodo.org/records/24616012) asks what follows if light can circulate indefinitely. In [the closed space studied by Luminet and colleagues](https://arxiv.org/abs/astro-ph/0310253), opposite faces of a dodecahedron are identified after a rotation. A ray crossing a face continues through its partner. A returning light signal can therefore reveal a property of the surrounding space without reflecting from a mirror.

There are three separate claims here. A field can propagate in a given geometry. Measurements of that field may reveal the geometry. The field may also determine which geometry exists. A returning signal alone establishes no such origin for space.

A related question in the discussion around Levent Alpoge concerned whether familiar integer operations might follow from a deeper structure. We can ask a precise version without assuming any particular result about absolute shtukas.

**Our hypothesis** is that arithmetic and physical measurements can both arise from the composition of the same transformations. A strong test should let us predict something about wave motion from a fact about multiplication. It should also tell us what an observer inside the system can measure.

We constructed a mathematical world to test this. Its field has one real amplitude per state. Light motivates the question. The simulated field lacks the transverse polarizations of electromagnetic radiation, and we have no derivation of Maxwell’s equations from its update.

The experiments below separate exact mathematical results, numerical observations and approximations. We changed the dynamics when a prediction failed. Each change matters for interpreting the evidence.

## 2. Where do addition and multiplication enter?

A state has three positions x, y and w, and an internal counter z. Every coordinate wraps around. First give the counter five possible values, 0 through 4.

A move X increases x by one. A move W increases w by one. A move Y increases y and adds the current x to the counter.

    Y(x,y,w,z) = (x, y+1, w, z+x mod 5)

Apply a reversible move T a times, then b times. The two sequences compose by addition. Negative counts mean applying the inverse.

    T^a T^b = T^(a+b)

For multiplication, go a steps along X, b along Y, then undo X and undo Y. Each forward Y adds x+a and each reverse Y subtracts x. The visible position returns to its start. The counter changes by

    Δz = b(x+a) − bx = ab mod 5.

![](art/rectangle.svg)

This is a finite version of the integer Heisenberg group with an extra commuting direction. One can define the same moves on unbounded integers. Our five-state counter preserves a remainder. It cannot distinguish seven from two.

The crucial assumption is the x in the definition of Y. Ordinary independent translations would give zero around every rectangle. The experiment now has a precise question. Does the same dependence on x constrain which waves can move through this space?

## 3. What multiplication predicts about waves

Let the counter have m values. A counter harmonic r is a wave that advances r/m of a cycle for every counter increment. Let a long step consist of s ordinary steps. Suppose differences across long links cost much more energy than differences across short ones.

For a wave to have zero energy on long links it must agree at their endpoints. A square with sides s adds s² to the counter. After going around it, a nonzero wave must return with its original phase. Hence

    exp(2πi r s²/m) = 1, or equivalently m divides r s².

An ordinary step followed by a long step also makes a rectangle when we undo them. This time the counter shift is s. For the ordinary step to preserve the wave’s agreement across long links, we need a stricter condition.

    m divides r s.

![](art/selection.svg)

For m = 25 and s = 5 every harmonic can have low frequency. Only harmonics 0, 5, 10, 15 and 20 preserve coherent short steps in the x and y directions. The other waves can still propagate through long links. The five coherent phases retain products modulo five.

These statements assume compatible periodic boundaries. We checked the general rule, including different twists, over 44,226 parameter choices. In a separate check of 59,132 finite spaces, the way the edges joined changed whether a slow component existed in 3,500 cases. A test of a small loop cannot replace a check of the whole space.

**What follows from the algebra?** The allowed phases. The cost of changing a wave across a link is an extra physical assumption. That cost is what converts a restriction on phase into a restriction on energy.

## 4. Can an observer infer space, time and arithmetic?

Give an observer a detector that records the return of a disturbance. Each local update limits which earlier events could affect a later event. Following the earliest possible arrivals gives a causal order. With one link per tick, the earliest reachable tick measures graph distance if a detectable signal travels along a shortest path. Longer links, cancellations and finite sensitivity change the operational distance.

Count the states V(r) within distance r. If doubling r multiplies this count by eight, the growth is three-dimensional at that scale.

    d(r) = log₂[V(2r)/V(r)]

![](art/returnaxes.svg)

In an earlier wave experiment with a known point source, inferred dimensions were within 0.006 of two, three or four in all 15 primary tests. A specially chosen broad source and detector in two dimensions then reproduced all 1,129 samples of a three-dimensional return within 6 × 10⁻¹⁵. An additional measurement direction distinguished those cases.

**Can a detector infer the arithmetic rule?** In a separate test we removed all coordinate, counter and direction labels from the graph of possible transitions between slow components. An algorithm given the graph family used neighbor counts, closed paths and the number of connected states to recover how many coherent product phases were possible in all 80 tested graphs. A detector restricted to signals with no variation across the counter cannot recover the twist, even with a complete time record.

The measurement duration mattered. For one pair of candidate graphs at scale ε = 1/128, the first 40 ticks with the same scaled impulse required at least 164 bits of absolute precision to guarantee separation. A single reading at tick 5,120 sufficed with 19 bits. This was a comparison between two known candidates. It does not establish that one detector can reconstruct an unknown world.

We supplied the update order and connectivity. Inferring them from returns is a different achievement from explaining why they exist.

## 5. What physical law did we give the field?

The moves specify possible interactions. To predict rates we must choose their strengths. Let L sum the differences between a site and its neighbors, with the following weights for one and five steps. A site spacing and a tick both equal 0.2ε in observer units.

    K = 0.208909 ε²         J = 1.208909 − K

Shrinking ε changes the relative strengths. Enlarging a box at fixed ε only moves its boundaries. These are independent tests.

We prepared a background that alternates sign across links. At one site its eight successive values are A, B, −B, −A, −A, −B, B, A with A ≈ 84.79 and B ≈ 35.21. We use the tangent of a logarithmic force within one unit of each value. For the deviation u from this state, the equation is

    (u_next − 2u + u_previous) / 0.04
    = a u − Lu − ∂ΔV/∂u,     a = 0.2 ln|background| − 0.8.

Here 0.04 is the squared microscopic tick before conversion to observer units. Leaving the unit neighborhood ends the regime under test.

Average over the counter using P. Smooth that average to get S. Let v retain the part varying with z and the smoothed mean. For a link between i and j, its weight cᵢⱼ is K or J.

    S = (I − L/[12(K+J)])Pu        v = u − Pu + S
    Mᵢ = ½ Σⱼ cᵢⱼ (vᵢ − vⱼ)²
    ΔV = Σᵢ [U(Sᵢ) − 0.001 Sᵢ Mᵢ / √(ε²+Sᵢ²)]

This choice connects two effects. Changing S changes how waves propagate. The wave differences measured by M also generate a force on S. Both effects follow by differentiating the same energy.

We compared three options for the restoring energy U. With U = 0 the spatial average can accumulate indefinitely. The other options, S⁴/4 and S⁶/6, resist large deviations. The next experiments ask which predictions survive these changes.

## 6. Can two independent inputs change a clock?

For the first joint test choose U = S⁴/4. Repeat a five-site pattern in each coordinate. Long links then see no difference in the deviation. A clock and both inputs occupy a single field evolving freely after launch.

Let δ = 2π/5. Sender A writes a cosine along the counter in column a on row zero. Sender B writes another cosine on row b. The two rows overlap when b = 0.

    A writes 0.1ε cos(δz) at x=a, y=0.
    B writes 0.1ε cos[δ(z+w)] across y=b.

The clock is a rotating wave with twice the counter frequency. When we average the squared differences over z, the cross terms between these two frequencies cancel. The inputs can change the clock through the shared mean field S.

**Why should the clock know the product?** Shifting column zero to a while adding ay to z preserves all links. On row b this adds ab to the argument of B in units of δ. Shifting w by −ab cancels it. The clock is prepared so that this combined transformation preserves its initial state. Its later phase profile along w must therefore shift by the product.

The clock’s average phase cannot reveal that shift. Measure instead how much the phase at each of five w positions differs from its average. Call these differences f(w). The first wave component is

    Z = (2/5) Σ f(w) exp(−iδw).

A shift by one site changes its phase by one fifth of a turn. We double the phase to remove a possible sign, divide by δ, round to the nearest integer and multiply by three modulo five. Three undoes the doubling. Whether rotation introduces further errors is an experimental question.

Symmetry permits Z = 0. If the product is invisible, no phase formula can recover it. We therefore set detection thresholds before scoring the clock.

## 7. What did the clock actually measure?

We tested 100 ordinary products across four scales, 25 with the twist reversed and 25 with it removed. Reversal predicts the negative of the product. Removal predicts zero. The detector used the same rule throughout.

![](art/clock.svg)

At time 0.8 the counter average already carried all 150 answers. The clock phase had no readable answers at the chosen threshold. At time 3.2 the clock phase gave all 150. The weakest successful modulation was about 1.9 × 10⁻¹² radians. Requiring 10⁻¹⁰ radians left 30 readable answers.

An independent calculation evolved the two counter frequencies and the mean separately while keeping their mutual interaction. It reproduced the decisions. Replacing S⁴/4 with S⁶/6 changed none of them. The predicted difference between the two laws was too small for these phase measurements to resolve.

**Could the inputs themselves contain the answer?** In a different launch, a flat graph reproduced an apparent product when the second sender imposed a phase proportional to its input times the column. Here B is identical in every column. A separate experiment with disjoint writes on different rows recovered 200 of 200 products from the mean field, using a different detector.

The clock requires a specified wave shape, a phase reference, synchronous sampling and averaging across many sites. This is a computation under controlled preparation. The measurements give no evidence that the number itself adds gravitational mass.

## 8. Does one speed imply one time?

If a wave has rest frequency Ω₀, momentum p and limiting speed c, relativistic motion predicts

    Ω² = Ω₀² + c²|p|²
    moving rate / rest rate = (Ω − p·v)/Ω₀ = √(1 − |v|²/c²).

The rate follows by tracking phase along the packet at velocity v = ∂Ω/∂p. A test of moving clocks therefore probes the shape of the whole frequency curve.

![](art/speeds.svg)

We launched weak packets in three counter harmonics along three axes and a diagonal. At each refinement the momentum magnitude grew as 1/√ε, while the wavelength covered more sites. At ε = 1/64 the measured speeds ranged from 99.28% to 99.80% of c. In a separate axial test near 0.68c, two clocks ran at 0.73262 of their rest rates against 0.73338 predicted.

**Two clocks can still disagree.** On the five-state graph we found two stationary waves with exactly the same vacuum frequency. One is constant across the counter. The other oscillates twice around it. We maintained a weak mean field with scaled amplitude S/ε near 0.01 and compared their rates under U = S⁴/4.

At ε = 1 the first clock sped up by about 490 parts per million. The second slowed by ten. Refinement preserved the split. The reason is visible in the equation. The restoring force changes the squared frequency of the mean oscillation by a term proportional to U″(S) = 3S². The other wave has zero counter mean and avoids that term.

With S⁶/6 the split disappears in the limit when the background amplitude shrinks as ε. It persists when that amplitude shrinks as √ε. Both fields approach zero. Agreement on a limiting speed alone cannot establish a universal rate of time.

## 9. Does the source behave like gravitational mass?

A gravitational explanation must connect at least three observations. Energy generates a field. That field changes clock rates. The same field predicts how freely moving objects accelerate.

**Energy.** In the weak, smooth wave limit the direct source divided by time-averaged quadratic wave energy approached 0.00100000618 in our normalization. The calculation covered both resting and moving waves and propagating oscillations of the mean. The coefficient depends on the chosen coupling.

The counterexample is simple. A uniform oscillation of S can store energy in its motion and restoring potential while every spatial difference vanishes. Then M is zero. The direct source in section 5 omits that energy. The simulation also supplies a tick. We have yet to derive a unique, conserved physical energy that generates the entire discrete evolution.

**Motion.** In a separate test we added a weak quadratic restoring force chosen using the box size. We calculated the response of three-dimensional packets to a prescribed static source. A packet moving toward the source gained momentum toward it while falling behind its free trajectory.

Why the lag? A spatially uniform field can change the propagation rate everywhere, even when its gradient is zero. Removing only the uniform component eliminated 92% of the phase shift and over 98% of the lag in the reference case. It left the momentum transfer unchanged.

    clock phase depends on the field along the path
    momentum transfer depends on its spatial gradient

This is a weak-field response calculation with an externally maintained source. For a stronger test, one freely evolving localized wave must create the field, two distinct clocks must respond, and the source must recoil consistently. A measured delay alone cannot establish attraction.

## 10. Could stable matter explain three dimensions?

A particle needs to remain localized. A freely spreading packet moving near c does not meet that condition. In the finite unregulated model we found a further problem. At exact tuning, any nonzero excitation varying across the counter eventually leaves the range where the force was defined. A compact launch did so after 13,817 ticks. Doubling one length delayed exit to 19,913 ticks.

To study binding at much larger scales, we used an approximation. Let ψ represent a slowly varying wave, ρ = |ψ|² its intensity and Φ the field it creates. With coefficients absorbed into the units, the energy in d dimensions is

    E = ∫ [|∇ψ|² + ½|∇Φ|² + U(Φ) − Φρ] dᵈx
    M = ∫ ρ dᵈx.

Here M means total wave action. We hold it fixed when changing width. A negative minimum means the localized configuration has less energy than a completely dispersed one. The approximation neglects the time required for the field to propagate.

**Why three dimensions first seemed special.** With U = 0 and a long-range field, the exterior field energy is finite only for d greater than two. At width R, positive constants A and B give

    E(R) = A/R² − B/R^(d−2).

A restoring minimum requires d below four. Together the conditions leave three.

**What changed the conclusion?** We allowed the same local restoring energies used in the clock tests. With U = Φ⁴/4 we found negative-energy bound profiles in four dimensions at four tested actions. The far field retained nonzero flux. A separate calculation establishes constrained minima above a threshold in dimensions four and five. With U = Φ⁶/6, that range extends through nine.

This overturns the argument that finite field energy and binding at some action explain why we see three dimensions. It concerns a continuum approximation. We have yet to exhibit a stable three-dimensional particle in the microscopic rule.

## 11. What if arbitrarily weak waves must bind?

There is a more restrictive test. Require binding at every sufficiently small positive action and a nonzero field flux at arbitrarily large distance. Flux measures how much of a source remains visible through an enclosing surface. In three dimensions constant flux gives a force proportional to 1/r².

![](art/flux.svg)

The fourth-power energy drains flux slowly enough that a finite box can hide the effect. The sixth-power energy permits a nonzero limiting flux. With that choice, a three-dimensional trial of width R gives

    E(R) = A M/R² − B M²/R + C M⁶/R³

for positive constants A, B and C and a suitable field amplitude. At every M greater than zero the negative term dominates for sufficiently large R. In four and higher dimensions the reduced problem has a minimum action for binding or fails to have a finite minimum. In one and two dimensions a nonzero limiting flux costs infinite exterior energy.

We solved the coupled radial equations in three dimensions while reducing the action by a factor of 16. The weak profile grew approximately inversely with action. Its binding energy fell approximately as the cube of the action. The weak solutions can require much larger boxes and longer runs than a concentrated initial packet.

**Under those two requirements the sixth-power model selects three dimensions.** The requirement of binding at arbitrarily small action is additional. If an elementary particle has a minimum allowed action, this argument cannot explain the dimension of space.

## 12. Does a bound wave survive a disturbance?

A minimum of a static energy cannot tell us how much of a disturbed wave escapes. We restored the time dependence of the field in the three-dimensional approximation and evolved two of the predicted profiles.

In scaled units the wave ψ and its field Φ obey

    i ∂ψ/∂t = −∇²ψ − Φψ
    (1/c²) ∂²Φ/∂t² = ∇²Φ − N⁶ Φ⁵ + |ψ|².

Here ∇² measures spatial variation through second derivatives. We scaled the radius and amplitude using the initial wave action, so the parameter N measures that action in fixed units. The field travels at speed c. We used spherical symmetry to make the calculation practical.

![](art/retention.svg)

We expanded each wave by 10% without changing its total action. At time 160 the coupled waves retained at least 99.67% of their action inside radius 25. Without the coupling, the same expanded profiles retained between 16.4% and 16.8%. The coupled waves kept at least 99.4% inside through roughly 49 phase cycles. A stronger outward disturbance produced a spreading tail around a persistent center.

**Could the earlier boxes have tested these waves?** At ε = 1 the larger estimated root-mean-square radius is about 8,200 sites. Accumulating one radian of phase due to binding would take about 1.8 million ticks. A ten-site box cannot represent that profile. The estimates come from matching the slow equations to the microscopic coefficients. Direct evolution of the original discrete field at that size remains unverified.

## 13. Does a moving bound clock slow down correctly?

A wave that binds to its own field has a slightly different frequency from a free wave. If motion slows every clock by the same factor, it must slow the **difference** between those frequencies by that factor too.

We calculated the phase accumulated along a moving trajectory. Define Γ = 1/√(1−v²/c²). The free wave’s rate falls by 1/Γ. In the model of section 5, the field changes the whole squared frequency by a common fraction at fixed momentum. The absolute coupling of a moving wave to that field therefore grows by Γ.

For weak binding, the field travels with the source. After stretching the coordinate along the motion by Γ, the energy cost of wave gradients and of the field gradients both carry a factor 1/Γ. Relative to these costs, the interaction is stronger by Γ². Minimizing the resulting energy contracts the transverse size by Γ⁴ in the dilute limit. The binding contribution to the phase rate grows by Γ⁷.

![](art/binding.svg)

At 0.68c the binding correction was 8.78 times its rest magnitude. Universal time dilation predicts 0.733. The correction is small and negative. The total clock still slows down. The two contributions follow different laws.

This is a prediction from a moving-wave approximation. We have yet to track the full microscopic object through that motion. Changing the interaction to affect only rest mass restores the expected binding rate in this calculation, but then a massless wave loses this leading coupling. That creates a new problem for any theory of how light gravitates.

## 14. Does the universe compute?

The strongest finding is a precise link between arithmetic and physical behavior. The same multiplication that changes a counter around a loop limits which low-frequency waves can carry a coherent signal. The same field can then register the result as a spatial variation in a clock’s phase.

The experiments also separate three questions that are easy to confuse.

**What does the algebra force?** Repeated moves give addition. The order of two different moves gives a product. The loop phases restrict the available waves. The algebra permits several energy laws and several numbers of extended directions.

**What can an observer measure?** Return times and wave patterns can reveal distance, dimension and arithmetic capacity under controlled conditions. Some measurements require averaging over space or extremely fine precision. Two equally fast clocks can still respond differently to a field.

**What determines the world itself?** Our construction supplies the connectivity, the order of updates and the nonlinear force. The most promising dimension argument needs an extra condition on weak binding. The gravity tests leave parts of the energy unaccounted for. The model has yet to derive these assumptions or reproduce all seven physical properties together.

The next experiment must put the claims at risk in the same system. Start from a predicted bound profile. Perturb it, measure any radiated energy and compare its motion with two different clocks in the field of a second object. Use the same coefficients to predict the arithmetic signal, phase shifts, momentum transfer and recoil. Repeat at larger sizes and longer times.

A successful result would establish a stronger mathematical model. Testing whether our own universe works this way would still require a prediction that distinguishes the model from existing physics and a measurement in nature.
