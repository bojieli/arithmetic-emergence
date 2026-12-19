---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** The same rule yields products modulo five and lets a local pulse identify 62 possible spaces in a controlled test, yet every periodic arithmetic launch we tested left two distinct spaces indistinguishable.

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

## 4. Can an observer infer space, time and arithmetic?

The update supplies a causal order. With one link per tick and a detectable front, the earliest arrival gives graph distance. Count the reachable states V(r) within r ticks. Eightfold growth on doubling r means three dimensions at that scale.

    d(r) = log₂[V(2r)/V(r)]

![](art/returnaxes.svg)

In an earlier wave experiment with a known point source, inferred dimensions were within 0.006 of two, three or four in all 15 primary tests. A specially chosen broad source and detector in two dimensions then reproduced all 1,129 samples of a three-dimensional return within 6 × 10⁻¹⁵. An additional measurement direction distinguished those cases.

An algorithm given unlabeled transition graphs and their family recovered the number of coherent product phases in all 80 cases. For free propagation, averaging over the counter removes the twist from the mean equation. The nonlinear interaction in section 6 can transfer information about the twist into that mean.

**How much space is enough?** A second estimator used both neighborhood growth and diffusion back to the starting point. It recovered all 20 large controls with two, three or four axes. Across 100 graphs it gave 31 correct answers and declined 69. One three-axis example gave a diffusion exponent near 5.90 while the walk was still spreading across internal states. A single exponent at one scale can misidentify dimension.

**Does multiplication select three dimensions?** For a rectangular loop with sides x and y, the counter shift can be written as xᵀBy. Here B lists the shifts for elementary loops. Reversing the order of the two steps reverses the sign. An elementary shift of one is enough to implement multiplication in that plane.

In three dimensions one coordinate can commute with the remaining two. In five dimensions we can have two independent planes, each computing products in the same counter, and still have one commuting coordinate. Both can give equal wave speeds in every direction at long wavelengths.

## 5. What additional symmetry would distinguish the dimensions?

Suppose that multiplying every nonzero counter label by the same invertible number could be realized by a physical symmetry of the lattice. The question is whether the wave harmonics can be exchanged without changing the law. This is a stronger requirement than simply renaming the counter values.

With five labels, doubling cycles through all nonzero values.

    1 → 2 → 4 → 3 → 1

On a single transverse plane a rotation or reflection can preserve oriented area or reverse it. Neither operation doubles the area modulo five. In four transverse coordinates, assign the two planes elementary counter shifts 1 and 2. Exchange the planes and reverse the orientation of one. The pair of shifts becomes (2, −1), exactly twice (1, 2) modulo five.

**A general restriction.** Let p be an odd prime. Assume one commuting axis and d−1 transverse coordinates whose loop matrix B is invertible modulo p. Let g generate all nonzero residues by repeated multiplication. A signed permutation R of these transverse coordinates must satisfy

    Rᵀ B R = g B  modulo p.

Taking determinants cancels det B. Since det R is ±1, we obtain

    g^(d−1) = 1  modulo p.
    Therefore p−1 divides d−1.

With p = 5 the smallest allowed dimension is five. We also checked the lowest wave frequencies in 43 classes of three- and five-dimensional examples. Four five-dimensional classes had a common lowest frequency for all four nonzero harmonics. The one successful three-dimensional class used a commuting direction that the symmetry preserves only modulo five. It has no fixed commuting coordinate axis.

A real field with five counter values has two independent complex harmonics, one for the senders and one for the clock. With three values it has only one. Keeping this separation, the specified symmetry and one fixed commuting axis rules out three dimensions in this family.

Identical rest frequencies are unnecessary for relativistic time dilation. The calculation shows what this particular symmetry would cost. It gives us a reason to test different clock frequencies against the same predicted elapsed time.

## 6. What physical law did we give the field?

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

## 7. Can two independent inputs change a clock?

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

## 8. What did the clock actually measure?

We tested 100 ordinary products across four scales, 25 with the twist reversed and 25 with it removed. Reversal predicts the negative of the product. Removal predicts zero. The detector used the same rule throughout.

![](art/clock.svg)

At time 0.8 the counter average already carried all 150 answers. The clock phase had no readable answers at the chosen threshold. At time 3.2 the clock phase gave all 150. The weakest successful modulation was about 1.9 × 10⁻¹² radians. Requiring 10⁻¹⁰ radians left 30 readable answers.

An independent calculation evolved the two counter frequencies and the mean separately while keeping their mutual interaction. It reproduced the decisions. Replacing S⁴/4 with S⁶/6 changed none of them. The predicted difference between the two laws was too small for these phase measurements to resolve.

**Could the inputs themselves contain the answer?** In a different launch, a flat graph reproduced an apparent product when the second sender imposed a phase proportional to its input times the column. Here B is identical in every column. A separate experiment with disjoint writes on different rows recovered 200 of 200 products from the mean field, using a different detector.

