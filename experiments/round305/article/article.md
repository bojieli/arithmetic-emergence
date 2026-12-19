---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** The arithmetic of a simulated space predicts where a wave cancels, but the same arithmetic permits different travel times and has yet to explain three dimensions or gravity.

## 1. What would a returning light signal prove?

**Hypothesis.** The transformations that give integers their addition and multiplication laws also determine how physical signals propagate. If this is true, an observer should be able to discover the arithmetic by sending signals, then use it to predict something about motion or gravity.

[The paper that motivated the question](https://zenodo.org/records/24616012) constructs a source-free electromagnetic field on a closed space. It starts with a three-dimensional sphere and identifies 120 points at a time according to a symmetry group. The result is the Poincaré homology sphere. The construction specifies a distance rule and a time coordinate. The field repeats after T = πR/c, where R is the curvature radius and c is the speed of light.

**Test.** We launched a small Maxwell pulse in three orientations in each space, subtracted the background and measured the return at the launch point.

![](art/echoes.svg)

The prism and Poincaré spaces have equal volume and local curvature. Both give a full return at T, yet their first echoes differ by a factor of six.

Light reveals geometry here. Can the same transformations generate both light and geometry?

## 2. Where do addition and multiplication enter?

Our second experiment uses a discrete scalar field. It has no electromagnetic polarization. We call its waves light-like when their frequency approaches zero with momentum.

A state has three position coordinates x, y and w, and an internal counter z. Every coordinate wraps around. First give the counter five possible values, 0 through 4.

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

We choose a sequence of ticks. One update can depend only on the preceding two field values and on specified neighbors. This supplies a causal order. To predict how an internal clock runs, we must choose the strength of each link. Let L sum the differences between a site and its neighbors, with the following weights for one and five steps. A site spacing and a tick both equal 0.2ε in observer units.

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

We tested several versions. The main revision keeps the free propagation intact and changes which differences generate the interaction. Write Mₛ for half the sum of squared differences over steps of length s. The original source uses K M₁ + J M₅. The revised source uses K (4M₁ + M₄)/5. We vary the interaction coefficient γ from its original 0.001 and usually take U(S) = S⁶/6. The free-wave and tensor calculations below use the linearized scalar law. The tensor is a separate extension. The article describes a family of experiments, each with its assumptions identified.

## 5. Can two independent senders multiply numbers?

For the following three experiments we use the original link differences, γ = 0.032, U(S) = ε⁴S⁶/6 and the interaction denominator √(1+S²). The long links span m steps in the phase scans, where m is the counter size.

One sender knows a and prepares a wave with a cycles along x. The other knows b and prepares a wave with b cycles along y that also varies around the counter z. For a counter with m slots let δ = 2π/m. The two initial field values at each site are both

    u = 0.06 cos(δax + φ) + 0.2 cos[δ(z + by)].

The receiver measures one number per tick, the average field over all positions and counter values. It has no input labels. This requires collecting readings across the system.

**Why does the product appear?** Under the rule in section 2, replacing x with x + b and z with z + b × y preserves all the links. That relabeling turns the second wave with zero input into the wave for b. It also advances the first wave by δab. So the receiver must see the same trace as for zero input with the first phase reduced by δab.

If a Y step adds qx instead of x, we must shift by the number k satisfying qk = b modulo m. The output is then ak. For q = 2 and m = 5, the inverse of two is three, because twice three leaves remainder one.

![](art/product.svg)

In this example a = 2 and b = 3. The expected shift is 2 × 3 × 3 modulo five, or three. We stepped the first phase backward over one cycle and measured that shift. Across four counter sizes, all 648 tests with nonzero inputs gave the predicted answer using a reference cycle with b = 0. Removing the counter shift eliminated the signal in the control.

## 6. Does the product survive at larger scales?

There are three ways to change the scale of the experiment. We can move the boundaries farther away, shrink the spacing between sites, or restrict the patterns a sender can prepare. Each tests a different claim.

**Keep the pattern five sites wide.** We reduced the spacing by a factor of 1,024 and increased the run from 32 to 32,768 ticks to keep the elapsed time at 6.4. The phase signal survived. Its largest relative discrepancy from an independently integrated limiting equation was below 0.015%. This calculation uses an exact repeating pattern. It says nothing about disorder in a large box.

**Limit the initial slopes.** Halving the spacing now requires halving both wave amplitudes. The signal fell by about eight each time. It vanishes if either input is absent and is unchanged by reversing the counter wave. For small amplitudes α and β the first possible term is therefore proportional to αβ².

**Keep the physical wavelength fixed.** We placed one complete cycle of the first wave across a unit interval with 5n sites. The second wave varied only around the counter. Shift the first wave by j sites and call the observed mean M(j). Translating the entire system by five sites preserves every connection. Hence

    M(j+5) = M(j).

The first harmonic over 5n launches vanishes exactly for n greater than one. The lowest allowed harmonic has index n.

![](art/bandwidth.svg)

The orange curve measures that allowed harmonic. By eightfold refinement it was below 10⁻¹². The green curve measures the difference between phase averages when we change q from one to two. It remained visible. Can we measure the rule without preparing any spatial pattern?

## 7. What can a spatially uniform wave reveal?

At every position we prepared the same counter wave, with r cycles around the counter. We used m counter values and long steps of length m. A step along y shifts the counter by qx. The two opposite steps together give the wave a position-dependent coefficient

    D(x) = 2K₀ [1 − cos(2πkx/m)],    k = qr modulo m.

Here K₀ is the short-link weight in physical time units. An observer can measure k up to sign. The graph supplies q. The sender supplies r. This experiment measures a property of the graph using a known probe. The earlier two-sender experiment had a different purpose.

**What did we predict incorrectly?** For these odd counter sizes, the first two averages of D and D² agree across all nonzero products. We predicted that the mean would first distinguish the products at order t⁶ through differences between neighboring D values. That prediction failed in 24 of 212 cases. All 24 had nine counter states.

![](art/order.svg)

The same term in time also depends on the average of D³. The identity

    4 cos³ θ = 3 cos θ + cos 3θ

explains the exception. When the sequence repeats in three steps, cos 3θ equals one everywhere. The contribution we omitted survives averaging.

**An independent check.** We fixed the correction and tested counters with 15, 21 and 27 states in the limiting equations. At time 0.2 the formula recovered all 60 nonzero input labels up to sign, representing 30 distinct classes. The differences were tiny, at most 3.25 × 10⁻¹¹ in model units. At time 0.8 the short-time formula already failed for some eleven-state inputs. Detection in a noisy field remains open.

## 8. Can a receiver infer distance and arithmetic together?

Both arithmetic experiments used global averages. For a local receiver we used a different preparation. Start four separated pulses moving inward. Two encode a and b in the first counter harmonic. Two encode c and d in the second. We choose their launch rows so each pair produces a phase proportional to its product. Their relative phase measures the difference. Vary the distances of the two pairs independently, and vary each strength by up to 25%. The receiver knows the equation, pulse shapes and sampling interval. It has five possible recording start times. It must recover the start, both distance shifts and ab − cd modulo five.

![](art/ranging.svg)

The receiver fits 53 samples at each of five positions and predicts the next eight. We first required both distances to change by the same amount. Every forecast had less than 1% relative error, yet only 21 of 625 trials passed all tests. Most of the measured signal comes from the individual pulses. Much smaller interference terms carry the arithmetic.

Allowing two shifts raised the count to 623. Optimizing both shifts for every possible start time fixed the two missed cases. All 625 fresh trials also passed. The largest error in a pulse’s starting radius was below 0.000001 in simulation units.

**Which result is fragile?** In a separate test with one shared shift, independent noise of standard deviation 10⁻⁸ left every range within 0.005. A detector that could abstain gave 540 correct differences and declined 85. At ten times the noise it declined every answer. A systematic sampling delay of 0.01 had the opposite effect in the original test. Every range failed while 495 differences remained correct.

## 9. How could an observer discover multiplication?

Suppose every position uses its own names for the counter labels. A sender excites two of its labels with equal and opposite pulses. A receiver one step east and one step north measures a single number after two ticks, the sum of squared differences from its local counter mean.

Two routes reach the receiver. Call their label permutations A and B. The unit square is the operation P obtained by following B and reversing A. The receiver sees the combined effect of the two paths. For a pulse vector v its reading is proportional to

    ‖Av + Bv‖² = 2‖v‖² + 2 v·Pv.

By repeating this for every pair of labels we reconstructed the cycles of P in all 570 scans. The measurement leaves their orientation ambiguous. That limitation has a consequence.

![](art/corners.svg)

**A stronger test.** Two senders on different sides of one receiver send opposite pulses. The reading vanishes if they reach the same label. Scanning the pairs establishes the correspondence between the two senders. Coordinated measurements across the grid now let us compare neighboring square loops in the same local frame.

If the four squares touching every corner perform the same oriented operation there, each square transported back to a common origin acts by the same P. Tiling a rectangle cancels the interior edges. The remaining loop performs P exactly ab times.

Twenty-nine networks passed this condition and all 270,656 rectangle checks. Alternating the direction of the counter advance preserved the cycle lengths but failed three quarters of the rectangle checks. These experiments require controlled resets and access to the region under test.

## 10. Can the arithmetic predict a wave measurement?

Measure a cycle of length five. Launch a positive pulse on one label and a negative pulse on the next. Place another detector four steps east and one step north. Suppose the only shortest routes are five unit steps long and every square has the same oriented action.

There are five possible places to take the northward step. Each choice changes the action by one power of P. At the earliest arrival the free wave has equal weight on the five paths.

    (I + P + P² + P³ + P⁴)v = 0

![](art/paths.svg)

**Prediction.** The detector should see no counter contrast at that tick, even though the detector one site closer sees a pulse. A scan of one square determined the cycle length before the distant measurements. The cancellation held to numerical precision for cycles of three, five and seven. Alternating the directions broke it. Turning on the interaction left a small residual whose amplitude relative to the initial pulse fell fourfold when we halved the input.

**Why the link lengths matter.** With ten-step links the five shortest paths were exactly the ones counted above. With five-step links the pulse could move five east, one west and one north. It arrived after three ticks with a nonzero signal. The unit squares had exactly the same multiplication rule in both cases.

Arithmetic predicts which contributions cancel. The dynamics determine which contributions arrive together.

## 11. What remains unknowable even with every sensor?

In a separate test we hid every coordinate, shuffled the sensor labels and allowed the observer to excite arbitrary groups of sites. Subtracting the response to opposite pulses reveals which sensors influence each other. Counting paths through four weak links identifies a unit counter shift C. Repeating paths then tests the predicted product.

    Xᵃ Yᵇ X⁻ᵃ Y⁻ᵇ = Cᵃᵇ    in traversal order

Four graphs passed every rectangular test from −8 to 8 in each direction. This observer had global access and knew the class of rectangular systems to consider. Even such an observer faces a fundamental limit.

![](art/nine.svg)

Suppose the counter has nine values and a square advances it by three. Write z = 3u + v with each digit between zero and two. Adding three modulo nine advances u modulo three and leaves v unchanged. The same operation occurs in a system with two independent three-state counters.

Ordinary addition with a carry can visit all nine values by repeating a single step. Independent digits return after at most three. Yet the entire field update uses only the shared operation and the same averages. Every launch and measurement agrees. The field reveals the part of arithmetic it uses.

This is one precise interpretation of the question raised by the discussion of Levent Alpoge’s work. Our experiment makes no assumption about any proposed result on absolute shtukas.

## 12. Why does a three-dimensional space sometimes look six-dimensional?

A graph specifies which states are connected. If every step takes one tick, the minimum number of steps gives a travel time. With several link lengths and weights, the first possible influence can be far too weak to measure. Distance inferred from a detected pulse then depends on the instrument.

One way to estimate dimension is to count sites V(R) reachable in R steps. In three dimensions doubling the radius should eventually multiply the count by eight before the boundaries intervene.

    d(R) = log₂[V(2R)/V(R)]

A second method uses the spectrum of one field returning to its launch point. Average the return on the two sides of every fourth tick. Apply a Gaussian time window to these samples to obtain R(s). This suppresses high frequencies. For linear dispersion in a continuum the weighted return scales as s raised to the power −d/2. We therefore estimate

    D(s) = log₂[R(s)/R(4s)].

![](art/scales.svg)

In the large three-axis test, fifth links rapidly spread a wave among positions with matching coordinate residues. Slower links subsequently open many internal states. A changing number of accessible states changes the inferred dimension. 

**Can we recover the number of axes?** A detector identified all 216 combinations of axes, loop order, length and boundary rule from one record per case in a known family. The scaling test on the same records matched the axis count just 20 times. It returned a different integer 35 times and gave no clear answer 161 times.

One three-axis example gave 5.37 and 5.28 in successive windows. Enlarging every period fivefold gave 5.39 and 5.40. Changing the loop order from twelve to one in the larger box gave 3.31 and 3.19. The extra accessible counter states matter even far from the boundaries. The multiplication rule permits two, three and four axes. It does not select three.

## 13. Can the dynamics select three dimensions?

Consider a disturbance applied at one point, equally to all counter labels. Keep the force constant for 0.8 units of time, then remove it. Subtract the spatial mean of the resulting displacement, square the rest, integrate over space and average over time after release. Call this quantity S.

Ask when S stays finite as we increase the physical volume and reduce the grid spacing. In D dimensions the number of waves in a narrow interval of wave number p grows as p^(D−1). At small p the displacement scales as 1/p. At large p abrupt switching gives a 1/p² envelope. Squaring and counting modes gives two tests.

    Long waves       ∫₀¹ p^(D−3) dp
    Short waves      ∫₁^∞ p^(D−5) dp

![](art/finite.svg)

In three dimensions, increasing volume and resolution together gave S = 5.202, 4.135, 3.941, 3.854 and 3.810. A separate continuum calculation predicted 3.772. Even here the corresponding squared gradient diverges.

**Does the model actually produce this source?** We removed the external force and launched a wave that varies across the counter. Its gradients generate a neutral force. In 45 interacting runs the integrated drive during the second half was between 95.5% and 102.6% of the first half. The source spread out and kept acting.

The mathematical condition singles out three dimensions for one externally chosen experiment. The microscopic dynamics have yet to explain why that experiment should determine the number of dimensions.

## 14. Does one speed imply one time?

If a wave has rest frequency Ω₀, momentum p and limiting speed c, relativistic motion predicts

    Ω² = Ω₀² + c²|p|²
    moving rate / rest rate = (Ω − p·v)/Ω₀ = √(1 − |v|²/c²).

The rate follows by tracking phase along the packet at velocity v = ∂Ω/∂p. A test of moving clocks therefore probes the shape of the whole frequency curve.

![](art/speeds.svg)

We launched weak packets in three counter harmonics along three axes and a diagonal. At ε = 1/64 their measured speeds ranged from 99.28% to 99.80% of c. Measuring time requires deciding which point of a spreading wave to follow.

**An apparent violation.** The center weighted by intensity moved faster than c in 13 of 240 intervals, even for freely propagating waves. Interference between opposite frequency components shifted the intensity. Removing the interference in a separate calculation explained all 13 jumps.

**A bound for all free modes.** For the five-state model we can prove a stronger statement. If λ is the nonnegative eigenvalue of the spatial difference operator L, the speed of an individual wave packet in the narrow-frequency limit satisfies

    |v|²/c² ≤ 1 − 0.0589307 λ.

Here c is the speed of very long neutral waves at the same resolution. The proof bounds each spatial derivative of λ using the corresponding link energy, then uses the exact four-tick dispersion relation. It constrains speeds. It does not tell us how an interacting clock ages.

## 15. Can a clock pass the test for the wrong reason?

For a stricter test, prepare a free wave in three dimensions in two ways. In the first, transform every frequency and momentum according to special relativity. In the second, add the same momentum to every component. Both waves move. Only the first preparation includes the predicted relation between the phases at different positions.

Call A the age read from the phase of the wave, calibrated with a resting copy. At the center of a clock moving along x, a relativistic preparation predicts

    Γ = 1/√(1−v²/c²)
    ∂A/∂t = Γ           ∂A/∂x = −Γv/c²
    dA/dt = ∂A/∂t + v ∂A/∂x = 1/Γ.

The last line measures aging along the path. Measuring the two derivatives separately tests the path itself. We inferred a straight path from an initial set of simultaneous readings, without supplying the velocity to the observer.

![](art/agecheck.svg)

At nominal speed 0.20c, the first packet lost 1.004 times the predicted amount of time. The second lost 1.140 times the prediction. Bending the assumed path to fit the final clock reading made the second result appear acceptable. It failed the separate derivative checks at every sample.

The successful preparation used relativity as an input. The experiment shows that the discrete field can preserve those phase relations over the observation period. It leaves open whether interacting matter creates and maintains them on its own.

## 16. What counts as energy in a discrete world?

A quantity can stay constant without determining the motion. For the free field we take the generator that advances the wave through one period of its background. A mode accumulating phase θ in four ticks of length h has frequency θ/(4h), choosing 0 ≤ θ < π. Its energy equals this frequency times its action, the conserved area of its oscillation in normalized phase coordinates divided by 2π.

**Can an observer measure it?** For a specified point launch, a detector sees the sum of many frequencies. A weighted combination of 121 consecutive readings estimated the free energy. On 48 new graphs it correctly ordered all 890 pairs whose energy difference exceeded 0.01. The weights relied on a symmetry pairing high and low frequencies.

![](art/power.svg)

We also constructed a nonnegative energy density ρ and a current j satisfying a local balance. The difference in energy between successive samples equals the net flow through neighboring faces. The exact density requires a spatial average whose weights decrease exponentially with distance but extend indefinitely.

**Interactions change the conclusion.** Three short waves can advance by a combined full cycle in four ticks. Near this resonance the correction required to preserve a smooth positive energy grows without bound as the box enlarges. The obstruction assumes positivity on the participating waves and a bounded cubic correction per site.

**How long must we watch?** On one deliberately tuned ring, a separate fourth-order calculation predicted a delayed energy response from three waves. After 1,642,863 periods the measured response reached 100.76% of a control launched with the extra harmonics already present. The response was only 1.79 billionths of the initial free energy. A long delay can conceal a real effect even when its absolute size remains tiny.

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

## 19. Does the probe actually fall toward the source?

A wave changes the counter average. Other waves respond to that change. This allows an attraction test before making any assumption about gravity.

An earlier experiment appeared to show repulsion. The source also changed the relation between momentum and velocity. Giving probes the same initial momentum placed them at different starting speeds. That difference alone could exceed the effect we wanted to measure.

**Match the measured starting velocity.** We adjusted each launch in its local field before letting it evolve freely. The largest initial mismatch was 1.04 × 10⁻¹². All 14 final velocity differences relative to the corresponding vacuum tests pointed inward. Two low-frequency probe types agreed within 3.97%, including tests at ±0.65c. The calculation still requires an externally prepared initial state.

**Control the size.** A periodic boundary can return a disturbance from the opposite direction. The graph below compares the predicted influence of a receding source before and after removing its nearest axial return.

![](art/images.svg)

Removing that contribution eliminated all four targeted sign reversals. This is a separate effect from the launch mismatch.

A further test used a moving probe and an offset source. A calculation using independent source and probe histories predicted all 18 measured transverse impulses within 2.31% and phase shifts within 2.09% after a stationary calibration. Its success supports the specified interaction in these simulations. It does not establish a universal law of gravity.

## 20. Can the same interaction explain clocks and light?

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

## 21. Can multiplication supply a better interaction?

The previous bound assumed that the same mixture applies to every wave. The transformations that produced multiplication give a precise way to relax that assumption. Let Z be a trip around a unit square, which advances the counter one step. For five values, averaging over repeated squares gives

    P = (I + Z + Z² + Z³ + Z⁴)/5
    P² = P.

If all five amplitudes agree, P leaves them unchanged. If they sum to zero, P removes them. This operation separates the light-like wave from the two kinds of massive waves in our test.

**A third law.** Give the average Pu the original interaction. Give the remaining part u − Pu the revised interaction. Both contributions enter a single potential. Differentiating it determines how the waves generate the average field and how they respond to it. The arithmetic makes this choice possible. Nothing in multiplication requires it.

We launched two kinds of massive waves, their resting references and a light-like wave together. We measured their frequency shifts after four updates under weak changes of the initial average field. We then used the measured shifts in the separate calculation of weak binding.

At ε = 1/64 the massive waves traveled near 0.90c. The calculated binding corrections were 1.00001 and 0.99994 times the values required by relativistic slowing. The light-like wave retained the original response within 0.003%.

**What remains to test?** These two successes use different parts of the same field. If they experience a common geometry, measurements on the resting clocks and the light-like wave should predict the moving waves without another choice of interaction.

## 22. Do all three waves measure the same geometry?

In a weak, static, isotropic geometry a resting clock measures the time scale. A light signal measures the propagation speed in the same coordinates. For a wave of fixed local mass, these measurements fix the frequency at every momentum p.

    Ω² = A m² + D c²p²

Here m is the unperturbed rest frequency. A and D both start at one. A weak field changes them. Define R as the fractional frequency response at fixed momentum divided by the resting clock’s fractional response. Differentiating the equation gives a prediction using only the resting clock and the light signal.

    f = m²/Ω²         R(moving) = f + (1 − f) R(light)

![](art/metrichold.svg)

For the third law the normalized light response was almost one. The two moving responses were 0.184 and 0.194. The discrepancy exceeded 0.80 for each wave. The two earlier laws passed this test within 0.00004 at the same resolution.

**Why size alone cannot fix it.** At 0.90c, f approaches 0.19. In the weak scalar binding calculation the ratio to the required binding shift is [R(moving)/f]⁴. A 1% tolerance on the binding correction requires R(moving) below 0.191. Retaining 99% of the original light response requires R(moving) above 0.991 under the shared geometry. These requirements remain incompatible in the smooth limit.

The conflict assumes a particular scalar binding law, a common metric and fixed local masses. A theory that changes how binding works must face the same measurements again.

## 23. What changes if the source carries momentum?

The scalar models describe the source by a single number at each site. A moving wave also carries momentum and exerts stress. Together these measurements form a symmetric array T. Its first entry is energy density, the next three describe energy currents and the spatial entries describe momentum flow.

**A new hypothesis.** Add a field that responds to this whole array. Require its free waves to follow the same frequency curve as the neutral wave and its source to satisfy the four conservation equations. The candidate we constructed has two independent propagating polarizations for each nonzero spatial momentum. The original scalar update does not supply this field.

For two narrow packets moving at velocities u and v in units of c, the proposed tensor interaction gives the following strength per unit energy of each packet.

    C(u,v) = 2(1 − u·v)² − (1 − |u|²)(1 − |v|²)

A resting source gives strength one for a resting probe and two for a light-speed probe. Two packets traveling together give (1 − |v|²)². The interaction distinguishes motion of the pair as a whole from motion of one wave relative to the other.

**How would this affect a clock?** The static response is 1 + |v|². This satisfies the shared geometry prediction of section 22 with R(light) = 2. We must recalculate binding because the scalar relation used in that section no longer applies.

Two further checks are necessary. The field must carry the right momentum when the source moves. Observers in relative motion must also agree when two waves exchange momentum. These tests probe different terms of the proposed interaction.

## 24. How does the binding change when the field propagates?

A disturbance moving at velocity v changes in time as well as in space. A Fourier component with spatial wave vector q has frequency v·q. The field it generates therefore contains a factor

    1 / [c²|q|² − (v·q)²].

Dropping the last term amounts to an instantaneous interaction. We compared both versions, allowing a Gaussian packet to choose three widths and its orientation by minimizing the moving energy E − v·P, where P includes field momentum.

![](art/propagating.svg)

At 0.9c the instantaneous calculation gave 30.4% of the required binding shift. Including propagation gave 100.001% for the same band and direction. Keeping propagation but coupling only to energy gave about 767 times the required shift. All three are predictions for a small contribution to the clock rate.

**Does the assumed shape decide the result?** Shrink any normalized profile by a factor s. In three dimensions its kinetic cost grows as s² and its attraction as s. Minimizing s²T − sV gives −V²/(4T). Bounding the kinetic cost in every direction therefore bounds the lowest binding energy without choosing the profile.

In the dilute tensor theory both bounds approach the relativistic prediction. Across two bands, three directions and three nominal speeds at ε = 1/512, the bounds differed from the target by at most 0.002%. This is a result about the reduced energy. The existence and lifetime of a moving microscopic object still require a dynamical test.

## 25. Would two observers predict the same collision?

Agreement for waves moving together leaves a second question. Compare the interaction of two incoming waves with two outgoing waves of different momenta. The total energy and momentum must be conserved. Describe the same collision from four frames, including one moving at 0.8c.

We compared one contribution to the interaction after removing the conventional factors used to normalize external waves. The continuum prediction is independent of the frame. In one neutral example the calculated coefficient divided by that prediction changed from 0.668 to −0.703. Refining the grid did not remove the discrepancy.

**The first cause.** Energy and current leave some freedom in the spatial stress. For transferred spatial momentum k in coordinates where the wave speed is one, we added

    ΔTᵢⱼ = (δᵢⱼ |k|² − kᵢ kⱼ)/4

per pair of normalized field amplitudes. This changes no measured energy or current. Multiplying by k and summing gives zero, so conservation is unchanged. The term vanishes in the previous calculation of uniform motion.

![](art/framecheck.svg)

**The second cause.** The periodic cell supplies extra momentum transfers. The correction fixed the smooth contribution, but the other terms could still change the answer by more than the entire target value. Averaging the interaction over the period of the cell suppressed them. With both changes the largest error at ε = 1/512 was 0.0018%. This is one exchange contribution in an added model. A complete theory could also contain other interactions.

## 26. Why does five appear in the gravitational test?

The multiplication experiment used a counter with five values. The wave law also gave a large weight to steps of length five. Waves differing in phase by a fifth of a turn per step agree again after five steps. The resulting momentum offsets are indexed by three residues,

    (a,b,d) modulo five, giving 5³ = 125 possibilities.

One is the ordinary smooth contribution. Does every one of the other 124 matter? We constructed a pair of waves in a single massive band that exchange their momenta. For a particular change of frame, every shifted contribution increased. Their errors cannot cancel.

**A restricted necessity result.** Suppose every component of the stress is averaged by the same translation-invariant rule at emission and response. Each shifted contribution is multiplied by the squared magnitude of the corresponding frequency response. To restore agreement for these waves, the average must remove all 124 shifted components.

Inverting the finite Fourier transform gives a simple arithmetic condition. The total weight on each residue class must equal 1/125. At least 125 positions are necessary. A uniform five-by-five-by-five box attains that minimum.

In a separate test with two different massive waves, averaging along just one direction failed. A three-site average on each axis also failed. The five-site box reduced the largest discrepancy below two parts per million at the finest resolution.

**Which five matters?** We removed the counter and its multiplication rule. All 124 shifted contributions still changed with the frame in the neutral test. Changing the strong step to three gave 26 shifted combinations. A step of fifteen gave 3,374. A five-site average failed in both cases.

The requirement follows from the strong step length s, which produces s³ − 1 shifted combinations even with ordinary translations. The exponent records the three axes we supplied. This test gives no independent evidence that multiplication determines gravity.

## 27. Does multiplication leave any signature in the interaction?

The average in section 26 removes a momentum transfer of one fifth of a turn. A series of smaller transfers can retain a phase. We tested the same rectangular construction as in section 2, this time changing the momentum of the waves.

Choose a charged wave, meaning one that varies around the counter, and a neutral wave that is constant across it. In each test the charged wave gains the momentum lost by the neutral wave. Prepare the wave pairs at equal incoming and outgoing frequencies. Compare the complex interaction coefficients for successive edges of a rectangle.

A cell containing five positions has five possible wave patterns at each momentum. Under a momentum change of one fifth of a turn along x, the components acquire successive phase shifts. The same change along y rotates the five components by a number of slots s. For effective twist r, that number obeys rs = 1 modulo five. The two operations depend on their order. For sides of a and b fifths of a turn, the predicted net phase is

    phase around the rectangle = 2π × a × b × s / 5    modulo 2π.

We divided each fifth of a turn into three or five smaller steps. All 512 tested loops agreed. Reversing the twist reversed the phase while leaving the free frequencies unchanged. Replacing the complex overlaps by their magnitudes preserved the strength of each interaction and erased the phase.

**Which scale does this describe?** To cover the same fraction of the lattice period, the required wave frequency rose from about 2 to 140 as we refined the grid by a factor of 64. At fixed physical momenta the phase instead fell roughly fourfold each time we halved the spacing. The result gives a way to detect the arithmetic at short wavelengths. We have no evidence here of an effect that stays finite at ordinary macroscopic scales.

## 28. What happens when the waves react to the field?

We let four wave amplitudes generate a tensor field at one momentum and respond to it. A single interaction term determines both directions of the exchange. This calculation retains only a small part of the full spatial system. Each transfer uses its own launch.

We changed the relative launch phase and read the intensity of a wave over time. The first and last readings alone gave a biased answer. Removing a predictable oscillation at twice the free frequency exposed the exchange. The measured changes recovered the arithmetic phase even in a version with two transverse polarizations starting at zero. That version leaves out the static part needed for ordinary gravitational attraction.

**A separate test failed.** The full tensor equations require the combined source to satisfy a local conservation condition. The energy and momentum of the free waves satisfied it. Once the waves responded to the field they exchanged momentum, and the same source formula became inconsistent.

![](art/coupled.svg)

We added a term that accounts for part of this reaction and changed the two starting values of the field accordingly. For the stationary wave pairs studied, the leading error fell from the third power of the coupling to the fifth. Unequal intensities required separate terms. The correction was built for a particular momentum. We have yet to find one local equation that works for arbitrary waves.

## 29. Which parts of gravity did we supply?

Allow three matter waves to exchange momentum. Correcting the interactions of each pair in isolation left a conservation error in all 36 tests. Including the missing third exchange removed an apparent singularity at long wavelengths. A correction based on the shifted wave frequencies worked for stationary waves. It failed with incident gravitational radiation.

We then supplied the matter and gravitational interactions from Einstein’s theory. To leading nonlinear order the proposed source has three contributions.

    Total source = R + M + B

R is the change in matter stress caused by motion. M accounts for the way the metric changes the measurement of matter stress. B comes from the gravitational field’s own dynamics. The constraint requires the divergence of their sum to vanish.

Across 192 continuum tests the largest normalized error was 0.174 with R alone. Including both other terms reduced it to 2.23 × 10⁻¹⁶. On the grid, evaluating each component at the correct time within a step brought the error down to 0.0000111 at refinement 128. Doubling resolution reduced it by about four. The continuum calculation checks the assumed gravitational law. It leaves open whether the arithmetic can determine that law.

**Can the wave response still be wrong?** Let a scalar wave and a tensor wave approach the same direction. Their interaction excites a wave at the sum of their momenta. Its sustained amplitude is a driving term divided by a small frequency mismatch. A tiny error in either frequency can cause a large change in amplitude.

![](art/near.svg)

At angle 0.2/n, with n the refinement factor, free dispersion predicted a limiting ratio of 16.8923%. We measured 16.8924% at n = 128. This is an intermediate wave coefficient in a specified description. Starting the driven mode from rest gave only 0.00245% complex error after 25.6 time units. Extending that interval by n² raised the error to 29.87%, mainly in phase. A complete test still needs a physical receiver.

## 30. Does the universe compute?

**What follows from the algebra?** Addition counts repeated transformations. Multiplication counts how many times a rectangular loop performs the same local operation. When the paths have equal weight, the measured cycle can predict exactly where the first wave signal cancels. Changing the available paths changed the arrival time without changing the arithmetic.

**What comes from the observer?** The first Maxwell experiment distinguished two spaces with the same local curvature. In the discrete model, a receiver could infer both distance and arithmetic. Yet even exact measurements cannot distinguish two addition laws that agree on every operation the field uses. The available experiments determine how much structure an observer can recover.

**What remains unexplained?** We imposed the connections and the ordering of updates. The three-dimensional result required an external source that the tested dynamics failed to produce. A prepared packet preserved relativistic phase relations, and a reduced theory gave the right slowing of binding. We have yet to demonstrate a stable moving object that creates and measures a common geometry under one microscopic law.

The proposed tensor also has a specific global problem. The sum of a spatial Laplacian over a periodic box is zero. The total energy of an isolated positive source is positive. A static equation equating them cannot hold. The binding calculation used unbounded space with a decaying field. A closed universe requires a separate treatment of the mean and its evolution.

**The next decisive experiment** is to let a bound object produce a field, use a resting clock and a traveling signal to measure it, then predict the motion and age of another bound object without adjusting any coupling. The same law must work for a second internal pattern, a different velocity and a larger volume.

Success would demonstrate a possible computational origin for these observations. Identifying that mechanism with nature would also require a measurable prediction about our universe.

