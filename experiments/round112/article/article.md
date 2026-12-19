---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** One simulated field can multiply numbers modulo five and generate a source whose spatial pattern carries the answer, yet two waves moving at the same speed can accelerate differently, so the model fails a basic test of universal gravity.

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

## 8. Can the same rule generate a source and respond to it?

For this test we changed the interaction explicitly. At each position, average the five counter amplitudes. Call the part left after subtracting this mean w. Call the smoothed mean S. Write L for the sum of differences from neighbors, weighted by κ ≈ 0.209 at one step and 1 at five steps. Applying I − L/[12(1+κ)] to the mean removes the alternating background. Add one term to the potential energy and use its negative derivative as an extra force.

    ΔV = −γ Σᵢ Sᵢ wᵢ (Lw)ᵢ,    γ = 0.001

Why this term? It makes the mean field sensitive to differences between neighboring waves. By the same differentiation it changes how those waves propagate through the mean field. We chose this interaction. Arithmetic alone gives no reason to prefer it.

**What generates the source?** Its spatial sum is γ times the sum of wᵢ(Lw)ᵢ. This is twice γ times the energy in spatial differences of w. Eighteen localized wave tests produced the predicted positive contribution with no external source. A wave with energy entirely in the mean has w = 0 and contributes nothing through this term.

**Does the answer itself add to the source?** The revised update still produced the correct product at tick two in all 300 primary trials, including controls with reversed or disabled counter shifts. It allows two links of influence per tick, and the launch used both one-step and five-step links.

We isolated the new source in those same records. Its first spatial Fourier component carried the correct product phase in all 300 trials when the detector knew the origin. Another 100 trials with new wavelengths and twists agreed.

At that update, the source summed over space equaled the sum from separate launches. The cross term canceled because the frequencies differed. At the next state, the total became sensitive to the interaction. With calibration, later totals distinguished zero, ±1 and ±2. Reflection symmetry makes the sign impossible to recover from these totals alone. This does not establish that information has gravitational mass.

**What happens to the clocks?** In a weak, nearly uniform field, a mode with spatial eigenvalue λ approximately obeys

    ω² ≈ (1 − 2γS)λ,    Δω/ω ≈ −γS.

The calculated fractional shift at fixed momentum was within 0.2% of that prediction in all ten long-wavelength cases. Would this agreement extend to motion?

## 9. Do the waves experience one geometry?

A common geometry should describe clock rates and trajectories together. We tested a specific weak-field model in which local time runs at a factor 1−γS and spatial distances are unchanged. In units with limiting speed one, it predicts the acceleration along a wave’s direction of motion,

    acceleration / (γ × field gradient) = 1 − 2v².

At speed 0.68 that gives +0.0752. We evolved two weak wave packets in a prescribed gradient, reversed its sign, and compared both with free motion. We measured acceleration after the field stopped increasing.

![](art/axial.svg)

Both accelerations had the opposite sign from the prediction. These were simulations of small disturbances with a fixed background. The source could not react to the packets.

**Why did the clocks agree more closely than the trajectories?** A clock measures a frequency. Motion also depends on how that frequency varies with momentum. If ω is frequency and p is momentum, then

    velocity = dω/dp.

At a smooth minimum and maximum of the same periodic frequency curve, velocity is zero. A common fractional frequency shift pushes momentum in the same direction at both points. The curve bends upward at the minimum and downward at the maximum. The velocities therefore change in opposite directions. Any theory that gives observers a universal geometry must explain why they cannot use both kinds of waves as equivalent probes.

Changing the spatial update to improve its long-wavelength accuracy restored the predicted sign at 0.68 in the calculation. One mode failed again at 0.69. The revised spatial update reaches 25 steps along an axis.

## 10. Could gravity and stable matter select three dimensions?

One proposed test is to require a field that reaches large distances. In the oscillating model, each extra axis increases the total strength of a site’s connections if we keep the individual strengths fixed. With the parameters chosen for three dimensions, the slow oscillation has a frequency gap in two dimensions and grows exponentially in four.

Dividing the same total connection strength among the axes removes that distinction. We obtained the long-range response in every tested dimension from two to six. Also, a fourth direction that closes on itself over a short distance can become difficult to detect.

![](art/dimension.svg)

A stricter test asks whether a localized wave can bind itself. Suppose its field responds linearly and remains unscreened. In d spatial dimensions its distant gradient falls as r raised to the power 1−d. The total field energy at large radii is finite only if d exceeds two.

Now broaden the wave by a factor R while keeping its integrated intensity fixed. In a simplified model the energy cost K of spatial variation scales as 1/R². The attraction scales as 1/R raised to the power d−2. With positive constants A and B,

    E(R) = A/R² − B/R^(d−2).

At a stationary width the second derivative with respect to log R is 2(4−d)K. A positive value means that a small change in width costs energy. It requires d below four. Together the two requirements give **d = 3**.

**The conclusion depends on linearity.** The original local force also produces a positive term proportional to the fourth power of the slowly varying field in its effective energy. Keeping that term allows finite field energy and a restoring response to width changes even in two dimensions. Both calculations concern reduced models. Neither proves that a stable particle exists in the full dynamics.

## 11. Does the universe compute?

The strongest result is specific. In one model, the same interaction that changes the rate of a wave also creates a source whose spatial pattern records a modular product. The algebra predicts how reversing a path changes that product. The dynamics determine whether anyone can measure it.

The stronger hypothesis needs more. Our graph already has three extended directions. Its time step, nonlinear force and observer equipment were supplied. A concentrated wave can spread, and two probes can disagree about acceleration. The experiments use several preparations and rule variants. No single simulation has generated all seven physical properties from arithmetic.

There is also a reason to simulate larger spaces. In a separate test, the root mean square amplitude of a neutral perturbation grew by a factor of about 8.8 over 32,768 ticks at a wavelength of 1,800 sites with a mean offset of 0.04. The new term vanishes when all five counter values agree, so it leaves this instability intact. A smaller box can exclude the unstable wavelength entirely.

**Can one wave change another wave’s clock without external forcing?** We launched two packets separately and together. An early phase change of about six parts in ten trillion radians matched the predicted internal coupling. It occurred within the short range of the added interaction. Later the packets overlapped, and most of the measured phase change persisted even with the new coupling removed. This test leaves long-range attraction unresolved.

A strong launch also exposed a stability problem. In a calculation with a wave localized along one direction, the peak amplitude exceeded one million after 45 ticks. Replacing S in the interaction by S/√(1+S²) kept the peak below 177 for 1,600 ticks. This adds a scale to the theory. This substitution can also make the integrated source negative. Assigning each link’s squared difference equally to its two endpoints restores positivity and kept the peak below 177 in the same test. Whether this revision preserves localization and motion remains open.

The next decisive test is to follow two different clocks through a field created by a freely evolving source, before the three waves overlap. One set of coefficients must predict both rates and trajectories.

*These are mathematical calculations and simulations. They provide no direct observation of the microscopic structure of our universe.*
