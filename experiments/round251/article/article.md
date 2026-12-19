---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** The same transformations encode multiplication and constrain wave motion, but the interaction that preserves both the predicted slowing of weak binding and the light response fails a separate test of shared spacetime geometry.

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

## 11. What can one detector learn from four launches?

The observer can displace one scalar and record that same quantity at the same position after each tick. It can reset the experiment. It knows the equation, the amplitude unit and two spatial periods. We hid the total counter size, the number of steps in its loop, the third period, the connection across its boundary and the interaction strength.

![](art/single.svg)

**Two strong launches.** Use opposite signs and compare the first readings. Subtracting cancels the interaction term that is even in amplitude. The remaining nonlinear part is proportional to (amplitude / counter size)⁵. Adding the readings measures interaction strength once the geometry is known.

**Two weak launches.** Subtract their histories and divide by twice the amplitude. This estimates the linear response. Compare it with predicted returns for different loop orders, lengths and connections. Use ticks 3 through 80 and reserve the last 40 for a forecast.

**An unexpected boundary effect.** We initially treated the first reading as independent of the distant boundary. Two strengths were wrong. A fifth link, a fourth-step interaction and a second fifth link can already span 14 sites in one update.

Correcting this effect gave all five quantities in 72 fresh cases and rejected all 24 omitted lengths. The largest forecast error was below 7 × 10⁻¹² in the normalized signal. In a stronger-launch test with noise of 10⁻⁹, 60 cases passed the detector thresholds. All 60 had correct geometry and counter values, but only eleven met the interaction tolerance of 10⁻⁷.

## 12. Can two different spaces agree on every local experiment?

The last result depended on a list of candidate worlds. Consider a broader family. Give the counter ten states and let each unit square add two. The even and odd slots form separate cycles. Change the boundary in the third direction so that only the odd slots shift on crossing it.

An observer who can excite only even slots from rest cannot detect the change. The interaction drives the odd slots, but all five acquire equal amplitudes. The new boundary simply exchanges identical values. An impulse in one odd slot distinguishes the graphs in two ticks.

**Would access to every counter slot be enough?** We tested an extension with 28 possible positions for an additional spatial index. A step along the third direction distributes its weight equally among twelve neighbors in this index. We compared two graphs. One contains eight groups of seven mutually adjacent vertices. The other contains none.

Choose any starting vertex. Divide the remaining vertices into its twelve neighbors and fifteen others. In both graphs each neighbor connects to the starting point, six neighbors and five others. Each other vertex connects to four neighbors and eight others.

Starting from rest, all members of each class respond identically. The same is true after every update because each class receives the same weighted inputs. Changing any counter value at the starting point preserves this equality. Even an observer choosing the next intervention from all previous measurements receives identical answers.

We checked the argument with 1,120,000 scalar amplitudes per graph. The largest local discrepancy in displacement or momentum was 5.33 × 10⁻¹⁵. A second marked position across a differing connection produced a first-tick signal of 5.42 × 10⁻⁶ in one graph and zero in the other.

A field can carry evidence of geometry. Which geometry an observer can reconstruct also depends on where the observer can act.

## 13. Why does a three-dimensional space sometimes look six-dimensional?

A graph gives connectivity. If every step takes one tick, the minimum number of steps gives a travel time. With several link lengths and weights, the first possible influence can be far too weak to measure. Distance inferred from a detected pulse then depends on the instrument.

One way to estimate dimension is to count sites V(R) reachable in R steps. In three dimensions doubling the radius should eventually multiply the count by eight before the boundaries intervene.

    d(R) = log₂[V(2R)/V(R)]

A second method uses the spectrum of one field returning to its launch point. Average the return on the two sides of every fourth tick. Apply a Gaussian time window to these samples to obtain R(s). This suppresses high frequencies. For linear dispersion in a continuum the weighted return scales as s raised to the power −d/2. We therefore estimate

    D(s) = log₂[R(s)/R(4s)].

![](art/scales.svg)