**What supplies the phase reference?** In a slow-wave calculation, changing a simply translates the pressure pattern for fixed b. A detector insensitive to translations therefore cannot recover the product. A second prepared wave supplies a reference. Comparing pressure harmonics then gave the right answer in all 1,500 views of 25 products. Those views reuse each trajectory at different origins. Rotating the reference independently changed the answers.

## 9. Does one speed imply one time?

If a wave has rest frequency Ω₀, momentum p and limiting speed c, relativistic motion predicts

    Ω² = Ω₀² + c²|p|²
    moving rate / rest rate = (Ω − p·v)/Ω₀ = √(1 − |v|²/c²).

The rate follows by tracking phase along the packet at velocity v = ∂Ω/∂p. A test of moving clocks therefore probes the shape of the whole frequency curve.

![](art/speeds.svg)

We launched weak packets in three counter harmonics along three axes and a diagonal. At ε = 1/64 their measured speeds ranged from 99.28% to 99.80% of c. Measuring time requires deciding which point of a spreading wave to follow.

**An apparent violation.** The center weighted by intensity moved faster than c in 13 of 240 intervals, even for freely propagating waves. Interference between opposite frequency components shifted the intensity. Removing the interference in a separate calculation explained all 13 jumps.

**Two clocks can still disagree.** On the five-state graph we found two stationary waves with exactly the same vacuum frequency. One is constant across the counter. The other oscillates twice around it. We maintained a weak mean field with scaled amplitude S/ε near 0.01 and compared their rates under U = S⁴/4.

At ε = 1 the first clock sped up by about 490 parts per million. The second slowed by ten. The mean oscillation feels a change in restoring force proportional to U″(S) = 3S². The other has zero counter mean and avoids it. With S⁶/6 the split disappears as ε shrinks if the background scales as ε, yet persists if it scales as √ε. A shared limiting speed leaves the clock question open.

## 10. Does energy determine the strength of attraction?

In the model a wave changes the counter average. That change affects another wave’s motion. We can calculate the resulting impulse in two ways. One assumes that each unit of wave energy contributes equally to the source. The other weights the spatial differences that appear in the actual interaction.

**How can we distinguish them?** Start with a resting source. Replace it with two waves traveling in opposite directions at equal speeds. Keep the same total free energy and zero net axial momentum. The waves separate, so each prediction includes the changing shape of the source. We measure the change in a probe’s transverse momentum per unit action relative to an isolated probe.

![](art/opposite.svg)

The original interaction counts differences across short and long links. The revised interaction of section 14 emphasizes the internal oscillation. In the example the waves have spatial wave numbers ±0.71, the initial separation from the probe is 36 and γ = 0.032.

For the revised interaction the energy prediction gave almost three times the observed impulse. Across 27 comparisons with internal motion, it missed every one by more than 10%. The spatial prediction came within 0.030% in all 27. For the original interaction both predictions passed the 10% test.

Here free energy is the sum of each free oscillation’s frequency times its positive action. We have yet to identify an exactly conserved energy for the driven, interacting field. The experiment tests a proposed source law under specified preparations.

## 11. Could stable matter explain three dimensions?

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

## 12. What if arbitrarily weak waves must bind?

There is a more restrictive test. Require binding at every sufficiently small positive action and a nonzero field flux at arbitrarily large distance. Flux measures how much of a source remains visible through an enclosing surface. In three dimensions constant flux gives a force proportional to 1/r².

![](art/flux.svg)

The fourth-power energy drains flux slowly enough that a finite box can hide the effect. The sixth-power energy permits a nonzero limiting flux. With that choice, a three-dimensional trial of width R gives

    E(R) = A M/R² − B M²/R + C M⁶/R³

for positive constants A, B and C and a suitable field amplitude. At every M greater than zero the negative term dominates for sufficiently large R. In four and higher dimensions the reduced problem has a minimum action for binding or fails to have a finite minimum. In one and two dimensions a nonzero limiting flux costs infinite exterior energy.

**Could a different shape evade the bound?** For the revised interaction we used the actual free oscillation frequencies in a static energy comparison. For four or more dimensions, a bound independent of packet shape gives

    E ≥ 0.55 T + 0.372 N² − G √M N √T.

T is the free energy above the lowest frequency at fixed action M, N measures the spatial gradient of the neutral field and G depends on dimension. Completing the square excludes negative energy for sufficiently small M. This covers mixed frequency bands and unequal widths. The comparison energy has no established conservation law in the full evolution.

In a periodic box a uniform field can lower the energy in any dimension by an amount proportional to M^(6/5) V^(−1/5), where V is volume. It fills the box. Counting this as a particle would give a false positive. Three dimensions remain a candidate under the extra weak-binding and flux requirements. We still need to establish stability.

## 13. Does a bound wave survive a disturbance?

