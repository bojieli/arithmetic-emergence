---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
lang: en
---

**Can a single algebra of transformations produce arithmetic and physical reality while also explaining why observers experience three spatial dimensions, universal relativistic time, stable matter and gravity?**

**TL;DR** Two waves carrying separate numbers can produce their product modulo five when they meet, but the same arithmetic permits different spatial dimensions, wave speeds and clock responses, so it cannot by itself explain the laws of physics.

## 1. What would count as a unified theory?

The hypothesis is that arithmetic and physical reality are two observable manifestations of the same underlying algebra. An algebra specifies which transformations are possible, how they combine and when two sequences produce the same result.

There are three progressively stronger claims.

1. **Representation.** Transformations can represent integers, addition and multiplication.
2. **Prediction.** An arithmetic relation discovered in one experiment predicts an independently measured physical effect.
3. **Explanation.** The same relation constrains which physical laws are possible. It explains, for example, why there are three large spatial dimensions or why different clocks agree.

The distinction matters because the same observation can fit several theories. We found an exact example. Starting with a wave that calculates a product, we could add another direction in space, localize the wave along it and preserve the answer and clock readings. That gives a specific test of what an observer can infer from a field.

![](art/algebra.svg)

![](art/concepts.svg)

**Exact** means the result follows from the stated rules. **Conditional** means it requires a specified measurement, preparation or extra law. **Partial** means a key property remains unexplained. **Open** means the proposed physical mechanism has yet to be demonstrated. All measurements below come from simulations.

### Why light matters

