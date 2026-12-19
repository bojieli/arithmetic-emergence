---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while explaining why we observe three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** A cyclic counter predicts how accurately weak waves conserve a measurable quantity, but the multiplication rule alone determines neither the number of spatial dimensions nor how gravity bends light.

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

**What did we assume?** We chose how a northward step changes the counter. This construction demonstrates how one algebra realizes both operations. We have yet to explain why nature would select it.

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

Only three large dimensions yield a finite nonzero limiting coefficient for this source. We measured 0.000935437 against a prediction of 0.000935435 in model units. A compact fourth direction preserved this response. Applying opposite forces at neighboring sites removed it.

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

## 14. Did we assume attraction and light bending?

**Attraction.** The matter experiment began with no external potential. We did choose an interaction energy density −g Φ ρ, where ρ is the matter density and Φ is a field with positive gradient energy. The same coupling g determines how matter produces the field and how another body responds.

    −∇²Φ = gρ,       U = −gΦ
    U(r) = −g² M / (4πr),       aᵣ = −g² M / (4πr²)

These equations apply to a weak static point source of strength M in three dimensions. Reversing g changes both production and response, so the force stays inward. Three spatial dimensions and an unscreened field give the inverse-square dependence. The calculation explains the sign within this model. It leaves the choice of interaction unexplained.

The simulation tested whether the field built up quickly enough to retain part of an initially unbound wave. That outcome depended on the launch. A separate static test found that a constant rest energy per unit action plus binding energy failed to predict the distant field strength across objects of different sizes.

**Beam deflection.** We used a different model for the beam. We assigned different interactions to waves uniform around the counter and waves varying around it. That choice let a source in the second group change the propagation of the first. A wave traveling more slowly on the side nearer the source should turn inward.

We measured the transverse momentum arriving at a detector relative to a source-free run. A weak-wave calculation predicted an inward angle of 2.346 microradians. The simulation gave 2.436. Reversing the offset reversed the shift. Halving the coupling reduced it by a factor of four. These checks support refraction of a scalar beam under the chosen interaction. The calculation and simulation share the same physical assumptions.

Neither experiment explains why arithmetic would require these couplings. To test that stronger claim we need to vary the interaction while keeping the arithmetic fixed.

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

Averaged over a time interval centered at 7σ, the measured radial gradients at 3σ, 4σ and 5σ were 1.000, 1.003 and 1.102 times the prediction. The outer result missed our 10% tolerance. Enlarging the box barely changed it. In a follow-up interval centered at 9σ the outer ratio fell to 1.001. The time elapsed since the signal arrived matters. This calculation tested the field around a packet. We have yet to measure the mutual acceleration of two stable bodies in this experiment.

**Is multiplication necessary for this field?** We changed the north step to add one to the counter at every column. East and north now commute. Traveling around a rectangle leaves the counter unchanged. Subtracting the north coordinate from the counter label turns this graph into five independent spatial grids.

We repeated the comparison with equal initial energy and the same spatial envelope, omitting the zero spatial momentum in both runs. At four packet widths, the late radial gradient was 0.99755 times the point-source prediction with multiplication and 0.99741 without it. Both packets retained over 99.6% of their energy inside the measurement radius over that interval.

The choice of packet matters. On the independent grids the second packet corresponds to an oscillating spatial pattern. A smooth pulse on those same grids spread outward, leaving less than 0.01% of its energy inside the radius. Comparing only to that pulse would have confused the loss of a concentrated source with the loss of multiplication.

## 20. What determines how far a wave bends?

Let α describe how a weak background changes a resting clock frequency and β how it changes the long-wave speed. With slow fall fixing the strength GM, a separate ray calculation in a prescribed spherical field gives the angle for a distant ray passing at impact parameter b.

    θ toward source ≈ (β/α) 2GM/(bc²)

The simplest shared rule scales both frequencies equally, so β/α = 1. General relativity gives 4GM/(bc²). Recovering that angle requires β/α = 2. Can we predict this ratio without using bending data?

**Can a common speed limit select the interaction?** We required that in each uniform background no small wave packet travel faster than the long waves there. We also required the leading wavelength-dependent correction to the long-wave speed to vanish. The original three-term rule failed the speed test. Its fastest packets traveled about 1.50 times as fast as the long waves.

Adjusting the strength of the three-term interaction to meet both requirements forced β/α = 1 within that restricted family. The result depended on which links we allowed. Adding one positive energy term involving the second difference across five-step links let the ratio vary again.

We then tested a seven-term family with the same arithmetic and identical free waves at zero background. Every member satisfied both propagation requirements, including the test for matter-like waves. The resting clocks had identical first-order responses. The long-wave speed could increase, decrease or stay fixed as the background changed. We verified those responses from the energy of the lattice. The corresponding inward, outward or absent bending follows from the ray calculation above.

**Can binding energy constrain the interaction?** Consider an object held together by its own weak scalar field. A stronger test asks whether its total energy, including the energy released when it binds, changes at the same fractional rate as a resting clock.

We studied a slowly varying wave packet in an approximation that conserves its wave action. Let N be the resting clock frequency relative to vacuum, v the wave speed relative to vacuum and χ the background field normalized so its gradient energy is |∇χ|²/2. Write B for the positive energy required to separate the object and R for its radius. A subscript zero denotes the vacuum value.

    D = (dN/dχ)²
    B/(N B₀) = (D/v)²
    R N/(R₀ v) = v/D

