---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** Two simulated waves carrying separate numbers produced their product modulo five when they met, but the same arithmetic allowed different dimensions, wave speeds and clock responses, leaving the physical laws underdetermined.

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

The variable distance also reveals information about b through the meeting time. We tested that loophole in a revised model with one-step and five-step links. Five different separations took the same number of steps to cross. The receiver still read all 25 products at tick two.

## 4. What does the receiver need to know?

A phase measures a wave’s position within its cycle. In the first experiment a change in launch phase could look exactly like a different product. Even the entire time history of the counter average could preserve the ambiguity.

We therefore let the two senders choose independent, unknown phases. Sender A transmitted two additional reference waves from columns 20 and 35. Both columns have remainder zero, and all three A waves start at the same phase. B has its own phase.

The receiver sums over the transverse positions and averages over the counter. Over the full length, A sends 4, 34 and −26 cycles in its three columns. B sends 3. The nonlinear interaction produces a component at twice each A frequency minus the B frequency. Over one fifth of the length these components make 1, 13 and −11 cycles. The sign identifies the direction in which phase is measured. Write φ for the measured phase at each frequency.

    2φ₁ − φ₁₃ − φ₋₁₁ ≈ 2πab/5  (mod 2π)

The common launch phase cancels because 2−1−1 = 0. The receiver’s origin cancels because 2×1−13−(−11) = 0. Only column a contributes a product shift.

![](art/phases.svg)

All 200 products at eight new wavelengths were correct. The original two-frequency reading on those same signals got 40 right. An independent calculation bounds the three-frequency phase error below 0.283 radians for every wavelength divisible by 12 and at least 36 sites under these launch assumptions. The decision boundary is π/5, about 0.628 radians.

**Missing references exposed a failure.** The detector initially reported an answer in 442 of 600 trials missing one or both references. Other harmonics leaked into the measured frequencies. Requiring the weakest measured amplitude to exceed half the strongest eliminated those false readings. Allowing the three A waves to start at unrelated phases still broke the calculation. In a separate 25-pair control only five answers were right.

**Can a receiver correct phase drift at first contact?** Sometimes different products are indistinguishable. Suppose the first sender adds one fifth of a turn per column. For b = 1, every input a now gives exactly the same summed record through tick seven as a coherent launch with a = 0. Moving the data column and relabeling the counter leaves the summed measurement unchanged until the waves can interact with the references. This ambiguity survives perfect measurement.

Even a drift of 0.008 radians per site made all 100 tested answers wrong. Setting the phase of the reference at column 35 using its equivalent position −15 on the ring restored all 100. This changes the transmitted signal. The sender must control the relative phases.

**Later interactions can reveal the difference.** We compared 84 possible signals with four nonzero values of b and five possible phase slopes. By tick 20, every pair with different products differed by more than twice a measurement error of 10⁻¹². With an error of 10⁻⁹, 20 signals still had ambiguous alternatives at tick 24. This test gives the observer a library of known signals and fixes the other launch conditions.

**Communication also costs time.** In the earlier two-wave experiment the field encoded the product within six ticks. A receiver collecting 1,200 spatial sums over the original graph could take until tick 3,618 to obtain all the data. Learning the wavelength first and combining later readings along the way reduced this to 697–1,213 ticks in the tested cases. Both schedules assume extra devices with clocks, memory and arithmetic. The wave has yet to supply those devices.

## 5. Can the same observations tell us why space has three dimensions?

The number of states reachable within distance r gives one definition of dimension. If doubling r multiplies that count by eight, the growth is three-dimensional at that scale.

    d(r) = log₂[V(2r)/V(r)]

The update also defines a causal order. A disturbance can affect only neighboring sites in one tick. Counting the first possible arrival measures distance in edges, although a weak first signal can fall below a detector’s precision. The model supplies the tick and the connections at the outset.

We tested an observer who knows only the return of a disturbance to its starting point. On a prepared oscillating background with a known point source, the inferred dimension was within 0.006 of two, three or four in all 15 primary tests.

![](art/returnaxes.svg)

When we allowed the source and detector to have a specially chosen spatial profile, a two-dimensional system reproduced all 1,129 samples of a three-dimensional return within 6 × 10⁻¹⁵. The imitation required a very broad profile. Measuring along one additional direction distinguished the tested cases.

The algebra offers a conditional explanation. If the output of every oriented rectangle must transform like a spatial vector under every proper rotation of the lattice, a nonzero bilinear alternating rule of this type works only in three dimensions. The cross product provides it. Giving each coordinate plane its own independent counter works in every dimension above one. We need a physical reason to favor the vector rule.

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

We also tested a modified local force and a source surrounded by a compensating negative shell. With a spatial average that removes the alternating signal, all 225 trials reported both a correct product and an accurate gradient in the same observation window. The worst root mean square gradient error was 0.407%.

![](art/combined.svg)

An inverse-square gradient is only one requirement. Would different bodies moving through it follow the same geometry?

On the tuned lattice two packets traveled at nearly identical speeds with different wavelengths. Their paths without a source agreed to within 0.008 distance units. With the source present, one bent 4.59 times as much as the other.

![](art/bands.svg)

We compared a common static geometry with a prediction based on dispersion, the dependence of wave frequency on wavelength. We accounted for the field sampled across each packet’s width. After one calibration, the common geometry predicted six of 35 new deflections within 20%. Dispersion predicted all 35. Without calibration the dispersion calculation passed 15.

That rules out the specific common response we tested. The field also exists when all counter copies agree, a condition that makes the arithmetic shift invisible. We have no evidence that multiplication causes the inverse-square field or that information alone supplies gravitational mass.

## 8. Does the universe compute?

A physical calculation needs an operation, a mechanism that makes the result observable and an observer able to distinguish it. We can now identify all three in the collision experiment. The order of moves supplies the product. The nonlinear interaction transfers it to wave phases. The receiver removes two unknown common launch phases using references carried inside the same field.

The stronger proposal remains open. The experiments used several preparations and, in some cases, different forces and time updates. No single tested rule has selected three dimensions, generated universal clocks, produced stable matter and made every probe respond to one geometry.

The next decisive test is to hold the rule fixed and ask whether the waves themselves can form the clocks, sources and detectors that the current experiments supply externally.

*These are calculations and simulations of mathematical models. They are not observations of our universe.*