In the large three-axis test, fifth links rapidly spread a wave among positions with matching coordinate residues. Slower links subsequently open many internal states. A changing number of accessible states changes the inferred dimension. Across 96 records the conservative early-scale estimator made 36 correct decisions and abstained 60 times.

**Can the observer still recover the number of axes?** In a second experiment one return record identified all 216 combinations of axis count, loop order, length and boundary rule in a known list. The scaling test on the same records matched the axis count just 20 times. It returned a different integer 35 times and gave no clear answer 161 times.

One three-axis example gave 5.37 and 5.28 in successive windows. Enlarging every period fivefold gave 5.39 and 5.40. Changing the loop order from twelve to one in the larger box gave 3.31 and 3.19. The extra accessible counter states matter even far from the boundaries. The multiplication rule permits two, three and four axes. It does not select three.

## 14. Does one speed imply one time?

If a wave has rest frequency Ω₀, momentum p and limiting speed c, relativistic motion predicts

    Ω² = Ω₀² + c²|p|²
    moving rate / rest rate = (Ω − p·v)/Ω₀ = √(1 − |v|²/c²).

The rate follows by tracking phase along the packet at velocity v = ∂Ω/∂p. A test of moving clocks therefore probes the shape of the whole frequency curve.

![](art/speeds.svg)

We launched weak packets in three counter harmonics along three axes and a diagonal. At ε = 1/64 their measured speeds ranged from 99.28% to 99.80% of c. Measuring time requires deciding which point of a spreading wave to follow.

**An apparent violation.** The center weighted by intensity moved faster than c in 13 of 240 intervals, even for freely propagating waves. Interference between opposite frequency components shifted the intensity. Removing the interference in a separate calculation explained all 13 jumps.

**Two clocks can still disagree.** On the five-state graph we found two stationary waves with exactly the same vacuum frequency. One is constant across the counter. The other oscillates twice around it. We maintained a weak mean field with scaled amplitude S/ε near 0.01 and compared their rates under U = S⁴/4.

At ε = 1 the first clock sped up by about 490 parts per million. The second slowed by ten. The mean oscillation feels a change in restoring force proportional to U″(S) = 3S². The other has zero counter mean and avoids it. With S⁶/6 the split disappears as ε shrinks if the background scales as ε, yet persists if it scales as √ε. A shared limiting speed leaves the clock question open.

## 15. Does the clock measure the predicted slowdown?

Suppose a clock should lose 0.04 units over 30. A clock with no slowdown at all would pass a 1% test of elapsed time. We therefore measured the lost time itself. For each short segment let β be the measured speed divided by c. Compare the relativistic prediction D with its leading approximation D₂.

    D = Σ Δt [1 − √(1 − β²)]
    D₂ = Σ Δt β²/2
    D − D₂ ≈ Σ Δt β⁴/8

We placed a moving wave clock in the path of two senders and used γ = 0.032. Its phase records their interaction. At five launch momenta in both directions and at rest the product 2 × 2 was always read as 4. A stationary clock exposed to the senders nevertheless lost 0.00624 units against an isolated clock. The clock is sensitive to the computation.

![](art/timing.svg)

At launch momentum 0.10 the predicted delay was 0.58382. We measured 0.58415 against an isolated clock and 0.58001 against a resting clock exposed to the senders. With this second reference all ten moving trials were within 2% of the predicted delay. None had an error smaller than half the separation between the two predictions.

The experiment detects slowing. Its precision does not distinguish the relativistic square root from the leading approximation. In a separate weak-field calculation, two resting clocks agreed to first order in a uniform field. In a spatially varying field their rates across five placements gave a spread of 0.36% of the common timing shift. That calculation held the clocks in place.

## 16. Can a clock pass the test for the wrong reason?

For a stricter test, prepare a free wave in three dimensions in two ways. In the first, transform every frequency and momentum according to special relativity. In the second, add the same momentum to every component. Both waves move. Only the first preparation includes the predicted relation between the phases at different positions.

