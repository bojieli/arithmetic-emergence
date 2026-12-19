---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while explaining why we observe three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** One rule on a Heisenberg-group lattice ties arithmetic to physics in a precise sense, though it does not produce it: addition appears as a charge conserved modulo five, which is the dual of a repeating symmetry the rule assumes, multiplication as a magnetic flux, and the resting clock rates are that flux’s lowest energy levels. Its smooth limit is an exactly relativistic theory of scalar fields, in which the slowdown of a moving clock is a theorem rather than a measurement, and the lattice’s departure from it falls as the fourth power of the spacing over seven spacings of the rule’s own symmetry relations, while an exactly boosted bound object keeps relativistic time to better than one part in ten million. The single long-range force is carried by that theory’s dilaton, which fixes the gravitational constant with no free parameter and makes gravitational charge equal total energy for a bound object, an identity the same quantum correction later spoils, but which also makes the bending of light provably zero for every theory of this kind, where observation requires very nearly the opposite. Three spatial dimensions is selected by three properties of this rule rather than derived, and the selection survives on full grids: two dimensions localizes nothing at all, four destroys an object pushed below its threshold, and three both makes the objects we solved for and lets two of them merge into a third. Matter does form by itself from disorder, at the predicted rate and into the predicted family. What finally rules the model out is not observation but its own quantum behaviour: the flat direction that keeps the force long-ranged does not survive one loop, and the same correction that at last predicts the gravitational constant also gives the mediator a mass whose product with that constant is a pure number, so the force’s range is a fixed multiple of the Planck length.

## 1. What can light tell us about space?

**Hypothesis.** Arithmetic and physics are two observable consequences of the same underlying transformations. A strong version of this idea says that discovering those transformations should let an observer predict the physical laws.