A minimum of a static energy cannot tell us how much of a disturbed wave escapes. We restored the time dependence of the field in the three-dimensional approximation and evolved two of the predicted profiles.

In scaled units the wave ψ and its field Φ obey

    i ∂ψ/∂t = −∇²ψ − Φψ
    (1/c²) ∂²Φ/∂t² = ∇²Φ − N⁶ Φ⁵ + |ψ|².

Here ∇² measures spatial variation through second derivatives. We scaled the radius and amplitude using the initial wave action, so the parameter N measures that action in fixed units. The field travels at speed c. We used spherical symmetry to make the calculation practical.

![](art/retention.svg)

We expanded each wave by 10% without changing its total action. At time 160 the coupled waves retained at least 99.67% of their action inside radius 25. Without the coupling, the same expanded profiles retained between 16.4% and 16.8%. The coupled waves kept at least 99.4% inside through roughly 49 phase cycles. A stronger outward disturbance produced a spreading tail around a persistent center.

**Could the earlier boxes have tested these waves?** At ε = 1 the larger estimated root-mean-square radius is about 8,200 sites. Accumulating one radian of phase due to binding would take about 1.8 million ticks. A ten-site box cannot represent that profile. The estimates come from matching the slow equations to the microscopic coefficients. Direct evolution of the original discrete field at that size remains unverified.

## 14. Does a moving bound clock slow down correctly?

A wave bound by its own field oscillates at a slightly different frequency from a free wave. If motion slows every clock by the same factor, it must slow the difference between these frequencies by that factor too.

At 0.68c the expected factor is 0.7332. The free waves agreed closely. In the moving-wave approximation, the small binding correction in our original law instead grew to about 8.77 times its rest magnitude at the finest scale shown. The correction is negative and small. The total clock still slowed.

**Why did the binding change so much?** The original energy Mᵢ counts spatial differences from both internal oscillation and ordinary motion. A faster wave couples more strongly to the field it produces. Define Γ = 1/√(1−v²/c²). In the dilute limit, this interaction makes the binding correction scale as Γ⁷. Universal time dilation requires 1/Γ.

We changed which differences generate the interaction, leaving the free propagation rule fixed. Let Mₛ denote the local sum of squared differences over steps of length s, including the factor ½. The new law uses a weighted combination that is sensitive mainly to the internal oscillation.

    Original    K M₁ + J M₅
    Revised     K (4M₁ + M₄) / 5

![](art/binding.svg)

At ε = 1/32 and 0.68c, the revised binding ratio agreed with the target within 0.01% across three tested directions, two wave types and two actions. These are calculations for weak traveling profiles. We have yet to track a microscopic bound object through that motion.

## 15. Where is the information stored?

A detector can see the right answer near a clock even when the clock carries no information. To distinguish these possibilities we prepared three waves in separate regions. Each of two senders knows one input. A third wave serves as the clock. All three propagate by the revised rule with coupling γ = 0.001. The field repeats across two spatial directions and extends along the third.

The incoming waves oscillate once around the counter. The clock oscillates twice. The average over the counter is a third measurable component. In a narrow-pulse test this mean gave 25 correct products at time 6.4. Removing the clock preserved the answers. The clock intensity gave none at the original threshold.

**Why the difference?** The two senders drive the mean through one interaction. The mean then changes the clock through another. At weak coupling we expect the mean signal to scale as γ and the intensity change as γ². Raising γ from 0.001 to 0.25 reproduced both complex signals within 0.24% of those predictions. The clock could then resolve all 25 products. This changes the law, so we returned to γ = 0.001 for the main test.

**How does the detector determine the phase?** Let A and B be the two first-counter-mode signals, separated by their different axial oscillations. Let I be the first axial Fourier component of the clock’s intensity. To remove ambiguity about the origin, use

    D = I A conjugate(B) / |A B|.

A shift of the axial origin rotates I and B together. Changing the counter origin rotates A and B together. Both cancel. The detector can measure the two references in the field. It still needs to distinguish the harmonics and to know when and where to sample.

**What if only the clock is visible?** At fixed b, translating the first sender by s sites and changing the second sender’s phase β by −2πsb/5 leaves the entire projected clock and mean records unchanged. For the clock projection Y,

    Y(a,b,β) = Y(0,b,β + 2πab/5).

For example, two different products, 4 and 1, gave projected clock records agreeing within 3 × 10⁻¹⁶ after the phase adjustment. If β is independent and uniform in every launch, no number of such records can identify a uniformly distributed product better than chance for fixed nonzero b.

With the local reference signals available the detector recovered all 125 active labels in a noisy test at time 29.4 with γ = 0.032. This is the sampling time. Delivering the whole sample takes longer. The clock alone with the same single-reading convention recovered 27. Section 20 asks when a sequence of clock readings can replace these references.

## 16. Which part of a wave should count as a clock?

