---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while explaining why we observe three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** The same transformations can produce modular arithmetic and predict when waves cancel, but they leave several physical laws undecided, including how fast signals travel and how matter couples to gravity.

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

The product comes from the difference between the two orders of performing moves. With unbounded integer labels this is ordinary integer multiplication. In our principal simulations the counter wraps after five states. We can distinguish products only by their remainders modulo five.

**What did we assume?** We chose how a northward step changes the counter. This construction demonstrates how one algebra realizes both operations. We have yet to explain why nature would select it.

## 3a. Can an observer discover that arithmetic?

Replace the electromagnetic field with a simpler real wave. A number at each site and counter label describes the displacement. The wave has no electromagnetic polarization. Each update depends on the previous two values, differences with neighboring values and an optional interaction between waves.

    u(next) = 2u(now) − u(previous) + h² × force(now)

Here h is the time step. The graph specifies which neighbors can exchange signals. The counter average describes one wave. Deviations from it describe waves that vary around the counter.

**Hide the labels.** Give each site its own names for the counter states. Excite two labels at one position with equal and opposite pulses. One step east and one step north, a detector measures how much the arriving values vary around their mean. The routes east then north and north then east can bring pulses to different labels.

The readings from every pair of starting labels revealed the cycle lengths of a trip around a square in all 570 simulated scans. But a cycle and its reverse have the same length.

![](art/corners.svg)

**The missing measurement.** Send opposite pulses from two neighbors to one receiver. They cancel if they arrive at the same label. Repeated comparisons let observers at different positions agree on which labels correspond.

If every square at a corner performs the same oriented operation P there, moving to the next corner preserves that operation under the measured correspondence. Tiling a rectangle cancels the interior edges. Its boundary performs P exactly ab times. This test passed on 29 networks across 270,656 overlapping rectangle checks. It requires controlled resets, synchronized readings and access to the region.

## 3b. How much can a distant observer recover?

The local experiment lets us control individual counter values. Suppose we can only prepare one wave and record its return. Could we still tell which arithmetic the wave obeys?

In the multiplication rule, a northward step adds 0, 1, 2, 3 or 4 to the counter as we move east across five columns. A competing rule adds 0, 1, 2, 1 or 4. In the fourth column they differ by two. We tested these and other rules using a wave that repeats every five columns and rows. Along a third axis its starting shape is an unknown sum of cosines.

**What the receiver measures.** Group the five counter values into two oscillating patterns by measuring how strongly they vary once and twice around the counter. We compared both recordings at every time from 0 to 32 in the continuous-time model. The rival rules use the same initial shape.

![](art/receivers.svg)

With perfect precision the two rules are distinguishable. With an error of one millionth, a receiver at the origin can miss the difference even if it records continuously. Adding a second calibrated receiver eight units along the third axis separated the target from all 84 alternatives, even allowing the two patterns to exchange names.

These are numerical bounds for this family of rules and starting waves. We used nonnegative cosine weights summing to one, wavenumbers from zero to two, and zero initial velocity. Recovering the rule depends on what the observer can prepare and where they can measure.

## 4. Can the arithmetic predict something the detector has never measured?

Suppose the local measurement reveals a cycle of length five. Launch a positive pulse on one label and an equal negative pulse on the next. Place a second receiver four steps east and one step north.

There are five ways to choose where the northward step occurs. Suppose these are the only shortest routes, each has equal weight and the square operations agree. The first signal must be proportional to the sum below, where v is the input pulse and I leaves it unchanged.

    (I + P + P² + P³ + P⁴)v = 0

![](art/paths.svg)

**Prediction.** The receiver sees zero counter contrast on the first possible arrival. A receiver one site closer still sees a pulse. Direct wave simulations confirmed both predictions for cycles of three, five and seven. Reversing the counter advance in alternating columns broke the cancellation.

**What determines distance?** Give the wave additional links spanning ten sites. The five short routes still arrive first. Replace them with five-site links and the wave can move five east, one west and one north. Now a signal arrives after just three ticks.

The same arithmetic permits both travel times. If an observer defines distance by signal travel time, the available links and their strengths matter. Even the earliest allowed signal may fall below the detection threshold.

## 5. Can the waves multiply two independent inputs?

The previous test used a rectangular path. Here the senders prepare two waves and let them interact freely. One sender chooses a, the other b. On an m-state counter let δ = 2π/m. The initial field is

    u = 0.06 cos(δax + φ) + 0.2 cos[δ(z + by)].

The receiver knows neither input. It measures the average over all positions and labels. The senders repeat the experiment at evenly spaced initial phases φ. We compare with a second phase scan in which b is zero.

**Why does the answer have to be a product?** If moving north adds qx to the counter, choose k such that qk = b modulo m. Relabeling x by x+k and z by z+by preserves the connections. It introduces the second input while shifting the first wave’s phase by δak. The entire output curve shifts by that amount, with sign determined by the scan direction.