[The paper that motivated this question](https://zenodo.org/records/24616012) constructs an electromagnetic field that repeats on a closed space. Start with the three-dimensional surface of a four-dimensional ball. Treat groups of 120 symmetry-related points as a single point. The resulting space is called the Poincaré homology sphere. Its geometry lets light circulate without mirrors.

**What does the light itself reveal?** We added a small electromagnetic pulse and measured what came back to the launch point. We compared four closed spaces using Maxwell’s equations.

![](art/echoes.svg)

The prism and Poincaré spaces have equal volume and local curvature. The signal returns fully at the same time T in both. The first echoes arrive at T/30 and T/5. Measuring the first echo distinguishes spaces that the full return leaves indistinguishable.

The construction assumes a distance rule and a time coordinate. To investigate whether transformations can explain those assumptions, we need a model where we can change them separately.

## 2. How can the same operations produce addition and multiplication?

Imagine a system in which an experimenter can perform reversible steps. Repeating the same step T first a times and then b times gives addition.

    Tᵃ Tᵇ = Tᵃ⁺ᵇ

For multiplication, give each position an internal counter z. Moving east increases the coordinate x by one. Moving north increases y by one and adds the current value of x to the counter. Reversing a move undoes its effect.

    X(x,y,z) = (x+1,y,z)
    Y(x,y,z) = (x,y+1,z+x)

Go east a steps, north b steps, west a steps and south b steps. The position returns to its start. The forward north steps each add x+a and the reverse steps each subtract x.

    Change in z = b(x+a) − bx = ab

![](art/rectangle.svg)

The product comes from the difference between the two orders of performing moves. With unbounded integer labels and signed steps this is ordinary integer multiplication. In our principal simulations the counter wraps after five states. We can distinguish products only by their remainders modulo five.

**What each half of this is worth.** The two halves are not on the same footing, and it is better to separate them now than to let the pairing flatter the weaker one. The multiplication is the substantial half, though not because it is conjured from nothing: the rule's own composition law contains the product of two coordinates explicitly, so a product is there from the start just as addition is. What the model does with it is the part worth claiming. The product reappears as the phase picked up on going around a rectangle — as the failure of two steps to commute — and so as something measurable, a flux, rather than a label. That is a correspondence between arithmetic we wrote down and a physical quantity, which is a weaker and more honest description than producing arithmetic from physics. The addition is weaker than it looks. A quantity conserved modulo five that adds when excitations combine is what any system with a five-fold repeating symmetry has: the conserved label is the symmetry's character, and characters multiply, which is exactly what makes the labels add. Read strictly, "addition is conserved" is a statement about the dual of a symmetry we installed ourselves by making the couplings repeat. A crystal calls the same thing momentum, and calls the interaction that sends two and two to minus one umklapp.

What survives that objection is narrower and still worth having. A conserved label that adds modulo five is generic; one that adds modulo five and *not* exactly is not. The interaction permits three charges of one and one of two to combine into nothing, which an exactly additive law with the obvious labels would forbid. That single process is not quite the witness it looks like, though: a continuous symmetry assigning the second label minus three times the first would also allow it, and allow it exactly. It takes a second process, one that forces the labels to close back on themselves, before the five-fold symmetry is pinned down and the continuous alternative is excluded. The honest claim is therefore about the family of allowed processes together, not about any one of them. That family we have now determined. Because the coupling matrix is non-zero in every one of the five sectors the counter label divides it into, the interaction contains every quartic process whose labels sum to a multiple of five, and no process whose labels do not. Searching over all the continuous assignments one could try, none survives the whole family: a symmetry that permits the first process always forbids another that the interaction also contains. So the five-fold symmetry is exact and the continuous alternative is excluded — which is what we wanted to say, though not by the argument we first gave for it. What it does not do is perform addition. Combining labels a and b leaves a final state of total label a+b spread over as many excitations as the dynamics likes, and no object carrying the label a+b need appear at all. A further reduction comes from the rule's own symmetry: we computed the complete symmetry group of the twenty-five-component operator and found it of order twenty, larger than the translations alone, with the extra elements exchanging a label and its negative. The five classes are therefore really three — zero, plus or minus one, plus or minus two — and what remains additive for the full group is a pair of signs rather than a fifth root of unity.

**Can the product become another input?** A rectangular trip changes only the counter. Two such changes commute. Repeating the same four-operation procedure on those outputs therefore gives zero. We need a way to transfer the result back to an operation that changes position. One solution uses three integer registers and allows permutations of their roles. Adding a multiple of one register into another can then produce a reusable product. The extra permission to exchange roles matters.

**What does a prime change?** Suppose a counter wraps at n. Can a rectangle whose side lengths lie between 1 and n−1 leave the counter unchanged? At n = 6, a 2 by 3 rectangle does. At n = 5 none can. In general, a return means that n divides ab. Such a rectangle exists exactly when n is composite. This tests a counter size that we supply. It gives no prediction of where the next prime occurs.

## 3. Can an observer discover that arithmetic?

Replace the electromagnetic field with a simpler real wave. A number at each site and counter label describes the displacement. The wave has no electromagnetic polarization. Each update depends on the previous two values, differences with neighboring values and an optional interaction between waves.

    u(next) = 2u(now) − u(previous) + h² × force(now)

Here h is the time step. The graph specifies which neighbors can exchange signals. The counter average describes one wave. Deviations from it describe waves that vary around the counter.

**Hide the labels.** Give each site its own names for the counter states. Excite two labels at one position with equal and opposite pulses. One step east and one step north, a detector measures how much the arriving values vary around their mean. The routes east then north and north then east can bring pulses to different labels.

The readings from every pair of starting labels revealed the cycle lengths of a trip around a square in all 570 simulated scans. But a cycle and its reverse have the same length.

![](art/corners.svg)

**The missing measurement.** Send opposite pulses from two neighbors to one receiver. They cancel if they arrive at the same label. Repeated comparisons let observers at different positions agree on which labels correspond.

If every square at a corner performs the same oriented operation P there, moving to the next corner preserves that operation under the measured correspondence. Tiling a rectangle cancels the interior edges. Its boundary performs P exactly ab times. This test passed on 29 networks across 270,656 overlapping rectangle checks. It requires controlled resets, synchronized readings and access to the region.

## 4. Can the arithmetic predict something the detector has never measured?

Suppose the local measurement reveals a cycle of length five. Launch a positive pulse on one label and an equal negative pulse on the next. Place a second receiver four steps east and one step north.

There are five ways to choose where the northward step occurs. Suppose these are the only shortest routes, each has equal weight and the square operations agree. The first signal must be proportional to the sum below, where v is the input pulse and I leaves it unchanged.

    (I + P + P² + P³ + P⁴)v = 0

![](art/paths.svg)

**Prediction.** The receiver sees zero counter contrast on the first possible arrival. A receiver one site closer still sees a pulse. Direct wave simulations confirmed both predictions for cycles of three, five and seven. Reversing the counter advance in alternating columns broke the cancellation.

**Can a wave measurement force the multiplication rule?** Replace the north step’s counter increment x by any function f(x) that repeats every five columns. We still use addition modulo five. A rectangle now changes the counter by

    b × [f(x+a) − f(x)].

Usually the result depends on where the rectangle begins. We looked for a physical condition that would remove that dependence.

Consider a wave that completes one oscillation around the five counter labels. From one row to the next, its phase can advance by zero, one, two, three or four fifths of a cycle. These five patterns repeat every five rows. For each pattern we measured the lowest frequency at which it can oscillate. We used the same strength for each nearest-neighbor spring in the repeating cell.

Of the 3,120 rules that connect all five labels, exactly 20 give the same lowest frequency for every pattern. All 20 have the form

    f(x) = c + sx   modulo five,   with s = 1, 2, 3 or 4.

We verified this by exact polynomial calculations. The closest alternative in a numerical scan split the lowest frequencies by 7.02% of the highest reading.

**What is this cell, mathematically?** The five labels and the two twisted steps generate the Heisenberg group modulo five, a group of order 125 in which the commutator of the two steps is the counter shift. After a Fourier transform in the counter, a wave of pattern r lives on a five by five grid threaded by a uniform magnetic flux of r fifths of a quantum per square, so the rectangle's counter shift ab is the phase a charge picks up around a magnetic area, the effect measured by Aharonov and Bohm. The operator that fixes the frequencies is then the magnetic Laplacian studied by Harper, and the lowest frequency of each pattern is its lowest Landau level. We built that operator independently and the two spectra agree to fifteen digits. The second pattern's resting frequency has the closed form

    m = √((5 − √5)/16) = 0.415626938.

**Does energy single out multiplication?** A different criterion asks which rule keeps every charged wave's lowest frequency above a common threshold. For counter sizes three through thirteen the two multiplication rules are the unique maximizers, by exhaustive search with exact integer certificates. From fifteen through thirty-one, every size we tested admits a better rule, including the primes seventeen, nineteen, twenty-three, twenty-nine and thirty-one. At seventeen the winner is a multiplication rule with two adjacent pairs exchanged. The magnetic picture shows why. The binding pattern of a multiplication rule carries a flux approaching one half, while the lowest level peaks near five twelfths, and the sizes five and seven happen to sit on that plateau. Energy therefore does not select multiplication in general, and the agreement at small sizes was a coincidence of size. Direct wave evolution reproduced the split. For the 20 successful rules, changing the row phase simply shifts which column has the lowest local energy. The frequencies stay the same. The rectangle adds sab, or ab when we count in units of a single square.

**Which assumption matters?** We gave two-column steps the same strength as one-column steps. In the five-column cell each column now couples equally to all four others. Any rearrangement of the columns preserves this coupling. All 120 permutations of the five increments pass the frequency test, including 100 that fail multiplication. The physical symmetry picks out multiplication only with restrictions on how the waves travel.

**Can traveling waves resolve the ambiguity?** For the one- and two-column links they can. But replace the two-column links with three-column links and the ambiguity returns. All 120 permutations now have exactly the same linear frequencies at every wavelength. Even a local detector that records the entire linear echo at its launch site cannot distinguish them.

A finite pulse provides a different measurement. We kept the same interaction at every site and launched a pulse of amplitude a, then repeated it with −a. Adding the returns cancels the linear signal. Dividing by twice the squared amplitude estimates the quadratic response.

    quadratic response ≈ [return(a) + return(−a)] / (2a²)

On grids of 80 and 160 columns, this measurement distinguished all 100 nonmultiplying alternatives from the multiplying rules in the simulation. Exact calculations explain why the difference is hard to see. At very early times the first difference in this response grows as time to the 24th power. At amplitude 0.01 the change in the raw signal can be as small as nine billionths of a displacement unit even at its peak.

On a ten-column grid the distinction disappears altogether. Every rearrangement of the five increments can be undone by relabeling sites while preserving every interaction. A larger world can make a question experimentally answerable even when the local equation stays the same.

**What determines distance?** Give the wave additional links spanning ten sites. The five short routes still arrive first. Replace them with five-site links and the wave can move five east, one west and one north. Now a signal arrives after just three ticks.

The same arithmetic permits both travel times. If an observer defines distance by signal travel time, the available links and their strengths matter. Even the earliest allowed signal may fall below the detection threshold.

## 5. Can the waves multiply two independent inputs?

The arithmetic construction used a rectangular path. Here the senders prepare two waves and let them interact freely. One sender chooses a, the other b. On an m-state counter let δ = 2π/m. The initial field is

    u = 0.06 cos(δax + φ) + 0.2 cos[δ(z + by)].

The receiver knows neither input. It measures the average over all positions and labels. The senders repeat the experiment at evenly spaced initial phases φ. We compare with a second phase scan in which b is zero.

**Why does the answer have to be a product?** If moving north adds qx to the counter, choose k such that qk = b modulo m. Relabeling x by x+k and z by z+by preserves the connections. It introduces the second input while shifting the first wave’s phase by δak. The entire output curve shifts by that amount, with sign determined by the scan direction.

![](art/product.svg)

Here q = 2, m = 5, a = 2 and b = 3. The output is 3 because the inverse of two modulo five is three. Across four counter sizes, all 648 nonzero input combinations produced the predicted remainder. They are related tests of one symmetry.

**Preparation matters.** The signal survived a 1,024-fold refinement when the senders retained a pattern five sites wide. Its physical period shrank by the same factor. When we kept the physical wavelengths fixed, translating by five sites forced the original phase harmonic to vanish. This method requires microscopic control, repeated preparation and global readout.

## 6. Can a wave tell us how many dimensions are large?

The rectangle requires two independent directions. We can add a third step W that leaves the counter unchanged. A fourth works equally well. Counting the states reachable in R steps gives a way to measure the resulting space.

    d(R) = log₂[V(2R)/V(R)]

Here V counts reachable states. If doubling the radius multiplies the count by eight, the observer measures three dimensions at that scale. A compact direction stops contributing once the observer can reach every point on it.

**An independent local measurement.** Apply a pulse F at one site and measure the work W delivered to the wave. Repeat with twice the duration M and half the amplitude. For waves whose frequency is proportional to momentum, doubling the duration roughly halves the range of momenta excited in every direction. The work falls by a factor of 2ᴰ. Each change in force is a quarter as large and there are twice as many changes.

    η = W / Σ(ΔF)²       η ∝ M^(3−D)

![](art/dimension.svg)

Only three large dimensions yield a finite nonzero limiting coefficient for this source. We measured 0.000935437 against a prediction of 0.000935435 in model units. This is the first of two reasons the model offers for three dimensions. The second is unrelated to it — it asks whether orbits in the model’s own attraction are stable, and whether an object of finite energy can sit in an empty exterior — and it selects the same number. It appears in section 26, because it cannot be stated until that attraction has been measured. A compact fourth direction preserved this response. Applying opposite forces at neighboring sites removed it.

**Can the source oscillate by itself?** We increased the inertia at a single site and gave it one initial push. In three dimensions the inferred damping coefficient agreed with the driven result within 0.026%. Two sites moving oppositely changed the scaling again. We supplied the extra inertia.

**Does a bound source meet that requirement?** We tested a cloud that expands and contracts while conserving its total matter content in an imposed trap. In 3D the inferred coefficient fell toward zero as the oscillation slowed. The point-source test distinguishes dimensions under a particular coupling. It does not explain why matter must have that coupling.

## 7. Does time require a shared clock?

For the next test we used the same counter moves with a specific wave equation. Each position stores its two most recent wave values. A spatial operator A combines weighted moves along the graph. The coefficient g repeats every four ticks.

    u(t+1) = g(t mod 4) u(t) − u(t−1) − 0.04 A u(t)

We evaluated A in four local stages. A site advances when each required neighbor can supply the matching stage. A neighbor already one stage ahead supplies its saved value. Two sites without a dependency can update in either order.

**What determines the result?** We ran 18 different schedules on cells with 625 values, including schedules that rarely selected some sites. All 360,000 completed site updates agreed exactly with a synchronized calculation. Using whichever neighbor value was newest broke that agreement.

![](art/order.svg)

The distinction matters. A count of how often a simulator tries to update a site has no physical significance here. The ordered sequence of local changes determines the result.

A consistent starting history matters too. On a ring, stage labels can increase all the way around and wrap back to the first label. In one such initialization every site waited forever. The experiment assumes local memory and an order of dependencies. It recovers neither an arrow of time nor a physical clock rate from arithmetic alone.

## 8. Which quantity is conserved?

Imagine reading a field while some sites have already advanced. Represent two real components by a complex value u. Their rotation gives a local quantity called charge, independent of any interpretation as electric charge.

    qᵢ(t) = Im[conj(uᵢ(t−1)) uᵢ(t)]
    Δqᵢ = Σⱼ wᵢⱼ Im[conj(uᵢ) uⱼ]

For real symmetric neighbor weights w, each contribution at i has an equal and opposite contribution at j. On an uneven observation surface only one end may have updated. Subtracting the transfer already counted at that end restores the balance.

On a 521-site ring, the apparent fractional discrepancy reached 0.00447 in units of initial squared amplitude. Including transfers reduced it below 6.2 × 10⁻¹⁷. The cancellation follows algebraically even with a local force proportional to |u|²u. The arithmetic of the counter is unnecessary for this identity.

**Energy asks a different question.** What quantity generates the changes in the wave? For a stable free mode that advances through angle θ every four ticks of duration h, choose the frequency branch connected to low frequencies. Let J be the enclosed area in normalized position and momentum divided by 2π.

    E = ωJ,       ω = θ/(4h)

![](art/power.svg)

This generates evolution observed once per period. For a specified point launch, 121 readings from a single detector estimated this energy on previously unseen graphs. Interactions can mix modes whose advances add to a full turn. Near such resonances a proposed smooth correction to the free energy becomes unbounded. An emergent energy law must specify which wavelengths, observation times and interactions it covers.

## 9. Can matter form while energy is conserved?

Conservation permits a region to become more tightly bound if another part of the system carries away energy. To test formation we used a slow-wave approximation with a complex matter wave ψ and an attractive field Φ. We set the wave speed to one. The operator ∇² measures spatial variation and N controls the nonlinear response.

    i ∂ψ/∂t = −∇²ψ − Φψ
    ∂²Φ/∂t² = ∇²Φ − N⁶ Φ⁵ + |ψ|²

Two spherical shells began outside radius 25 with no attracting field. The waves generated Φ themselves. We tracked the fraction of wave action, the integral of |ψ|², that remained near the center.

![](art/budget.svg)

At N = 1, the energy remaining in the box became negative. The energy carried away exceeded the positive launch energy. Their sum reproduced the launch energy to about eight parts per million at the end.

    −0.001645705 + 0.003250665 ≈ 0.001604973

At N = 0.25 the central fraction stayed between 41.5% and 48.9% over the final 1,600 time units. With attraction disabled it ranged from 0.14% to 0.23%. A single shell could also concentrate. The two-shell collision was unnecessary.

The shells had a common center and organized inward motion. Spherical symmetry excludes sideways breakup. These assumptions allow us to study capture without having demonstrated spontaneous mobile particles in the microscopic rule.

## 10. Can a denser region coexist with increasing entropy?

A snapshot shows where matter is concentrated. Entropy depends on how many microscopic arrangements could produce the same observations. To test both at once we returned to the counter graph. We selected one oscillating component, making propagation nonlocal, and added a focusing interaction that weakens at high density.

We measured the peak density on every fifth plane, the fraction of total wave power on those planes and the fraction in a band of slowly varying waves on the remaining planes. We grouped nearby readings into bins. Because the two sets of planes are disjoint, we could calculate the fraction of all fields at fixed total power that match all three readings.

    s = ln(fraction of matching states) / number of sites

We began with random waves biased toward low frequencies. On the 20 × 20 × 20 grid, the peak rose from about six times the average to about 28 times the average. In all 12 refined trials the peak grew and the readings became compatible with more microscopic states. Spreading across wave modes outweighed the rarity of the dense peak. At side ten, one of 12 cloud runs passed.

**What did the readings miss?** We reversed the evolution after 40 time units. One change to the relative phase between the two sets of planes preserved every site's density, the energy at intervention and all three readings. With this change all 12 refined runs missed the original coarse state. Without it all 12 returned. A phase change applied equally everywhere also allowed recovery.

This calculation counts states at fixed power. It leaves energy unconstrained in the count. It establishes one way that a growing concentration can coexist with a larger volume of compatible states. Establishing thermodynamic entropy production would require justifying the constraints, the preparation and the measurements.

## 11. Can small concentrations assemble into larger ones?

A chain from dispersed material to durable structures requires several distinct processes. We tested three of them. The first test changes the arithmetic wave equation. The other two use the same radial binding equations as the shell experiment.

**Formation from disorder.** We kept one oscillating component of the counter wave, making propagation nonlocal, and added a focusing interaction that saturates at high density. Each step preserves the sum of squared amplitudes. A uniformly random state at fixed total remains uniformly distributed because both free propagation and the local phase changes preserve that distribution.

We also tried random waves biased toward low frequencies. Dense spots appeared, some exceeding 180 times the mean density. Across 162 runs spanning three starting distributions, three interactions and three sizes, none held 10% of the total in a three-site-wide cube for 16 consecutive steps. The peaks also appeared when we removed the counter twist. A small bound object could escape this test.

**Assembly.** In a separate radial experiment we delayed the arrival of the second shell. We tracked the parts a and b of the wave that came from each shell. Both felt the attraction of the combined wave. Inside a fixed radius the observed density includes interference.

    |a + b|² = |a|² + |b|² + 2 Re[conj(a)b]

With equal shares, the final central concentration exceeded the sum from two separate runs, but the original core fell below the required minimum. With a 70% initial share, the first core and incoming material both persisted, but their combined concentration fell short of the separate sum. Grid refinement and a larger box preserved this split.

**Maintenance.** We repeatedly removed material from an already bound wave. Supplying energy to the attracting field restored the required shape and concentration in zero of eight windows. An external controller replacing lost wave action met the criteria in seven. The distinction follows from the equations. Energy can change the distribution of the matter wave while its total action stays fixed.

These experiments test prerequisites for assembly. They have yet to produce autonomous repair, stars, planets or life.

## 12. How long can a bound wave keep oscillating?

A stable concentration and a stable clock require different evidence. A bound object may lose its oscillation while its center survives. To test that distinction we started with a prepared radial equilibrium and excited a small periodic change in its size.

Near N = 1.083 the matter and attracting field produced outgoing waves of almost equal amplitude and opposite sign at the oscillation frequency ω. The linearized calculation predicts exceptionally weak radiation there.

**What happens at finite amplitude?** Nonlinear interactions multiply waves. The square of an oscillation contains a component at twice the frequency. Its cube contains one at three times the frequency. Cancellation at ω need not cancel either of them.

    cos³(ωt) = [3 cos(ωt) + cos(3ωt)] / 4

In this model, three times the frequency is high enough for a matter wave to propagate away. We infer the frequency from the ratio of energy flow to action flow. Let A measure the oscillation of wave action within radius 10. The escaping matter amplitude scales as A³ at leading order, so its power scales as A⁶. Halving the disturbance should reduce that power by about 64.

**The channel that never closes.** The leak just measured has a threshold: three times the frequency must clear the gap before a matter wave can carry energy away, and the near-cancellation described above removes the contribution at the frequency itself. Neither protection covers the amplitude direction. That direction is exactly flat, so waves along it cost nothing to make at any frequency whatever, and the square of an oscillation always contains a component at twice the frequency. A localized object therefore always has somewhere to leak, however carefully the other channels are closed. The leak is slow, because the object is broad compared with the wavelength it has to radiate into and the suppression is exponential in that ratio. But slow is not zero, and at the amplitudes a calculation can actually resolve — where the object must be wide enough to hold together and still fit the grid — the ratio is not large and the suppression is not severe. These objects are long-lived rather than permanent, and the distinction is not academic: a calculation in a periodic box cannot see it at all, because whatever leaks out comes back.

**And they need a background to exist in.** About the empty state the model has no localized objects of any kind, static or oscillating. Every component is massless there, so nothing confines, and a scaling argument applied to any finite-energy disturbance shows its radius must grow at least in proportion to time. Objects exist only against a nonzero amplitude, which is also what gives them their mass; it is the same fact, met for a third time, that every mass in this model is proportional to the background.

**A faster channel, and an artefact we should name.** Before that slow leak has time to matter, something cruder happens. The amplitude direction is flat, so the background is free to move, and a concentration of energy pulls it down: the uniform amplitude is driven toward zero at a rate set by the mean energy density around it. Every mass in the model is proportional to that amplitude, so as it falls the object swells, and in the end it dissolves. The rate depends on the mean density, and in a calculation of finite extent that means it depends on the size of the box. We measured this. The same object in a box twice as wide held together two and two-thirds times as long, against the two and five-sixths that the argument predicts, and the exponent came out at 1.42 where the argument gives three halves; changing the grid spacing by a factor of four changed the answer not at all, which is what separates a physical effect in the infrared from an artefact of the mesh. Holding the uniform amplitude fixed removed the effect altogether. In the box where the object had dissolved at twelve hundred units of time, it instead survived thirty thousand — twenty-five times as long — with no decay we could measure: the fraction of energy in the core began at 0.8333, ended at 0.8337, and over three hundred samples stayed between 0.8333 and 0.8463, drifting up and down on a slow breathing cycle rather than downward, while the total energy held to five parts in a hundred thousand. The core was detected at every single sample. The same holds in the two larger boxes, at the same value, as it must once the mean density no longer drives anything.

This deserves to be said plainly, because it is not a property of the object. A persistence time measured this way is a property of the volume it was measured in. And in the quantised theory the amplitude is held in place by the very loop that lifts the flat direction, so the drainage does not happen at all; what is left is the slow leak of the previous paragraph, which these calculations therefore do not test.

Two cautions about that last step, which is tidier than the physics. Holding the uniform amplitude fixed by hand is not the same as what the loop does. The loop gives the amplitude mode a mass at every wavelength, and that cuts the long-range attraction at the same stroke as it stops the drainage — so it does not leave the bound objects otherwise untouched, it shortens the force that binds them. A calculation that freezes only the single uniform mode leaves the attraction at every other wavelength exactly as it was. It is a third system, neither the classical one nor the quantum one, and what it isolates is the drainage, not the physical object's fate. The second caution is that the drainage is only an artefact for a single object in otherwise empty space. Spread matter out at some mean density and the same equation gives a draining time equal to the free-fall time of that density, which does not care how large the box is. What the box size controls is the mean density we accidentally chose by putting one object in it.

![](art/leakage.svg)

A calculation of the outgoing wave predicted the measured matter power within 2% in four comparisons at radius 200 over times 1,600 to 2,400. These measurements required preparing the smaller harmonics as well. Simpler initial conditions excited nearby frequencies and obscured the result.

The weakest currents were smaller than the error in the global energy budget. We measured them directly at the detector and compared with a stationary control. The result identifies a loss mechanism for the oscillation. The lifetime of the remnant remains unknown.

## 13. Will a clock set in motion by a collision show relativistic time?

Start with an oscillating wave at rest. Send a separate pulse toward it. Infer its velocity v from its measured trajectory. Use the phase of a matching stationary wave to read elapsed time. No Lorentz transformation enters the preparation.

    Predicted delay = ∫ [1 − √(1 − v²/c²)] dt

Here c is the long-wave speed. Reversing the incoming pulse direction should reverse the motion while preserving the predicted delay.

**The arithmetic lattice.** In a nonlinear version of the counter model, the pulse moved the wave in the expected direction. All 32 interacting launches with nonzero pulse failed the 5% endpoint test under both phase readings. The smallest overlap with the translated stationary profile along the measured line was above 99%.

At one resolution the expected delay was 0.0000052. The central phase gave −0.00574 and the phase of the whole measured line gave +0.000577. A collision can disturb the clock more than the tiny motion-induced effect we seek. This experiment cannot distinguish a failure of the clock from a failure of the underlying spacetime symmetry.

**A separate control with relativistic equations.** We added explicit binding in a continuum theory with Lorentz symmetry. A pulse accelerated a resting object to 0.248c. It retained 98.36% of its charge near its center. Its phase registered 3.827 units of delay against 4.296 predicted. Changing the pulse and extending the flight improved agreement to 98.4% in one comparison.

Agreement depends on launch history and readout. Universal proper time requires different clocks to agree after comparable motion, including a period of undisturbed travel.

## 14. What did we put into the equations, and what did we measure?

The shell and beam experiments used different interactions. Each explains an effect given a particular rule. Combining their results cannot show that a single rule produces gravity.

**Why does the matter field attract?** In section 9 we set the initial field to zero. We kept the interaction energy −g Φ ρ, where ρ = |ψ|² and g was set to one. Varying this one energy term gives both the source of the field and the potential felt by matter. For a weak static field we can neglect the fifth power of Φ.

    −∇²Φ = gρ,       U = −gΦ

In three dimensions a point source of strength M gives a potential U with the following inward force on a unit probe.

    U(r) = −g² M / (4πr),       −dU/dr = −g² M / (4πr²)

Reversing g reverses both the field and the response. Their product keeps the force inward. The inverse square comes from propagation without screening in three spatial dimensions. We assumed those dimensions.

The field built up from zero. The interaction was present from the start. What we could learn from the simulation was whether the waves would stay together long enough for that field to concentrate them. At N = 0.25 over 41% of the wave action remained near the center in the final observation interval. Disabling attraction left less than 0.24% there. This comparison tests retention under the chosen law.

**Why does the beam turn?** We deliberately distinguished waves uniform around the counter from waves varying around it. We chose an interaction allowing the second group to change the speed of the first. The resulting speed was lower nearer the source. In the weak, slowly varying limit, the inward side of a wavefront advances less far. The direction perpendicular to that front turns inward.

The detector measured transverse momentum relative to a source-free run. We imposed no beam trajectory. Before the beam runs a weak-wave calculation predicted an inward angle of 2.346 microradians. We measured 2.945 on the coarser grid and 2.436 on the finer one. Reversing the offset reversed the shift. Halving the coupling reduced it by a factor of four. Two resolutions leave the limiting angle uncertain. This tests scalar refraction. The beam has no electromagnetic polarization.

**Does arithmetic force either effect?** We can keep the arithmetic and the small waves in vacuum fixed while changing the interaction. Section 15 shows how the leading source can vanish. Section 20 shows how to retain the response of resting clocks while reversing the predicted bending. Those alternatives rule out a unique prediction from the counter arithmetic and vacuum waves alone.

## 15. Can a shared response arise without assigning different rules to matter and light?

We gave every counter state one displacement q and one momentum p. Every neighboring pair obeyed the same rule. We used continuous time here to isolate what the interaction contributes. Let f(q) = tanh(q), a bounded function whose slope at zero is one. The energy contains two terms.

    Site energy = exp[2a f(q)] p² / 2
    Link energy = exp[b(f(qᵢ)+f(qⱼ))] (qᵢ−qⱼ)² / 2

The constants a and b determine how the field changes inertia and stiffness. All nine combinations drawn from −1, 0 and 1 have positive energy for nonuniform displacements, the same counter arithmetic and the same linear waves around zero. No term specifies a distance-dependent attraction.

Consider a small wave on a uniform background q = s. Every frequency is multiplied by the same factor.

    ω(s) / ω(0) = exp[(a+b) f(s)]

This is a prediction about a clock at rest. It also tells us how strongly a wave acts on the background. After accounting for the oscillating part of the motion, a wave of energy E produces a leading source proportional to (a+b)E. In a weak static approximation the interaction energy of two distant sources is proportional to

    −(a+b)² E₁ E₂ / distance.

Changing the sign of both couplings leaves the attraction unchanged. Choosing a = −b cancels the leading source entirely. A finite pulse can still reach a detector in that case. Measuring a pulse alone would give a false indication of long-range attraction.

We tested 90 paired settings with positive and negative launches. At the smaller amplitude and time step, the largest absolute error in the source per unit energy was 0.0000103 after removing the oscillatory endpoint contribution.

These calculations assume a gapless scalar wave, positive gradient energy and a slowly varying background. The packet experiment checks the source. It does not measure the mutual orbits of two durable bodies.

## 16. Does the common response survive a small change to the rule?

We kept precisely the same graph, the same free waves and the same energy signs. We changed the displacement used in each link difference. Let Lq at a site be the sum of differences between that site and its neighbors.

    vᵢ = qᵢ + c f(qᵢ) (Lq)ᵢ

Replacing qᵢ−qⱼ by vᵢ−vⱼ still treats all counter states equally. For a vibration with Lq = λq, the fractional frequency shift per unit background now depends on the vibration.

    d ln ω / ds at s = 0 is a + b + cλ.

Consider a = ¼, b = 0 and c = −1/16. A mode with λ below four has a positive response. Above four, the response is negative. Both occur on the same 625-state graph. Their mutual interaction in the static approximation reverses sign.

![](art/slope.svg)

The same effect occurs when the spatial steps commute and the rectangular loop no longer multiplies. The common response in the simpler family follows from how inertia and link stiffness were chosen. Arithmetic alone neither enforces that response nor forbids it.

This comparison provides a way to reject explanations. If two admissible local laws reproduce every free measurement and disagree on the interaction, we need an independent reason to exclude at least one. Choosing the one that agrees with gravity and then reporting that agreement as a prediction would be circular.

## 17. If clocks agree, do objects fall together?

The simpler interaction gave every free frequency the same fractional shift in a uniform field. We kept that interaction and imposed a weak, steady gradient to test how wave packets move. This isolates the response to a known field. A separate experiment is needed to generate that field from a second object.

We released four standing packets. They differed in their pattern around the counter and their oscillation frequency. In each case we measured the acceleration of the center of wave energy. We repeated the experiment with the gradient along W, the direction that leaves the counter untouched, and then along X, one of the directions used for multiplication.

Along W, all four normalized accelerations were within 0.004% of one. Along X, the two lowest-frequency packets gave 0.186 and 0.478. The two excited packets gave −2.720 and −1.140. They accelerated in the opposite direction.

**Where does the sign come from?** A gradient changes momentum. To convert that change into a velocity shift, we also need the slope of velocity against momentum. In this graph some excited waves have a negative slope. A shared frequency shift leaves that slope unconstrained.

Adding strong links that span five sites made the predicted acceleration ratios approach one for long waves. Those links are another physical choice. We next tested whether the unwanted differences could be canceled exactly at low momentum.

## 18. Can the same law support arithmetic and common acceleration?

For the ordinary spring model there is an obstruction. A link can advance a wave in space and rearrange its five labels. A wave uniform across those labels feels the full link. When we average the response over all five oscillation patterns of a charged sector, the rearrangement reduces the link’s contribution to the curvature of squared frequency. Each positive spring adds a discrepancy of the same sign. Increasing the strength of five-step links reduces the fractional discrepancy.

**A different local energy.** Let U be a step in any direction. Combine three displacements that differ by five steps. On the internal counter they perform the same operation.

    D = 0.12 U⁻⁴ + 0.96 U − 0.08 U⁶

The weights sum to one. The weighted displacements and squared displacements both sum to zero. This cancels the leading spatial dependence of the internal motion. A separate five-step term supplies a common spatial response. The negative coefficient is allowed because the total energy can be written as a sum of squares.

We designed this change to restore equal acceleration at long wavelengths. Broad packets in all ten tested bands gave transverse to axial acceleration ratios from 0.99921 to 0.99991. A seven-term version improved the broad-wave result further. Narrow waves still differed by up to 22 percentage points in that version. These releases used an imposed background gradient.

**Can observers still detect multiplication?** The old shortest-path cancellation at four steps east and one north failed. Longer links changed which signal arrived first. We found a different prediction using the three-term rule. Launch opposite pulses on two counter labels, then reverse the launch signs and take the difference between records. At one step north and one step either east or west, exchanging the axes pairs detector labels with exactly opposite readings.

At time one those two detectors distinguished the unit-slope multiplication rule from all 624 alternatives of period five whose north step leaves the counter unchanged at column zero. The proof needs calibrated labels and sufficiently precise readings. It concerns arithmetic modulo five.

## 19. Can one packet change another clock without an imposed field?

We kept the three-term rule and the same field-dependent inertia at every site. The initial displacement was zero everywhere. We launched a planar source and a weaker, stationary oscillating packet by specifying their initial velocities. Both evolved freely. We calibrated the clock by observing the weaker packet in isolation.

For a broad plane of energy per transverse site A, the weak-field approximation predicts a clock shift after the signal travels a distance d. We choose units with long-wave speed one.

    Δτ(t) ≈ −A(t−d)²/4,      t > d

The main run used A = 0.000035 and d = 96. Between times 144 and 192 the predicted change was −0.06048. Comparing runs with opposite probe signs gave −0.060469. At a single site an observer measuring the difference between two counter labels found a delay at all 147 matched crossings across ten clock modes. Repeated crossings share a trajectory. Turning off the interaction eliminated the main delay.

The apparent motion toward the source was more sensitive to the measurement. A direct estimate of the packet center showed motion even in a control where the effect should vanish. Only the paired measurement supported an inward shift. These planes extend across the transverse directions. Their field does not test the inverse-square force of a compact object.

**What changes for a localized source?** We set the displacement to zero and initialized a localized oscillation of width σ = 25 with no wave in the counter average. We computed the first nonlinear contribution to that average, called Q. For a slowly varying field outside a source of energy E, the prediction in three dimensions is

    Q(r) ≈ −E/(4πr),      ∂Q/∂r ≈ E/(4πr²).

Averaged over a time interval centered at 7σ, the measured radial gradients at 3σ, 4σ and 5σ were 1.000, 1.003 and 1.102 times the prediction. The outer result missed our 10% tolerance. Enlarging the box barely changed it. In a follow-up interval centered at 9σ the outer ratio fell to 1.001. The time elapsed since the signal arrived matters. This calculation tested the field around a packet. Section 25 measures mutual acceleration directly under a revised rule.

**Is multiplication necessary for this field?** We changed the north step to add one to the counter at every column. East and north now commute. Traveling around a rectangle leaves the counter unchanged. Subtracting the north coordinate from the counter label turns this graph into five independent spatial grids.

We repeated the comparison with equal initial energy and the same spatial envelope, omitting the zero spatial momentum in both runs. At four packet widths, the late radial gradient was 0.99755 times the point-source prediction with multiplication and 0.99741 without it. Both packets retained over 99.6% of their energy inside the measurement radius over that interval.

The choice of packet matters. On the independent grids the second packet corresponds to an oscillating spatial pattern. A smooth pulse on those same grids spread outward, leaving less than 0.01% of its energy inside the radius. Comparing only to that pulse would have confused the loss of a concentrated source with the loss of multiplication.

## 20. What determines how far a wave bends?

Let α describe how a weak background changes a resting clock frequency and β how it changes the long-wave speed. With slow fall fixing the strength GM, a separate ray calculation in a prescribed spherical field gives the angle for a distant ray passing at impact parameter b.

    θ toward source ≈ (β/α) 2GM/(bc²)

The simplest shared rule scales both frequencies equally, so β/α = 1. General relativity gives 4GM/(bc²). Recovering that angle requires β/α = 2. Can we predict this ratio without using bending data?

**Can a common speed limit select the interaction?** We required that in each uniform background no small wave packet travel faster than the long waves there. We also required the leading wavelength-dependent correction to the long-wave speed to vanish. The original three-term rule failed the speed test. Its fastest packets traveled about 1.50 times as fast as the long waves.

Adjusting the strength of the three-term interaction to meet both requirements forced β/α = 1 within that restricted family. The result depended on which links we allowed. Adding one positive energy term involving the second difference across five-step links let the ratio vary again.

We then tested a seven-term family with the same arithmetic and identical free waves at zero background. Every member satisfied both propagation requirements, including the test for matter-like waves. The resting clocks had identical first-order responses. The long-wave speed could increase, decrease or stay fixed as the background changed. We verified those responses from the energy of the lattice. We then propagated a beam through a weak gradient held fixed by an external source. We measured the change in transverse phase per unit distance. Dividing by the incident wave number, gradient and elapsed time, with a correction for beam width and a sign convention favoring inward turning, gives an estimate of β in units where α = 1.


The wave changed direction in opposite ways under rules with identical arithmetic. This experiment isolates the response to a field. It leaves the production of that field by moving matter for a separate test.

**Can binding energy constrain the interaction?** Consider an object held together by its own weak scalar field. A stronger test asks whether its total energy, including the energy released when it binds, changes at the same fractional rate as a resting clock.

We studied a slowly varying wave packet in an approximation that conserves its wave action. Let N be the resting clock frequency relative to vacuum, v the wave speed relative to vacuum and χ the background field normalized so its gradient energy is |∇χ|²/2. Write B for the positive energy required to separate the object and R for its radius. A subscript zero denotes the vacuum value.

    D = (dN/dχ)²
    B/(N B₀) = (D/v)²
    R N/(R₀ v) = v/D

Why are these linked? Doubling the size of a fixed wave profile divides its kinetic energy by four and its attraction energy by two. Balancing those terms sets both the radius and the binding energy. Consequently, if the binding energy scales like the clock frequency, the radius also scales like the distance a wave travels during one clock cycle. Counting these as independent successes would overstate the evidence.

Numerical stationary solutions confirmed the scaling. In our initial family the binding test selected β/α = 4/3. Changing how the resting clock responds at second order allowed β/α = 2 as well. Choosing that change to recover the target angle would put the answer into the model.

## 21. Can arithmetic explain approximate conservation?

The binding calculation assumes the packet keeps approximately the same wave action. For a nearly monochromatic wave this is its energy divided by its frequency. One way the assumption can fail is for two waves to combine into another at their summed frequency.

Here the counter arithmetic constrains the physics directly. Label patterns have indices from zero to four. Combining two patterns adds their indices modulo five. Two waves with index one can therefore feed index two.

This is conservation of a charge that takes values modulo five, and it does not involve the twist at all. Changing the combination of the two pattern charges requires five units of it, so the leading process is fifth order in amplitude, which is the exponent 4.99 we measured. That is why this conservation law survived when we removed the multiplication loop, while the frequencies did not. The receiving wave must also have the right frequency and momentum for sustained resonant transfer.

In the seven-term rule we proved that two lowest-band waves with index one and momenta below 0.069 radians per site cannot meet those conditions. At higher momentum we found an allowed conversion. Direct nonlinear evolution reproduced its complex amplitude to within 0.15% in a refined test.

**Does matching the frequency guarantee conversion?** We returned to the alternative graph in section 4 with eastward steps of one and three columns. Its linear frequencies are identical for all 120 arrangements of the north increments. We sent two waves in opposite directions and chose their frequencies so the sum nearly matched a third vibration.

![](art/conversion.svg)

The target responds to the product of the two incoming wave patterns. On the multiplying graph, reflecting the columns exchanges the two incoming patterns. Their product stays unchanged. The target pattern reverses sign, so the contributions cancel in pairs. This eliminates the leading transfer into this particular vibration. On the other graphs, changing one incoming phase switched which arrangement excited the target. The graph can therefore change what waves produce together even when every individual frequency agrees.

**What caused the remaining prediction error?** In the strongest case the complex amplitude prediction missed our absolute error limit by about 3%. The waves themselves shift the mean displacement of the grid. That changes the frequency of all three oscillations while they interact. We calculated the change directly from the initial amplitudes and the force equation. On 24 new runs, nine had appreciable predicted conversion. In those nine, including this shift reduced the error by factors of 403 to 1,591. These waves filled the entire grid. A single localized packet need not produce the same mean shift.

**Does closing one route protect a whole packet?** We localized the incoming waves along one axis. In the widest packets, one multiplying rule put about 247 times less energy into the selected vibration than one alternative with identical linear frequencies. Summing over all measured second-harmonic vibrations reduced the factor to 1.95. Another multiplying rule gave the largest total in the same comparison. Energy can enter other vibrations and later return. The experiment shows why a selection rule alone cannot establish particle stability.

**How much of a localized packet lies in the protected momentum range?** For the seven-term rule and a stationary shape with a root-mean-square radius of 20 lattice spacings, 45% of the wave action lies outside the range covered by the proof. At radius 80 the fraction falls to 0.0034%. Being outside that range does not imply decay.

**Where can the signal go?** Around a five-state counter, a real oscillation has a uniform part and two independent patterns. The first completes one cycle around the labels. The second completes two. Each can rotate in either direction. Denote the signed angular quantities of these patterns by J₁ and J₂. Each quantity is proportional to the signed area swept per unit time by its two displacement components, using coordinates with ordinary quadratic kinetic energy.

    J = J₁ + 2J₂

Two first-pattern waves can feed the second pattern. The index balance 1 + 1 − 2 = 0 lets this exchange change J₁ while preserving J. The counter also permits 1 + 2 + 2 = 5 because five steps return to the original label. This process can change J.

Suppose the first oscillation has small amplitude a and the second is generated at order a². Then the product associated with 1 + 2 + 2 has size a × a² × a² = a⁵. More generally, any term that changes J must carry a nonzero multiple of five units of index. The first possible contribution to its rate of change is therefore fifth order.

In ten initial patterns the median absolute rate scaled as a raised to the power 4.99. If we gave the second oscillation the same initial order as the first, the exponent fell to 3.00. We also changed the interaction to depend on the absolute label while keeping every free wave unchanged. This independently reduced the exponent to 3.00.

![](art/torque.svg)

The fifth-order suppression survived removal of the multiplication loop. The relevant arithmetic here is addition modulo five. This result applies at weak amplitude over fixed times. It gives no guarantee that small changes stay small indefinitely.

## 22. Can a localized object persist?

We returned to the radial approximation, which conserves total wave action by construction. Starting with the stationary density and zero field, the packet retained over 98% of its action within twice the initial radius after four binding times. Without the interaction the fraction fell to 7.4%. We define one binding time as the initial stationary packet’s wave action divided by its binding energy.

We then used a Gaussian density and gave it outward motion. In one run the outward motion doubled the initial kinetic energy. The central fraction fell to 24% at four binding times and recovered to 62% at sixteen. Doubling the extra energy left only 1% in the center at sixteen.

![](art/retention.svg)

**Does the microscopic lattice agree?** We evolved all five labels on a three-dimensional grid with 230 sites per side and a damped outer region. The initial packet had a root-mean-square radius of 16 sites. We measured energy within 32 sites of the center over the last three of roughly ten binding times.

With the predicted initial field, the central region held 96% of the initial energy on average. With no initial mean field, it held 90%. Turning off the nonlinear interaction reduced the result to 5% in the prepared-field comparison. Increasing the box to 290 sites per side changed the prepared-field result by about 0.2 percentage points.

**Why the measurement matters.** With no initial mean field, the central signal in the first oscillation alone was about 83% of its initial total around four binding times. Using the weighted angular quantity in section 21 gave about 97% over a surrounding interval. The two measurements use different coordinates and account differently for the second pattern. Treating the missing first-pattern signal as escaped matter would overstate the loss.

The concentrated signal also lasted much longer in some preparations. In the radius-16 run, the weighted angular quantity inside twice the initial radius averaged 97.8% of its initial total between 50 and 100 binding times. The corresponding fraction with zero initial mean field was 96.3%. We still detected outgoing radiation. The result measures persistence over that interval.

**Can a core develop where we initially put no matter?** We placed a coherent wave in a hollow sphere. The inner 16 sites in radius had zero initial displacement and momentum. We varied the initial wave strength four ways and tested whether the center kept a substantial energy fraction throughout a fixed interval.

All four trials failed the original test. In one trial the center briefly held 52% of the energy but fell to 4% during the same interval. Some conclusions changed when we enlarged the box. A field traveling outward could disturb the center again after reaching the edge.

**How large was the error?** We repeated that trial on a periodic grid with 720 sites on each side. We used an interval short enough that a wave traveling at the vacuum speed from a neighboring copy could not reach the center. We then changed the smaller box to let the average spherical wave continue outward. The smaller simulation used only its own field measurements.

![](art/boundary.svg)

On the 290-site grid this reduced the root-mean-square error in the central energy fraction from 12.45 percentage points to 0.17. In the later interval used to score persistence, grids with 290 to 500 sites per side gave central fractions averaging 17–18%, below our 20% criterion. We checked this result directly on a grid of 940 sites per side without damping. The mean was 17.31%. A stronger shell averaged 25.45%, but the fraction fell as low as 3.86%. That failed our second requirement, keeping at least 10% in the center throughout the interval. Both launches produced temporary concentrations. Neither established a persistent central object by these criteria.

**What would it take for a clock to last indefinitely?** The seven-term rule has a restriction we can prove even on an infinite grid. Suppose a localized object repeats exactly and all its fields contain a finite list of frequencies. Call the highest one ω and its spatial amplitude u. The cubic force produces a term at 3ω. No acceleration or linear term can cancel it. Therefore

    u M(u²) = 0.

M is the positive semidefinite operator built from the seven steps. Wherever u is nonzero, M(u²) must vanish. Everywhere else u² vanishes. Summing the products of the complex conjugate of u² with M(u²) therefore gives 〈u², M(u²)〉 = 0. This requires u² to be constant over the connected grid. A nonzero constant would require infinite kinetic energy. So an exactly repeating localized clock would need infinitely many harmonics. This proof gives no lifetime estimate.

We also followed the two standard packets for 3,200 time units in the smooth limit of this rule. Their average energy inside radius 80 during the last quarter was 98.8% and 98.3% of the initial total. Increasing both initial amplitudes by 20% reduced those fractions to 77.2% and 87.7%. The equations still allowed energy to escape.

**Can a small change to counter addition protect a clock?** Label the same five patterns −2, −1, 0, 1 and 2. The original interaction permits 2 + 2 to produce −1 because they agree modulo five. We evaluated the potential energy twice, reversing the signs of the two patterns labeled ±1 the second time, and took the average.

This keeps 1 + 1 = 2 and removes 2 + 2 = −1. It leaves the energy of a single pattern pair unchanged. The change imposes a continuous rotation symmetry and an exactly conserved quantity measuring the rotation. Section 26 explains why the shared scalar geometry survives this change.

With the revised interaction we found two numerical profiles that rotate at fixed frequency. Their energies were 1.6% and 2.2% below the minimum for dispersed free waves carrying the same conserved quantity. When we evolved each profile for 800 time units under the original rule, the previously absent pattern grew to about a quarter of the starting amplitude. Under the revised rule it stayed below 3 × 10⁻¹⁴ of that amplitude.

That contrast is the whole matter, and it is worth saying plainly what it costs. The revised interaction is built by averaging the rule with a reflected copy of itself, and what that averaging deletes is exactly the set of terms in which the counter's labels add up to five rather than to zero. Those terms are the arithmetic. They are what makes five the same as nothing, and without them the labels simply add as integers and the counting never closes. But they are also the terms that spoil the conserved quantity the rotating profiles live on, because a term that moves the total by five does not leave it fixed. So the two things we most wanted cannot be had at once. The interaction that makes addition close modulo five is the interaction that leaves these objects nothing to conserve, and the interaction that hands them a conserved quantity is one whose arithmetic is ordinary integer addition. We did not so much choose between them as quietly use one in this chapter and the other in the chapter on arithmetic.

What actually becomes of an object under the original rule is worth reporting, because it is neither of the two simple answers. Followed for twelve thousand time units, its conserved quantity does not drain steadily away. It sloshes between the two patterns, swinging by a quarter of its value with a period near three and a half thousand, while the sum of the two declines slowly underneath. Fitting that slow decline after the initial adjustment, and discarding the adjustment itself because the profile we started from solves the other rule, gives a time to fall by a factor of e of a few hundred thousand units. That is twenty to fifty times longer than we watched, and the objects were still present at the end of the run. So they are neither permanent nor fleeting. They are long-lived in the way an oscillating lump with no protecting symmetry is long-lived, and the honest thing to ask of them is a lifetime rather than a verdict.

**Can the object resist a disturbance?** The profiles repeated the same pattern along one direction of the cell. We allowed all five positions along that direction to vary independently. At higher concentrations the linear equations predicted a disturbance growing exponentially. At one concentration the predicted growth rate was 0.0310 per unit time. The full nonlinear evolution gave 0.0308. Within 200 time units the disturbance grew by a factor of 477. Two less concentrated profiles showed no comparable growth.

The revised rule gives us candidates for stable matter and a way to reject some of them. The rejection is narrower than it first appeared: solving the stationary objects and their linear spectra showed that the instability occupies a window in charge, roughly 52 to 95 in the three-dimensional case, and is absent above it, with the stable points confirmed by dense full-spectrum calculations. It is also not a sideways instability, which is what we first called it. The growing mode lives in the internal direction of the cell, not in space: inside that same window, twenty-four runs perturbing an object spatially — displacing it, squeezing it along two axes, and adding noise — all decay, at rates below 2.4 parts in a thousand, while the internal mode grows at 16 to 31 parts in a thousand. The lower edge of the window sits at a slightly smaller charge than we reported, since a point we had listed as unstable shows no growth on a full grid. Objects of large charge passed every linear test we made. We introduced the extra symmetry ourselves.

**Do such objects form by themselves?** We started from disordered fields and let them evolve. Two things happened, one encouraging and one not. The encouraging one: where attraction dominates, the rate at which structure grows matches an absolute prediction with nothing fitted — within 3.1% at one background density, 5.5% and 9.7% at a quarter and four times that density — using the coupling the model fixes by itself, with no screening length and no adjustable constant, while a control with the attraction switched off grows at between 4% and 11% of the predicted rate. Repeating this on full three-dimensional grids, with the sector’s closure verified rather than assumed, confirms it and adds the part that matters most: the objects that form are the same objects we solved for. In the dilute case they sit within 3% of the stationary branch in energy, and when two of them merge the result is another member of the same branch — two lumps of charge 135 settle at charge 251 with energy 76.10 and frequency 0.2256, against the branch’s 74.82 and 0.2277, agreeing to 1.7% and 0.9%; a smaller pair agrees to 0.3%; and an object given slightly too little speed to orbit spirals in and becomes the same thing. Followed for ten times longer, the merged object does better than that: it radiates its excess over some seventeen hundred time units and then sits within one to two percent in energy, a part in a thousand in radius and one percent in frequency, with no further trend, the remaining difference being its own breathing. That also explains the one disappointing number in these runs. Objects that condense out of disorder match the branch to between one and four percent at first, but after they begin merging they stay four to twenty-six percent too energetic and never settle — because a closed box cannot carry the excess away. The isolated merger is the same physical event with empty space around it, and it relaxes completely. The shortfall is a missing radiation sink, not the rule. So the rule makes objects, and the objects it makes combine into more of themselves. The objects that form also carry the long-range tail that a bound object must carry, and the control does not: the ratio of tail to enclosed energy brackets its predicted value on formed objects and sits between zero and 0.004 in the control.

The discouraging one is structural, though it turns out to be less damaging than it first looked. With the background left free, nothing clumps at all, because the background itself collapses first: the mean amplitude falls to zero on the same timescale as the growth it was supposed to support. Every formation result above therefore holds the background fixed by hand.

Working out what that means took a derivation rather than more runs. The amplitude obeys □ρ = T/ρ exactly, where T is the trace of the stress tensor of everything other than ρ itself, so the source acts on the uniform amplitude as a tadpole — it has no restoring force of its own, and matter pushes it one way only, because every mass in the model is proportional to ρ. For cold matter the push is constant, so the amplitude does fall as the square of the time, and it reaches zero after 1/√(2πGε), where ε is the mean energy density. That is simply the free-fall time. We had reported the collapse time as depending on the inverse square root of the background amplitude; at fixed matter content the dependence is the opposite, the square root or the first power, and the agreement we measured was with a source whose strength had been scaled along with the background.

Two things follow, and they pull in opposite directions. The first is a theorem, and it confirms the worry: no term consistent with four-dimensional scale invariance can give the amplitude a stable minimum away from zero. The argument is Euler’s theorem on homogeneous functions — at any critical point of a degree-four potential the potential vanishes, the whole ray through that point is critical, and the radial fluctuation is exactly massless, so an isolated minimum is impossible. The restoring force on the uniform mode simply is the mediator’s mass squared. So “the flat direction protects masslessness” and “the uniform mode cannot be stabilised” are one fact stated twice, as we suspected.

The second cuts the other way. The roll requires matter to fill space, or a periodic box, because only then does the source have a uniform component. For an isolated object in infinite space the amplitude does not roll at all: the apparent fall over a large region is the object’s own field spreading into the light cone, and once that field reaches the boundary, Gauss’s law cancels it exactly and the average stops moving. We then measured exactly that, in two independent codes. The boundary term is identically zero before light can cross the region, exactly half transitioned at the moment it can, at four different radii, and afterwards cancels the source term to within a part in a thousand; in three dimensions the average over a ball stops at the crossing time and stays stopped for four times as long, at a level predicted with nothing fitted. The amplitude’s equation of motion was confirmed in the same runs, and so was the correction to its dependence on the background: the exponents come out at 0.000 and +0.500 at fixed action, and −1.000 and +1.000 at fixed energy, never the −0.5 we had reported. Our formation runs are in periodic boxes, so what they show is the collapse of a matter-filled universe, not the destruction of the vacuum by a lump of matter. And a matter-filled universe is not static in Newtonian gravity either, nor in general relativity. This is the ordinary statement that gravitating matter collapses, arriving here on the free-fall timescale, and not a pathology peculiar to this model.

What remains true, and what we should have said in the first place, is narrower: the model has no static matter-filled cosmology, and it cannot be given one without either making the long-range field massive or giving up the scale invariance that makes the flat direction exact. Both the theorem and the flat direction are statements about the classical theory, which is the only theory we have simulated. We then did the one-loop calculation, and it changes the picture in both directions at once.

The flat direction does not survive quantisation. Integrating out the fluctuations about a uniform background gives the amplitude a potential, with a coefficient of ρ⁴ log ρ equal to the trace of the squared index-space operator divided by 32π²N² — positive for any theory of bosons, whatever the spectrum. The potential has a minimum at a definite nonzero amplitude, and unusually for this kind of calculation the minimum is trustworthy: the tree-level term vanishes along the flat direction, so the minimum balances one loop against one loop rather than one loop against tree level, and the logarithm sits at exactly one. The large number of components has nothing to do with it, since the index space is a volume rather than a count of species and the loop parameter does not depend on it.

So the amplitude is determined, and with it the strength of the attraction: the model predicts its own gravitational coupling rather than inheriting it. But the same calculation gives the long-range field a mass, and the mass comes with a prediction of its own. The Newton constant and the mass satisfy G m² = (trace of the squared operator)/32π³N², a pure number — which means the range of the force is a fixed multiple of the Planck length, with no freedom to make it longer except by making the index-space coupling extraordinarily small. That multiple is now a number. The index-space operator turns out to be the Laplacian of a six-valent graph rather than the ten-valent one the rule’s seven terms suggest — the step along the third axis is the commutator of the other two rather than an independent step, and the plain second-axis step is not a step of the same group action at all — which is fixed by requiring the two exactly known clock rates, including the sixteen-fold degeneracy of one of them, to appear in the spectrum, and only that reading reproduces both. With it the product of the Newton constant and the squared mass is 21/640000π³, and the range of the force is **972 Planck lengths, about 1.6 × 10⁻³² metres**. No other reading of the step set or its normalisation moves that outside about 1.5 to a thousand Planck lengths. So the force is not merely short ranged: it is absent at every scale anything could be measured at.

Two things this does not say. The radial mode is still the lightest massive state in the theory, which is what a pseudo-Goldstone boson of broken scale invariance should be — though calling the gap a loop factor flatters it. Diagonalising the three-axis operator on all six hundred and twenty-five components gives the squared mass ratio as 0.064, where a bare loop factor would give 0.006: the six hundred and twenty-four massive modes running in the loop contribute a sum that cancels most of the suppression, leaving the radial mode at about a quarter of the lightest matter mass rather than a tenth of it. Its range is correspondingly shorter, under four Compton wavelengths of the matter it would bind — so the structure is internally consistent, it simply describes nothing we could see. And the theory remains weakly coupled: the scale at which its couplings diverge sits some eight orders of magnitude above its own Planck scale. The model is not ruled out by becoming strongly coupled. It is ruled out because the force it generates has a range of 10⁻³² metres. Treated as a quantum theory, this model’s long-range force is not long range. That is a fourth reason, independent of the three in section 27, that it is not our gravity, and the most severe of them: the others say the force law is wrong, and this one says there is no force at all beyond a few Planck lengths.

Two further consequences are worth recording. The anomaly spoils the identity between gravitational charge and energy — the charge picks up a correction of relative size one loop factor which depends on what the object is made of, an Eötvös-type violation in principle measurable. And the theory has a Landau pole and is trivial in the continuum, so it is an effective theory below some cutoff; in that effective theory the absence of a mass term, which the whole structure rests on, is a tuning that no symmetry protects, because scale invariance is anomalous. The classical results in this paper are unaffected by any of this, since the simulations are classical; what changes is what the model could be if taken seriously as a fundamental theory, and the answer is that it could not. Isolated matter in an infinite background is untouched by the argument, provided the object is not so compact that the amplitude reaches zero inside it. Two further honest findings: at low velocity spread the control forms long-lived lumps too, by contact rather than attraction, so only the regime of larger spread and lower density is a clean test of gravity; and what forms is not the family of rotating objects described above — the formed objects carry ten to fifty times their charge and rotate at rates no coherent ground-state rotor can. All subsequent results in the original seven-term model use its original interaction unless explicitly stated.

## 23. Does a moving object keep relativistic time?

[Todd and Menicucci](https://arxiv.org/abs/1612.06870) showed how observers using sound clocks could measure special relativity inside a medium with a preferred rest frame. [Barceló and Jannes](https://arxiv.org/abs/0705.4652) studied how motion changes the forces holding a measuring rod together. Our question combines these two problems. If the waves themselves hold a clock together, will its ticking slow by the predicted amount when it moves?

We gave a prepared packet a spatial phase gradient. Its motion and shape then evolved freely. We measured its position from the center of the first oscillation pattern and read its phase through a window following that center. Each preparation had its own stationary control. In units where long waves travel at speed one, the prediction for uniform motion is

    moving rate / resting rate = √(1−v²).

All ten moving packets remained concentrated over roughly two binding times. Only four matched the predicted rate within 1%. In one run the packet traveled 62 sites and retained 96% of its initial first-pattern signal in a moving ball. Its speed in the second half was 0.234. The predicted rate ratio was 0.972 and the measured ratio was 0.934. Enlarging the grid changed the ratio by less than 0.0002.

With the nonlinear interaction disabled, six moving waves passed the rate test and all six spread out. A phase can follow the expected timing law even when there is no lasting object to carry it.

**Why might a bound clock run differently?** The field that keeps the object together carries energy and momentum. When the object moves, the energy stored in that field changes. The clock measures the phase of the entire bound wave, so a calculation based only on a freely traveling wave can miss a change in binding energy.

Let d = β/α be the ratio introduced in section 20. It measures how strongly the long-wave speed responds to a background compared with a resting clock. Let x be the energy needed to separate the object divided by the rest energy of its separated constituents. For a weakly bound packet of constant shape translating slowly at speed u, our approximate calculation gives

    extra slowdown ≈ 12 d x u² / (1−3x)
    extra slowdown = √(1−u²) − measured moving-to-rest rate

The sign is a testable prediction. We varied d across five values while preserving the free waves, the counter arithmetic and the initial wave patterns. For two packet sizes and three launch gradients, the extra slowdown divided by speed squared increased with d in all six comparisons. Reversing the sign of d reversed the timing discrepancy.

**Settled with an exact object.** The packets above were assembled by hand and set moving by a kick, and neither step is innocent. Two developments make the test clean. The revised counter rule of section 23 has exact rotating solutions, so there is a genuine bound object to boost rather than an approximation to one; and a boost of an exact solution is again an exact solution, so a moving object can be constructed rather than launched. With that object the discrepancy from the predicted rate is tiny and falls steeply. At a quarter of the original spacing it lies between three parts in a hundred million and one part in ten million, in four independent ladders at two binding strengths and two speeds: a boosted bound object on this lattice keeps relativistic time to within one part in ten million or better. The first halving of the spacing reduces the discrepancy by 16.2, 15.7, 16.1 and 18.0, against the 16 that a fourth power predicts, in all four ladders. The second halving scatters — 22.8, 10.9, 20.4 and 4.4 — and one ladder changes sign, which is the signature of a second error term of opposite sign appearing once the total has fallen to a few parts in a hundred million, the same situation section 25 ran into in a box too small. So we do not quote a single exponent for this quantity: what is measured is a steep fall, consistent with a fourth power over the first halving, down to an absolute level better than one part in ten million. A second, fully three-dimensional code reproduces the speed to five digits and the discrepancy to three.

**Then what were the earlier discrepancies?** Three causes, none of them a failure of the timing law, and a fourth that turns out to dominate the earliest of them. The fourth came out of re-examining the original clock runs: the packets used there were not bound states even before they were set moving. Their width oscillates by 36% for one clock and 44% for the other **while at rest**, where a correctly prepared object of the same family breathes by 4% and 8%. So most of the preparation error in that work was in choosing the profile’s amplitude rather than in the launch, and changing only that amplitude moves the measured timing discrepancy by a median of 0.18 and by as much as 0.67 parts in a hundred — larger than the effect being measured, and in one case reversing its sign. On the clocks prepared closer to a true bound state the two species agree to within 0.02 and 0.05, which is well inside the threshold set in advance; on the badly prepared ones they disagree by 0.10 and 0.21 and differ in sign. That is non-universality of the packet, not of time. First, a packet set moving by a kick is not the boosted packet: projected onto the exact moving solution it is one to five percent excited, and judged by whether it still obeys the resting object’s own relation between two readouts it misses by 0.15 to 0.64, where an exact boost sits at 0.05 to 0.08. Second, the residual discrepancy of an object that is genuinely accelerated, one to fifteen parts in ten thousand, is not a lattice effect: it is unchanged to three significant figures when the spacing is refined fourfold and the step halved, it shrinks when the acceleration is made more gradual, and over a long run it oscillates through zero with the object’s own breathing period instead of sitting at an offset. Averaged over that period it is of order one part in a hundred thousand. Third, the simple estimator that compares late-window rates is itself biased, by up to 0.16 parts in a hundred even for an exact boost, because these objects are not stationary and the two fits cover different stretches of the object’s own time. To which should be added that at the spacings used in the earlier runs the rule’s own failure to close the relativistic relations is 8% and 3%, six to forty times the discrepancies under discussion, so those runs could not have settled the question in either direction.

**What the bound object settles about attraction.** For an exactly periodic object the correction term of section 27 vanishes identically rather than on average, so the gravitational charge should equal the total energy with nothing left over. Across a thirteen-member family of these solutions the two agree to between eight parts in a hundred billion and one part in a billion, which is the solver’s own tolerance. The binding energy is 1.60% and 2.22% of the free constituents at the two strengths, and the object does not radiate: the power leaving a surrounding sphere is bounded by four parts in ten billion of its energy per unit time and changes sign between spacings, so it is consistent with zero. That is as it should be, since the rotation is motion along a symmetry direction rather than a time-dependent source, and it corrects an expectation we had stated the other way.

![](art/timing.svg)

The formula was much less reliable for the size of the effect. On new interaction settings it reduced the median rate error only slightly at radius 20 and increased it at radius 16. Several packets spread substantially. Their shape changes violate an assumption in the calculation.

**Could the best clock readings come from spreading waves?** We repeated the zero-response test on a larger grid. We changed a second coefficient controlling how the resting frequency varies in stronger fields. One setting kept over 91% of the initial signal near the moving center at both launch gradients. The rate errors were 0.33% and 0.92%. Even the latter small-looking error amounts to about 12% of the predicted slowdown itself. When we doubled the observation interval, the faster launch still retained 96% near the center, yet its overall width grew by 62% and the slowdown error was 10.9%. A spreading tail can coexist with a concentrated center.

**Why does this matter for gravity?** In this weak-binding approximation, d = 0 removes the extra slowdown. It also removes the leading deflection of the scalar wave. Matching the gravitational bending angle requires d = 2. These predictions conflict when one scalar mediates both the binding and the optical response. The argument assumes a steadily moving object and a particular phase clock. It does not exclude other physical mechanisms.

## 24. Which arithmetic information can a field carry?

We put the nonlinear interaction into just one part of the energy. Let M describe the seven weighted steps that include counter changes. Let G describe spatial steps that leave the counter unchanged. Q is the displacement at each site and P its momentum.

    F(Q) = Q + Q²/2
    H = [PᵀP + F(Q)ᵀ M F(Q) + Qᵀ G Q] / 2

Around a uniform displacement S, a small vibration changes F by (1 + S) times its displacement. This gives the resting clock a response to the field. The long-wave speed stays fixed because G dominates propagation at long wavelengths.

**How does a vibration create a background?** The counter average S can start at zero and still change. Let brackets mean an average over all positions and counter values. On a periodic grid, summing the equation of motion gives an exact relation.

    −〈Q̈〉 = 〈Q M Q〉 + ½〈Q M(Q²)〉

At small amplitude the first term dominates for a vibration with nonzero internal energy. It equals twice the part of the quadratic energy density stored in the counter-changing steps. This explains why equal displacements can produce different responses, and why matching that energy removes the leading difference in the average.

**What does the average miss?** Prepare a cosine that makes r cycles around a counter with n states. Moving north by j steps at column x advances the counter by jx. The vibration therefore measures the product rjx modulo n. For a reduced fraction r/n with denominator at least four, the initial acceleration of the background at each column is

    −S̈(x,0) = (A²/8) Σⱼ bⱼ [1 − cos(2πrjx/n)].

Here A is the vibration amplitude and bⱼ are the seven step weights, which sum to one. Averaging over columns eliminates a cosine unless the reduced denominator divides j. Across 856 inputs the formula for the spatial average agreed with direct calculation to within 10⁻¹⁵. We varied the counter size while keeping the weights fixed. The five-state model is one member of that test family.

Can an observer recover the fraction by measuring the background alone? We read the strongest spatial frequency of S after release, identifying frequencies related by reflection. With complete periods available, the reading recovered all 152 tested reduced fractions at time 1 for both amplitudes. At time 32 it recovered 78 at the lower amplitude and 39 at the higher one. Halving the time step gave the same classifications. The early signal carries arithmetic information. Later, other vibrations can become stronger.

![](art/frequency390.svg)

**What survives when the strongest frequency changes?** A fraction such as 3/10 describes three cycles across ten columns. Another vibration can become stronger while the entire pattern still repeats every ten columns. An observer measuring the repeat distance can recover the denominator without knowing the numerator.

In a separate test with twice as many counter states, the strongest frequency identified only 42 of 152 inputs at the higher amplitude at time 32. Measuring the shortest repeat distance recovered all 152 denominators.

What if two patterns coexist? A pattern repeating every 4 columns and another repeating every 6 both return after 12 columns. The general prediction is

    joint period = lcm(a, b) = ab / gcd(a, b).

The equations guarantee that this distance is a period. The measured pattern could repeat sooner. To test that possibility, we fixed four counter sizes in advance and used every compatible pair of periods from 4 through 30. Across 920 readings the shortest repeat distance always equaled the least common multiple. The product alone gave the right answer 136 times. With added noise the detector recovered 901 of the 920 periods.

Adding the two signals after evolving them separately gave exactly the same periods. The arithmetic follows from the repetitions the waves share. It does not require a new interaction that multiplies numbers.

## 25. Do different clocks agree at the same speed?

**What holds the clock together?** A vibration of resting frequency m costs less energy where (1 + S)² is smaller. Creating a spatial gradient in S costs energy. The competition can support a localized object. [Levin and Rubakov](https://arxiv.org/pdf/1010.0030) and [Loiko, Perapechka and Shnir](https://arxiv.org/abs/1805.11929) studied this dependence in localized oscillations called Q-balls. Their equations conserve a charge associated with continuous rotation of the oscillation phase. Our lattice permits transfer between vibrations, so we measure how long localization lasts.

We used two distinct oscillations of the five counter states as clocks. Both remained localized in the initial tests, including a larger grid and a halved time step. Free waves also kept accurate phase time, but more than doubled their width.

To compare the clocks at equal speed, we varied the phase gradient until the positions gave the target velocity. The search never used the recorded clock rates. We divided each moving rate by the resting rate of a packet prepared with the same amplitude.

![](art/clocks.svg)

**When do the clocks agree?** At the standard amplitude, the measured ratios differed by 0.031 percentage points at speed 0.22 and 0.003 points at speed 0.31. Both met our 0.1-point agreement criterion.

**What counts as the speed of a clock?** Changing launch amplitudes by 20% widened the spread to 0.265 and 0.335 percentage points among packets passing our size and retention tests. Halving the time step confirmed a discrepancy for the first vibration. A longer experiment revealed a problem with the comparison itself.

At 120% amplitude we tracked two packets for 420 time units. Both oscillation patterns moved at 0.3100 over the second half. Their centers of energy moved at 0.3074 and 0.2875. The second packet exchanged substantial amplitude between two vibrations. Tracking one of them can misrepresent how the whole packet moves.

**Where should we read the phase?** We initially changed the path used to predict elapsed time while keeping the clock reading from the old path. That was a measurement error. If a wave has phase ωt − kx, moving the detector by Δx changes the reading by −kΔx.

![](art/clockpositions.svg)

We repeated the same four moving trajectories and measured the phase at three positions on every time step sampled. For the faster second clock, the rate exceeded the prediction by 0.465 percentage points along the oscillation path. Changing only the prediction gave an apparent shortfall of 0.240 points. Reading the phase along the energy path as well gave an excess of 0.378 points. The sign agreed across all three paths in each of the four runs.

**Which difference survives the measurement checks?** At standard amplitude and speed 0.31 the two clocks agreed within 0.082 percentage points in their average moving-to-rest ratios. But the resting packets themselves changed over time. We therefore compared the moving clock with what its stationary counterpart would have read after the predicted elapsed time.

    τ(t) = ∫₀ᵗ √(1 − v(s)²) ds
    Phase difference = φ_moving(t) − φ_rest(τ(t))

We measured how fast this difference grew relative to the resting rate. Whether the two clock types agreed within 0.1 percentage points now depended on how we read them.

Changing the preparation of the first clock gave a clearer result. Both amplitudes passed the size and retention tests. Raising the launch amplitude by 20% shifted the relative rate discrepancy by 0.226 to 0.264 percentage points across 27 choices of position, phase measurement and velocity smoothing. These are different readings of the same trajectories. The stronger packet shrank to 69% of its initial radius halfway through the experiment and expanded again. We have yet to show whether the difference persists in a settled clock.


**Does a larger box fix the discrepancy?** We split the energy of each spatial link equally between its endpoints. With the same two strong launches, increasing the side length from 540 to 700 reduced the timing errors from 0.279 and 0.509 percentage points to 0.220 and 0.430. In the larger box both energy centers moved at speed 0.31. But tracking the original vibration gave speeds of 0.312 and 0.341.

We therefore measured the center of the energy within the moving core and read the phase there. On the 540 grid we adjusted the two launches until both local speeds were within 0.00001 of 0.31. The timing errors were still 0.281 and 0.481 percentage points. We then kept the physical side length at 540 and used 700 sites per side. The same local detector measured speeds of 0.309999 and 0.309998 after we adjusted the launches. The timing errors fell to 0.223 and 0.150 percentage points. The second clock now had the smaller error, a reversal that persisted across nine choices of phase measurement and smoothing. At speed 0.22, refinement reduced the first clock’s error from 0.246 to 0.181 percentage points but increased the second’s from 0.059 to 0.095. The measured speeds were within 0.00002 of the target. Both grids used a time step of 0.25. Two spacings cannot tell us whether both errors approach zero. Matching the speed also leaves room for differences in internal excitation.

**What do the two clocks do differently?** A nonlinear vibration can excite a second pattern. In a weak pulse confined along one axis, the second clock transferred about 0.0225% of its energy into the doubled counter harmonic. The first transferred about 0.00021%. Reflection symmetry suppresses one route for that transfer in the first clock.

We then measured how the energy *within that harmonic* was distributed among five vibration patterns in three dimensions. For each clock we tested two amplitudes, at rest and moving. Averaged over three snapshots per setting, the fourth pattern held 88% to 99% of that harmonic’s energy in the second clock and less than 0.016% in the first. A separate Fourier calculation confirmed the split. These internal differences give us a way to distinguish the clocks. We have yet to show that they cause the timing difference.

**Does the field itself obey relativistic symmetry?** A change of inertial frame is called a boost. In a relativistic theory, performing two small boosts along perpendicular axes in opposite orders gives a difference corresponding to a rotation. Combining that rotation with a third boost gives another boost. The braces below are Poisson brackets. They measure how one transformation changes another when the order is reversed.

    Kₓ = sum of position x × local energy
    K_w = sum of position w × local energy
    {{Kₓ, K_w}, Kₓ} = −K_w

We tested these candidate generators on a field that varied along two axes and was uniform along the third. We measured the mismatch between the two sides as a fraction of the initial magnitude of K_w. Doubling the initial width from 8 to 16 and then 32 lattice units reduced the initial error from 16.9% to 1.67% to 0.123%.

The result changed once we let the field evolve. At width 32, the error reached 6.09% after 64 time units. Halving the integration step changed this result by less than 0.01 percentage points. For that same profile at a quarter of the initial field and momentum, the error stayed below 0.15% at all seven sampled times.

**Was the symmetry error caused by the lattice?** We set the initial counter average of the field and its momentum to zero at every position. The nonlinear interaction generated a new background. The largest error in the three-boost relation across seven observations reached 7.97% in one strong trial.

We then held the physical width of the initial field fixed. Each time we halved the spacing h between sites, we divided the original spatial operator G by h² to preserve the long-wave speed. The largest measured errors in a box 18 initial widths across were

    h = 1       7.97%
    h = 1/2     0.699%
    h = 1/4     0.0442%
    h = 1/8     0.00285%
    h = 1/16    0.000179%

The other two symmetry errors also fell below 0.001% at the finest spacing. This changes our interpretation of the coarse simulation. Large errors in this test can come from a lattice that fails to resolve the evolving field. Refining the rule tests its continuum limit. The same improvement has since been demonstrated directly for a physical clock — an exact bound object of the revised rule, boosted rather than launched, whose timing error falls at the same fourth power (section 23). For clocks assembled by hand under the original rule it remains unshown, and section 23 also explains why those clocks were never the right test.

**How exact is that fourth power?** We continued the refinement to seven spacings between one twelfth and one twenty-fourth of a site. Each consecutive ratio of errors agrees with the fourth-power prediction to four significant figures. For the three-boost relation the measured ratios are 1.851, 1.705, 1.6013, 1.5238, 1.4639 and 1.4161, against predictions 1.852, 1.7046, 1.6018, 1.5242, 1.4641 and 1.4164; the two other relations behave the same way. The exponent is 4.000 over a factor of two in spacing. A second starting configuration has a prefactor 1.88 times larger but the same exponent, so the configuration sets the size of the error and the lattice sets its rate of disappearance.

![](art/symmetry.svg)

Two cautions come with that number. The three-boost error is weighted by position, so it is sensitive to how far away the periodic copies are in a way the other two are not; a box of 12 widths gives a contaminated answer, while boxes of 18, 24 and 30 widths agree, in one case to thirteen digits. The contamination has been traced: the array of positions used to build the boost generator is discontinuous where the periodic box closes on itself, and the spatial operator divides by the square of the spacing, so a field amplitude of one part in ten million at that seam produces an error growing as the inverse cube of the spacing. Fitting the whole small-box sequence to a fourth power minus an inverse cube, with the fourth-power coefficient taken from the large box, recovers every point with a seam coefficient constant to three percent. A third caution concerns the number rather than its trend, and we have since measured it rather than merely warning about it. The error is divided by a boost charge that depends on where the spatial origin is placed. At the same spacing, box, configuration and time, that choice has a zero and a pole within two percent of the box width of the origin we used — the pole sitting exactly at the field’s own energy centroid — so moving the origin by less than a fifth of the field’s width sends the same measurement from one part in a billion to three parts in a thousand, six orders of magnitude, through both. The numerator is an exact quadratic in the shift and the divisor an exact linear function, as the algebra requires, and the prediction of one shift from three others holds to a part in ten billion even at times when the diagnostic is meaningless, because it is algebra rather than physics. Across seven spacings and four different origins the exponent is 4.00 in every case, with the whole family differing by a constant factor of 7.1 at every spacing. So the table measures the exponent, and the amplitude is not a measurement of anything.

**What can be quoted instead.** Two replacements were built that do not refer to an origin at all. The informative one is the rotation that two perpendicular boosts produce when applied in the two orders — the lattice’s version of the rotation that composing two boosts produces in relativity, which must equal the product of the two rapidities. The lattice falls short of that product by 6.2 parts in a million at a spacing of one sixteenth, and that shortfall falls as the fourth power of the spacing with an exponent of 4.011 measured end to end, agreeing with a fourth power to between 0.04 and 0.7 percent at every step. It is unchanged by doubling the box (nine digits), by halving the time step (six digits), and by the substeps of its own construction (nine digits), and its size sits seven percent below the rotation error, which is the right company since both test the same bracket. If a single number is wanted for how far this lattice sits from relativistic symmetry, it is that one, together with its spacing — not the quantity in the table.

**A monitor for the contamination.** The seam itself can be watched directly, by testing a bracket that the continuum theory satisfies identically and the seam spoils. In a clean box it reads two parts in 10¹⁶, flat in time and spacing; in the contaminated box it grows as the inverse square of the spacing, exactly the counting of the single commutator responsible, while the fraction of the field’s energy near the edge — the quantity we had been using to check for this — stays constant to eleven percent across the same refinement. That is a direct measurement of why our earlier check was the wrong one. It also settles the late-time behaviour: in the larger box the monitor stays clean through the times where the smaller box’s result is destroyed, and the three-boost error there is a physical two parts in a hundred thousand rather than the catastrophic value the smaller box reports, so the uneven growth described below is contamination rather than physics, and the position-weighted diagnostic is trustworthy four times longer than we thought. And the error accumulates with time. Doubling the observation time from 64 to 128 units multiplies it by 3.1, independently of spacing, while the rotation and momentum errors grow by 2.1 and 2.4. The accumulation is not a power law: at 96 units the three-boost error is a third of its value at 64 and a tenth of its value at 128, so it oscillates inside a growing envelope, while the other two rise smoothly. The honest statement is a joint one. At a fixed observation time the lattice approaches relativistic symmetry as the fourth power of the spacing; at a fixed spacing the departure accumulates, smoothly for the two relations that do not weight by position and unevenly for the one that does.

**What would universal time require?** Different waves can experience different propagation geometries, as [Barceló, Liberati and Visser](https://arxiv.org/abs/gr-qc/0111059) showed. Even if interactions bring their limiting speeds together, as in the quantum models of [Anber and Donoghue](https://arxiv.org/abs/1102.0789), the internal rates of bound clocks still need testing. [Paige, Plato and Kim](https://arxiv.org/abs/1809.01517) found that how a quantum clock starts moving can affect its reading. For our classical packets we can compare different launches after the shapes settle. We can also vary the background and ask whether the ratio of two resting frequencies stays fixed, following the logic of [NIST’s comparison of hydrogen and cesium clocks](https://www.nist.gov/news-events/news/2018/06/nist-atomic-clock-comparison-confirms-key-assumptions-einsteins-elevator).

**Is the time in our equations an extra input?** It is not. The relations an internal observer can collect are coincidences, statements that when one clock reads a given value another subsystem is in a given state, and these are exactly the path through configurations with no rate attached. But the rate is recoverable: for a law of this kind the elapsed time between two configurations is fixed by the path and the kinetic term alone, through dt = P·dQ/P·P. This is the ephemeris time astronomers read off the planets, and the principle is [Jacobi’s](https://arxiv.org/abs/0903.3489) as revived by Barbour. We reconstructed elapsed time from unlabelled snapshots of our own model and recovered 100.007 against a true 100. What cannot be recovered is the origin, the sign and the unit of time, and nothing else. Among all possible readings, the ones in which the law keeps its simple form, with no friction term, are exactly the linear functions of our t; a badly chosen clock announces itself from inside as the same spurious drag on every subsystem at once.

**Then what is assumed about time?** Three things, and they should be named in place of the parameter t: that history is a one-parameter ordered continuum of states; that the law is autonomous and second order with a positive kinetic term, whose sign relative to the spatial term is what makes the geometry Lorentzian rather than Euclidean; and, on the lattice only, the grid frame and the integration step, which an observer could in principle detect.

**What this means for the moving clocks.** In the smooth limit the slowdown of a moving clock is an identity rather than a measurement. If a configuration solves the equations, so does its boosted copy, and every local reading of the boosted copy at the moving position equals the resting reading at time t divided by the usual factor. We confirmed this numerically for both clock species, to about two parts in a hundred thousand of the accumulated phase. That sharpens what our lattice measurements can mean: they test the lattice and the preparation, not the principle. Three effects of that kind have now been separated. A packet launched by a phase gradient is not the boost of the resting packet at all; judged by whether it still obeys the resting packet’s own relation between readouts, it misses by 0.15 to 0.64 where an exactly boosted packet sits at 0.05 to 0.08. The naïve rate estimator is biased by up to 0.16 percentage points even for an exact boost, because these packets are not stationary and the two fits cover different stretches of the clock’s own time. And the spatial stencil alone, at unit spacing, shifts the two species by −0.09 and +0.20 percentage points, in opposite directions, falling to −0.05 and +0.02 at spacing 0.8. Those numbers are the size of the discrepancies we had been reporting.

**Can an observer do without t entirely?** We built a small universe with three clocks, two at rest and one moving, and asked whether the relations among their readings follow from the model with nothing fitted. They do, to between 0.012 and 0.036 radians over about 70 radians of accumulated phase, using each clock’s own speed and the potential of its two companions. Leaving the potential out fails by a factor of ten, so the agreement is a joint test of the time dilation and the attraction, not of kinematics alone.

## 26. Do two of these objects pull each other closer?

We placed two prepared packets at rest with no initial background field. We also launched each alone. We compared the center of each packet with the center calculated by adding the two isolated density patterns. We repeated the test with one packet’s oscillation reversed to check how much of the apparent movement came from interference.

![](art/pair.svg)

The first wave reaching the other packet gives it a brief push. After that, the measured centers continue to accelerate inward. For initial separations D of 128, 160 and 192 sites, we found

    inward acceleration × D² ≈ 2.27, 2.32 and 2.27.

A weak static source with the measured energy E predicts E/(4π) ≈ 2.33.

**Why that coefficient contains no free parameter.** The interaction energy is homogeneous of degree four in the field, and it vanishes, with vanishing gradient, along the line where the cell's squared amplitudes are all equal. That line is an exact set of equilibria of the lattice rule at every spacing, not only in the smooth limit: a uniform field has zero energy to 3 × 10⁻¹², zero force to 3 × 10⁻¹⁵, and the vacuum has exactly one zero mode. The long-range field is motion along that line. It is therefore exactly massless in the discrete model, which is why its far field is a clean inverse distance rather than a screened one, and its strength is fixed by the vacuum amplitude alone,

    G = 1/(4πρ₀²),     ρ₀ = 1 here.

The combination E − dD/dt of this section is the conservation law belonging to rescaling the field, and D is the charge of that rescaling. For an object that repeats periodically the average of its rate of change vanishes, which is the virial theorem, and that is why gravitational charge equals total energy. The same identity says something we had not noticed: any periodically repeating object of energy E must carry a tail in the squared amplitude falling as E/2πr, so for such an object the long-range field is not optional. That a light-like wave sources almost nothing is a separate fact, which holds because the trace of its stress vanishes at every point, and not a consequence of this identity. We have also not exhibited an exactly periodic localized solution of the original rule; round406 showed none exists with a finite list of frequencies, and Derrick's theorem excludes static ones. The agreement depends on what we track. Fitting the position inside a smaller region changed the distance exponent from 2.00 to 1.81. A momentum measurement gave 2.56. We suspected that waves from the periodic copy of the source reached the detector edge in the most widely separated pair. Increasing that box from 540 to 660 sites per side changed the momentum exponent to 2.06. The center-based exponent changed only from 2.00 to 1.99. The boundary affected the two measurements differently.

For the second kind of clock the isolated energy predicts a coefficient of 1.73. The three observed values were 1.66, 1.74 and 1.67. The distance exponent was 1.97 in the main region and 1.50 in the smaller one. We then replaced just one packet, keeping the other packet’s initial state fixed. At separation 160, the two kinds of probe differed in acceleration by about 0.2% for one source and 1.1% for the other. At separation 128 both differences were about 1%. We compared each mixed pair with the mean over the two initial signs in the corresponding identical pair. The larger measurement region includes most of the packet. Tracking just the inner part at separation 160 gave differences of 18% and 23%. A deforming core and a whole packet can give different answers to the question of equal fall. Both packets move, so changing the probe can also affect the source motion.

The force law matters even before the packets have moved very far. At a separation of 160, each packet shifted inward by 2.48 sites. Applying the static attraction from the moment the field arrived predicts only 0.75 sites. Including the impulse from the arriving wave predicts 2.61. We developed that explanation after seeing the trajectories.

**Could it predict a new distance?** For an initially absent field and a source that starts emitting at time zero, let h be the time since the wave reached the other packet. The point-source approximation gives

    inward shift ≈ E/(4π) × [h/D + h²/(2D²)].

The first term is the motion following the initial impulse. The second is the displacement from continued acceleration. Before running a fourth distance of 240 sites, we used the measured energy of an isolated packet to predict a shift of 1.57 sites. We measured 1.49. Omitting the impulse gave 0.33.

Across all four distances, using the larger box for the last two, the fitted exponents were 2.02 for the center and 2.05 for momentum. The smaller measurement region still gave 1.79. These four distances cover less than a factor of two. The evidence supports approximately inverse-square attraction over this range.

**Does a fast body fall the same way?** This is where the model parts company with both of its classical rivals, and we have now measured it rather than derived it. We flew packets past a resting source at speeds from 0.35 to 0.60 of the wave speed, at two impact parameters, with the strength of the source read from its own field rather than fitted — 1.7940 against the 1.7938875 the solver tabulates, agreeing to six parts in a hundred thousand. Writing the deflection as (2GM/b)(1 + c v²)/v², Newton predicts c = 0, general relativity c = +1, and this model c = −1. The measurement gives c = −0.98 at the larger impact parameter and −1.24 at the smaller, inside a window fixed before the runs. In absolute terms the model’s prediction comes out at 1.018 ± 0.033 of the measured deflection, Newton’s at 0.760 and general relativity’s at 0.582. At six tenths of the wave speed a body is deflected by half the general-relativistic amount and three quarters of the Newtonian one.

![](art/deflect.svg)

**And its pull weakens as it moves.** The same runs measured the field around a packet launched at speed v and found its strength across the direction of motion unchanged to 0.6% up to v = 0.54, which is the statement that the charge sourcing the field is the rest energy and falls as the inverse of the usual relativistic factor; sourcing by total energy would have required 18% more. This does not contradict the virial identity above. For a body at rest the two agree exactly, internal motion and binding included, which is why a bound object’s charge is its whole energy; the distinction appears only when the body as a whole moves, and for light, which sources almost nothing.

**How much does unbound motion weigh?** None of it, and we can now say that as a number. Define the ratio of what a disturbance contributes to the attraction to what it contributes to the energy. General relativity sets that ratio to one for everything. This model sets it to the inverse square of the relativistic factor, so it falls to zero as the disturbance approaches the wave speed. Measured across fifteen cases from the slowest to a quarter of the speed of light, the ratio follows that law to one part in seven hundred; for pure waves it follows a separate prediction, fixed in advance, over five decades of wavelength and amplitude to two parts in ten thousand. The cleanest version of the result needs no fitting at all: a packet of bound field leaves a static tail of 22.1 in our units, and pure radiation of twice that energy leaves a tail of exactly zero. We have since tested the shape of that tail rather than its total, and more stringently. The prediction fixes the deficit in the squared amplitude at every point, not merely its integral: it should equal the energy enclosed divided by two pi times the distance, with nothing adjustable anywhere. Compared point by point against the measured energy density, with no fitted coefficient, the measured field comes to 0.9992 of the predicted one, at a correlation of 0.999993. That is the sharpest form in which this model's attraction has been confirmed. The same test on a box full of objects instead of one gives about six tenths, which is as it should be: the law assumes a single isolated source, and in a crowded box no region is far from everything. So it is a statement about isolated objects, and the formation results, obtained in exactly the crowded regime, do not inherit its precision. That crowded figure deserves less weight than the precise one: those runs begin from a random field, and repeating one with a different random start moves the answer by several hundredths, so only the trend across densities is firm, not any single value along it. The isolated measurement has no such looseness, because the object it starts from is solved rather than drawn at random. We have since untangled two things that figure was mixing together. Repeating the most dilute case in a box half again as wide moves the answer from one and seven tenths of a percent below the prediction to a third of a percent, which is no longer distinguishable from exact agreement, and sixteen runs put the shift at odds of about a thousand to one. So at low density the shortfall was the finite box cutting the tail off, not the law failing, and a dilute field in a large enough box obeys it as well as a single solved object does. The crowded case is a different matter, and the honest statement about it is narrower than the one we made above: the relation being tested keeps only the first term of an expansion, and at the density where structures form that term is no longer the whole story. What stops describing the field there is the linearised form, not the attraction it came from. One caution belongs with the result. It is a measurement of the classical theory, in which the mediating mode is exactly massless and an inverse-distance tail is what the equations demand. In the quantised theory the same mode is massive and the tail is cut off below four Compton wavelengths of the matter it binds — well inside the range over which this agreement was measured. The agreement is real, and it is agreement about the classical model. Adding heat to a body increases its weight by 0.43 of what it adds to its energy, and adding light increases it by 0.0013 of what it adds. This is the model’s sharpest disagreement with general relativity after the bending of light, and it is a disagreement about what gravitates rather than about how strongly. Along the direction of motion the field is compressed by just the factor that keeps the two statements consistent, and the two packets’ transverse impulses cancel, so the third law survives. Both results hold at one lattice spacing only, and the excess of two to seven percent over the point-particle prediction is not yet attributed; the packets also cannot be pushed past about 0.61, where they fragment, so the regime in which the three laws differ most remains out of reach for matter.

**Can an observer infer the dimension?** One recording is ambiguous. A slowly growing source in three dimensions can imitate a sudden source in two. With two detectors at different distances we can eliminate the shared source history by comparing the predicted propagation between them. With a shared calibration this identified three dimensions in all 36 comparisons using the packet trajectories. With independent unknown detector gains it succeeded in 20. Those comparisons reuse the same trajectories.

**Could the physics favor three dimensions?** We asked which dimensions allow both a weak static field of finite energy around a packet and an energy advantage for binding at arbitrarily small wave action. Wave action N measures the amount of oscillation, approximately the energy divided by the resting frequency. We hold it fixed for this comparison.

In two dimensions the field of an isolated weak source has a logarithmic large-distance divergence. In higher dimensions a smooth packet of radius R pays an energy cost for localization and gains energy through attraction.

    localization cost ∝ N/R²
    attraction gain ∝ N²/R^(d−2)

In three dimensions the gain eventually exceeds the cost as R increases. In four dimensions the ratio stays proportional to N. In higher dimensions it decreases with R. For the weak static fields we considered, an energy bound extends the exclusion at small action in four or more dimensions to irregular packet shapes.

**What the solved objects show.** We have since solved the stationary objects themselves, at integer and intermediate dimensions, instead of comparing scaling estimates. The binding fraction follows the predicted power of the wave action, 1 − E/(mN) proportional to N raised to 2/(4 − d). The measured exponents are 1.335, 2.033, 2.767 and 4.280 at d = 2.5, 3, 3.25 and 3.5, against 1.333, 2, 2.667 and 4 — but the agreement degrades as the dimension rises, by 0.1%, 1.7%, 3.8% and 7.0% respectively and by 17% at 3.75, over narrow ranges of action, and we have not identified the cause of that drift. The exponent itself needs less than one might think: a mediator that is exactly massless, a dimension strictly between two and four, and a conserved charge whose mass varies along the flat direction. It does not need the quartic degree of the interaction, which merely supplies those ingredients without tuning. In four dimensions and above there is no object at all below a threshold in action, measured at 1467, 41913 and 1.33 million at d = 4, 5 and 6. Above that threshold compact large-amplitude objects do exist, and they passed every linear stability test we made, so we cannot say that higher dimensions are unable to hold matter. Time evolution agrees: in four dimensions packets below the threshold disperse, while large ones keep 87% and 96% of their action. In two dimensions a packet placed in empty space never becomes static, its central field drifting by E/2π per factor e of time, but it does not disperse either.

Circular orbits separate the dimensions more sharply than the objects do. Writing x for the depth of the field at the orbit, the squared ratio of radial to orbital frequency is [(4 − d) + 2x(d − 3)]/(1 − x). Three dimensions is stable already at first order in the field, as is any dimension below four. Four dimensions is stable at every radius but only at second order. Five and six dimensions are unstable in a weak field, becoming stable only when x exceeds 1/4 and 1/3 — and stable is not the same as bound: those five-dimensional orbits have more energy than their constituents at rest for x below one half, so they would not hold together.

These were comparisons under radial symmetry; they have since been repeated on full grids in each dimension, starting from disorder, and the selection survives and sharpens. In two dimensions nothing localizes at all — the densest region carries more than three times the energy the branch allows at its charge, and spreads rather than settling. In four, nothing forms below the threshold charge, every region that does form is above it, and an object placed in an ambient well that pushes it below its local threshold is destroyed outright: its peak amplitude falls monotonically by a factor of two thousand two hundred and stays down, while a heavier object at the same ambient value re-collapses to exactly the rescaled amplitude and holds it, ending some eight hundred times above the other. In a smaller box the doomed object appeared to bounce back, which we had flagged as a caveat; at twice the box it does not, so the bounce was the box rather than the object — the same lesson, twice in one study, that a box too small to hold the natural length of the problem invents its own answer. Halving the spacing changes none of it. That threshold had been a scaling argument; it is now a direct simulation of an object being destroyed by crossing it. Three dimensions is therefore the only integer dimension with all three properties: a static exterior of finite energy, bound objects at arbitrarily small action, and orbits that are stable in a weak field. It is not singled out by the bare existence of stable matter. The argument assumes a static mean field tending to the chosen vacuum and compares states at fixed action, and it holds the rule and the charge symmetry we imposed fixed, so it selects a dimension rather than deriving one. We have not simulated formation in any dimension other than three.

**Does the same rule bend waves?** At finite wavelength we measured a small effect. For wave number k the response predicted by this energy is

    β(k) = M(k) / [G(k) + M(k)].

Here M(k) and G(k) are the contributions of the two sets of steps to the squared frequency in vacuum. At small k they scale as k⁸ and k², respectively, and the eighth power is a consequence of how the rule was built rather than an accident. Its seven weights reproduce a single-column step from steps of one, four, six, nine, eleven, fourteen and sixteen columns, and written out they are the seven-point interpolation of a fifth root, exact through sixth order. That exactness is equivalent to the vanishing of the first six moments of the weights, which holds identically in whole numbers. The seventh moment does survive, but it enters only for waves that carry charge; for the neutral waves that carry the long-range field the first surviving moment is the eighth, and it fixes the coefficient exactly, at 231/10 in units of the spacing. The scaling we measured is therefore forced, with no number left to fit. Halving k should therefore reduce the response about 64 times. From 0.12 to 0.06 we measured a reduction by a factor of 61. All six measurements agreed with the full expression within 0.8%. This rule lets us explain the residual bending and why it vanishes for long waves. The gravitational response we sought would have to survive that limit.

**Does light itself generate the field?** We superposed two waves of equal frequency at a small angle. Their interference produces a stationary pattern of energy. We started with no scalar displacement at the pattern’s wave number and measured how much appeared per unit of input energy. Reversing the signs of both waves and averaging the two runs isolates the part that is unchanged by this reversal.

With physical wavelengths fixed, reducing the grid spacing from 1 to 1/8 lowered the light-like signal from 0.00155 to 1.14 × 10⁻¹⁰. The two massive signals stayed near 0.995 and 0.996. This measures one component of the generated field. We did not measure a force between beams.

Our original prediction for this test confused two limits. At fixed wavelength the gradient contribution tends to a constant as the spacing h shrinks. Only the numerator shrinks, as h⁸. The last halving gave an exponent of 7.98. The sixth power above applies when we lengthen the wave on a fixed grid.

**Why can matter accelerate while long waves travel straight?** To leading order our frequency equation is

    ω² = |k|² + m²(1 + S)².

A massive packet can lower its energy by moving toward smaller S. For a massless wave, setting m to zero removes S entirely. Geometrically this is what happens when a single factor rescales all local lengths and times together. It changes clock rates while preserving the paths of light.

**Can the same geometry describe both matter and its source?** In the smooth limit we can answer this for the full nonlinear field. Each position has three spatial remainders modulo five and one counter value. Together they give 625 classes. Interpolate each class to the same physical point. Write X = 1 + Q and separate its overall size ρ from its relative pattern n.

    ρ = √〈X²〉,     X = ρ n,     〈n²〉 = 1.

The brackets average over the 625 classes. Near the uniform state ρ agrees with 1 + S to first order. The distinction matters for strong waves.

The fifth steps give each component the same wave speed. The shorter links act on X², so their energy is quartic in X. Consequently changing the pattern n costs a factor ρ² in its kinetic term and ρ⁴ in its potential. Both factors have a geometric interpretation. The entire pattern moves according to the metric

    g = ρ² η,

where η is the flat spacetime metric. The equation for ρ also has a geometric form. In our units the scalar curvature R equals six times the trace T of the pattern’s stress tensor.

    R = −6 ρ⁻³ □ρ = 6 T.

Here □ is the spatial Laplacian minus the second time derivative. The pattern determines the curvature through its energy and stresses. The curvature in turn affects the pattern. This description requires positive ρ and fields that vary smoothly within each class.

We tested both equations by evolving the original lattice with all 625 classes and a pattern varying along one oblique direction. After four time units we measured the curvature from the microscopic acceleration and compared it with the stress prediction. Halving the spacing from 1/8 to 1/16 reduced the relative error from 8.44 × 10⁻⁷ to 5.31 × 10⁻⁸. We then started the geometric equations from the same initial state and evolved them independently. At time four the relative difference between the two predicted fields fell from 0.29% to about 0.0000066% across five spatial resolutions. We compared the displacement from vacuum and used paired time steps to remove the leading time integration error. This tests one evolving pattern over a short interval. Whether different moving clocks read the same proper time remains open.

**Which energy determines the strength of attraction?** At distance r, write the exterior amplitude as ρ = 1 − C/(4πr). The coefficient C measures the strength of the field. For a localized object with a static exterior, the equations give

    C = total energy − rate of change of D.

D measures changes in the field amplitude and the radial distribution of energy flow. For a repeating object its change over a period is zero. The average field strength then equals the rest energy, including the energy of binding and the field outside the object.

We launched two prepared packets with no exterior field. Both generated one. At radius 120 their late field strengths were 95.88% and 96.85% of the initial energies. Why was energy missing from the estimate?

An outgoing wave carries energy away. For a purely outgoing scalar wave the energy radiated through a sphere per unit time is

    power = 4πr² (∂ρ/∂t)².

The measured pulses carried away 4.19% and 3.20% of the initial energies. Subtracting these losses predicted both field strengths within 0.08% of the initial energy. We then varied the initial field, even reversing its sign. Across twelve preparations and three radii the largest error averaged over times 320 to 640 was 0.13%.

Shorter intervals gave errors up to 0.65%. In one strong launch energy also escaped through changes in the internal pattern. The field strength and the radiation estimate both exceeded the energy remaining near the packet by similar amounts. Their close agreement alone would have concealed this effect.

**Why three spatial dimensions enter again.** In D spacetime dimensions, multiplying every length and time by Ω multiplies the volume by Ω to the power D. The kinetic term has two derivatives, leaving two fewer powers. To absorb both measured factors into one metric we need

    Ω^(D−2) = ρ²,     Ω^D = ρ⁴.

For variable ρ these require Ω = ρ and D = 4. This explains a compatibility between our quartic rule and three spatial dimensions. A sixth-degree interaction would instead fit two spatial dimensions. We still chose the interaction and the graph.

This reproduces a known scalar theory of gravity. [Girelli, Liberati and Sindoni](https://arxiv.org/abs/0806.4239) derived a related geometry in a different field model. [Deruelle](https://arxiv.org/abs/1104.4608) discusses the equivalence principle in Nordström gravity. Its central limitation is now explicit. Multiplying the metric by a positive factor leaves the light cone unchanged.

## 27. Could a stronger coupling to light fix gravity?

Consider two narrow streams of light with equal energy. Reverse one of them. Its energy stays the same and its momentum changes sign. Can the long-range field convey that distinction to another stream?

**The classical prediction.** We compare the static part of the interaction at a fixed spatial wave number perpendicular to both streams. In [linearized general relativity](https://arxiv.org/abs/gr-qc/9712019), energy, momentum and stress all contribute. Dividing out the common distance dependence and setting the response between two resting sources to one gives, for beams at relative angle θ,

    K(θ) = 2(1 − cos θ)² = 3 − 4 cos θ + cos 2θ.

This coefficient is zero for parallel beams and eight for opposite beams. It describes one Fourier component of the interaction. It is not an acceleration in laboratory units.

**Why no scalar can.** The obstruction is not special to one field. Take any local theory of finitely many scalars with Lorentz symmetry and at most two derivatives. Its static long-range exchange is a sum of products of charges, each the integral of a density that does not change under a change of frame. A source moving at speed v therefore carries √(1 − v²) times its resting charge, and the interaction between two sources carries the factor (1 − v₁²)(1 − v₂²), which vanishes for light. The rays say the same thing, with one qualification. The highest-derivative part of every wave equation in such a theory is the flat one, so the characteristic surfaces are exactly flat and a ray in the short-wavelength limit cannot be bent at any order in the background. A packet of finite frequency does bend a little, through the position-dependent mass it acquires in the background, but that bending falls as the inverse square of the frequency and is therefore chromatic, where the bending of general relativity is the same for every color. Adding fields, enlarging the counter or changing the degree of the potential cannot alter this. Admitting higher derivatives would, because gradients of the background can then enter the leading part, but that is no longer a theory of this family. Within the family, every theory has d = 0.

**There is also nothing here to bend.** A sharper way to put the obstruction: in this model the only massless field is the long-range field itself. The waves we called light-like in section 20 are long-wavelength waves of that same field — the gravitational field examining itself — and every other excitation has a rest frequency. The model therefore has no massless matter to lens, and our measurement of zero deflection says that the gravitational scalar does not refract itself. An extension that produced bending would have to supply two things rather than one: a massless matter field to be bent, and a helicity-two field to bend it.

**Why one scalar fails.** Suppose a source pointing along direction i excites one long-range field by an amount aᵢ. A detector pointing along j responds to each unit of that field by bⱼ. Even allowing arbitrary directional dependence, the response is Kᵢⱼ = aᵢ bⱼ. It must satisfy

    K₊₊ K₋₋ = K₊₋ K₋₊.

For opposite directions the classical prediction gives zero on the left and 64 on the right. No adjustment of the two couplings can make these equal. This argument assumes linear response through one independent long-range mode at the chosen wave number.

**Would several ordinary fields suffice?** Suppose each field has positive quadratic energy and the same linear coupling for emission and detection. After diagonalizing the static energy, the interaction is a sum of products with positive weights. It must satisfy |K₊₋|² ≤ K₊₊ K₋₋ by the Cauchy–Schwarz inequality. The opposite beams violate this condition too. A theory with constraints can evade this argument. The signs of a static interaction alone do not determine whether propagating waves carry positive energy.

**Could the microscopic rule already provide more modes?** Write X = 1 + Q. The potential energy splits into nonnegative terms quadratic and quartic in X. At a static equilibrium in a periodic box, rescaling X must leave the energy unchanged to first order. Hence

    2V₂ + 4V₄ = 0.

Both terms must vanish. The fifth steps then make X constant within each of 625 groups, and the remaining links make X² common to all groups. The signs can differ. Every such equilibrium with nonzero resting clock frequencies has just one long-range mode. Additional modes can look long range in a small box and disappear when we measure at longer wavelengths.

We also tested two possible alternatives. For weak Gaussian fluctuations, combining nearby field readings into new observables still leaves at most one independent response diverging as the inverse squared wave number. Two traveling periodic backgrounds reproduced their initial states accurately, but small disturbances grew by factors of about 210 and 26 within one period. An interacting, persistent medium could behave differently.

**Can our waves supply a conserved source?** A symmetric relativistic stress tensor makes total energy flow equal to total momentum in units where the wave speed is one. A free wave of frequency ω carries energy current per unit wave action

    J(k) = ω(k) dω/dk.

The counter allows two waves of type one to feed a wave of type two. We found a conversion where the frequencies add exactly but the currents fail to add. At resonance the discrepancy accumulates over a free period, while any regular cubic correction to the current returns to its starting value on that free orbit. A nonlinear replay reproduced the predicted leading change within 0.02% at the smallest amplitude and finest time step tested.

This rules out an exact conserved momentum with that free-wave current and regular higher-order corrections at the tested spacings. Energy is still conserved. In a separate calculation holding the outgoing physical momentum at 0.4, the current mismatch fell from 0.00133 to 0.0000866 to 0.00000547 as we halved the spacing twice. A conservation law can therefore become accurate for smooth waves even when it fails on the grid.

**How would we test a revised rule?** The angular formula separates a constant, a term sensitive to direction and a term sensitive to the orientation of stress. We used the classical equation to generate synthetic readings for eight beam directions. A fit using energy, momentum and stress predicted 97 new beam directions to numerical precision. Yet the same minimum-norm fit missed the response matrix for streams at mixed speeds by 18%. For light, energy density equals the sum of transverse pressures, so the fit could not distinguish their coefficients. Adding one resting source resolved that ambiguity.

That exercise checks the measurement procedure. A revised microscopic rule would have to generate the responses independently. We should measure them for light and resting matter first, then predict moving mixtures without adjusting the rule.

**A more basic obstruction, which we should have identified first.** Everything in this model is a scalar: a single number at each site, carrying no orientation of its own. Look along a travelling scalar wave and rotate your view about its direction of travel, and nothing changes. A field that bends light the way gravity does cannot behave that way. Rotate about the line of sight and it must come back to itself only after half a turn — the behaviour physicists label helicity two. No collection of scalars, however they are combined, produces it. The small-wave spectrum of this model contains six hundred and twenty-five scalar modes and nothing else. We spent several sections asking whether the source of a tensor field could be made consistent; the spectrum settles the question before the source is reached, because there is no tensor wave to source.

**Binding does not rescue it.** One could hope that while no single wave has the right behaviour, some bound combination of them might. Weinberg and Witten showed that this hope fails in general: a theory with a conserved stress tensor that transforms properly under changes of reference frame cannot contain a massless particle of helicity two among its composite states. General relativity slips past this result because its own stress tensor is not a proper tensor on physical states — the freedom to relabel coordinates, the very thing that makes it a theory of geometry, is what breaks the theorem's assumption. This model has no such freedom. Its effective metric is built from the field amplitude on a fixed background, which is an ordinary measurable object rather than a redundancy of description. The escape route is not available here.

**What the bending measurements were really testing.** This changes how to read the experiments in which we inserted a tensor field by hand and found that light bent by the right amount, that both kinds of packet fell together, and that clocks shifted correctly. Those results follow from minimal coupling for any matter that respects special relativity. They confirm that the lattice reproduces that coupling faithfully, which is a demanding check of the discretisation and was worth making. They are not evidence that the model can generate the field we handed it.

**And a sign that rules out the obvious repair.** It is tempting to read this theory as the scale-changing part of general relativity, waiting for its tensor partner to be supplied. The signs forbid it. Einstein's equation relates the curvature to the trace of the matter content with one sign; this model relates them with the other. Completing the model's own action to a general geometry therefore yields a negative gravitational constant. More tellingly, the amplitude here is a healthy wave carrying positive energy, whereas the corresponding mode of general relativity carries the opposite sign and does not propagate at all. The two are not the same object with a piece missing. They are different objects.

## 28. Does the universe compute?

The connection between arithmetic and waves works in both directions within a specified family of models. The multiplication loop predicts cancellations at particular detectors. With the original cell connections, equal frequencies across five wave patterns force the multiplication loop. Changing those connections breaks the converse. A separate prediction about approximate conservation survives even when the loop ceases to multiply because it follows from cyclic addition.

**What follows from that structure?** Reversible steps realize addition. The chosen dependence of one step on another realizes multiplication. Connectivity defines possible paths. Propagation weights and interference determine which paths an observer can detect. Local dependencies suffice to reproduce a specified temporal order.

**Does relativity require sacrificing attraction?** On the coarse grid, adding a mass term μ²S²/2 reduced the three-boost error. It also changed the static equation for the field. At distance r the potential of a point source in the continuum is proportional to

    exp(−μr) / r.

The exponential suppresses attraction beyond distances of order 1/μ. That effect persists at arbitrarily fine resolution. The massless rule already approached the relativistic symmetry relations under refinement while keeping its long-range static response. This test gives us no reason to add the mass term.

**What remains missing?** The scalar changes resting frequencies but leaves the speed of long waves unchanged. The common metric in section 26 explains why this failure persists under refinement. Our model is classical. The missing light deflection arises before we ask how to quantize it. [Donoghue’s effective field theory](https://arxiv.org/abs/gr-qc/9405057) illustrates how quantum corrections to gravity can already be computed at low energies.

**Where does the explanation stop?** We can vary the number of directions, the wave equation and the gravitational coupling while leaving the product rule unchanged. Those changes have measurable consequences. The arithmetic alone therefore cannot determine all the physical laws tested here. The converse also fails for the weak exterior field. Observing that field would not tell us whether the multiplication loop exists.

**Would perfect clocks explain gravity?** We asked what would follow even if every weakly bound clock obeyed the relativistic rate exactly. Suppose one interaction transmits the effects of energy, momentum and stress at a common wave speed. Assume the same coefficients govern binding and radiation, and every allowed combination of sources radiates nonnegative energy.

Within this approximation, the clock requirement and the radiation test leave one number undetermined. Call it d, the response of a light-like wave to a stationary source, normalized by the attraction between slow objects. The allowed range is

    0 ≤ d ≤ 2.

At d = 0 long waves travel straight, as in our model. At d = 2 they have the full reference deflection.

**What d is, in standard terms.** This family is massless scalar-tensor gravity, and d = 1 + γ, where γ is the quantity that light bending and radio-signal delay measure in the solar system. The Cassini spacecraft measured γ − 1 = (2.1 ± 2.3) × 10⁻⁵. Our model sits at the far end of the family, d = 0 and γ = −1. Stated plainly, the attraction measured in section 26 is the very component that observation constrains to be nearly absent. In the standard parametrization a probe of speed v passing a mass M at distance b is deflected by (2GM/b)(1/v² + γ), and this model has γ = −1 exactly, so its deflection is (2GM/b)(1/v² − 1): always weaker than Newton’s, never stronger, and zero for light. We confirmed that law three independent ways, by closed-form orbit, by integrating the force, and by the impulse approximation, agreeing to six digits. The same factor makes the ratio of gravitational charge to inertia fall as the inverse square of the usual relativistic factor, so a body moving at speed v falls short of the Newtonian acceleration by a fraction v² across its path and 2v² along it. At the Earth’s orbital speed that is a part in a hundred million; for a binary pulsar a part in a million; for light, everything. Bound objects are the exception that makes the model look ordinary at low speed, because for them the pressure integral vanishes and the charge is the whole energy, binding included. There is also a sign obstruction to repairing this from the inside. The amplitude's own action is the conformal part of the Einstein-Hilbert action with the opposite sign, so completing it into a metric theory would give a negative gravitational constant and waves of negative energy. The amplitude can be an additional scalar beside a metric. It cannot be the metric's own scale. Both limits permit ideal clocks in this calculation. They differ in what an oscillating source can emit. The predicted weight of radiation from the isotropic part of the transverse stress is 1 − d/2. Measuring this component would independently test the bending prediction. We imposed ideal timing here. The lattice has yet to produce it universally.

The seven-term model assumes three spatial axes and continuous time. Earlier results using discrete updates or explicitly relativistic equations cannot establish that these properties emerge in this model.

**The decisive experiment, and its answer.** The argument above separates two questions we had been treating as one. Generating a field that bends light is impossible in this family, so what remains is narrower and sharper: given such a field, do the lattice's own clocks, packets and waves all respond to one and the same geometry? We tested that by supplying a helicity-two exchange by hand, changing only two site factors in the rule and leaving it identical — bit for bit — to the original when the field is switched off. One calibration from slow matter fixes the strength; the deflection, the redshift of both clock species and the signal delay then follow with nothing left to adjust.

**They all see the same geometry, to one or two percent.** The bending coefficient comes out at 1.99933 against a predicted 1.99891, agreeing to two parts in ten thousand. Slow matter falls at 0.995 and 1.007 of the predicted rate for the two clock species. Both species redshift at 1.017 and 1.021 of prediction, agreeing with each other to four parts in a thousand. The signal delay, the weakest of the four, comes out at 1.027. Every test was fixed in advance, and all four pass.

Getting there required correcting the probe rather than the theory. Our first attempt found the two clock species disagreeing by 22%, which would have ruled out an emergent tensor as surely as an inserted one. The cause was that we had placed a packet prepared in isolation into the background instead of solving for the state the background actually supports. There is an exact identity on this lattice relating a bound state's frequency to the multipliers it sits in, and the placed packet violated it; preparing the probe properly, with its profile dilated and its momentum rescaled by the amounts that identity requires, moved the response from +0.074 with the wrong sign to −1.003 and −0.998, correct to three parts in a thousand, and restored the superposition of the separate effects for both species. The same identity sets the floor on these measurements at one to three percent, which is why the agreement above is quoted at that level and not better.

The equivalence principle in this construction is also an identity rather than a numerical coincidence. Falling under the two multipliers separately gives +1.816 and −0.795, which sum to 1.021 against 1.024 measured together; those coefficients are four times the kinetic energy and minus twice the mass energy, each divided by the total, so their sum is one precisely when the packet satisfies its own dilatation identity — which it does, with the three energies in the ratio 0.454, 0.398 and 0.149. This is the structure that makes gravitational charge equal total energy in section 26, arrived at independently.

So the coupling side of the problem is sound, and the obstruction is isolated to generating the field. That obstruction now has a specific form: a source that does not conserve momentum cannot consistently source a helicity-two field, because the identity guaranteeing consistency fails, and this rule's momentum conservation is only approximate at finite spacing. Whether that is fatal depends on its size rather than its existence, and we have not measured it.

The experiment that would settle the original question is harder, and part of it has now been done. Structures do form from disordered fields, at the rate the model predicts with nothing fitted, and they carry the long-range tail a bound object must carry while a contact-bound control does not. But they form only with the background held fixed by hand. With it free, the whole periodic box collapses on the free-fall time, which is the ordinary behaviour of gravitating matter and not a defect of this rule — no theory gives a static matter-filled universe. It does mean, though, that these runs cannot separate the growth of a structure from the collapse of everything around it, because when the matter fills the box the two timescales are the same. What remains is to separate them: matter dilute enough, or a region small enough against the distance light travels in the time available, that growth is fast compared with the global collapse, so that structures form, are identified by local observation alone, and then have both their internal clocks and the waves around them respond to one and the same geometry — with every parameter fixed across all of those tests.

**Where this leaves the question.** Of the four things we set out to explain, two are now settled inside the model and two are not. Arithmetic is a magnetic flux together with a conserved charge, exactly and checkably, although the energetic argument that singles out multiplication holds only for counters of thirteen labels or fewer and fails for every larger odd size we tested. Universal relativistic time is a theorem of the smooth limit; the rule’s own symmetry relations approach it as the fourth power of the spacing over seven spacings, and an exactly boosted bound object keeps that time to better than one part in ten million. The discrepancies reported earlier in this paper were preparation, estimator and resolution rather than physics. Three spatial dimensions is selected and not derived: it is the only integer dimension of this rule with a static exterior of finite energy, bound objects at arbitrarily small charge, and orbits stable in a weak field — but the rule was chosen by us. Gravity is where the model fails, and it fails definitely rather than inconclusively. It produces exactly the kind of attraction that solar-system measurements say must be nearly absent, it cannot bend light at all, it has no massless matter to bend, and the no-go argument of section 27 says that every theory reachable from it by adding scalar fields shares all three defects.

A successful result would explain why distinct observers agree on physical laws inside a computational model. Whether that is how our universe works would still require a prediction that distinguishes it experimentally from existing physics.