The arithmetic counter offers an alternative to intensity. Decompose the field into the average over the counter and two oscillations, one turning once around the counter and the other twice. Each oscillation has a complex amplitude A and a corresponding momentum P.

The interaction sums squared differences over the entire counter. Opposite frequencies pair together. Rotating A and P by the same phase changes none of these sums, and each oscillation can rotate independently. This symmetry gives a conserved quantity called charge. Here it has no assigned electrical meaning.

    ρ = −Im[conjugate(A) P]
    Q = Σ ρ                  X = Σ position × ρ / Q

In the update, adding a real multiple of P to A leaves ρ unchanged. When a link changes P, the charge lost at one end is gained at the other. A direct check found relative charge drift below 1.5 × 10⁻¹⁴. Local contributions can be negative, so conservation alone cannot guarantee a sensible trajectory.

**Test with two clocks.** We added the charges of two oscillations with equal weights. With the same launch as in section 9, every one of 2,880 measured segments across 12 runs stayed below c. Correcting the initial momentum of each frequency also removed the apparent violations in the intensity measurement.

Along the charge trajectory we computed the elapsed time predicted by relativity, using each measured displacement over a short interval Δt.

    τ = Σ Δt √[1 − (ΔX / cΔt)²]

We then asked when a copy at rest reached each observed phase. Ten of twelve preparations stayed within 1% of the predicted duration under both this calibration and a constant rest rate. The two failures used the strongest coupling and largest amplitude. Their discrepancies reached 1.93% even with the full rest history. Changing the initial momentum left almost the same discrepancy.

The next test uses the charge of the second oscillation alone. This leaves the first oscillation available to carry the inputs.

## 17. Can a moving clock receive the answer in time?

A narrow clock spread so quickly that a detector following its brightest point missed every product. We therefore made a broader pulse converge as it moved. Both senders start 30 units from the meeting point. Let Y measure distance from the clock’s initial center and T = 30/c. Its initial phase is

    φ(Y) = kY − Y² / [2T Ω″(k)].

The curvature Ω″ of the frequency curve determines how quickly different parts converge. The launch uses the distance and dispersion. It requires no knowledge of the product.

We tracked charge flowing through an axial region of radius four. With sender amplitudes of 3, an initial clock radius of 18 and communication at speed c, all 25 answers arrived too late to find half the intensity inside that region.

We increased the launch radius to 19.5 and restricted the answer detector to a radius of one. Three overlapping windows must agree at three consecutive observations. Steering still uses older data from the full region.

![](art/received.svg)

All 25 products arrived while at least 52.1% of the clock intensity remained within four axial units. All 37 controls stayed silent. Reversing the twist reversed all five tested answers as predicted. The most recent clock reading was 0.2 time units old. Its largest accumulated error through its own timestamp was below 0.070% of the predicted duration. Treating that reading as current gave errors up to 0.644%.

Under random displacements of magnitude 10⁻¹¹, increasing γ from 0.001 to 0.032 and raising the intensity threshold from 10⁻¹² to 1.024 × 10⁻⁹ restored 25 correct deliveries. A coherent disturbance at the measured frequency still produced false labels at the same root mean square amplitude.

The simulation supplies synchronized sensors, a launch location and a calibrated resting clock. The detector obeys a communication delay. Its components have yet to be constructed from the field itself.

## 18. Does the clock measure the predicted slowdown?

Suppose a clock should lose 0.04 units over 30. A clock with no slowdown at all would pass a 1% test of elapsed time. We therefore measured the lost time itself. For each short segment let β be the measured speed divided by c. Compare the relativistic prediction D with its leading approximation D₂.

    D = Σ Δt [1 − √(1 − β²)]
    D₂ = Σ Δt β²/2
    D − D₂ ≈ Σ Δt β⁴/8

We increased γ to 0.032 to strengthen the record. At five launch momenta in both directions and at rest the first answer to 2 × 2 was always 4. A stationary clock exposed to the senders nevertheless lost 0.00624 units against an isolated clock. The clock is sensitive to the computation.

![](art/timing.svg)

At launch momentum 0.10 the predicted delay was 0.58382. We measured 0.58415 against an isolated clock and 0.58001 against a resting clock exposed to the senders. With this second reference all ten moving trials were within 2% of the predicted delay. None had an error smaller than half the separation between the two predictions.

The figure compares endpoints. Across times 15 through 30 the square root had a slightly smaller average squared error with either reference. Both formulas improved substantially on zero delay. We then subtracted the stationary 2 × 2 disturbance from three new input pairs at four new signed momenta. All twelve corrected delays stayed within 0.00025 of the corresponding isolated moving controls throughout times 15 to 30, as predicted. The two formulas still changed rank between the final reading and the full interval.

## 19. Can a detector change the sign of a timing effect?

We first removed one sender at a time. Across 15 trials, adding the two individual clock shifts predicted the shift with both senders to within 0.022% at time 30. Each sender affected the clock without producing a confirmed product.