Why are these linked? Doubling the size of a fixed wave profile divides its kinetic energy by four and its attraction energy by two. Balancing those terms sets both the radius and the binding energy. Consequently, if the binding energy scales like the clock frequency, the radius also scales like the distance a wave travels during one clock cycle. Counting these as independent successes would overstate the evidence.

Numerical stationary solutions confirmed the scaling. In our initial family the binding test selected β/α = 4/3. Changing how the resting clock responds at second order allowed β/α = 2 as well. Choosing that change to recover the target angle would put the answer into the model.

## 21. Can arithmetic explain approximate conservation?

The binding calculation assumes the packet keeps approximately the same wave action. For a nearly monochromatic wave this is its energy divided by its frequency. One way the assumption can fail is for two waves to combine into another at their summed frequency.

Here the counter arithmetic constrains the physics directly. Label patterns have indices from zero to four. Combining two patterns adds their indices modulo five. Two waves with index one can therefore feed index two. The receiving wave must also have the right frequency and momentum for sustained resonant transfer.

In the seven-term rule we proved that two lowest-band waves with index one and momenta below 0.069 radians per site cannot meet those conditions. At higher momentum we found an allowed conversion. Direct nonlinear evolution reproduced its complex amplitude to within 0.15% in a refined test.

How much of an actual packet falls under this protection? For the stationary shape with a root-mean-square radius of 20 lattice spacings, 45% of the wave action lies outside the range covered by the proof. At radius 80 the fraction falls to 0.0034%. Being outside that range does not imply decay.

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

**Can a core develop where we initially put no matter?** We placed a coherent wave in a hollow sphere. The inner 16 sites in radius had zero initial displacement and momentum. We varied the initial wave strength four ways and tested whether the center kept a substantial energy fraction throughout a fixed interval.

All four trials failed the original test. In one trial the center briefly held 52% of the energy but fell to 4% during the same interval. Some conclusions changed when we enlarged the box. A field traveling outward could disturb the center again after reaching the edge.

**How large was the error?** We repeated that trial on a periodic grid with 720 sites on each side. We used an interval short enough that a wave traveling at the vacuum speed from a neighboring copy could not reach the center. We then changed the smaller box to let the average spherical wave continue outward. The smaller simulation used only its own field measurements.

![](art/boundary.svg)

On the 290-site grid this reduced the root-mean-square error in the central energy fraction from 12.45 percentage points to 0.17. In the later interval used to score persistence, grids with 290 to 500 sites per side gave central fractions averaging 17–18%, below our 20% criterion. The larger reference run ended before that later interval.

## 23. Does a moving object keep relativistic time?

We gave a prepared packet a spatial phase gradient. Its motion and shape then evolved freely. We measured its position from the center of the first oscillation pattern and read its phase through a window following that center. Each preparation had its own stationary control. In units where long waves travel at speed one, the prediction for uniform motion is

    moving rate / resting rate = √(1−v²).

All ten moving packets remained concentrated over roughly two binding times. Only four matched the predicted rate within 1%. In one run the packet traveled 62 sites and retained 96% of its initial first-pattern signal in a moving ball. Its speed in the second half was 0.234. The predicted rate ratio was 0.972 and the measured ratio was 0.934. Enlarging the grid changed the ratio by less than 0.0002.

With the nonlinear interaction disabled, six moving waves passed the rate test and all six spread out. A phase can follow the expected timing law even when there is no lasting object to carry it.

The localized packets also changed shape and speed. The discrepancy shows that speed alone failed to predict this clock reading under these launch conditions. Establishing universal proper time requires clocks with different internal states following comparable trajectories.

## 24. Does the universe compute?

Our strongest evidence connects an arithmetic symmetry to two physical measurements. The loop operation predicts cancellations at particular detectors. Cyclic symmetry predicts how quickly a weighted quantity can change as the wave amplitude decreases. The second prediction survives even when the loop ceases to multiply.

**What follows from that structure?** Reversible steps realize addition. The chosen dependence of one step on another realizes multiplication. Connectivity defines possible paths. Propagation weights and interference determine which paths an observer can detect. Local dependencies suffice to reproduce a specified temporal order.

**Where does the explanation stop?** We can vary the number of directions, the wave equation and the gravitational coupling while leaving the product rule unchanged. Those changes have measurable consequences. The arithmetic alone therefore cannot determine all the physical laws tested here. The converse also fails for the weak exterior field. Observing that field would not tell us whether the multiplication loop exists.

The seven-term model connects the counter, the approximate conservation law and finite-time localization of moving objects. It assumes three spatial axes and continuous time. Earlier results using discrete updates or explicitly relativistic equations cannot establish that these properties emerge in the seven-term model.

**A decisive next experiment.** Fix one local interaction and its conserved quantities. Start from disordered fields. Identify structures using only local observations. Predict which will persist, then use collisions to move two different kinds of clock. Ask whether the same energy that accounts for their formation predicts how both clocks and free waves respond to a distant source. Keep all parameters fixed across these tests.

A successful result would explain why distinct observers agree on physical laws inside a computational model. Whether that is how our universe works would still require a prediction that distinguishes it experimentally from existing physics.