The [electromagnetic proposal that motivated this investigation](https://zenodo.org/records/24616012) considers light circulating on a closed space. Its geometry is related to the [dodecahedral cosmology studied by Luminet and colleagues](https://arxiv.org/abs/astro-ph/0310253). Opposite faces of a dodecahedron are identified after a rotation, allowing a path to return without a mirror.

The proposal specifies the space and its metric, the rule for measuring distances. A circulating field on that space establishes compatibility between the field and the geometry. The deeper question is whether observations of the field determine the geometry uniquely, and whether the field generates it.

The number-theory discussion around Levent Alpoge raises a parallel question about whether familiar arithmetic follows from a richer structure. Our tests use the integer Heisenberg group. They require no claim about absolute shtukas or the announced proofs.

## 2. What does the model assume?

A state has three position coordinates, x, y and w, and an internal counter z. Each coordinate wraps around. The smallest shared test system has 10 × 10 × 9 positions and five counter values, giving 4,500 states.

Each state has six neighbors, reached by three moves and their inverses. Write the state in the order (x, y, w, z). Each coordinate wraps at its own period.

$$
\begin{aligned} X(x,y,w,z)&=(x+1,y,w,z)\\ Y(x,y,w,z)&=(x,y+1,w,z+x)\\ W(x,y,w,z)&=(x,y,w+1,z) \end{aligned}
$$

The crucial term is z + x. Moving along Y changes the counter by an amount that depends on the horizontal position.

**The wave equation is an additional assumption.** At each state let u be the present real amplitude, u₋ and u₊ the preceding and following amplitudes, and S the sum of the six neighbors’ present amplitudes. The shared rule is

$$
u_{+}=1.72u-u_{-}+0.04S+0.004u\ln(u^2).
$$

The neighbor sum propagates a disturbance. The logarithmic term makes overlapping waves interact. We set that term to zero at u = 0 by continuity. The coefficients include a time step of 0.2 in model units. Nothing in the three moves fixes those coefficients.

## 3. Arithmetic and topology

### Integers and addition are exact within the model

Write T for a reversible move. Its exponent counts repetitions, and a negative exponent reverses direction.

$$
T^0=I,\qquad T^{-a}=(T^a)^{-1},\qquad T^aT^b=T^{a+b}.
$$

I leaves the state unchanged. Addition follows directly from combining two sequences of the same move.

When the operation repeats after p steps, the final state records the count modulo p. A five-state counter identifies 7 with 2. An observer needs additional information to distinguish them.

### Multiplication follows from the order of moves

Read the moves from left to right. Walk a steps along X, b along Y, then undo X and undo Y. Write C for a single counter increment.

$$
X^aY^bX^{-a}Y^{-b}=C^{ab}.
$$

The position returns to its origin. The forward Y steps add x + a each, while the reverse steps subtract x each. For counter period p,

$$
\Delta z=b(x+a)-bx=ab\pmod p.
$$

A 3 × 2 rectangle advances the counter by six before wrapping, or one position on a five-state counter.

![](art/rectangle.svg)

This is the precise connection between multiplication and geometry in the model. The signed area of a rectangle determines an observable change in the state. The identity follows from how Y depends on x. Reversibility alone would also permit X and Y to commute, in which case the change would be zero.

### Prime factors are observable through returns

For a cycle of length p and stride k, the first return takes

$$
L(p,k)=\frac{p}{\gcd(p,k)}.
$$

Here gcd means greatest common divisor. On a cycle of length 12, strides of one, two and three give return counts of 12, six and four. This reveals divisibility. It does not explain why a particle should have any particular mass.

## 4. Can an observer discover the rule?

In a separate test of the algebra, we hid the coordinates, counter and multiplication formula. The observer could apply two reversible operations and test whether two sequences ended in the same state.

A search for short operations that commute with both moves discovered the rectangular path and its return period. Across periods 7, 12 and 17, it correctly predicted the outcomes of **1,452 unseen rectangles and 3,000 random sequences**.

The search already understood counting and inverse operations. A modified rule at one unvisited location gave exactly the same answers during training, then violated 60 rectangle predictions. Local success could not establish global uniformity.

A stronger test removed the operation labels too. Given complete wave readings and the family of possible force laws, the observer recovered all 27,000 directed neighbor connections in the 4,500-state system. It then reconstructed a consistent set of directions and the five-step period. Several choices of orientation remained equivalent.

**The observer can recover a structure that predicts experiments. The data need not identify a unique microscopic description.**

## 5. Does multiplication have a physical effect?

### Did the wave compute the answer or carry it?

In the first experiment, we applied a rectangle to a pulse before releasing it. A receiver compared the arriving pulse with a reference and recovered all 25 products modulo five. We repeated the experiment with the arithmetic shift disabled during travel. The receiver still recovered all 25. The calculation had already happened at launch.

### Two inputs that first interact during propagation

We therefore gave one wave only the first number and another wave only the second. The first occupies column a in row zero. The second spans every column in an even row whose number equals b modulo five. The rows 2, 4, 6, 8 and 10 encode 2, 4, 1, 3 and 0 respectively. Both waves start at the same time. Each extends along the third direction, w.

The first contact must occur in column a, halfway between the rows. If the initial separation is 2s rows, the two fronts arrive after s ticks. The first has advanced its counter by as, the second by −as. The relative shift is 2as, equal to ab modulo five.

Why is the interaction detectable? For positive amplitudes A and B arriving at the same site, the logarithmic part F of the update produces an extra signal

$$
\Delta=F(A+B)-F(A)-F(B)>0.
$$

Our actual signals oscillate through positive and negative values. We chose different numbers of oscillations around the counter and along w. The first wave makes one cycle around the counter and the second makes two. Along w they make four and three cycles respectively over a common length. Call their phases P and Q. The force mixes the waves, producing contributions with phases 2P − Q and P + 2Q. The first has 2 × 1 − 2 = 0 cycles around the counter, the second 1 + 2 × 2 = 5. Both survive averaging over the five counter values. Along w they have five and ten cycles.

Call the complex amplitudes of these two patterns Z₁ and Z₂. Each records a strength and a phase, the position of an oscillation within its cycle. Moving the detector changes the phase of the second twice as much as the first. The following combination cancels that change and predicts the product.

$$
2\arg Z_1-\arg Z_2\simeq \frac{2\pi}{5}(2ab)\pmod{2\pi}.
$$

In fifths of a turn, the two arriving signals have phase shifts −as and 2as. The two mixed patterns therefore shift by −4as and 3as. Twice the first shift minus the second is −11as. Since 2s equals b modulo five, this is twice the product modulo five. Multiplying that reading by three recovers the product modulo five because six leaves remainder one.

![](art/meeting.svg)

**What had to be known?** The receiver knew the orientation and launch time. It looked for repetitions in the first reading to learn the wavelength. It then measured the relative phase at the first detectable interaction. It used a sum over the transverse positions and the counter at each of 1,200 positions along w, including periodic repeats. These measurements were initially treated as simultaneous.

At eleven wavelengths the receiver got the product and first detection time right in all 1,375 readings. These covered 25 operand pairs and five detector offsets per wavelength. The offsets share trajectories. All 605 missing-input controls stayed silent. Two earlier receivers failed at particular wavelengths. At the longest separation the new receiver was also vulnerable to small errors in the measured sums.

**How soon could one observer know the answer?** The first detectable interaction occurred between ticks two and six. We then allowed each directed link to carry one number per tick and supplied a network of relays with memory. A schedule that collects every reading at one site finished at tick 3,618. It passed all 175 active tests at seven new wavelengths and rejected all 77 controls in double precision. Rounding each transmitted partial sum to single precision left zero correct active readings. This is one collection method. The minimum cost of reading the answer remains unknown.

Reversing the counter shift reversed the products. Removing it gave zero. The initial row separation also changes the meeting time. In a separate test using the longer links described below, we chose five separations that all took two steps to cross. The interaction then revealed all 25 products at the same tick.

### Is multiplication necessary for the observed motion?

This is the more demanding test. Replace the Y rule with one that advances the counter only when y wraps around. The new graph stays connected. Rectangles now leave the counter unchanged. The maximum shortest distance between states increases from 14 to 34 steps.

Yet if both initial readings have equal amplitudes across the five counter values at each position, **every subsequent reading is identical in both worlds**.

The proof is short. Moving along Y permutes the five values. Permuting equal values has no effect. Every site therefore receives the same neighbor contributions in both worlds. Applying the same local force preserves the equality at the next tick, and the argument repeats indefinitely.

### Which motions leave the arithmetic operations accessible?

Consider a revised rule with two kinds of links. The original unit steps remain. Longer jumps carry a wave over many microscopic sites. For the simulations, let D(S) add the amplitudes one step forward and backward along S and subtract twice the central amplitude. With H the physical length of a five-step jump, the revised equation is

$$
u_{tt}=\sum_{S=X,Y,W}\left[0.25D(S)+H^{-2}D(S^5)\right]u-u+0.1u\ln(u^2).
$$

The numerical update uses a centered time difference with step 0.2H. At five counter values, five successive Y steps leave the counter unchanged. Assign each long link a cost proportional to the squared difference of the amplitudes at its ends, divided by the squared physical jump length. As this length shrinks, a wave with bounded cost must change very little across each jump.

Take an internal pattern that repeats after exactly n counter shifts. Each shift advances its phase by one nth of a turn. Suppose the long jumps in the plane have integer displacements (a,b) and (c,d). Switching their order changes the counter by their signed area. Two nearly unchanged copies of the same wave cannot differ by a fixed nonzero phase. Hence

$$
n\mid(ad-bc).
$$

The vertical bar means “divides.” For five counter values, the perpendicular jumps (2,1) and (−1,2) enclose area five. They satisfy this condition.

Now require the wave to stay at low cost after either elementary move X or Y. Repeat the area test between each long jump and each unit move. The four areas are the four coordinates, up to sign. **Every coordinate must be divisible by five.** The smallest area of an independent pair rises from five to twenty-five.

This is a restriction on the links in the revised model. The cost law, the original operations and the requirement that intermediate states stay accessible are assumptions. A device that only delivers a completed product can avoid the last requirement.

**Does the arithmetic then fix the speed?** We varied the strength of the five-step links along W. The measured coefficient of the long-wavelength second derivative along that axis changed from 0.260 to 2.010. This coefficient sets a speed scale. The receiver described in section 7 still decoded all 175 tested products under each law. The arithmetic restricts the choice of jumps while leaving their strength free.

## 6. Space, distance and dimension

**Space is recoverable under controlled conditions.** Local disturbances reveal which sites influence each other. The reconstruction above required independently prepared inputs and a sensor at every site. An observer with access only to the equal-amplitude waves cannot distinguish the two geometries.

**Distance depends on the measurement.** In the shared rule the first possible signal travels one edge per tick. Its amplitude can be extremely small. At 1% noise relative to the launch, a simple threshold missed 214 of 384 connections between sources and receivers. Fitting the full wave history recovered all 384 distances when the graph and equation were known. On unfamiliar pulse shapes, a separate calibrated decoder placed only 37.71% of 5,632 measurements within one edge. An observer needs a reliable signal model to turn arrival times into distances.

**Dimension measures growth with distance.** Let V(r) count all reachable states within r steps. If the count grows as a power of r, doubling r estimates the exponent.

$$
d_{\rm eff}(r)=\log_2\frac{V(2r)}{V(r)}.
$$

Four steps reach 287 states and eight reach 2,863, giving 3.32. At fourteen steps the full graph is exhausted. The value 3.32 describes one range of distances.

Keeping one direction short as the system grows gives a large-scale dimension near two. Allowing all three to grow gives a value near three. Both choices preserve multiplication. At matched initial energy, the ability to transport an internal pattern also survived adding a fourth direction. The choice of counter matters too. A single counter in three dimensions always leaves a preferred commuting direction. If we require the output of a rectangle to transform as a spatial vector under every proper rotation of the grid, the cross product gives a solution in three dimensions alone. That extra requirement needs a physical explanation. With one independent counter for each coordinate plane, every dimension from two upward works.

**Can a single observer infer the dimension from a returning wave?** With a known point disturbance the measured decay gave estimates within 0.006 of two, three or four in all 15 tests. We then allowed the source and detector to extend over a hidden region. By designing their spatial profile, a two-dimensional simulation reproduced every sampled three-dimensional return over 1,129 ticks within 6 × 10⁻¹⁵. That imitation required a broad, specially chosen profile. An observer who could also sample a nearby direction distinguished the two cases.

![](art/returnaxes.svg)

A low-energy observer also faces a limit in principle. We constructed two different graphs whose wave operators agree exactly below a specified energy. An observer using only those modes can measure the large-scale geometry and still miss a difference in the outcomes of short rectangular paths.

### Can the wave reveal how many dimensions it occupies?

Consider an experiment with a moving wave, an internal oscillation that serves as a clock and an arithmetic signal. Add a new coordinate j. Give each copy of the wave a different positive amplitude multiplier g(j), large near the center and decreasing away from it. The field in the enlarged space is now g(j)u.

For our ideal logarithmic force the change is exactly calculable.

$$
F(gu)=gF(u)+0.1\,gu\ln(g^2),\qquad F(u)=u[0.1\ln(u^2)-1].
$$

The last term is the extra force due to the change in amplitude. Choose the profile so that propagation along j cancels this term. We proved that such a profile exists even on an infinite chain, with finite sum of squared amplitudes. In a 150-site example, 97.8% of that sum lay within five units of the center.

Apply the same profile to both initial states and to each input. Every subsequent state then has the form g(j)u. At a fixed j, all amplitudes change by one common positive factor. Zero crossings of the clock and the phase of the arithmetic signal are unchanged. We can repeat the construction along more directions.

This result concerns a family of prepared states. An observer who can excite motion along j can discover the new direction. A detector restricted to the original measurements cannot. The proof uses the ideal logarithm. The numerical cutoff near zero breaks exact scaling for very small values. In a direct simulation with one extra direction, all 25 products were still recovered and 19 clock crossings agreed within 3 × 10⁻¹⁴ time units for the pair followed over 600 ticks.

## 7. Energy and stable matter

**Energy conservation is a condition on the update.** In the original rule a conventional energy estimate varied by 6.79% in one demanding test. A revised rule replaces the local derivative of a potential V by its slope between the previous and next amplitudes a and b.

$$
D(a,b)=\frac{V(a)-V(b)}{a-b},\qquad D(a,a)=V'(a).
$$

Multiplying this slope by the amplitude change gives exactly the change in potential. When the energy balance is summed over all sites, exchanges across each link cancel. On the bounded branch we tested, this conserves an energy defined on two successive frames. Both updates retain all 25 multiplication results. The arithmetic allows either energy law.

**Transporting a pulse and transporting its identity are different tests.** With the nonlinear force, 84% of a pulse remained near its predicted position after 150 ticks. With the force removed, 14% did. Removing the arithmetic shift while keeping the force gave 87%. The force explains most of the localization in this comparison.

**Where did the information go?** We launched two otherwise identical pulses with opposite internal signs. Along W, 95.4% of the squared difference in the internal fields and velocities stayed near the moving center. Along X, 90.2% stayed near the starting point. These are median fractions over times 121–239 at launch speed 0.30. The five-step jumps brought the moving fraction to about 85% in three directions in a separate test.

### Where is a computed result stored?

Copying a known bit into a moving pulse was possible. At a writing radius of six, a detector following the pulse recovered both signs at every tick in six settings. Recovering a computed product from the same location requires an extra control. In an earlier experiment two input pulses interacted inside a moving wave. A receiver following it decoded every product. Removing the moving wave and following the same path gave the same score. Radiation from the interaction was sufficient.

A stronger test asks where the arithmetic signal is concentrated. To make that signal measurable over time we used two patterns with independently chosen spatial frequencies.

One input sets a phase pattern across the counter z and coordinate y. After the wave evolves, a second input supplies a pattern across x. For counter period p and a phase setting j, the patterns are

$$
B=\cos\!\left(\frac{2\pi(z-by)}{p}\right),\qquad A_j=\cos\!\left(\frac{2\pi(ax+j)}{p}\right).
$$

There is a direct reason the product appears. Change coordinates to x′ = x − b and z′ = z − by. A step along Y now increments z′ by x′, exactly as before. The first pattern becomes independent of b. In the second pattern, ax + j becomes ax′ + j + ab. The product is a shift of the phase setting.

On a periodic cell, scanning j and measuring the phase at y = 0 recovered every product modulo five and seven across 600 ticks. The receiver had to know the order of the settings. The phase also has a sign ambiguity. Doubling its angle removes that ambiguity, and division by two is unique modulo an odd number.

### Can a single wave experiment give the answer?

The scan has an important limitation. It combines measurements from separately prepared systems. We replaced the sequence of phase settings by a pattern across space. The first input stays the same. For the second we use

$$
A=\cos\!\left(2\pi\left(\frac{ax}{p}+\frac{y}{p^2}\right)\right),\qquad y=pj,\quad j=0,\ldots,p-1.
$$

At period five the receiver measures five lines at y = 0, 5, 10, 15 and 20 in one field. Each line samples a different phase. The lines interact during evolution. The receiver compares their oscillation across the counter and measures how far the pattern has shifted.

The derivation is exact on a periodic slab. In addition to the earlier coordinate change, set y′ = y + pab. This removes the product from the second input and shifts the detector lines by ab. On each line z′ equals z modulo p. The zero-shift response is symmetric under simultaneous reversal of x and y, fixing the phase up to a sign. This is why doubling the angle works.

An independent simulation recovered all 285 products for periods 3, 5, 7, 9 and 11 at tick 20. Shifting the reference by one setting shifted every answer by one. The receiver needs a calibrated origin and sufficient signal. It also needs time to collect the readings. At period five a synchronized network can bring the full transverse measurement to one point in eight edge steps. A detector confined to the origin cannot even distinguish two opposite products from its entire time history. This network assumes sensors, memory and communication along the edges.

**Does the moving object hold that answer?** In a slab moving along W, all 25 products decoded at all seven observations. The same was true without the moving object. We therefore measured how much of the projected signal followed it. We required more than half the intensity within five units of the moving center, more than in the matched empty-field test and more than twice the intensity in each of two comparison regions, one at launch and one equally far in the opposite direction.

All 25 passed at tick 240. None passed at tick 600. Increasing the longitudinal box from 500 to 6,250 sites left every pass count unchanged. In the larger box even the fastest possible disturbance from the inputs could not reach its periodic copy. This particular loss of concentration survives removal of that boundary effect.

### Does a localized pulse store the answer?

The receiver relies on a symmetry of the extended wave. Giving the wave a finite width breaks that symmetry when the edges influence the detector. For example, at a half-width of 50 sites, all sampled products decoded through tick 36. By tick 60 every nonzero answer failed. Subtracting a separate run with only the first input restored every answer. The first input alone had produced a signal in the detector.

![](art/interval.svg)

Localizing the pulse in all three directions made the problem harder. The direct receiver recovered only the nine zero products at each of nine observations. Repeated preparations recovered all 225 readings in one test. Removing the disturbance inside the moving region in a separate test still left enough information outside to reconstruct every answer. A detector that can read the answer has yet to establish where it is stored.

## 8. Time, clocks and relativity

**Causal order tells us which events can influence one another. A clock must also measure duration.** We used two oscillations on the same moving pulse. One measures the mean wave across the counter. The other measures the pattern that distinguishes the five counter values.

For each oscillation we measured its frequency at rest and in motion. Special relativity predicts the same ratio for both at constant speed v, with c the limiting speed.

$$
R=\frac{f_{\rm moving}}{f_{\rm rest}}=\sqrt{1-\frac{v^2}{c^2}}.
$$

At a measured speed of 0.373 in units where c = 1, the prediction was 0.92783. The two measured ratios were 0.92495 and 0.92415. We then reduced both the spacing along W and the time step. Over the first 120 time units, more than 96% of the internal variation stayed near the moving center. Over longer intervals its central signal could nearly vanish. At that point the fitted clock rate depended strongly on sampling frequency.

![](art/clocklimit.svg)

**Is the simulated world too small?** In a separate clock test we varied the travel distance available before a wave wraps around. With the same local rule, increasing that length from 9 to 39 reduced the relative rate error from 6.31% to 0.28%. Increasing it to 609 left the error near 0.28%. At that length, dividing both spacing and time step by four reduced it to 0.0031%.

The reason for distinguishing size from resolution is mathematical. As the axial spacing and time step shrink, the equation along W approaches

$$
\partial_t^2 u-c^2\partial_w^2u=G(u).
$$

Here u collects the amplitudes on a transverse slice. G includes the connections within the slice and the local force. The left side already has relativistic symmetry along W.

The revised rule gives a useful comparison. Five-step jumps preserve each coordinate modulo five and the counter. Each of the 625 resulting components receives the same wave operator when the mesh becomes fine. In prepared slabs moving along X and W, two clock rates agreed with the predicted slowing to within 0.1% through 1,200 time units at the two finer spacings tested for that duration. The launch itself used a relativistic transformation. This checks whether prepared clocks survive.

**What happens when a kick sets the clock in motion?** A kick changes the internal energy and can send part of the wave backward. We measured the moving core’s energy and speed during an early interval and used them to predict both later clock rates. The prediction included relativistic slowing and the change in intrinsic frequency with energy. It passed a 0.1% tolerance in 96 of 96 slab trials across launch amplitudes, directions, spacings and box sizes. Using speed alone passed 16.

### Can one field multiply, keep time and retain the result?

We measured all three on the same moving slab. For each input pair we compared the frequency of the average field with a stationary slab that received the same inputs. We also decoded the product in each of 600 observations and required the signal to stay concentrated at every observation from 240 to 300. Each observation was 0.2 time units after the previous one.

Reducing only the time step from 0.20 to 0.05 left the fastest clock about 0.51% slow relative to the prediction. Reducing the axial spacing as well, while keeping the long-wavelength speed coefficient fixed, reduced the error to about 0.03%. This distinguishes spatial resolution from the total size of the simulation.

![](art/joint.svg)

At the finest resolution all 75 clocks passed the 0.1% tolerance under 36 choices of how to estimate frequency. All 45,000 product readings were correct. **Only 20 of 75 cases also kept the signal concentrated throughout the test interval.** At speed 0.35 the only five successes were cases where a was zero. At 0.45 none passed. Estimating the detector position from the written field itself gave the same counts.

We then repeated the test at four new speeds. At 0.23 every input passed. At 0.27 and 0.33 only the five cases with a = 0 passed. At 0.40 none did. Every failure across the seven speeds included a time when the moving signal was at most twice as strong as the signal near launch. A wave can yield the correct answer far from where the inputs met while much of the response remains there.

### What traveled with the moving object?

We measured the energy of the whole wave, the part of the field that varies across counter values and the particular oscillation that gives the product. For a = 2 and b = 1 at launch speed 0.35, the energy stayed concentrated while the arithmetic signal spread.

![](art/transport.svg)

Reshaping both inputs to follow the carrier raised the minimum local share of the arithmetic signal from 9.4% to 54.1% in that example. Yet applying the same inputs to an empty system produced an even stronger local signal at some times. Across all three original speeds no pair then satisfied the full test throughout the interval.

The comparison matters because the field has many possible patterns. A measurement of where the energy is concentrated cannot tell us which information is concentrated there.

### Does the average rate describe a clock at every instant?

A clock can accumulate an error and then lose it before the final reading. In a separate test of fully localized waves, a receiver predicted an internal phase from an earlier calibration. We varied launch speed, direction and writing time across 18 settings. A binary sign remained readable in all 18. Distinguishing eight phases at three selected times also passed in all 18. Checking every late tick reduced that to 11. Only one setting passed the finer phase tolerance.

None of the tested internal patterns at writing radius eight kept the predicted constant rate within 0.1% across every sliding interval of 20 time units. A more detailed prediction did succeed. We supplied the entire initial field, the location and timing of the write and the evolution law. A calculation of how small disturbances propagate then predicted the changing local rates of both oscillations in all 18 new settings. This explains more of the observed motion, but the necessary data go well beyond the speed of a clock.

We tested whether a few extra measurements would suffice. We prepared circular and elliptical waves with the same energy, center velocity and central amplitude to eight significant digits. A predictor using just those rounded readings must give each pair the same answer. In two pairs, at least one local rate prediction must then err by 0.446% and 0.469%, respectively. The spatial shape contains information that those three readings lose.

## 9. Light and gravity

**The shared wave fails two basic tests for light.** It lacks a regular small-amplitude wave limit about zero and the two independent transverse polarizations of electromagnetic radiation. Removing the local forces produced a scalar wave with a limiting speed close to one. In a separate model, adding fields on links, a gauge constraint and calibrated energy terms around ten-step loops allowed two polarizations to approach the same speed. Those additions identify what the scalar rule lacks.

**A change in travel time alone cannot establish gravity.** In the shared update a change of amplitude A at one site produces a first signal at a site d steps away. If N shortest paths join the sites, the first difference is

$$
\delta u_d=A\,N(0.04)^d.
$$

Every shortest path contributes one factor of 0.04 per step. Before the disturbance reaches a site its local force is identical in the two runs. This makes the first signal independent of the background, even though a localized disturbance changed the response by 23.63% at tick 28.

For a stationary localized source in the original model, a field tending to zero at large distance decays at least exponentially. That excludes an inverse-distance potential in this setting. A different possibility is to measure the change in an oscillating background.

### Could a collective oscillation transmit gravity?

The dimension experiment points to a constraint on the force law. Suppose one positive localized profile in an added direction must preserve **every** input. Suppose also that the added lattice is infinite and connected, with a bounded number of neighbors and a fixed finite set of positive link strengths. For a continuous odd force acting at each site, these assumptions force the form

$$
F(s)=s\,[b+\alpha\ln(s^2)],\qquad \alpha>0.
$$

Here b is a constant. The reason is that multiplying the amplitude by each profile value must add a fixed amount to the force per unit amplitude. The spatial equation forces these scale factors to generate arbitrarily small changes in log amplitude. Continuity then makes the force per unit amplitude linear in that logarithm. This is a consequence of the extra localization requirement. Multiplication alone never imposed it.

The positive sign has a physical consequence. Take a uniform field oscillating through zero and add a small wave. In continuous time, for our value α = 0.1, perturbations grow when their spatial eigenvalue lies between 0 and 0.2. Smaller positive eigenvalues correspond to longer waves. A larger box can expose this instability. A steady additive source also fails to excite the slow phase oscillation in the way required for an inverse-distance potential.

### Can a different background produce an inverse-square force?

Take the revised rule from section 5 with the five-step jump length set to one. Choose even periods in all three visible directions. Assign opposite signs to neighboring sites, like a three-dimensional checkerboard. Both the one-step and five-step moves reverse the sign. All five counter values at a site start with the same amplitude.

We prepared an oscillation that reverses sign every four ticks. We tuned the time step to about 0.196716 at short-link weight 0.25. A second version kept the step at 0.2 and changed the weight to about 0.208909. The original pair of settings failed this stability test.

At these settings the response to a steady external source grows approximately as the inverse square of the spatial wave number at long wavelengths. This is the response of the Poisson equation. In three dimensions, a source of integrated strength Q then predicts a time-averaged change Φ and an outward rate of decrease

$$
\Phi(r)\simeq\frac{Q}{4\pi c^2 r},\qquad -\frac{d\Phi}{dr}\simeq\frac{Q}{4\pi c^2r^2}.
$$

Here c is the long-wavelength speed coefficient calculated from the links. We fitted no amplitude to the data. In one test we reversed the source and divided the difference of the two fields by two. At radii 8 to 24, over ticks 281 to 320, the root mean square relative gradient error across three directions fell from 31.72% to 0.259% when the period grew from 400 to 800 sites per side.

![](art/gradient.svg)

### What was the smaller box hiding?

Three effects depend on the size of the system.

**Returning waves.** With a fixed turn-on time of 1,224 ticks and an equal negative drive spread uniformly throughout the box, the worst cycle error near the source stayed below 1.2% across five box sizes. Turning on the source in 32 ticks gave errors from 16.6% to 68.4%. We measured radii 8 to 12 over the last 2,048 of 8,192 ticks after turn-on. Putting the negative drive in a spherical shell beyond the detectors also reduced the bias farther out. The source was engineered for this purpose.

**Drift of the average.** At 600 sites per side, a slower turn-on by itself left a spatial mean of 0.079 after 2,048 more ticks. The uniform subtraction reduced its magnitude below 0.000000024. The local gradient error stayed close to 0.55% either way. Local agreement can coexist with drift elsewhere.

**Resonance.** We removed the drive entirely and chose a disturbance whose spatial mean stays exactly zero. A small error in the initial background amplitude generates a slow oscillation. It can amplify a wave at half its frequency. From the update equation we predicted that a wave with a period near 3,680 sites would be particularly sensitive.

![](art/resonance.svg)

For these runs we chose a symmetry of the three-dimensional equations that lets only one direction vary freely. Over 2,327,120 ticks, background offsets of three parts per million gave peak gains of 1,146 and 1,625 at period 3,680. Changing the period to 3,660 kept both gains below 1.42.

**Is the resonance a property of the time step?** We doubled the number of ticks per oscillation from eight to sixteen and retuned the initial amplitude and step to preserve the long-range response. At 3,680 sites the calculated gain for a weak disturbance fell below 1.013. The resonance moved to about 5,700 sites. With further time refinement it moved to 8,250, 11,730 and 16,610 sites.

An independent continuous-time calculation on the same spatial lattice found a different instability. At 3,680 sites an upward amplitude error of about 368 parts per million is needed to destabilize the first sine wave. At three parts per million, both signs give a bounded linear response for that wave. A much longer wavelength can still grow for the positive offset. The narrow resonance belongs to the discrete dynamics. Increasing the size of the simulation alone cannot resolve this difference.

## 10. Can arithmetic change a field that hides the counter?

The counter shifts disappear whenever all five copies agree. The gradient experiment stays in precisely this sector. We therefore know the field can arise without multiplication.

**Can we read the product and the gradient together?** In one modified rule we changed the second derivative of the local force around selected background amplitudes. This preserves the prepared oscillation and its linear response while changing how waves interact. We used the extended phase patterns of section 7, a positive source and a compensating negative shell. We read the arithmetic phase 40 ticks after the second input and measured the gradient over the eight ticks ending then.

![](art/combined.svg)

The product was correct in all 225 cases across three box sizes, three background amplitudes and 25 input pairs. Reading the gradient directly failed every joint test. A three-site average along w suppressed the alternating input while preserving the slowly varying field. All 225 then passed. Averaging in all three directions reduced the worst root mean square gradient error to 0.407%. All 99 missing-input controls stayed silent at full precision. At 30 bits over the tested amplitude range, 45 controls falsely signaled an answer even though every product was still correct.

Increasing the input amplitudes brought the required precision down to 24 bits in the tested settings. With stronger inputs and a 30-bit readout we also hid the time of the write. A detector using fixed linear weights and comparisons gave the right answer in all 600 cases across eight phases of the background. All 264 missing-input controls stayed silent. This detector still needs a prepared sampling region. The test did not include time to collect its readings.

These two measurements can coexist. The source and its compensation are external, and this modified law loses the exact higher-dimensional construction of section 6.

### A direct prediction for the averaged wave

A stronger test uses no sustained external source. Prepare two waves. As the counter runs from zero through four and wraps back to zero, the first wave completes one cycle and the second completes two. Averaging over the counter erases either pattern on its own.

The nonlinear force mixes the waves. One allowed term uses two copies of the first wave and a reversed copy of the second. Its counter dependence cancels because 1 + 1 − 2 = 0. We chose the wavelengths so the remaining spatial pattern completes one cycle across the box.

Apply the rectangular path from section 3 to the first wave and leave the second as a reference. The path shifts the first phase by 2πab/5. The second phase stays at zero. After removing a predicted overall minus sign, the phase of the mixed wave should be

$$
\phi_{\mathrm{out}}\simeq 2\phi_1-\phi_2=\frac{4\pi ab}{5}\pmod{2\pi}.
$$

![](art/neutral.svg)

We recovered all 25 products at two different periods, 228 and 838 sites. Reversing the path reversed the products. Moving both waves together gave zero every time. Removing the counter shift made all inputs give the same signal, even though that signal was stronger.

The path performs the multiplication. The interaction makes the result visible in a different measurement. The 25 input pairs generate just five distinct phases. The output amplitude was below 5 × 10⁻¹⁰ in a background with peak amplitude near 85. We used a known spatial origin and a measurement across the entire period.

### Could a local observer read the product?

For the two waves just described, changing the product can be exactly equivalent to shifting the observer and relabeling the counter. When the period is divisible by five the entire counter-averaged record can then be identical, however long the observation lasts.

The collision experiment in section 5 avoids this ambiguity by creating **two** measurable harmonics. We also tried a more demanding version on the alternating background. Four prepared waves generated two slow harmonics in one trajectory. A local detector learned their frequencies without being told its position, the precise wavelengths or the scheduled reading time. At 129 sampled columns it recovered the frequency and product in 330 of 330 tests from 30 trajectories. Noise of ±10⁻¹¹ reduced that to 287. The receiver knew the orientation, a frequency range and the relation between the two harmonics. Removing a separate reference run still leaves the need for calibrated input phases.

### Can the waves form stable moving matter?

For each site we measured how much the five counter values differed. This gives a nonnegative measure of where the internal pattern is concentrated. In the tuned model, without an external drive, weak packets spread almost exactly as predicted from their range of wavelengths. Raising the amplitude on one branch of the wave spectrum reduced spreading. Eight of sixteen launches passed all our finite-duration tests of confinement.

This result depends on what we measure. A pattern can stay concentrated while the energy difference between the packet and the undisturbed oscillating background changes sign. A calculation for weak waves traced the sign reversal to the interaction between the background and its disturbance. We still lack a positive conserved energy for a stable object and evidence of stability through collisions.

### What prevents a gravitational interpretation?

We assigned one test probe a potential proportional to the local field and another a potential proportional to its square. For the first, the part of the force that reversed with the source followed the inverse-square prediction within 0.41%. For the second, that component was below 2.1 × 10⁻¹¹ of the same prediction. These probes were mathematical measurements at fixed locations. Reversing the first probe’s assigned charge reversed the force.

We then let a clock packet move past the source under the field update itself. We measured its motion against a matched run with no source. The packet bent slightly **away** from the source for either sign of the drive. Increasing the drive tenfold increased the deflection about a hundredfold. Moving the source to the opposite side reversed the deflection.

![](art/clockforce.svg)

### Can one geometry predict the motion of two clocks?

Two wave packets can travel at the same speed with different wavelengths. In one matched pair their paths without a source stayed within 0.008 distance units of one another. With the source on, one bent 4.59 times as much as the other.

![](art/bands.svg)

We compared two predictions. The first assigned the same gravitational response to packets at the same speed and accounted for the field sampled over each packet’s width. The second used dispersion, the measured relationship between a wave’s frequency and its wavelength. We calibrated each prediction on one encounter and then predicted 35 others.

The common static geometry met a 20% tolerance in six cases. The dispersion prediction met it in all 35, with a median error of 6.68%. Without calibration the latter passed only 15. These data reject the specific common response we tested. They leave open other couplings and other limits of the model.

A second difficulty concerns the source. Equal-energy waves can generate opposite signed responses. The model needs a reason for energy to produce a universal attraction before an inverse-square gradient can be identified with gravity.

## 11. What would change the conclusion?

The most direct connection is the collision. The move algebra predicts a relative shift. The nonlinear force makes that shift visible after the counter is averaged away. Which observations carry the answer also depends on how the waves were prepared. A unified theory must explain those ingredients together.

1. **Matter and dimension.** Identify a mechanism that favors three extended directions over two or four while carrying the same internal pattern in all directions.
2. **Universal time.** Use an independent standing-wave estimate of the limiting speed to predict the rates of clocks that form without a prescribed relativistic launch, including motion across the arithmetic plane.
3. **Gravity.** Infer a geometry from one probe of a distant source. Predict clock rates, trajectories and signal delays for other probes without changing the coupling.

**Does the universe compute?** The experiments show that a suitably equipped observer can recover arithmetic from simulated wave measurements. They leave open whether the laws of our universe originate in computation. To explain those laws, the proposed arithmetic must constrain what observers measure, even if they cannot see the individual operations.

### Evidence and reproducibility

The [experiment guide](findings.md) connects these claims to the methods and controls (`methods.html`). The downloadable research archive includes simulation sources, recorded observations and analysis scripts. The results are measurements in mathematical models. None is a measurement of the physical universe.
