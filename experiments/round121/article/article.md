---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** In a simulated world, the same multiplication rule that shifts a wave around a loop restricts which waves can approach a common speed, but the model still assumes a space and a clock and has yet to explain stable matter or gravity.

## 1. What would a wave have to explain?

The [physics paper that motivated this investigation](https://zenodo.org/records/24616012) considers light circulating in a closed space. In the [dodecahedral geometry studied by Luminet and colleagues](https://arxiv.org/abs/astro-ph/0310253), opposite faces are identified after a rotation. A path leaving through one face continues through its partner. Light can return without a mirror.

That observation raises two questions. Could an observer reconstruct the space entirely from measurements of the field? Could the field itself determine which space exists?

The distinction matters. If two different spaces give an observer exactly the same record, even a perfectly accurate measurement cannot tell them apart.

The number-theory discussion around Levent Alpoge suggests a related question. Could familiar arithmetic be a consequence of a more basic structure? We can test a precise version without relying on claims about absolute shtukas.

**Our hypothesis** is that arithmetic and physical measurements could both follow from the same rules for composing transformations. To test it, we need a prediction connecting them, an experiment that could break that connection and an account of what the observer must know.

## 2. How can a path multiply two numbers?

Consider a world with three position coordinates x, y and w. Each position has five internal states, numbered 0 through 4. Call the internal label z. All coordinates wrap around at their boundaries.

A step X increases x by one. A step W increases w by one. A step Y increases y by one and adds the current x to the internal label.

    Y(x,y,w,z) = (x,y+1,w,z+x mod 5)

Write T for a reversible move. Doing it a times and then b more gives addition.

    T^a T^b = T^(a+b)

For multiplication, move a steps along X, b along Y, then undo X and undo Y. The forward Y steps add x+a each. The reverse Y steps subtract x each. The position returns to its starting point, while the internal label changes by

    Δz = b(x+a) − bx = ab mod 5.

![](art/rectangle.svg)

The signed area of a path has become a measurable change of state. This algebra is a finite version of the integer Heisenberg group with an additional commuting direction. Repetitions represent integer addition. The five-state measurement preserves only a remainder. It cannot distinguish 7 from 2.

There is a limitation already. We specified the dependence of Y on x. A theory of physics must explain what else follows from that choice.

## 3. Can the field calculate the product itself?

Applying the rectangle to a wave before releasing it would put the answer into the launch. We wanted two senders, each knowing only one operand.

Give each state a real amplitude u. Each tick updates that amplitude from the previous value v and the sum S of its six neighbors.

    u(next) = 1.72u − v + 0.04S + 0.004u ln(u²)

At zero the last term has limiting value zero. The implementation also bounds the logarithm near zero. This is a scalar wave model. It has neither the two transverse polarizations of light nor a derivation of Maxwell’s equations. The update is an additional physical assumption.

Sender A chooses column a in row zero. Sender B fills an even row whose number has remainder b modulo five. The rows 2, 4, 6, 8 and 10 encode 2, 4, 1, 3 and 0. Both waves extend along w.

If the rows are 2s steps apart, the first possible meeting occurs in column a after s ticks. One wave has traveled s steps forward along Y and the other s steps backward. Their relative internal shift is

    2as = ab mod 5.

The nonlinear term makes the overlap detectable one tick later. Reversing the counter shift reversed the product. Removing the shift gave zero.

![](art/meeting.svg)

The receiver learned the wavelength by looking for repetitions before the first interaction. Across eleven wavelengths, 25 operand pairs and five positions it recovered the right product at the right tick in all 1,375 readings. All 605 missing-input controls stayed silent. Several positions share one simulated trajectory. The long separations were most sensitive to noise because each shortest-path step reduces the arriving amplitude by a factor of 25.

The same construction extends to every odd modulus in the ideal logarithmic model, including composite numbers. Each modulus needs a different counter and launch. The signal weakens exponentially with distance. The numerical logarithm cutoff erases the weakest contacts starting at modulus 37.

## 4. What does the receiver need to know?

A phase measures a wave’s position within its cycle. In the first experiment a change in launch phase could look exactly like a different product. Even the entire time history of the counter average could preserve the ambiguity.

We therefore let the two senders choose independent, unknown phases. Sender A transmitted two additional reference waves from columns 20 and 35. Both columns have remainder zero, and all three A waves start at the same phase. B has its own phase.

The receiver sums over the transverse positions and averages over the counter. Over the full length, A sends 4, 34 and −26 cycles in its three columns. B sends 3. The nonlinear interaction produces a component at twice each A frequency minus the B frequency. Over one fifth of the length these components make 1, 13 and −11 cycles. The sign identifies the direction in which phase is measured. Write φ for the measured phase at each frequency.

    2φ₁ − φ₁₃ − φ₋₁₁ ≈ 2πab/5  (mod 2π)

The common launch phase cancels because 2−1−1 = 0. The receiver’s origin cancels because 2×1−13−(−11) = 0. Only column a contributes a product shift.

![](art/phases.svg)

All 200 products at eight new wavelengths were correct. The original two-frequency reading on those same signals got 40 right. An independent calculation bounds the three-frequency phase error below 0.283 radians for every wavelength divisible by 12 and at least 36 sites under these launch assumptions. The decision boundary is π/5, about 0.628 radians.

**What if the sender is imperfect?** We let the phase vary across the three columns. The original reading recovered 161 of 600 products. We then measured a signal already present one tick after launch. If the three starting phases are α₀, α₊ and α₋, define D = 2α₀−α₊−α₋. The early signal gives approximately 5D, while the collision adds 2D to the product phase. Subtracting two fifths of the early reading recovered all 600 products. The receiver needed no lookup library.

A phase is measured only up to a full turn. Large errors can look like small ones. In one exact example, adding a fifth-turn per column when b = 1 makes every a give the same summed record through tick seven as a coherent launch with a = 0. No increase in numerical precision can distinguish those early records. Later interactions can separate them.

**Communication costs time.** In the earlier two-wave setup the field encoded the product within six ticks. A simulated receiver using local links and buffers needed 697–1,213 ticks to deliver the answer. Its memory, timing and calculations were supplied externally.

## 5. Can the same observations tell us why space has three dimensions?

The number of states reachable within distance r gives one definition of dimension. If doubling r multiplies that count by eight, the growth is three-dimensional at that scale.

    d(r) = log₂[V(2r)/V(r)]

The original update also defines a causal order. A disturbance can affect only neighboring sites in one tick. Counting the first possible arrival measures distance in edges, although a weak first signal can fall below a detector’s precision. The model supplies the tick and the connections at the outset.

We tested an observer who knows only the return of a disturbance to its starting point. On a prepared oscillating background with a known point source, the inferred dimension was within 0.006 of two, three or four in all 15 primary tests.

![](art/returnaxes.svg)

When we allowed the source and detector to have a specially chosen spatial profile, a two-dimensional system reproduced all 1,129 samples of a three-dimensional return within 6 × 10⁻¹⁵. The imitation required a very broad profile. Measuring along one additional direction distinguished the tested cases.

Four receivers also recovered the dimension in all 768 noiseless trials with an unknown launch position and a compact, nonnegative source. With 1% relative measurement errors, accuracy fell to 51%. A carefully prepared source with both signs can defeat the inference.

An observer can sometimes measure how many directions a signal explores. Explaining why that number should be three requires an additional physical condition.

## 6. Do energy, matter and relativistic time follow?

To test this we allowed waves to move over both one-step and five-step links. Five Y moves leave the counter unchanged. We could vary the strength of those longer links, changing the speed of waves while preserving the arithmetic.

We could also change the time update to conserve a particular energy exactly while preserving the multiplication results. This freedom shows that the arithmetic alone does not select a unique energy law.

**Matter requires stability.** We launched packets and measured how tightly the differences between their five internal amplitudes stayed concentrated. Stronger packets in one family spread much more slowly. Eight of sixteen passed all the initial confinement tests.

![](art/focus.svg)

We repeated seven of the successes in larger boxes for twice as long. None passed all the original limits. Five retained a concentrated center while their outer regions spread. Some width measurements still depended on the box size. The energy difference between a packet and its oscillating background crossed zero even while the center remained visible. We cannot yet assign the packet a stable positive mass.

**Relativistic time requires agreement between clocks.** A clock moving at speed v should slow according to a common limiting speed c.

    moving rate / rest rate = √(1 − v²/c²)

Two prepared oscillations agreed with this prediction to within 0.1% in selected fine-grid experiments. Their launch already used a relativistic transformation. In freely prepared localized waves, changing the shape could change a clock’s measured rate even at matched energy, velocity and central amplitude. Reproducing the expected rate for selected clocks leaves the universality of time open.

## 7. Can a field with an inverse-square gradient produce gravity?

We prepared a background that alternates sign between neighboring positions and reverses sign every four ticks. At two tuned choices of step and link strength, its response to a steady external source approached the three-dimensional Poisson equation. A source of strength Q then gives a change in the field Φ with the approximate form

    Φ(r) ≈ Q/(4πc²r)
    −dΦ/dr ≈ Q/(4πc²r²)

The speed coefficient comes from the links. We fitted no amplitude to the radial profile. Three extended dimensions were already part of this calculation.

The size of the world mattered. In one measurement the gradient error fell from 31.72% to 0.259% when we increased the period from 400 to 800 sites per side. Returning waves contaminated the smaller box. A separate narrow instability moved to longer wavelengths when we shortened the time step. A larger grid by itself cannot settle whether a measurement is reliable.

We then compared packets moving at nearly identical speeds but different wavelengths. Without the source their trajectories agreed within 0.008 distance units. With it, one bent 4.59 times as much as the other.

![](art/bands.svg)

After calibration, a common static geometry predicted only six of 35 additional bends within 20%. A calculation based on wavelength-dependent propagation predicted all 35. The field therefore produced a convincing spatial profile while the probes disagreed about its effect.

The clocks exposed a related problem. In a long-wavelength test, the two clocks’ fractional responses differed by a factor of 1.335. The changes in their squared frequencies were much closer. For a small change this implies

    Δω/ω ≈ Δ(ω²)/(2ω²).

A lower-frequency clock then shifts more in fractional terms. A common change in the rate of time would shift both by the same fraction. We used that difference to design a revised rule.

## 8. How does multiplication constrain wave motion?

The earlier tests let us change the physics while keeping the arithmetic fixed. Is there any prediction the arithmetic forces us to make?

Consider the same moves with a counter of size m. A counter harmonic r is a wave that advances by a fraction r/m of a cycle each time z increases by one. Take five steps on each side of a square. The multiplication rule shifts z by 25. The wave gains a phase

    phase around the square = 2π × 25r/m.

Give each five-step link a large energy cost for a difference between its endpoints. A wave of zero cost must agree across every such link. After going around a square, it must therefore equal its starting value. For a nonzero wave this requires

    m divides 25r.

For m = 9, neither r = 1 nor r = 2 qualifies. For m = 25, both qualify. This is a necessary condition. One must also check that the wave fits around the entire periodic space. On our 25-state grid a wave constant on every fifth column and zero on the others works at zero transverse momentum for both harmonics.

**A physical prediction needs an energy law.** Write L for a weighted sum of differences from neighbors. Let ε set both the site spacing and the tick duration to 0.2ε in the units of the observer. Choose link weights

    one step     K = 0.208909 ε²
    five steps   J = 1.208909 − K.

As ε decreases, the short links weaken. A wave that still costs a finite amount on the long links oscillates ever faster in the observer’s units. The loop condition determines which waves can avoid this cost. The two nine-state waves could not reach 0.68 times the reference speed along w in our tests. The two 25-state waves could.

There are two different experiments here. Enlarging a box keeps the local physics fixed and delays returning signals. Decreasing ε changes the relative strength of the links. A larger box cannot change the phase around an elementary square.

## 9. Can one revised law support clocks and arithmetic?

We chose a new interaction after the earlier clocks disagreed. To give waves a common fractional frequency shift, we wanted a field that changes the strength of spatial differences. If that field also evolves, the same interaction produces a source for it.

Start with the alternating background in section 7. Its amplitude follows an eight-tick cycle with successive values A, B, −B, −A, −A, −B, B, A, where A ≈ 84.79 and B ≈ 35.21. We replaced the logarithmic force near each of these four values by its tangent line. Within one amplitude unit, the deviation u obeys

    (u_next − 2u + u_previous) / 0.04
    = a u − Lu − ∂ΔV/∂u

Here a = 0.2 ln|background| − 0.8. The denominator is the microscopic squared tick. The conversion to observer time uses ε. This rule holds only while the field stays inside those neighborhoods.

Let P average over z. Smooth that mean to remove an alternating pattern, and call the result S. Let v include both the smoothed mean and the part varying with z. For link weights cᵢⱼ from section 8, use

    S = (I − L/[12(K+J)]) Pu       v = u − Pu + S
    Mᵢ = ½ Σⱼ cᵢⱼ (vᵢ − vⱼ)²
    ΔV = −0.001 Σᵢ [Sᵢ / √(ε² + Sᵢ²)] Mᵢ.

The derivative acting on S produces a source proportional to local energy in spatial differences. The derivative acting on M changes the wave speed. At a weak uniform S the leading fractional rate shift for slow waves at fixed momentum is approximately −0.001 S/ε. Two different oscillations on the 25-state graph generated a mean field and experienced a returning phase change without external forcing.

This construction adds a force, a saturation scale and a prepared background. A field can have kinetic energy at an instant when all its spatial differences vanish. A source tied to M therefore needs an additional test before we can identify it with total energy.

## 10. Does the arithmetic survive in the slow waves?

A successful calculation can be misleading. When only fifth steps act on the 25-state graph, relabeling the counters can remove the twist entirely. In one preparation a flat graph reproduced the whole observed signal when we gave the second sender a phase proportional to its input times the column number. The preparation already contained the spatial pattern the receiver was looking for.

We tested a different preparation in the revised law. Repeat a five-site pattern in x, y, w and z. All fifth steps leave it unchanged. The weak one-step links now determine how the pattern spreads. Write δ = 2π/5.

* A chooses column a on row zero and writes 0.1ε at z = 0 modulo five.
* B writes 0.1ε cos[δ(bz+w)] across row two. Every column gets the same signal.

These two inputs occupy different rows. Neither sender knows the other input. The receiver divides deviations by ε and measures two wave components, one varying along x and one varying along both x and w.

    F(k,l) = average of (u/ε) exp[−iδ(kx+lw)]
    D = F(1,1) × complex conjugate of F(1,0).

Why should this give a product? Moving A from column zero to a preserves the links if we also add ay to z. On row two that changes B’s phase by 2ab units. Shifting w by −2ab cancels this change. The two measured components acquire the same x shift, which cancels in D. What remains is a phase of 2δab relative to the column-zero experiment.

Reflection makes the column-zero value real. Doubling the phase removes its possible minus sign. We divide by δ, round to the nearest integer and multiply by four, the inverse of four modulo five.

**The symmetry allows silence.** At observer time 0.8, both components exceeded 10⁻¹² in normalized units in all 200 cases across eight scales. Every product was correct. All 288 missing-input or disabled-interaction controls were silent. Reversing the twist reversed the product. Removing it gave zero.

## 11. Could an observer actually read the answer?

The detector in section 10 needs a controlled wave phase and averages over a whole repeating pattern. The choice of units matters too. A fixed normalized signal has physical amplitude proportional to ε.

![](art/bits.svg)

We rounded the 25 measured averages in physical units to multiples of 2 raised to the power −k. Each component had to exceed one rounding step. At ε = 1/128 and time 0.8, k = 36 left every answer blank. At k = 41 all 25 products were correct and every control was silent. Waiting until time 1.6 reduced the first successful k to 38. These counts assume ideal averaging and background removal.

At k = 60 the threshold was so low that 25 controls triggered in the first measurement at the finest scale. This exposed residual errors in the numerical calculation. We cannot infer arbitrarily precise measurements from these simulations.

**Does the signal disappear in the limiting equation?** We checked this separately with a simpler input. A sends a cosine along z and B sends a cosine along z+w on row b. For b = 0 the inputs overlap. For this preparation a bound on the series expansion of the limiting dynamics gives a minimum normalized amplitude above 4.815 × 10⁻¹⁰ at time 0.8. Independent numerical integration gave 4.816 × 10⁻¹⁰. That proof applies to the simpler preparation.

One receiver at a fixed transverse position recovered at most 13 of 25 products with the same simple phase rule. Adding a weak reference wave to the disjoint experiment allowed the receiver to change its coordinate origin. Changing only the reference phase by one fifth of a turn shifted all 25 answers. A shared phase standard remains part of the experiment.

## 12. Do all the waves experience one time and one gravity?

For a slow wave with rest frequency Ω₀, momentum p and limiting speed c, the target dispersion and the rate along its trajectory are

    Ω² = Ω₀² + c²|p|²
    (Ω − p·v)/Ω₀ = √(1 − |v|²/c²).

The second equation follows from the first when v is the momentum derivative of Ω. Measuring it tests how closely a prepared packet follows that dispersion. It does not independently establish the behavior of every possible clock.

![](art/speeds.svg)

We evolved localized weak packets in three counter harmonics along x, y, w and a diagonal. For this test |p| grew as 1/√ε, so the wavelength still spanned increasingly many sites. The twelve measured speeds ranged from 94.45% to 98.43% of c at ε = 1/8 and from 99.28% to 99.80% at 1/64. These are freely spreading linear waves.

In a separate axial test near 0.68c, two moving clocks ran at 0.73262 of their rest rates at ε = 1/8. The measured speeds predicted 0.73338. A stricter test asks how the packets accelerate in a prescribed weak gradient. If only the local time rate changes by a fractional amount −φ, the longitudinal prediction is

    acceleration / (gradient of φ) = c² − 2v².

At ε = 1/8 we measured 0.08525 against 0.09068 predicted, about 6% low. At 1/16 the discrepancy fell to 1.6%. The independent prediction from the actual wave dispersion was closer at both scales. A force generated by freely moving matter still needs to reproduce the clock and trajectory measurements together.

## 13. Could gravity and stable matter select three dimensions?

One proposed test is to require a field that reaches large distances. In the oscillating model, each extra axis increases the total strength of a site’s connections if we keep the individual strengths fixed. With the parameters chosen for three dimensions, the slow oscillation has a frequency gap in two dimensions and grows exponentially in four.

Dividing the same total connection strength among the axes removes that distinction. We obtained the long-range response in every tested dimension from two to six. Also, a fourth direction that closes on itself over a short distance can become difficult to detect.

![](art/dimension.svg)

A stricter test asks whether a localized wave can bind itself. Suppose its field responds linearly and remains unscreened. In d spatial dimensions its distant gradient falls as r raised to the power 1−d. The total field energy at large radii is finite only if d exceeds two.

Now broaden the wave by a factor R while keeping its integrated intensity fixed. In a simplified model the energy cost K of spatial variation scales as 1/R². The attraction scales as 1/R raised to the power d−2. With positive constants A and B,

    E(R) = A/R² − B/R^(d−2).

At a stationary width the second derivative with respect to log R is 2(4−d)K. A positive value means that a small change in width costs energy. It requires d below four. Together the two requirements give **d = 3**.

**The conclusion depends on linearity.** The original local force also produces a positive term proportional to the fourth power of the slowly varying field in its effective energy. Keeping that term allows finite field energy and a restoring response to width changes even in two dimensions. Both calculations concern reduced models. Neither proves that a stable particle exists in the full dynamics.

## 14. Does the universe compute?

We have one precise connection between arithmetic and physics. The product of two step counts determines the shift around a loop. If changing a wave across an edge costs energy, that shift excludes certain waves from the low-frequency spectrum. The same transformation also determines the phase of a measurable product. This is a testable constraint on a family of models.

**What is supplied?** We chose the graph, its extended directions, its update order, the energy of a spatial difference, the strength of each link and the oscillating state. A clock and a receiver require additional preparation. The experiments show how an observer could infer some properties of this world. They do not explain why a world with these rules exists.

**What could rule the model out?** In the revised law a positive source accumulates in the spatially uniform part of the mean field. A finite periodic world has no boundary through which it can escape. At exact critical tuning a mathematical argument shows that any nonzero counter-dependent excitation must eventually drive the system outside the region where we defined the tangent-line rule. A compact excitation left that region after 13,817 ticks in one test. Doubling one length delayed the exit to 19,913 ticks.

This is a stronger limitation than a discrepancy in one clock. It concerns the long-term consistency of the proposed state. The result assumes exact tuning and finite volume. It does not predict the lifetime of a localized wave in infinite space.

**A possible repair** adds ½μ² Σᵢ Sᵢ² to the potential. This weak restoring force limits accumulation and shortens the range of attraction. In a five-state variant we chose μ inversely proportional to the box length. We found bounded extended waves and a static force within 2.4% of the inverse-square target for compact sources at separations of 72 to 143 sites in a box of side 1,280.

The repair depends explicitly on the size of the world. The next test must use one set of parameters for a localized source, two moving clocks and the arithmetic signal while varying the box size and observation time independently.

A theory in which computation gives rise to spacetime would also have to derive the causal structure and explain why observers see three spatial dimensions. Our simulations have yet to do either. They give no direct evidence that light constitutes space, that information by itself gravitates or that our universe runs this calculation.