We then kept just one sender and reversed the launch momentum k of the clock. For each direction we subtracted the indicated age with the sender from the age without it. Call the resulting delay S(k). The direction effect is

    G(k) = S(k) − S(−k).

At time 30, increasing the box period from 120 to 180 barely changed G. Refining the grid mattered. At k = 0.10 the point reading fell from +165 to −3 millionths of a time unit across four resolutions. We cannot establish its limiting sign. At all four resolutions a radius of 2 gave positive G and a radius of 2.5 gave negative G.

The figure keeps the original grid and a radius of 4 fixed. Only the sample times and phase corrections change.

![](art/collection.svg)

The first detector combines simultaneous samples. The second takes the latest signals that could have reached the receiver, advancing their phases at the resting frequency. The third uses the two most recent samples to estimate the signal between sampling times. The fourth uses a common sample time 3.7 units earlier.

These instruments sample different events. At k = 0.10, the difference was negative for simultaneous samples and positive for the latest reachable samples in all four resolutions and at both broadcast intervals tested. By time 32 all four original methods agreed in sign. We assume synchronized sensors and immediate projection across a transverse slice. The result describes the instrument during an encounter. It cannot establish a universal clock law.

## 20. What can four waves compute together?

Consider two displacements in the plane, (a,c) and (d,b). Follow the first, then the second, then undo each in the same order. The extra counter change from taking the first displacement before the second is

    q = ab − cd   modulo five.

This is the signed area of the parallelogram they span. It extends the rectangular loop of section 2. Can a field produce the same number without being instructed to trace that loop?

**The experiment.** Each of four senders knows one number. Use the five-site periodic geometry of section 7. Instead of reserving the second counter oscillation for a clock, give it to the second pair of senders. The first pair uses column a and row b. The second pair uses column c and row 3d. The second oscillation winds twice around the counter, and 2 × 3 = 1 modulo five. Each column pulse starts on row zero.

The interaction averages squared wave differences over the counter. Different counter frequencies cancel in this average. Each pair separately produces a wave of one cycle along w. Its phase carries its product by the translation symmetry of section 7. If their strengths are equal, their sum after dividing by the common strength is approximately

    Z = exp(iδab) + exp[i(δcd + φ)],    δ = 2π/5.
    |Z|² = 2 + 2 cos(δq − φ).

We set the relative phase φ to 0.181 radians. With zero offset the cosine would confuse q with −q. At this offset there are five distinct magnitudes.

![](art/circles.svg)

The algebra determines the phase shifts. It gives no guarantee that the two signal strengths match. This is the main dynamical problem.

## 21. Can one measurement recover both products?

We solved the weak-interaction equations before running the four waves together. Each sender has a starting displacement and momentum. Its number changes only the location of that pattern. The predicted response for one pair on row j is

    gain(j) = Lᵀ Gⱼ R.

L and R contain the two launch values for the left and right senders. The four entries of Gⱼ come from propagating each combination of unit displacement and unit momentum. Reflection makes rows j and −j equivalent in this calculation. We solved gain(0) = gain(1) = gain(2) for each pair, then matched the two strengths. We chose tick 797 using the predicted strength and sensitivity to a one-tick error.

![](art/snapshot.svg)

**What passed?** The nonlinear simulation gave all 625 product differences correctly at the chosen time. All 2,500 single omissions and 625 interaction-off cases gave no answer. Reversing the twist reversed all the answers. Two finer resolutions gave all 625 again at the same physical time. The preparation repeats a microscopic pattern. These tests measure precision within that geometry.

**What does the observer need to know?** With a shared phase origin, the full complex measurement also identified both individual products in all 625 fresh trials. When both right senders added the same random phase, just 20 original pairs were recovered. Their difference remained readable in all 625 trials. Randomizing only one right sender left 71 correct differences.

The magnitude can also be measured from variation across five axial averages. Each average requires access to the transverse section. We supplied the detector, the phase offset and the observation time. The field evolved without further input.

## 22. Can the field tell an observer when to read?

The preceding detector was told the tick. We removed that input. Each snapshot contains four wave patterns, one per sender, separated by their axial and counter frequencies. In each pattern let u denote the complex amplitude across the transverse sites. Concentration changes with time even if the overall strength is unknown. Measure

    concentration = Σ |u|⁴ / (Σ |u|²)².

The free equation predicts the four concentrations at the desired event. A detector checks whether a snapshot matches that prediction. It also uses the four total powers to estimate the unequal signal strengths and correct the magnitude used to read the product difference.

**Does a matching pattern identify the event uniquely?** In 25 extended runs the answer was correct at tick 797 every time. In 22 of those runs the detector triggered again near tick 5,610. Five of the extra readings gave wrong numbers.

![](art/event.svg)

