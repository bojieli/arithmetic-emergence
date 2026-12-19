---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** A moving wave in our simulation recorded all 25 products modulo five while keeping approximately relativistic time, but the record required precise measurements and the same model still fails a test of gravity.

## 1. What would count as an explanation?

The [physics paper that prompted this investigation](https://zenodo.org/records/24616012) asks what follows if light can circulate indefinitely. In [the closed space studied by Luminet and colleagues](https://arxiv.org/abs/astro-ph/0310253), opposite faces of a dodecahedron are identified after a rotation. A ray crossing a face continues through its partner. A returning light signal can therefore reveal a property of the surrounding space without reflecting from a mirror.

There are three separate claims here. A field can propagate in a given geometry. Measurements of that field may reveal the geometry. The field may also determine which geometry exists. A returning signal alone establishes no such origin for space.

A related question in the discussion around Levent Alpoge concerned whether familiar integer operations might follow from a deeper structure. We can ask a precise version without assuming any particular result about absolute shtukas.

**Our hypothesis** is that the same transformations determine integer operations and constrain physical laws. We can test it at three levels. Does the algebra predict which waves can exist? Can two waves from separate senders make a third wave record a product? Do the interactions that enable this computation also explain measured distances, clock rates and gravity?

We gave each state one real field amplitude. We specified which states are connected and how the amplitudes change in one tick. This lets us distinguish what the algebra requires from what a particular choice of dynamics contributes.

Throughout this article a simulated light signal means a wave whose frequency tends to zero with its momentum. The field has no electromagnetic polarization. Deriving Maxwell’s equations would be a further requirement for identifying it with physical light.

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

**What supplies the phase reference?** In a slow-wave calculation, changing a simply translates the pressure pattern for fixed b. A detector insensitive to translations therefore cannot recover the product. A second prepared wave supplies a reference. Comparing pressure harmonics then gave the right answer in all 1,500 views of 25 products. Those views reuse each trajectory at different origins. Rotating the reference independently changed the answers.

## 8. Does one speed imply one time?

If a wave has rest frequency Ω₀, momentum p and limiting speed c, relativistic motion predicts

    Ω² = Ω₀² + c²|p|²
    moving rate / rest rate = (Ω − p·v)/Ω₀ = √(1 − |v|²/c²).

The rate follows by tracking phase along the packet at velocity v = ∂Ω/∂p. A test of moving clocks therefore probes the shape of the whole frequency curve.

![](art/speeds.svg)

We launched weak packets in three counter harmonics along three axes and a diagonal. At ε = 1/64 their measured speeds ranged from 99.28% to 99.80% of c. Measuring time requires deciding which point of a spreading wave to follow.

**An apparent violation.** The center weighted by intensity moved faster than c in 13 of 240 intervals, even for freely propagating waves. Interference between opposite frequency components shifted the intensity. Removing the interference in a separate calculation explained all 13 jumps.

**Two clocks can still disagree.** On the five-state graph we found two stationary waves with exactly the same vacuum frequency. One is constant across the counter. The other oscillates twice around it. We maintained a weak mean field with scaled amplitude S/ε near 0.01 and compared their rates under U = S⁴/4.

At ε = 1 the first clock sped up by about 490 parts per million. The second slowed by ten. The mean oscillation feels a change in restoring force proportional to U″(S) = 3S². The other has zero counter mean and avoids it. With S⁶/6 the split disappears as ε shrinks if the background scales as ε, yet persists if it scales as √ε. A shared limiting speed leaves the clock question open.

## 9. What would it take for energy to gravitate?

A gravitational explanation must connect at least three observations. Energy generates a field. The field changes clock rates. The same field predicts how freely moving objects accelerate.

**Energy.** For smooth weak waves, the direct source divided by time-averaged quadratic wave energy approached 0.00100000618 in the units of section 5. The calculation covered resting and moving waves and propagating oscillations of the mean. The coefficient depends on the coupling we chose.

There is a counterexample. A spatially uniform oscillation can store energy in motion and in its restoring potential while every spatial difference vanishes. Then Mᵢ is zero. The direct source omits that energy.

**Motion.** In a separate test we used a weak quadratic restoring force whose strength depended on the box size. We calculated the response of three-dimensional packets to a prescribed static source. A packet moving toward the source gained momentum toward it while falling behind its free trajectory.

A uniform part of the field can change the propagation rate everywhere, even where its spatial gradient is zero. Removing that part eliminated 92% of the phase shift and over 98% of the lag in the reference case. It left the momentum transfer unchanged.

    phase change depends on the field along the path
    momentum transfer depends on its spatial gradient

A measured delay alone cannot establish attraction. The source also needs to respond to the moving waves. And a theory of gravity must explain what happens to waves traveling at the limiting speed.

The next two tests depend on whether the system can form matter in the first place. We need an object that can stay together and a clock whose rate depends on that binding.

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

A wave bound by its own field oscillates at a slightly different frequency from a free wave. If motion slows every clock by the same factor, it must slow the difference between these frequencies by that factor too.

At 0.68c the expected factor is 0.7332. The free waves agreed closely. In the moving-wave approximation, the small binding correction in our original law instead grew to about 8.77 times its rest magnitude at the finest scale shown. The correction is negative and small. The total clock still slowed.

**Why did the binding change so much?** The original energy Mᵢ counts spatial differences from both internal oscillation and ordinary motion. A faster wave couples more strongly to the field it produces. Define Γ = 1/√(1−v²/c²). In the dilute limit, this interaction makes the binding correction scale as Γ⁷. Universal time dilation requires 1/Γ.

We changed which differences generate the interaction, leaving the free propagation rule fixed. Let Mₛ denote the local sum of squared differences over steps of length s, including the factor ½. The new law uses a weighted combination that is sensitive mainly to the internal oscillation.

    Original    K M₁ + J M₅
    Revised     K (4M₁ + M₄) / 5

![](art/binding.svg)

At ε = 1/32 and 0.68c, the revised binding ratio agreed with the target within 0.01% across three tested directions, two wave types and two actions. These are calculations for weak traveling profiles. We have yet to track a microscopic bound object through that motion.

## 14. Can two separate senders make a clock record a product?

On a repeating five-site pattern the two interactions are indistinguishable. A fifth step returns to the start and a fourth step goes back one site. To test the revised law we gave each sender a separate pulse. One carries column a, the other row b. The clock occupies a third region between them. We verified that the three independently computed starting states add together on both initial time slices.

We measure the first spatial harmonic of clock **intensity** along w. Here R is the amplitude projected onto the clock pattern and ΔX is the site spacing. The factor 20 stays fixed when we double the box.

    C = (ΔX / 20) Σ |R(w)|² exp(−iδw)

At time 6.4 the mean field gave 25 correct products. The clock gave zero above 10⁻¹². The interaction acts twice. The two inputs first drive the mean, then the mean changes the clock. If the coupling is γ we expect the first signal to scale as γ and the second as γ².

Changing γ from 0.001 to 0.25 reproduced both complex predictions within 0.24%. All 25 clock readings now passed and all 11 omitted-input controls stayed silent. This changes the physical law. We next let the detector read at the first crossing of the threshold.

![](art/collision.svg)

At distance 9 only five of 25 answers registered. All had b = 0, so every readable product was zero. An observer who counts only successful detections would miss the failure. We next tested box size, observation time and the choice of origin.

## 15. What does an observer actually need to know?

**Could the box have caused the missed readings?** We can rule this out along the direction of travel in six tested cases. Each update can extend a disturbance by at most 14 sites. The mean is smoothed over five sites, the interaction reaches another four, and differentiating the energy introduces five more. A site spacing equals one tick in our units.

    furthest possible signal at time 14
    = 9 + 2.5 + 14 × 14 = 207.5

An interval of length 420 therefore contains the entire disturbance. We compared it with length 80 for a = 2, every b and one missing input. All 846 complex clock readings matched to the last stored digit. The transverse coordinates still repeat.

**Would more time help?** By time 18 three of the five rows were detectable. For the remaining rows, peak amplitude reached 85% of threshold. Combining the squared complex signals from 20 successive samples made all five readable. At distances 11, 13 and 15 that detector still missed two rows. Halving the grid spacing at 9 and 15 preserved the outcomes.

**Can a detector work without knowing its position?** The phase of the mean field alone is ambiguous. Moving the origin by one site changes the apparent product by one. But the incoming waves provide two reference phases. Measure the first counter harmonic, then separate its spatially uniform component A₀ from the component B₁ that turns once every five sites. If Z₁ is the matching spatial component of the mean field, use

    D = Z₁ A₀ conjugate(B₁) / |A₀ B₁|.

Shifting the spatial origin rotates Z₁ and B₁ equally. Shifting the counter origin rotates A₀ and B₁ equally. Both changes cancel. This identity holds for any field with nonzero reference signals. Whether the remaining phase gives the product depends on the dynamics.

With the original coupling 0.001 at distance 5, one snapshot of the field gave 75 correct readings across three preparations of the 25 pairs. All 33 missing-input cases stayed silent. This detector uses the **mean field**, bypassing the weaker clock intensity. A separate test restricted measurements to three overlapping windows. It gave 5,452 correct readings and no errors on new launches, but stayed silent at 88.6% of the tested active positions. The detector still uses all 125 internal values per site and a scheduled observation time.

## 16. Which part of a wave should count as a clock?

The arithmetic counter offers an alternative to intensity. Decompose the field into the average over the counter and two oscillations, one turning once around the counter and the other twice. Each oscillation has a complex amplitude A and a corresponding momentum P.

The interaction sums squared differences over the entire counter. Opposite frequencies pair together. Rotating A and P by the same phase changes none of these sums, and each oscillation can rotate independently. This symmetry gives a conserved quantity called charge. Here it has no assigned electrical meaning.

    ρ = −Im[conjugate(A) P]
    Q = Σ ρ                  X = Σ position × ρ / Q

In the update, adding a real multiple of P to A leaves ρ unchanged. When a link changes P, the charge lost at one end is gained at the other. A direct check found relative charge drift below 1.5 × 10⁻¹⁴. Local contributions can be negative, so conservation alone cannot guarantee a sensible trajectory.

**Test with two clocks.** We added the charges of two oscillations with equal weights. With the same launch as in section 8, every one of 2,880 measured segments across 12 runs stayed below c. Correcting the initial momentum of each frequency also removed the apparent violations in the intensity measurement.

Along the charge trajectory we computed the elapsed time predicted by relativity, using each measured displacement over a short interval Δt.

    τ = Σ Δt √[1 − (ΔX / cΔt)²]

We then asked when a copy at rest reached each observed phase. Ten of twelve preparations stayed within 1% of the predicted duration under both this calibration and a constant rest rate. The two failures used the strongest coupling and largest amplitude. Their discrepancies reached 1.93% even with the full rest history. Changing the initial momentum left almost the same discrepancy.

The next test uses the charge of the second oscillation alone. This leaves the first oscillation available to carry the inputs.

## 17. Can the moving clock and the computation work together?

We returned to the weak coupling 0.001. The narrow clock gave an unexpected result. At time 6.4 the detector centered on its charge read all 25 products. A detector at the brightest point read none. Only 14% of the charge remained within four units of its center.

We widened the clock and made its outer parts move toward its center. Each sender started 30 units from the meeting point. We used the predicted travel time T = 30/c to choose an initial phase. If Y measures position from the initial clock center, the phase was

    φ(Y) = kY − Y² / [2T Ω″(k)].

Here Ω″ measures how quickly group velocity changes with momentum. The phase gradient varies across the pulse so that the rear catches up with the front near time T. Neither sender knows the other input.

![](art/focus.svg)

A reading required agreement across radii 1, 2 and 4 at three consecutive observations. At that time we required half the charge and half the intensity inside radius 4. The maximum elapsed-time error up to detection had to stay below 1% of the predicted duration.

The five exploratory products and all 20 remaining pairs passed. The clock traveled at about 0.18–0.20c. All eleven missing-input cases stayed silent. Without focusing, the five exploratory products were still readable but the clock missed the concentration requirement.

**What did the clock do?** Its phase measured time. The surrounding mean field provided the product. Removing the clock preserved the sampled answer in a separate test. To show that the clock itself acquired information, we needed to change what we measured.

## 18. Did the clock itself record the answer?

We measured a spatial variation in the clock’s intensity, using the incoming waves as phase references. The first attempt returned 3 for five different answers, even with the coupling disabled. The edges of the clock pulse generated a false signal. Smoothing its initial shape suppressed that signal by roughly nine orders of magnitude.

For each window we divided the magnitude of the first spatial harmonic of intensity by the summed intensity. We required a ratio above 10⁻¹². To track the detector, we used the flow of conserved charge within four units of its position. An external calculation still combines these samples at the same instant.

With the original coupling and sixfold stronger inputs, all 25 products were readable. Only five met the concentration test when read at the global charge center. Doubling those input amplitudes again and using local tracking gave all 25 products with at least 50.7% of the intensity nearby. All 17 controls stayed silent. The largest timing error through detection was below 0.106% of predicted elapsed time.

![](art/agreement.svg)

**Where was the record?** In the sixfold experiment we kept the entire clock component and erased the others at time 34. Using a known phase origin, we could still recover each of five tested products at least once between times 40 and 50. Only three were readable at time 50. Replacing the clock alone also let the remaining waves write the answers again.

This intervention establishes temporary storage in the extended clock field. It leaves open whether a compact piece could carry the answer independently or how a physical observer would collect the measurements.

## 19. The price of restoring time dilation

The revised law weakens the source per unit wave energy as speed increases. In the same smooth limit in which the bound clock improves, the source strength relative to rest approaches

    1 − v²/c².

For a massless wave traveling at c this is zero. We tested the response in the other direction too. A weak gradient that accelerated a massive probe produced vanishing first-order deflection of the smooth massless branch as the grid was refined. The model cannot explain gravitational bending of light this way.

**Could we simply add more scalar fields?** There is a mathematical obstacle. Suppose all the added fields have positive wave energy, share the same propagation law and use the same coupling to generate and respond to a field. Write f(v) for the list of their coupling strengths per unit energy at speed v. Normalize the rest vector to length one.

In the dilute binding calculation, common time dilation requires the length of f(v) to equal 1−v²/c². The interaction with a source at rest is the dot product of the two lists. It obeys the Cauchy–Schwarz inequality,

    |f(0) · f(v)| ≤ |f(v)| = 1 − v²/c².

If the couplings vary continuously up to the massless limit, the interaction must vanish. Increasing the number of such fields cannot fix it. This conclusion depends on the assumptions above, including the weak, dilute approximation. It does not exclude every possible scalar theory.

We therefore tested an interaction that also depends on the direction of momentum and on stress, the flow of momentum across a surface.

## 20. What changes if gravity responds to stress?

We imposed an additional tensor field and asked what velocity dependence is compatible with relativity. Set c = 1. Let u and v be the two velocities. For weak exchange bilinear in the packets’ stress tensors, symmetry and relativity allow a family of interactions after normalizing the attraction at rest.

    K(u,v) = a(1−u·v)² + (1−a)(1−|u|²)(1−|v|²)

Here K is an interaction per unit energy of each packet. All choices of a give the same result for two packets traveling together. They predict different bending for a massless ray passing a stationary source. Matching [the weak-field prediction of general relativity](https://arxiv.org/pdf/1105.3735#page=29) sets a = 2. This calibration came from outside the arithmetic model.

![](art/lens.svg)

A moving source distinguishes the laws even if we divide each result by its own static prediction. For a source moving at 0.8c in the same direction as a ray, the original energy-only coupling predicts 8.33 times its static bending. The calibrated stress interaction predicts one third. The plotted values come from integrating the weak force along the unperturbed ray.

The tensor model also failed a global test. In a flat periodic world its linear gravitational constraint requires the total source energy to vanish. An isolated positive source violates that requirement. Allowing an expanding geometry can accommodate it, but doing so in our test required supplying nonlinear gravitational equations.

## 21. Does the universe compute?

**What the algebra determines.** Repeated transformations add. Changing their order produces a counter shift equal to a product. That relation restricts the waves that can carry the answer. It leaves their interaction strength undetermined. Two models can agree on every product in a repeating cell and disagree on the behavior of a moving clock.

**What the observer must supply.** The graph sets possible routes, and the update sets a causal order. A clock can provide an elapsed time along a measured path. The strongest arithmetic test also needs a prepared encounter, a rest calibration, phase references and a sensitive detector. In a separate five-product test with a known origin, rounding field samples to 44 fractional bits worked. At 40 bits all eleven controls produced spurious individual readings.

**What matter would have to explain.** Stable binding of arbitrarily weak waves could narrow the possible dimensions under the assumptions of section 11. We still need to show that a localized object carries several clocks that agree through sustained motion. The clock pulse owes its temporary concentration to the initial phase profile. A particle would need a dynamical reason to stay together.

**What gravity would require.** A pair of scalar waves can make both patterns of transverse stress associated with gravitational radiation. To identify a new propagating wave, we also need a sharp frequency with finite weight as the volume grows. In the free scalar calculation, the weight in a shrinking frequency interval goes to zero for regular fluctuations. We could tune two background waves to reproduce equal signals at one momentum. Changing that momentum by 10% broke the agreement. This calculation held the background fixed. A genuinely interacting collective mode remains possible.

Moving existing nodes in an otherwise flat geometry also gave zero linearized curvature. Independent changes of lengths and angles can represent both distortions. We supplied those extra variables and their equations. The central open problem is whether the original dynamics can produce them and fix their coupling to energy and stress.

**Our revised claim** is that one algebra can constrain arithmetic and wave propagation together. The tests leave the origin of the geometry, stable matter and universal gravity unresolved.

A successful result would establish a stronger mathematical model. Testing whether our own universe works this way would still require a prediction that distinguishes the model from existing physics and a measurement in nature.