Call A the age read from the phase of the wave, calibrated with a resting copy. At the center of a clock moving along x, a relativistic preparation predicts

    Γ = 1/√(1−v²/c²)
    ∂A/∂t = Γ           ∂A/∂x = −Γv/c²
    dA/dt = ∂A/∂t + v ∂A/∂x = 1/Γ.

The last line measures aging along the path. Measuring the two derivatives separately tests the path itself. We inferred a straight path from an initial set of simultaneous readings, without supplying the velocity to the observer.

![](art/agecheck.svg)

At nominal speed 0.20c, the first packet lost 1.004 times the predicted amount of time. The second lost 1.140 times the prediction. Bending the assumed path to fit the final clock reading made the second result appear acceptable. It failed the separate derivative checks at every sample.

The successful preparation used relativity as an input. The experiment shows that the discrete field can preserve those phase relations over the observation period. It leaves open whether interacting matter creates and maintains them on its own.

## 17. Does a bound wave survive a disturbance?

A particle requires a localized object that survives motion and disturbance. In a slow-wave approximation a wave can attract itself through the counter average. We evolved two spherical bound profiles.

In scaled units the wave ψ and its field Φ obey

    i ∂ψ/∂t = −∇²ψ − Φψ
    (1/c²) ∂²Φ/∂t² = ∇²Φ − N⁶ Φ⁵ + |ψ|².

Here ∇² measures spatial variation through second derivatives. We scaled the radius and amplitude using the initial wave action, so the parameter N measures that action in fixed units. The field travels at speed c. We used spherical symmetry to make the calculation practical.

![](art/retention.svg)

We expanded each wave by 10% without changing its total action. At time 160 the coupled waves retained at least 99.67% of their action inside radius 25. Without the coupling, the same expanded profiles retained between 16.4% and 16.8%. The coupled waves kept at least 99.4% inside through roughly 49 phase cycles. A stronger outward disturbance produced a spreading tail around a persistent center.

**Could the earlier boxes have tested these waves?** At ε = 1 the larger estimated root-mean-square radius is about 8,200 sites. Accumulating one radian of phase due to binding would take about 1.8 million ticks. A ten-site box cannot represent that profile. The estimates come from matching the slow equations to the microscopic coefficients. Direct evolution of the original discrete field at that size remains unverified.

## 18. Does a moving bound clock slow down correctly?

A wave bound by its own field oscillates at a slightly different frequency from a free wave. If motion slows every clock by the same factor, it must slow the difference between these frequencies by that factor too.

At 0.68c the expected factor is 0.7332. The free waves agreed closely. In the moving-wave approximation, the small binding correction in our original law instead grew to about 8.77 times its rest magnitude at the finest scale shown. The correction is negative and small. The total clock still slowed.

**Why did the binding change so much?** The original energy Mᵢ counts spatial differences from both internal oscillation and ordinary motion. A faster wave couples more strongly to the field it produces. Define Γ = 1/√(1−v²/c²). In the dilute limit, this interaction makes the binding correction scale as Γ⁷. Universal time dilation requires 1/Γ.

We changed which differences generate the interaction, leaving the free propagation rule fixed. Let Mₛ denote the local sum of squared differences over steps of length s, including the factor ½. The new law uses a weighted combination that is sensitive mainly to the internal oscillation.

    Original    K M₁ + J M₅
    Revised     K (4M₁ + M₄) / 5

![](art/binding.svg)

At ε = 1/32 and 0.68c, the revised binding ratio agreed with the target within 0.01% across three tested directions, two wave types and two actions. These are calculations for weak traveling profiles. We have yet to track a microscopic bound object through that motion.

## 19. Can one echo measure energy?

For a free wave, the repeating background returns to the same phase every four ticks. Each stable oscillation rotates by an angle θ over that interval. Its frequency is θ divided by the interval. Weighting the positive action of each oscillation by this frequency gives a conserved energy for the linear motion.

A detector at one site does not see the individual oscillations. It sees their sum. On this lattice the sign of a mode can be reversed on alternating sites, pairing a spatial eigenvalue λ with L − λ, where L is twice the weighted degree. Each member of a pair has the same intensity at the detector.