We added a second measurement per pattern, the sum of squared differences across neighboring transverse sites divided by eight times the total power. This measures spatial contrast. The combined detector rejected all the repeat events. It also worked in fresh extended runs. In a separate 1,601-tick test with independent strength errors up to 50%, it identified one event and read the correct difference in all 625 cases.

**What information did the observer need?** A receiver using nine transverse positions and a sequence of samples recognized the event and recovered all 625 differences with strengths varying by up to 25%. It stayed silent on all 525 controls. It still needs synchronized samples and the preparation model.

## 23. Can a receiver infer distance and arithmetic together?

Start four separated pulses moving inward. Two encode a and b, two encode c and d. Vary the distances of the two pairs independently, and vary each strength by up to 25%. The receiver knows the equation, pulse shapes and sampling interval. It has five possible recording start times. It must recover the start, both distance shifts and ab − cd modulo five.

![](art/ranging.svg)

The receiver fits 53 samples at each of five positions and predicts the next eight. We first required both distances to change by the same amount. Every forecast had less than 1% relative error, yet only 21 of 625 trials passed all tests. Most of the measured signal comes from the individual pulses. Much smaller interference terms carry the arithmetic.

Allowing two shifts raised the count to 623. Optimizing both shifts for every possible start time fixed the two missed cases. All 625 fresh trials also passed. The largest error in a pulse’s starting radius was below 0.000001 in simulation units.

**Which result is fragile?** In a separate test with one shared shift, independent noise of standard deviation 10⁻⁸ left every range within 0.005. A detector that could abstain gave 540 correct differences and declined 85. At ten times the noise it declined every answer. A systematic sampling delay of 0.01 had the opposite effect in the original test. Every range failed while 495 differences remained correct.

## 24. Can exact measurements determine which sites connect?

Consider two graphs with 20 × 10 × 10 positions and five counter values. Both have the same arithmetic in the first two directions. In the third direction, one returns to the starting column after ten steps. The other shifts the column by ten on crossing the boundary.

![](art/hidden.svg)

**Why are the graphs different?** Count all ten-step walks along unit links that end where they started. Only ten consecutive steps in one direction can wind around the third axis. In the first graph both signs of that walk return at all 10,000 states. In the second neither returns. All other walks agree on closure. The difference of 20,000 survives any relabeling.

**Why can a field miss this?** Suppose the displacement and momentum at launch both satisfy

    f(x + 10, y, w, z) = f(x, y, w, z).

Every operation in the update preserves this equality. The shifted neighbor always supplies the same value as the ordinary one. By induction the two histories agree everywhere for every tick. Our period-five arithmetic inputs have this symmetry. All 25 tested launches agreed through tick 797.

A small added wave proportional to cos(2πx/20) reverses sign under that shift. At amplitude 0.0001 it produced a difference of about 0.00000482 after one update at the boundary. Averaging over the third direction almost erased it. Both the preparation and the detector determine which connections are observable. This result concerns discrete graphs. It leaves continuum topology open.

## 25. Can a signal sent and received at one site identify space?

The preceding test measured a known boundary. An observer confined to one state has a harder problem. We varied the length of the third direction over all even values from 10 to 70 and used both connection rules. The observer knew the 62 candidates. It changed one counter component at one site and recorded only that component there.

The simulation used the full interaction. For each candidate the observer predicted the return using the linear equation, then chose the smallest maximum discrepancy over the recorded history. It divided each record by the launch amplitude.

![](art/echoes.svg)

A weaker pulse reduced the error from ignoring interactions. Combining two opposite launches also helped. Subtracting their histories cancels every term even in the initial amplitude. With h the magnitude and u the recorded field, the observer used

    [u(t, h) − u(t, −h)] / (2h).

**How reliable is 62 out of 62?** In the paired test at tick 70 the smallest guaranteed tolerance to error in the normalized trace was only about 8 × 10⁻¹⁰. In the weak single launch at tick 140 it was about 3 × 10⁻⁶. Duplicating a source ten columns away restored the original symmetry and erased the distinction between the two wraps.

This experiment separates a finite set of known alternatives. For an unknown world the observer would also have to infer the propagation law and decide which other connection patterns to consider.

## 26. Can a measured answer determine the next input?

When three inputs were present from the start, both detectors recovered ab and av in all 125 trials. Exchanging a traveling input changed the second result. To test feedback we prepared just a and b. At time 29.4 the receiver sampled the field. At 30.3 the simulation paused. An external controller took the measured product j from the mean field and committed to three continuations. The clock kept evolving. At 34.5 we added a pulse on row j, added one on the next row, or left the field alone.

![](art/decision.svg)

The first input a must remain available. If both operations work, the two active continuations must give

    a j = a²b       and       a(j + 1) = a²b + a   modulo five.

At 38.4 the mean and clock each recovered all 50 active answers and stayed silent on all 25 omissions. Both also gave every first answer. The two active answers differ for 20 of the 25 pairs. We used one new phase and noise draw per pair.