![](art/product.svg)

Here q = 2, m = 5, a = 2 and b = 3. The output is 3 because the inverse of two modulo five is three. Across four counter sizes, all 648 nonzero input combinations produced the predicted remainder. They are related tests of one symmetry.

**Preparation matters.** The signal survived a 1,024-fold refinement when the senders retained a pattern five sites wide. Its physical period shrank by the same factor. When we kept the physical wavelengths fixed, translating by five sites forced the original phase harmonic to vanish. This method requires microscopic control, repeated preparation and global readout.

## 6. Why do we observe three dimensions?

Counting accessible sites measures how the number of possibilities grows with distance. If V(R) is the number reachable within R steps, one estimate is

    d(R) = log₂[V(2R)/V(R)].

Internal states that become accessible at different scales can affect the inferred dimension. The counter rule itself permits different numbers of spatial axes. We therefore asked whether the dynamics make three axes special.

**A conditional result.** Apply a force at one point for a fixed interval, then switch it off. Average the total squared displacement after removing uniform drift. Call the result S. In D dimensions the number of wave modes in a small interval of wave number p grows as p raised to D−1. The displacement scales as 1/p at long wavelengths. Abrupt switching gives a 1/p² envelope at short wavelengths. Squaring and counting gives two integrals.

    Long waves      ∫₀¹ p^(D−3) dp
    Short waves     ∫₁^∞ p^(D−5) dp

![](art/finite.svg)

In three dimensions, increasing the physical volume and refining the grid together gave S = 5.202, 4.135, 3.941, 3.854 and 3.810. A separate continuum calculation predicted 3.772.

**Does the model generate that force?** We replaced the external source with a wave whose gradients generate a force on the average field. Across 45 interacting runs, the integrated drive in the second half was 95.5% to 102.6% of the first half. The source spread out and kept acting. Smoothing the external force also changed the dimension criterion. The reason for three dimensions remains open.

## 7. What would make a sequence of updates into physical time?

A tick orders the changes in the model. A clock measures the evolution of a physical object. Special relativity predicts how much time a clock moving at speed v should accumulate relative to a resting one.

    Δτ / Δt = √(1 − v²/c²)

Here c is the limiting speed of long waves. We tested whether an observer could read this slowing from an interacting wave on a grid of 1,000³ positions. The observer first recorded a stationary wave. It then estimated the moving wave’s position and speed from local readings.

**Control the preparation.** In one family we transformed every frequency and momentum using the Lorentz transformation. In a second we gave all components the same momentum shift. Both packets moved. Only the first had the relativistic relation built into its initial phases.

![](art/clocktest.svg)

We required a terminal delay within 5% of the prediction, a monotone clock, a bound on the full timing error and concentration of the packet throughout 100 samples. Nine sensors observed each run. The nine readings share one wave and one calibration.

At speed 0.35 the boosted wave passed at all nine locations. The momentum-shifted wave passed at none. One displaced sensor passed only 34 of 99 stricter intermediate checks on the boosted wave. Calibrating at the same displacement raised that to 98.

We can read a carefully prepared moving clock. Universal time dilation would require a much stronger result, including clocks put into motion through physical interactions.

## 8. What counts as energy?

A useful definition of energy should explain how a state changes in time. Our free field evolves on a repeating background. Suppose a mode advances by angle θ in four ticks of length h. Choose the frequency branch from zero up to half a turn per period. If J is the area enclosed by the normalized oscillation in its position–momentum plane divided by 2π, its energy is

    E = ωJ,     ω = θ/(4h).

Summing over modes gives a generator for evolution from one background period to the next. For a specified point launch, 121 successive detector readings estimated this energy on previously unseen graphs.

![](art/power.svg)

**Interactions complicate this definition.** For some short waves the phase advances combine to a full turn per background period. Near that resonance, keeping energy positive on those waves can require an unbounded coefficient in a proposed cubic correction as the box grows. The obstruction applies to a particular smooth expansion.

**A test lasting 6,571,452 periods.** On a tuned ring, the spatially uniform part of the field accelerated. Its displacement grew approximately as time squared. The resulting frequency shift accumulated into a phase change proportional to time cubed. Extending the experiment fourfold predicted a 64-fold increase in excess phase. The largest angular error was 0.00463 radians across forecasts reaching 37.26 radians.

These angles are measured modulo a turn. A separate calculation found a positive, locally conserved quantity for waves that vary around the counter. Its value weights different wave modes unequally. Under our finite-range assumptions, equal weights for every mode are impossible. Conservation alone cannot identify the generator of time evolution.

## 9. Does the field produce stable matter?