**Use that symmetry.** For each possible pair calculate its response at ticks 0 to 120 and its energy. Find weights that approximate the energy with one sum of the readings, using the same weights for every graph.

    E estimated = Σₜ weight(t) × normalized return(t)

![](art/power.svg)

The first averaging method missed a 1% target in every case. A constant guess could have passed that target since the energies were so similar. We therefore required the method to distinguish small differences between graphs.

On 48 new graphs the symmetry-based estimate ranked all 890 pairs differing by more than 0.01 correctly. Its maximum absolute error was 0.000334. A separate calculation bounds the error below 0.045 for any noiseless linear point return under the stated spectral and timing conditions. On controls that break the pairing, the largest error rose to 0.809.

This estimates the energy of a unit pulse in the linear limit. Conservation during interactions needs a separate test.

## 20. Can energy be measured at each position?

A total energy gives no information about where it moves. To test a possible source for gravity we want an energy density ρ, an energy current j and a symmetric array T that also records momentum flow. Conservation means that any loss inside a region equals the net outward flow.

    T₀₀ = ρ         T₀ᵢ = Tᵢ₀ = jᵢ
    Δₜρ + Σᵢ Δᵢ jᵢ = 0

Here Δ takes a difference across neighboring times or positions divided by their separation. For a free wave we separated the five counter patterns into independently propagating components. We normalized each component y so that its total energy equals the generator of its four-tick motion.

**The local formula matters.** For samples y₋, y, y₊ separated by H, one conserved expression gives (y² − y₋y₊)/(2H²). Two standing waves can cancel at the center now and reinforce each other equally one interval earlier and later. This gives negative density there.

We redistributed the energy while preserving its sum and the conservation equations. The new density adds the squares of a time difference and spatially filtered fields. It is nonnegative everywhere. In 44 mixtures of waves the total agreed with the independently evaluated generator to within three parts in a trillion. The filtering gives distant sites exponentially decreasing weights that never have a fixed cutoff.

**What limits the flow?** Every individual free mode travels at or below the speed of very long neutral waves, when speed is defined by the variation of frequency with momentum. Yet four standing waves gave zero density at one point and a nonzero average current on its surrounding faces. The result also follows by adding up the changes in nearby densities.

On a ring of 800 sites we even constructed zero density through a radius of 100 sites with a current of about 1.46 × 10⁻⁴⁷ at the center. This tiny effect rules out an exact bound on that current using the chosen nearby densities. It gives no evidence that a signal can outrun light.

## 21. Does energy determine the strength of attraction?

In the model a wave changes the counter average. That change affects another wave’s motion. We can calculate the resulting impulse in two ways. One assumes that each unit of wave energy contributes equally to the source. The other weights the spatial differences that appear in the actual interaction.

**How can we distinguish them?** Start with a resting source. Replace it with two waves traveling in opposite directions at equal speeds. Keep the same total free energy and zero net axial momentum. The waves separate, so each prediction includes the changing shape of the source. We measure the change in a probe’s transverse momentum per unit action relative to an isolated probe.

![](art/opposite.svg)

The original interaction counts differences across short and long links. The revised interaction of section 18 emphasizes the internal oscillation. In the example the waves have spatial wave numbers ±0.71, the initial separation from the probe is 36 and γ = 0.032.

For the revised interaction the energy prediction gave almost three times the observed impulse. Across 27 comparisons with internal motion, it missed every one by more than 10%. The spatial prediction came within 0.030% in all 27. For the original interaction both predictions passed the 10% test.

**Does energy balance when the waves interact?** In a separate slab simulation, for each unit gained by the nonuniform mean field, uniform motion gained 0.12433, the oscillating packet lost 0.19025 and the interaction term fell by 0.93403. Including that last term was essential.

In four refined runs the residual fell by a factor of four when the spacing and time step halved. At the finest resolution it was below 0.0018% of the peak nonuniform field energy. A separate interval calculation rules out exact conservation of this particular formula.