In five tests each, removing a erased both answers. Removing b erased the first while a separately supplied second pulse still worked. Without the twist, the first answer was zero. At the second reading the reference for a fell below threshold in all five cases.

**What did the controller do?** It read a phase, rounded it to a row and supplied a new pulse. It had no need for either original operand. We allowed 0.9 time units to gather samples from a radius of 0.9, then 4.2 to reach the far edge of the pulse at distance 4.5. The assumed signal speed is about 1.10. This budget assumes synchronized instruments, immediate processing and negligible transverse delay. The controller is external to the field equation.

## 27. Can the same wave stay localized and keep time?

In the feedback experiment the receiver initially extended 26.2 units along one axis. It focused near the origin. At the second delivery, time 39.3, about 50.9% of its projected intensity lay within four units along this axis. The same shape can focus under free propagation.

**How much could fit inside an actual sphere?** Repeat the transverse pattern over a cube of side 120. Each transverse site appears 960² times per slice. A disk of radius four centered at the origin contains at most 3,222 copies of any site. A sphere fits inside this disk extended over the measured axial interval. Its fraction of the projected intensity therefore satisfies

    fraction ≤ 0.509 × 3,222 / 960² < 0.00178.

Less than 0.18% could fit. A larger periodic box cannot turn this receiver into a localized particle. We therefore tried a different preparation that can spread in all three directions.

We prepared waves of different momenta to converge near time 30. The initial phases varied between the axial and transverse directions. We chose the launch using momentum 0.10 and tested it again at 0.15 and 0.20. The wave evolved freely throughout. No senders were present.

At the intended time more than half of both quantities lay inside the ball. Along the measured center of charge the phase recorded 95.76–96.19% of the predicted delay. A receiver on a straight line specified at launch recovered 99.87–100.19% of its own predicted delay. These receivers sample different points and compare against different trajectories.

**Does that accuracy persist?** At momentum 0.20 the measured center recovered 75% of the expected delay by time 5, 115% by time 15 and 96% by time 30. The largest accumulated error was below half a percent of total elapsed time. That apparently precise result conceals a large error in the effect being tested.

**Could a small box explain the error?** In a separate three-dimensional test with a different launch, increasing the grid from 900³ to 1,200³ at fixed spacing changed the recovered fraction of the delay from 85.7% to 87.6%. Changing γ from zero to 0.032 barely affected it. Both sizes held a majority of the charge and intensity in the moving and stationary balls only at sampled times from 26 to 33.6. These two sizes show a volume effect. They do not establish the limit in an infinite volume.

**What can we predict from a resting clock?** Shifting the central momentum of a Gaussian multiplies each Fourier component by a known factor. In free evolution the components evolve independently. Using 35 numbers from the resting field per frame, we predicted the indicated delay within 0.513% in 19 cases. This predicts the clock’s errors too. Agreement with that calculation cannot establish universal time dilation.

A separate free spherical wave kept over 55% of both quantities within radius four throughout the 9.9 units needed for feedback in a continuum calculation. It required incoming waves prepared over a large region. There were no senders. It disperses afterward.

## 28. The price of restoring time dilation

The revised law weakens the source per unit wave energy as speed increases. In the same smooth limit in which the bound clock improves, the source strength relative to rest approaches

    1 − v²/c².

For a massless wave traveling at c this is zero. We tested the response in the other direction too. A weak gradient that accelerated a massive probe produced vanishing first-order deflection of the smooth massless branch as the grid was refined. The model cannot explain gravitational bending of light this way.

**Could we simply add more scalar fields?** There is a mathematical obstacle. Suppose all the added fields have positive wave energy, share the same propagation law and use the same coupling to generate and respond to a field. Write f(v) for the list of their coupling strengths per unit energy at speed v. Normalize the rest vector to length one.

In the dilute binding calculation, common time dilation requires the length of f(v) to equal 1−v²/c². The interaction with a source at rest is the dot product of the two lists. It obeys the Cauchy–Schwarz inequality,

    |f(0) · f(v)| ≤ |f(v)| = 1 − v²/c².

If the couplings vary continuously up to the massless limit, the interaction must vanish. Increasing the number of such fields cannot fix it. This conclusion depends on the assumptions above, including the weak, dilute approximation. It does not exclude every possible scalar theory.

**What if the scalar waves travel at different speeds?** For independent positive channels traveling faster than the packet, a variational bound on the lowest binding energy still forces the response to vanish. In units where c = 1, a radial trial state gives

    |K(0,v)| ≤ Γ⁻² / √[arctan(Γv)/(Γv)].

The right side decreases as Γ⁻³ᐟ² at high speed. The argument requires a regular coupling that extends continuously to the massless limit. It leaves open radiating channels and independent couplings to distinct species.

## 29. Why can two source laws look identical?

When two sources of equal energy give different accelerations, we can reject a simple energy rule for those preparations. Agreement is harder to interpret. The propagation equation itself can force two different quantities to be nearly proportional.