A particle candidate must stay localized, survive disturbances and move. The wave must also produce the field that binds it. In a slow-wave approximation the counter-dependent wave ψ and the field Φ that attracts it obey the following scaled equations.

    i ∂ψ/∂t = −∇²ψ − Φψ
    (1/c²) ∂²Φ/∂t² = ∇²Φ − N⁶ Φ⁵ + |ψ|²

The operator ∇² measures spatial variation. The parameter N sets the scale of the wave action. We evolved two spherically symmetric profiles and expanded each by 10% while keeping its total action fixed.

![](art/retention.svg)

By time 160 each coupled profile retained at least 99.67% of its action inside radius 25. Without the attraction the fraction was below 17%. A stronger disturbance produced a spreading tail around a persistent center.

**What could a ten-site box miss?** Matching this approximation to one microscopic parameter choice gave an estimated radius of about 8,200 sites for the larger profile. One radian of phase due to binding would require about 1.8 million ticks. Even the recent thousand-site grids cannot contain that profile at those parameters.

The moving-clock test used a different preparation. We still need one freely moving, self-bound object to pass both tests under the same microscopic rule.

## 10. Can one interaction account for clocks and light?

Binding changes a clock’s frequency slightly. If motion slows every clock by the same factor, it should also slow the frequency difference due to binding. At speed 0.68c the predicted factor is about 0.733. In the dilute approximation to our original interaction, this small correction instead grew to about 8.77 times its resting magnitude.

We changed which differences between neighboring field values generate the attraction. The new interaction improved the binding prediction. We then asked what it did to the bending of a fast signal.

![](art/contrast.svg)

For the original interaction the normalized response to a weak field stayed near one. The revised law predicted 1 − v²/c². A wave traveling at the limiting speed then had almost no response.

**Can we mix the two?** Let a be the fraction of the original interaction. In this family the smooth light response is a. The ratio of the predicted binding correction to the one required by relativity is

    [1 + a v²/(c² − v²)]⁴.

At 0.8c, keeping that correction within 1% requires a below 0.001402. That leaves at most 0.141% of the original light response.

This failure persists in the smooth approximation. Increasing the number of sites cannot change the formula. We therefore tested a field that also responds to momentum flow and stress.

## 11. What happens when we add gravity?

In Einstein’s theory a moving wave contributes energy, momentum and stress. The gravitational field also contributes to the equations governing its own evolution. We introduced these interactions explicitly and tested whether the simulated waves respect the resulting conservation condition.

At the first nonlinear order, the source combines three terms. R is the change in matter stress caused by recoil. M describes how the gravitational field changes the measurement of matter stress. B comes from the gravitational field’s own dynamics.

    Σμ ∂μ (Rμν + Mμν + Bμν) = 0

Across 192 continuum calculations, the largest normalized conservation error fell from 0.174 for recoil alone to 2.23 × 10⁻¹⁶ for all three terms. The grid approximation retained a small error that fell by about four when the spacing halved.

**Does a small conservation error guarantee the right wave?** We crossed a cone of scalar waves with a tensor wave and measured the response at four positions. The receiver compared the two opposite pairs and used the incoming frequency as a phase reference. At refinement n = 128, we used cone half angle 0.2/n and a detector radius proportional to n.

![](art/windows.svg)

The long observation lasted n² times the short one. Small differences in wave speed accumulated into a detectable phase error. Changing how the wave propagated across local groups of sites reduced that error dramatically while leaving the arithmetic unchanged. This improved a model in which we had supplied the gravitational law.

## 12. Can two detectors disagree about the same theory?

**Prediction from free waves.** We first calculated free-wave speeds in two directions. From those measurements and the known symmetry of the grid we predicted the leading error in a different experiment with new wave frequencies, crossing angles and detector orientations.

For the original propagation rule the predicted discrepancies were 7.076% and 5.179%. The two measured discrepancies agreed within 0.002 percentage points. The improved rule reduced both errors to less than 0.00038%.

**An independent measurement.** A detector at the center of a symmetric cone should read zero. Exchanging the transverse directions reverses the polarization response while leaving the cone unchanged. The improved rule failed this test in the first direction.

![](art/sensors.svg)

The difference of the two arm readings rejected a contribution that both shared. The center retained it.

We changed the spatial stress by a term whose divergence is zero. That choice preserves the conservation test, energy density and free-wave speeds. It reduced the unwanted central signal by a factor of about 209,000. A third direction chosen for this check gave a similar reduction.

The two detector readings constrain different parts of the theory. A theory selected by the first measurement alone would have missed a physical requirement of the second. These are perturbative calculations with specified incoming waves and fixed detector coordinates. A complete test would also let the measuring apparatus respond to gravity.

## 13. Can a test with free waves miss a failure of gravity?

We constructed two interactions that give exactly the same source for any pair of freely propagating waves. When matter recoils, the result also depends on how it couples directly to two gravitational waves at once. Physicists call this a contact interaction.