## 22. Does the probe actually fall toward the source?

An earlier experiment appeared to show repulsion. The source also changed the relation between momentum and velocity. Giving probes the same initial momentum placed them at different starting speeds. That difference alone could exceed the effect we wanted to measure.

**Match the measured starting velocity.** We adjusted each launch in its local field before letting it evolve freely. The largest initial mismatch was 1.04 × 10⁻¹². All 14 final velocity differences relative to the corresponding vacuum tests pointed inward. Two low-frequency probe types agreed within 3.97%, including tests at ±0.65c. The calculation still requires an externally prepared initial state.

**Control the size.** A periodic boundary can return a disturbance from the opposite direction. The graph below compares the predicted influence of a receding source before and after removing its nearest axial return.

![](art/images.svg)

Removing that contribution eliminated all four targeted sign reversals. This is a separate effect from the launch mismatch.

A further test used a moving probe and an offset source. A calculation using independent source and probe histories predicted all 18 measured transverse impulses within 2.31% and phase shifts within 2.09% after a stationary calibration. Its success supports the specified interaction in these simulations. It does not establish a universal law of gravity.

## 23. Can the same interaction explain clocks and light?

The revised interaction brought the binding correction closer to relativistic time dilation. What did the change do to a fast signal? We prepared a weak spatial variation of the mean field. We measured the change in transverse flow of a carrier moving across it, divided by the accumulated gradient and a common response scale.

For sufficiently smooth waves the two interactions predict different limits. With speed v and limiting signal speed c,

    Original response ≈ 1
    Revised response ≈ 1 − v²/c².

![](art/contrast.svg)

Two massive wave types agreed closely at matched velocity in both laws. They disagreed across laws. At 0.8c the original response was close to one and the revised response close to 0.36. For the gapless wave the revised response fell below one millionth.

**Can we mix the two laws?** Let a be the original interaction’s fraction. The remaining fraction uses the revised law. In the smooth limit the normalized light response is a. The dilute binding calculation predicts the following ratio between the actual magnitude of the binding correction and the value required by time dilation.

    Ratio = [1 + a v²/(c² − v²)]⁴

At 0.8c, keeping this correction within 1% requires a below 0.001402. That leaves at most 0.141% of the original light response. This bound concerns the small binding contribution to a clock’s frequency. It assumes a single scalar interaction and a weak bound wave.

Direct simulations verified the weak response interpolation for two mixtures. Testing the binding prediction on a moving microscopic object remains open.

## 24. Can multiplication supply a better interaction?

The previous bound assumed that the same mixture applies to every wave. The transformations that produced multiplication give a precise way to relax that assumption. Let Z be a trip around a unit square, which advances the counter one step. For five values, averaging over repeated squares gives

    P = (I + Z + Z² + Z³ + Z⁴)/5
    P² = P.

If all five amplitudes agree, P leaves them unchanged. If they sum to zero, P removes them. This operation separates the light-like wave from the two kinds of massive waves in our test.

**A third law.** Give the average Pu the original interaction. Give the remaining part u − Pu the revised interaction. Both contributions enter a single potential. Differentiating it determines how the waves generate the average field and how they respond to it. The arithmetic makes this choice possible. Nothing in multiplication requires it.

We launched two kinds of massive waves, their resting references and a light-like wave together. We measured their frequency shifts after four updates under weak changes of the initial average field. We then used the measured shifts in the separate calculation of weak binding.

At ε = 1/64 the massive waves traveled near 0.90c. The calculated binding corrections were 1.00001 and 0.99994 times the values required by relativistic slowing. The light-like wave retained the original response within 0.003%.

**What remains to test?** These two successes use different parts of the same field. If they experience a common geometry, measurements on the resting clocks and the light-like wave should predict the moving waves without another choice of interaction.

## 25. Do all three waves measure the same geometry?

In a weak, static, isotropic geometry a resting clock measures the time scale. A light signal measures the propagation speed in the same coordinates. For a wave of fixed local mass, these measurements fix the frequency at every momentum p.

    Ω² = A m² + D c²p²