Consider the original sum of spatial differences in section 14. Let λ be the eigenvalue of L for one free wave, θ the angle through which its oscillation advances every four ticks, and n = 1/ε. Write J̄ for the long-time average of the spatial quadratic ⟨u, Lu⟩ and E for frequency times positive action. For a single oscillatory branch,

    n² J̄ / E = 2λ θ′(λ) / θ(λ).

The four values within a period satisfy a symmetric eigenvalue problem with a phase across its ends. Differentiating with respect to that phase relates the sum of their squared amplitudes to the action across the boundary. This gives the equation above. An independent check using seven modes over 8,192 ticks agreed within 2 × 10⁻¹⁴.

For slow waves θ is approximately proportional to √λ. Substitution gives a ratio of one. The first correction for our rule is about 0.003334λ. Hence measurements on long waves alone can make a spatial interaction appear to couple to energy. The result concerns a sum over space averaged over time. Gravity would have to act locally on evolving sources as well.

**Can we predict the force without fitting it?** In the moving-source simulations a source first changes the mean field in proportion to γ. The mean then changes the probe through a second factor of γ. With zero initial mean, reversing γ and the mean together preserves the probe motion. At fixed finite time this gives

    Δv = γ² C + O(γ⁴).

We calculated C by evolving the free source, the disturbance it emitted and the response of a free probe. It reproduced all 72 signed velocity changes to within 0.116% relative error. Those results were already available. We then froze predictions for four new source preparations at six detector positions under two interactions. All 48 signs agreed and the largest relative error was 0.169%. These measurements share source histories. In a separate resolution test only seven of eleven qualifying ratios between the two laws changed by less than 0.05.

**Is this energy conserved during interaction?** The free energy is constant over four ticks of the linear rule. In one interacting example, adding a time-centered interaction energy still left a change of 8.458 × 10⁻¹¹ over four ticks. Interval arithmetic excludes zero. This rules out that exact formula. Other conserved quantities and approximate conservation at long wavelengths remain possible.

## 30. What changes if gravity responds to stress?

We imposed an additional tensor field and asked what velocity dependence is compatible with relativity. Set c = 1. Let u and v be the two velocities. For weak exchange bilinear in the packets’ stress tensors, symmetry and relativity allow a family of interactions after normalizing the attraction at rest.

    K(u,v) = a(1−u·v)² + (1−a)(1−|u|²)(1−|v|²)

Here K is an interaction per unit energy of each packet. All choices of a give the same result for two packets traveling together. They predict different bending for a massless ray passing a stationary source. Matching [the weak-field prediction of general relativity](https://arxiv.org/pdf/1105.3735#page=29) sets a = 2. This calibration came from outside the arithmetic model.

![](art/lens.svg)

A moving source distinguishes the laws even if we divide each result by its own static prediction. For a source moving at 0.8c in the same direction as a ray, the original energy-only coupling predicts 8.33 times its static bending. The calibrated stress interaction predicts one third. The plotted values come from integrating the weak force along the unperturbed ray.

The tensor model also failed a global test. In a flat periodic world its linear gravitational constraint requires the total source energy to vanish. An isolated positive source violates that requirement. Allowing an expanding geometry can accommodate it, but doing so in our test required supplying nonlinear gravitational equations.

## 31. Does the universe compute?

**What survives a change in the experiment?** The signed area of an integer loop appears as a counter shift and as the difference between two products carried by waves. The second result survives losing a common phase reference. It requires prepared senders, a way to recognize the measurement event and a particular interaction. In the separate experiment that feeds one answer into the next calculation, an external controller still supplies the next wave.

**What changes when the world gets larger?** The sharpest example came from a receding source. A disturbance could travel through the periodic boundary and reach a probe from the other side. In the weak-interaction calculation we separated that returning contribution from the direct one.

![](art/images.svg)

Removing the nearest axial return eliminated all four targeted sign reversals. The calculation agreed with 40 matched nonlinear measurements at the two smaller sizes within 0.0141% of the corresponding stationary response. This separates one source of error. The difference between the two source laws in section 10 remains a separate problem.

**What remains after controlling the boundary?** Preparing probes for their local field gave inward velocity changes in ten tests. The preparation itself shifted their initial speeds enough to reverse the apparent effect when comparing final velocities with vacuum. A fair comparison must match the measured starting speeds. In a separate calculation, two resting clocks agreed to first order in a uniform field. In a spatially varying field, their readings across five placements spanned 0.36% of the common timing shift. The calculation holds the clocks in place. A freely moving bound clock still needs to pass this test.

**Our conclusion.** The algebra predicts a measurable relation between multiplication and propagation. Even complete field histories can leave the underlying connections ambiguous. The model still requires a choice of dimension, an update rule and prepared observers. A unified explanation would have to predict stable moving matter, clock rates and gravitational effects from that same rule, then pass an independent physical test.
