---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** One field computes products and reveals the loop that generates them, yet even perfect measurements leave parts of arithmetic undetermined and the model does not explain universal clocks or gravity.

## 1. What would count as an explanation?

The [physics paper that prompted this investigation](https://zenodo.org/records/24616012) asks what follows if light can circulate indefinitely. In [the closed space studied by Luminet and colleagues](https://arxiv.org/abs/astro-ph/0310253), opposite faces of a dodecahedron are identified after a rotation. A ray crossing a face continues through its partner. A returning light signal can therefore reveal a property of the surrounding space without reflecting from a mirror.

There are three separate claims here. A field can propagate in a given geometry. Measurements of that field may reveal the geometry. The field may also determine which geometry exists. We can test the second claim by constructing two different spaces and asking which signals distinguish them. Even a successful reconstruction would leave the third claim open.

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

## 4. What physical law did we give the field?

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

The wave differences generate a force on S, which in turn affects propagation.

We tested several versions. The main revision keeps the free propagation intact and changes which differences generate the interaction. Write Mₛ for half the sum of squared differences over steps of length s. The original source uses K M₁ + J M₅. The revised source uses K (4M₁ + M₄)/5. We vary the interaction coefficient γ from its original 0.001 and usually take U(S) = S⁶/6. These choices matter for the clock and gravity tests.

**A local test of the loop law.** At one position displace the five counter values by A times (2, −½, −½, −½, −½) on two consecutive initial slices. Read those values as q₀ through q₄ at that position. The combination

    D = (q₁ + q₄ − q₂ − q₃) / (√5 A)

vanishes through three updates. Four updates allow a rectangle. Without the interaction, D then equals 4√5 × 0.2⁸ K⁴ for the twisted graph and zero without the twist. The signal falls by a factor of 256 when ε halves.

## 5. Can an observer recover multiplication without coordinates?

We replaced every state label with a random number. The observer received no coordinates, grouping of counter states, modulus or field equation. It could reset the field, excite arbitrary groups and read every amplitude after one tick. It knew to look for a rectangular system with a possible counter shift.

**Recover the connections.** Partition the states into 32 random groups. Excite each group with amplitude +0.01 and then −0.01. Subtracting the responses cancels the part that is even in the input. Repeat with 24 partitions. At an outside sensor, the groups that produce a response narrow down which states influence it. Sorting the measured strengths separates weak links from strong ones.

**Recover the counter.** Follow the weak links. The third direction participates in more closed squares because it commutes with both other directions. Set it aside and count paths of length four. In the five-state example, exactly four paths reach each adjacent counter state. These pairs form cycles. Treating each cycle as one position restores the rectangular grid. Opposite edges and shared squares then let the observer assign directions consistently.

**Predict a new path.** Call the measured unit loop C. We checked that C commutes with every step. Swapping the order of a horizontal and vertical step contributes one C. Interchanging a steps with b steps requires ab swaps. Hence

    Xᵃ Yᵇ X⁻ᵃ Y⁻ᵇ = Cᵃᵇ    in traversal order.

The reconstructed moves agreed with the hidden generator labels up to orientation and axis order. Four graphs passed every rectangular check from −8 to 8 on each side. Two controls with independent translations gave no distinguished plane. A nonuniform shift failed the symmetry test.

This procedure uses global interventions and a strong assumption about the kind of geometry to seek. With a three-state counter, four extra spatial endpoints passed the four-path test. A six-step count separated them. We retained that failure and tested the revised method on four new graphs.

## 6. How many states does the loop reveal?

Suppose Y adds qx modulo m instead of x. Repeating a unit square returns the counter to its start after

    r = m / gcd(m,q)    repetitions.

With m = 9 and q = 3 the loop visits only three values. A nonlinear measurement reveals more. Assign random values to the states and subtract each value’s successor around its measured cycle. The resulting launch sums to zero on every cycle. Average the responses to this launch and its negative. The linear part cancels. At one tick the remaining signal is shared by all counter states at the same position.

Eight pairs of launches recovered the correct grouping in all eleven simulated graphs, including nine states grouped into three cycles. This still leaves two possible addition laws.

![](art/nine.svg)

Write z = 3u + v with each digit between zero and two. Adding 3x modulo nine has precisely the same effect as adding x to u modulo three while leaving v alone. All links, averages and forces agree under these two descriptions. Their equality persists under any preparation of the original field.

Addition with a carry lets one step visit all nine states. With independent digits, every repeated addition returns within three steps. The two addition laws are mathematically different. Only the operation used by the field is observable.

## 7. Which measurement would distinguish the addition laws?

An additional operation must act differently in the two proposals. We changed the boundary in the third direction. After ten forward steps it now adds one with a carry in the first model, or advances the second digit alone in the other. Three crossings advance the first digit in one case and return both digits in the other.

**Linear prediction.** A single displacement is launched and measured at the same state. The shortest distinguishing path travels 30 sites along the third direction. The fifth links let it do so in six updates. The two directions contribute equally, and the initial half kick halves each contribution. With J the fifth-link weight and r₆ the ratio of the periodic background factors at ticks six and zero,

    difference / launch amplitude = (0.04 J)⁶ / r₆ ≈ 1.254 × 10⁻⁸.

The zero-coupling measurements agreed within four parts per billion of this prediction. Before the extra operation was introduced, the two models had identical neighbors at all 29,160 states and identical field histories for all 60 simulated ticks.

**Why was there also a difference at tick four?** Two waves can each travel 15 sites in three updates. Their counter labels determine whether they interfere. The interaction measures squared differences and its smoothing step can transmit this change five sites to the detector in the next update.

For launch amplitude A and coupling γ, a calculation using only free waves predicted the leading fourth-tick difference,

    Δu₄ ≈ 4.5482 × 10⁻¹⁴ γ A².

Eight further simulations using extended precision agreed within 0.01%. Ordinary precision missed by up to 22%. The effect could be too small for a physical instrument to detect.

We supplied the new operation. Nothing in the original shared evolution selected either extension.

## 8. What can four waves compute together?

Consider two displacements in the plane, (a,c) and (d,b). Follow the first, then the second, then undo each in the same order. The extra counter change from taking the first displacement before the second is

    q = ab − cd   modulo five.

This is the signed area of the parallelogram they span. It extends the rectangular loop of section 2. Can a field produce the same number without being instructed to trace that loop?

**The experiment.** Each of four senders knows one number. Use a pattern repeated every five sites. Assign the first counter harmonic to one pair of senders and the second to the other. The first pair uses column a and row b. The second pair uses column c and row 3d. The second oscillation winds twice around the counter, and 2 × 3 = 1 modulo five. Each column pulse starts on row zero.

The interaction averages squared wave differences over the counter. Different counter frequencies cancel in this average. Each pair separately produces a wave of one cycle along w. Its phase carries its product because shifting column a changes the phase on row b by 2πab/5, and likewise for the other pair. If their strengths are equal, their sum after dividing by the common strength is approximately

    Z = exp(iδab) + exp[i(δcd + φ)],    δ = 2π/5.
    |Z|² = 2 + 2 cos(δq − φ).

We set the relative phase φ to 0.181 radians. With zero offset the cosine would confuse q with −q. At this offset there are five distinct magnitudes.

![](art/circles.svg)

A receiver must estimate unequal strengths. With a calibrated phase measurement, both products were recovered in all 625 tests with four separated pulses. Randomizing a shared phase preserved the difference in every test but left only 17 correct ordered pairs.

## 9. Can a receiver infer distance and arithmetic together?

Start four separated pulses moving inward. Two encode a and b, two encode c and d. Vary the distances of the two pairs independently, and vary each strength by up to 25%. The receiver knows the equation, pulse shapes and sampling interval. It has five possible recording start times. It must recover the start, both distance shifts and ab − cd modulo five.

![](art/ranging.svg)

The receiver fits 53 samples at each of five positions and predicts the next eight. We first required both distances to change by the same amount. Every forecast had less than 1% relative error, yet only 21 of 625 trials passed all tests. Most of the measured signal comes from the individual pulses. Much smaller interference terms carry the arithmetic.

Allowing two shifts raised the count to 623. Optimizing both shifts for every possible start time fixed the two missed cases. All 625 fresh trials also passed. The largest error in a pulse’s starting radius was below 0.000001 in simulation units.

**Which result is fragile?** In a separate test with one shared shift, independent noise of standard deviation 10⁻⁸ left every range within 0.005. A detector that could abstain gave 540 correct differences and declined 85. At ten times the noise it declined every answer. A systematic sampling delay of 0.01 had the opposite effect in the original test. Every range failed while 495 differences remained correct.

## 10. Can exact measurements determine which sites connect?

Consider two graphs with 20 × 10 × 10 positions and five counter values. Both have the same arithmetic in the first two directions. In the third direction, one returns to the starting column after ten steps. The other shifts the column by ten on crossing the boundary.

![](art/hidden.svg)

**Why are the graphs different?** Count all ten-step walks along unit links that end where they started. Only ten consecutive steps in one direction can wind around the third axis. In the first graph both signs of that walk return at all 10,000 states. In the second neither returns. All other walks agree on closure. The difference of 20,000 survives any relabeling.

**Why can a field miss this?** Suppose the displacement and momentum at launch both satisfy

    f(x + 10, y, w, z) = f(x, y, w, z).

Every operation in the update preserves this equality. The shifted neighbor always supplies the same value as the ordinary one. By induction the two histories agree everywhere for every tick. Our period-five arithmetic inputs have this symmetry. All 25 tested launches agreed through tick 797.

A small added wave proportional to cos(2πx/20) reverses sign under that shift. At amplitude 0.0001 it produced a difference of about 0.00000482 after one update at the boundary. Averaging over the third direction almost erased it. Both the preparation and the detector determine which connections are observable. This result concerns discrete graphs. It leaves continuum topology open.

## 11. Can a signal sent and received at one site identify space?

The preceding test measured a known boundary. An observer confined to one state has a harder problem. We varied the length of the third direction over all even values from 10 to 70 and used both connection rules. The observer knew the 62 candidates. It changed one counter component at one site and recorded only that component there.

The simulation used the full interaction. For each candidate the observer predicted the return using the linear equation, then chose the smallest maximum discrepancy over the recorded history. It divided each record by the launch amplitude.

![](art/echoes.svg)

A weaker pulse reduced the error from ignoring interactions. Combining two opposite launches also helped. Subtracting their histories cancels every term even in the initial amplitude. With h the magnitude and u the recorded field, the observer used

    [u(t, h) − u(t, −h)] / (2h).

**How reliable is 62 out of 62?** In the paired test at tick 70 the smallest guaranteed tolerance to error in the normalized trace was only about 8 × 10⁻¹⁰. In the weak single launch at tick 140 it was about 3 × 10⁻⁶. Duplicating a source ten columns away restored the original symmetry and erased the distinction between the two wraps.

**Can the equation be hidden?** In a further test, the first two readings calibrated two unknown constants in a known equation. In two clean runs the receiver identified all 68 in-family trials and rejected all 32 outside cases. With noise of standard deviation 10⁻¹⁰ it rejected everything. Doubling the time step and dividing every force by four also gave identical records. An absolute time scale must come from elsewhere.

## 12. Why does a three-dimensional space sometimes look six-dimensional?

A graph gives connectivity. If every step takes one tick, the minimum number of steps gives a travel time. With several link lengths and weights, the first possible influence can be far too weak to measure. Distance inferred from a detected pulse then depends on the instrument.

One way to estimate dimension is to count sites V(R) reachable in R steps. In three dimensions doubling the radius should eventually multiply the count by eight before the boundaries intervene.

    d(R) = log₂[V(2R)/V(R)]

A second method uses the spectrum of one field returning to its launch point. Average the return on the two sides of every fourth tick. Apply a Gaussian time window to these samples to obtain R(s). This suppresses high frequencies. For linear dispersion in a continuum the weighted return scales as s raised to the power −d/2. We therefore estimate

    D(s) = log₂[R(s)/R(4s)].

![](art/scales.svg)

In the large three-axis test, fifth links rapidly spread a wave among positions with matching coordinate residues. Slower links subsequently open many internal states. A changing number of accessible states changes the inferred dimension. Across 96 records the conservative early-scale estimator made 36 correct decisions and abstained 60 times.

The same rectangular multiplication law works in two, three and four dimensions. Measuring three over an interval does not explain why nature would select it.

## 13. Does one speed imply one time?

If a wave has rest frequency Ω₀, momentum p and limiting speed c, relativistic motion predicts

    Ω² = Ω₀² + c²|p|²
    moving rate / rest rate = (Ω − p·v)/Ω₀ = √(1 − |v|²/c²).

The rate follows by tracking phase along the packet at velocity v = ∂Ω/∂p. A test of moving clocks therefore probes the shape of the whole frequency curve.

![](art/speeds.svg)

We launched weak packets in three counter harmonics along three axes and a diagonal. At ε = 1/64 their measured speeds ranged from 99.28% to 99.80% of c. Measuring time requires deciding which point of a spreading wave to follow.

**An apparent violation.** The center weighted by intensity moved faster than c in 13 of 240 intervals, even for freely propagating waves. Interference between opposite frequency components shifted the intensity. Removing the interference in a separate calculation explained all 13 jumps.

**Two clocks can still disagree.** On the five-state graph we found two stationary waves with exactly the same vacuum frequency. One is constant across the counter. The other oscillates twice around it. We maintained a weak mean field with scaled amplitude S/ε near 0.01 and compared their rates under U = S⁴/4.

At ε = 1 the first clock sped up by about 490 parts per million. The second slowed by ten. The mean oscillation feels a change in restoring force proportional to U″(S) = 3S². The other has zero counter mean and avoids it. With S⁶/6 the split disappears as ε shrinks if the background scales as ε, yet persists if it scales as √ε. A shared limiting speed leaves the clock question open.

## 14. Does the clock measure the predicted slowdown?

Suppose a clock should lose 0.04 units over 30. A clock with no slowdown at all would pass a 1% test of elapsed time. We therefore measured the lost time itself. For each short segment let β be the measured speed divided by c. Compare the relativistic prediction D with its leading approximation D₂.

    D = Σ Δt [1 − √(1 − β²)]
    D₂ = Σ Δt β²/2
    D − D₂ ≈ Σ Δt β⁴/8

We placed a moving wave clock in the path of two senders and used γ = 0.032. Its phase records their interaction. At five launch momenta in both directions and at rest the product 2 × 2 was always read as 4. A stationary clock exposed to the senders nevertheless lost 0.00624 units against an isolated clock. The clock is sensitive to the computation.

![](art/timing.svg)

At launch momentum 0.10 the predicted delay was 0.58382. We measured 0.58415 against an isolated clock and 0.58001 against a resting clock exposed to the senders. With this second reference all ten moving trials were within 2% of the predicted delay. None had an error smaller than half the separation between the two predictions.

The experiment detects slowing. Its precision does not distinguish the relativistic square root from the leading approximation. In a separate weak-field calculation, two resting clocks agreed to first order in a uniform field. In a spatially varying field their rates across five placements gave a spread of 0.36% of the common timing shift. That calculation held the clocks in place.

## 15. Does a bound wave survive a disturbance?

A particle requires a localized object that survives motion and disturbance. In a slow-wave approximation a wave can attract itself through the counter average. We evolved two spherical bound profiles.

In scaled units the wave ψ and its field Φ obey

    i ∂ψ/∂t = −∇²ψ − Φψ
    (1/c²) ∂²Φ/∂t² = ∇²Φ − N⁶ Φ⁵ + |ψ|².

Here ∇² measures spatial variation through second derivatives. We scaled the radius and amplitude using the initial wave action, so the parameter N measures that action in fixed units. The field travels at speed c. We used spherical symmetry to make the calculation practical.

![](art/retention.svg)

We expanded each wave by 10% without changing its total action. At time 160 the coupled waves retained at least 99.67% of their action inside radius 25. Without the coupling, the same expanded profiles retained between 16.4% and 16.8%. The coupled waves kept at least 99.4% inside through roughly 49 phase cycles. A stronger outward disturbance produced a spreading tail around a persistent center.

**Could the earlier boxes have tested these waves?** At ε = 1 the larger estimated root-mean-square radius is about 8,200 sites. Accumulating one radian of phase due to binding would take about 1.8 million ticks. A ten-site box cannot represent that profile. The estimates come from matching the slow equations to the microscopic coefficients. Direct evolution of the original discrete field at that size remains unverified.

## 16. Does a moving bound clock slow down correctly?

A wave bound by its own field oscillates at a slightly different frequency from a free wave. If motion slows every clock by the same factor, it must slow the difference between these frequencies by that factor too.

At 0.68c the expected factor is 0.7332. The free waves agreed closely. In the moving-wave approximation, the small binding correction in our original law instead grew to about 8.77 times its rest magnitude at the finest scale shown. The correction is negative and small. The total clock still slowed.

**Why did the binding change so much?** The original energy Mᵢ counts spatial differences from both internal oscillation and ordinary motion. A faster wave couples more strongly to the field it produces. Define Γ = 1/√(1−v²/c²). In the dilute limit, this interaction makes the binding correction scale as Γ⁷. Universal time dilation requires 1/Γ.

We changed which differences generate the interaction, leaving the free propagation rule fixed. Let Mₛ denote the local sum of squared differences over steps of length s, including the factor ½. The new law uses a weighted combination that is sensitive mainly to the internal oscillation.

    Original    K M₁ + J M₅
    Revised     K (4M₁ + M₄) / 5

![](art/binding.svg)

At ε = 1/32 and 0.68c, the revised binding ratio agreed with the target within 0.01% across three tested directions, two wave types and two actions. These are calculations for weak traveling profiles. We have yet to track a microscopic bound object through that motion.

## 17. Does energy determine the strength of attraction?

In the model a wave changes the counter average. That change affects another wave’s motion. We can calculate the resulting impulse in two ways. One assumes that each unit of wave energy contributes equally to the source. The other weights the spatial differences that appear in the actual interaction.

**How can we distinguish them?** Start with a resting source. Replace it with two waves traveling in opposite directions at equal speeds. Keep the same total free energy and zero net axial momentum. The waves separate, so each prediction includes the changing shape of the source. We measure the change in a probe’s transverse momentum per unit action relative to an isolated probe.

![](art/opposite.svg)

The original interaction counts differences across short and long links. The revised interaction of section 16 emphasizes the internal oscillation. In the example the waves have spatial wave numbers ±0.71, the initial separation from the probe is 36 and γ = 0.032.

For the revised interaction the energy prediction gave almost three times the observed impulse. Across 27 comparisons with internal motion, it missed every one by more than 10%. The spatial prediction came within 0.030% in all 27. For the original interaction both predictions passed the 10% test.

Here free energy is the sum of each free oscillation’s frequency times its positive action. We have yet to identify an exactly conserved energy for the driven, interacting field. The experiment tests a proposed source law under specified preparations.

In one four-tick example, adding a time-centered interaction energy to the conserved free quantity left a change of 8.458 × 10⁻¹¹. Interval arithmetic excludes zero. This rejects the proposed formula. The possibility of another invariant remains open.

## 18. Does the probe actually fall toward the source?

An earlier experiment appeared to show repulsion. The source also changed the relation between momentum and velocity. Giving probes the same initial momentum placed them at different starting speeds. That difference alone could exceed the effect we wanted to measure.

**Match the measured starting velocity.** We adjusted each launch in its local field before letting it evolve freely. The largest initial mismatch was 1.04 × 10⁻¹². All 14 final velocity differences relative to the corresponding vacuum tests pointed inward. Two low-frequency probe types agreed within 3.97%, including tests at ±0.65c. The calculation still requires an externally prepared initial state.

**Control the size.** A periodic boundary can return a disturbance from the opposite direction. The graph below compares the predicted influence of a receding source before and after removing its nearest axial return.

![](art/images.svg)

Removing that contribution eliminated all four targeted sign reversals. This is a separate effect from the launch mismatch.

**Why is gravity still open?** Attraction alone leaves the source law undetermined. The revised interaction failed the equal-energy test. A universal theory would also have to predict the response of a massless wave, clock rates and free fall from the same field. We have no such result.

## 19. Does the universe compute?

**What the model establishes.** A repeated transformation gives addition of step counts. Exchanging the order of two motions gives a product. The same algebra restricts the phases of waves and predicts which information interference can record. An observer with enough control can reconstruct the loop operation without coordinate labels.

**Which operations can the field reveal?** In the nine-state example every measurement of the original field is compatible with two incompatible ways of extending addition. More precision and larger simulations cannot resolve an operation the evolution never uses. This is a concrete qualification to the idea that arithmetic and physics are two manifestations of one structure. The field identifies a part of that structure.

**Where the physical argument stands.** The update supplies causal order and connections. Travel time and dimension can be estimated over restricted scales. A free energy can be defined for the linear motion. Bound profiles persist in a reduced three-dimensional calculation. Moving clocks slow and several probes fall toward a source. These results depend on different preparations, approximations and, in some cases, different interaction laws.

**What could change the conclusion?** Fix one equation and one set of parameters. Use a stable moving object made from the field to send signals, keep time and measure the response to another object. Determine its velocity and source energy without fitting the force. Predict how a second kind of clock and a massless wave respond to that same source. Repeat after moving the boundaries and refining the lattice independently.

A successful model would still need a measurable prediction about nature. The present work establishes links between computation and propagation in a constructed world. It has yet to explain why physical spacetime has the properties we observe.