Here m is the unperturbed rest frequency. A and D both start at one. A weak field changes them. Define R as the fractional frequency response at fixed momentum divided by the resting clock’s fractional response. Differentiating the equation gives a prediction using only the resting clock and the light signal.

    f = m²/Ω²         R(moving) = f + (1 − f) R(light)

![](art/metrichold.svg)

For the third law both reference responses were almost one. The two moving responses were 0.184 and 0.194. The discrepancy exceeded 0.80 for each wave. The two earlier laws passed this test within 0.00004 at the same resolution.

**Why size alone cannot fix it.** At 0.90c, f approaches 0.19. In the weak scalar binding calculation a 1% tolerance on the binding correction requires R(moving) below 0.191. Retaining 99% of the original light response requires R(moving) above 0.991 under the shared geometry. These requirements remain incompatible in the smooth limit.

The conflict assumes a particular scalar binding law, a common metric and fixed local masses. A theory that changes how binding works must face the same measurements again.

## 26. Would coupling to momentum as well as energy help?

An interaction that uses the full array T can distinguish two waves moving together from two waves passing each other. Consider a specific additional rule. For velocities u and v expressed in units of c, its strength per unit energy of each wave is

    C(u,v) = 2(1 − u·v)² − (1 − |u|²)(1 − |v|²).

A resting source gives strength one for a resting probe and two for a light-speed probe. Two waves moving together give C(v,v) = (1−|v|²)². If binding kept the same dependence on the square of the interaction strength, this would cancel the unwanted velocity dependence exactly.

    Γ⁷ C(v,v)² = 1/Γ

This cancellation follows from the proposed rule. We checked a separate question. Does the stress calculated from the discrete waves approach the required values at momenta chosen from the smooth theory? Across ten massive wave bands, three directions and three speeds up to 0.90c, the largest relative error in this coefficient fell from 10.2% at ε = 1/16 to 0.039% at ε = 1/256.

**Two problems remain.** We imposed the coupling. A working theory would need an evolving field, a consistent response of the source and a new calculation of binding. In a static periodic box the sum of a spatial Laplacian is zero, so an isolated positive mean source cannot satisfy the simplest proposed field equation.

The second problem concerns conservation. In the original and revised interacting laws, three short waves can accumulate exactly one full cycle of combined phase in four ticks in the infinite lattice. The periodic background then permits coherent energy transfer. Near that resonance the cubic correction needed to conserve a positive free energy grows without bound as boxes enlarge. This excludes a smooth local extension with bounded cubic coefficients and positive weights on those waves. Effective conservation for long waves remains possible.

## 27. Does the universe compute?

**What follows from the algebra?** Addition counts repeated moves. A rectangular loop records a product modulo the counter size. The same operation restricts wave phases and provides a way to separate the waves that interact differently. Measurements reveal the operations used by the field. Two addition laws that agree on those operations can remain indistinguishable.

**What follows from the dynamics?** We supplied connections and a sequence of updates. An observer can measure travel times and recognize a spatial model from signals. Counting accessible states gives a dimension that depends on scale. We have no mechanism selecting three axes. A prepared moving wave can preserve relativistic phase relations, and an approximate three-dimensional bound profile can survive disturbances. We have yet to demonstrate both properties in the same freely moving microscopic object.

**What does gravity require?** The decisive test compares three measurements under one law. The original interaction gives a light response but the wrong moving binding. The revised interaction improves binding but loses the light response. A counter-dependent interaction achieves both targets and fails the shared geometry prediction. The next theory has to predict all three together.

**What would change the conclusion?** Fix one microscopic evolution. Let a localized object made of that field generate a disturbance. Use a resting clock and a light signal to measure its effect. Predict the motion and elapsed time of a second bound object before observing it. Repeat with a different internal pattern, larger boundaries and finer spacing.

A successful simulation would establish that these phenomena can share a computational origin under stated assumptions. Identifying that origin with our universe would also require a prediction tested against nature.