To see why, let F measure how far a wave is from satisfying its free equation. For a wave with phase advance p₀ per sample, expected free phase θ and sample duration H, define

    F(p) = 2[cos(p₀) − cos(θ)] / H².

We changed the interaction by a term proportional to F(p) + F(q), where p and q label two waves. This changes the trace of the stress, the part proportional to the spacetime metric. It vanishes for free waves. During recoil, a forced response contains a factor 1/F(p). Multiplying by F(p) cancels that denominator, leaving a finite contribution.

**A controlled comparison.** We kept the other gravitational interactions fixed and tested 48 new pairs of incoming matter waves. Doubling n halves the spacing. The original error stayed near 0.114. With the trace correction it fell by a factor of four at each step.

![](art/recoil.svg)

**What actually changes the prediction?** In 32 collisions we calculated the two polarizations of an outgoing gravitational wave. With contact fixed, changing the trace shifted the predicted amplitude vector by a median of 4.95% in the continuum calculation.

Changing how we describe the matter wave also changes the contact interaction. When we applied both changes together, the total sources agreed to within 5 × 10⁻¹⁶ relative to the sum of the separate contributions. The earlier test identified an inconsistent combination of terms. It could not choose a unique definition of matter stress.

## 14. Can a larger simulation restore conservation?

Consider two incoming matter waves that scatter and emit a long gravitational wave. Its leading amplitude depends on how each incoming and outgoing wave propagates. We can calculate that part from the free wave equation and the scattering strength without simulating the emitted wave.

**A symmetry hid an error.** Our first pairs traveled with opposite momenta. Some errors canceled. For a moving pair, exact conservation would require four vectors derived from the free wave equation to sum to zero after weighting. Each vector describes how the equation changes with frequency and momentum.

In one family of collisions we bounded the determinant of those four vectors away from zero at five grid spacings. This means no choice of nonzero weights can make the sum vanish. Enlarging the box at the same spacing leaves this problem in the wave equation.

**Why refinement helps.** For a phase advance θ per sample, the time component contains sin θ. The phases themselves add in these collisions. We therefore adjusted how each wave couples to gravity using a local approximation to the square root of θ/sin θ.

    x = 1 − cos θ          P(x) = 1 + x/6 + 19x²/360

![](art/soft.svg)

With the correction, the long-wavelength error fell about sixteenfold per halving of the spacing. At fixed emitted momentum it fell about fourfold on the finer grids. The calculation concerns a supplied gravitational interaction and assumes all other contributions remain finite as the emitted frequency approaches zero.

## 15. Can one wave equation improve both predictions?

A small conservation error still leaves a question about the amount of radiation. We tested whether one choice of wave equation could predict both the conservation condition and the amplitude of the emitted wave.

A five-site step contributes 25 times as much to the squared speed of a long wave as a one-site step of equal strength. Let J and k denote the strengths of these two steps. Holding their sum fixed as the grid changes alters the speed.

    Squared speed ∝ 25J + k

We kept this combination fixed for long waves. Applying the change at every wavelength made some short waves grow spontaneously. We therefore reduced the change for short waves and checked the stability bound over the full range of free waves.

**How we tested the interaction.** We calculated the correction to each wave’s amplitude from its free equation. We then applied it wherever that wave enters an interaction, including the gravitational field’s interaction with itself. We compared the resulting radiation with the continuum calculation for the same collision.

![](art/matched.svg)

The two versions use successively more accurate approximations to spatial and temporal derivatives. In the sixth-order version, halving the spacing reduced both errors roughly 66-fold. Exact conservation still fails at finite spacing. We also supplied the matter and gravitational interactions. This test shows how accurately a local rule can reproduce those equations. It leaves their origin unexplained.

## 16. Does the universe compute?

There are three distinct claims here.

**Can a physical model perform arithmetic?** Yes. Two independently prepared waves in this model produced modular products. A separate local experiment let observers reconstruct the operation around a square without sharing counter names.

**Can arithmetic constrain physical predictions?** Yes, conditionally. The measured cycle length predicted a missing wave arrival. We also needed to know which paths arrive together and how much weight each carries. The same cycle supported different travel times, dispersion laws and stress responses.

**Do those transformations explain our universe?** We have no such derivation. The model specifies a network and an order of updates. A particular displacement experiment favored three dimensions, but the field did not generate the required source. The moving clocks inherited relativistic preparation. The most successful gravity tests used interactions from Einstein’s theory.

The next test should combine what the separate experiments have established. Let a localized wave bind itself, acquire velocity through a collision and generate the field felt by another object. Use a resting clock and a traveling signal to infer that field. Predict the second object’s acceleration and accumulated time without changing the interaction or providing the receiver with its trajectory.

A successful result would establish a common mechanism inside the model. Connecting it to our universe would also require a measurable prediction that distinguishes it from existing physical theories.
