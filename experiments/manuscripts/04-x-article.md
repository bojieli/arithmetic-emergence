# Is the Universe a Computation? I Simulated Several Universes with GPT-6.3 Astra and 32 GPUs

If the universe is a computation, could we discover its rules by doing physics?

Last Sunday, GPT-6.3 Astra and I were discussing [mathematician Levent Alpöge’s proof of the Riemann hypothesis](https://alpo.ge/remark.pdf). The conversation turned to the relationship between addition and multiplication.

Astra picked two numbers, eight and nine. Eight is two cubed and four is two squared. To multiply eight by four, just add the exponents. You get two to the fifth power.

But what happens when we add one to eight? Nine is three squared. Even the prime has changed.

In this representation, multiplication is easy and adding one is awkward. What if we started with just the operation of adding one?

I asked Astra to simulate a system that follows one rule from state to state. Call the initial state 0, the next 1, then 2. Could those transitions alone give us addition and multiplication?

Later we turned the question around. We used a multiplication rule to build a simulated universe. Now imagine living inside it, able to do experiments but unable to read the source code. **Could we recover the multiplication rule we’d started with?**

Over the next few days, Astra and I ran more than 10,000 simulations across several model universes, using up to 32 GPUs at once.

**Main findings**

| Research question | Main finding |
|---|---|
| How do addition and multiplication arise from states and transformations? | Joining two sequences of pulses gave us addition. Storing the number to add at each step gave us multiplication. |
| Can physical measurements reveal the rules of arithmetic? | Given certain symmetries, comparing vibrations at one frequency revealed the multiplication rule. |
| Does the emergence of physical laws follow a scaling law? | For weak waves, the fractional change in charge followed a power law. Its exponent depended on the ring size and the modes we excited. |
| Why is there a speed limit for signals? | As the grid got finer, the energy beyond the limiting front tended to zero. Long waves could approach that limit. |
| Can we tell time from motion? | We could identify the middle frame and estimate the intervals. The same equations also fit the entire film in reverse. |
| What keeps a particle stable? | In the modified model, some cores had too little energy to disperse into free waves carrying all their charge. |
| Why do different clocks measure the same elapsed time? | With a particular symmetry in the equations, a pulse changed four clock rates by nearly the same fraction. |
| Why does matter attract matter? | Each core changed the field and drew the other closer. The attraction was nearly inverse square, yet a neutral light ray went straight. |
| Why do we live in three spatial dimensions? | In our model, only three dimensions allowed a static exterior of finite energy and binding at arbitrarily small charge. |
| What kind of universe could produce an observer? | We tested one requirement for comparing measurements. A bit stayed readable in two and three dimensions. Its lifetime depended on the detector. |
| How do an observer’s abilities affect the laws they discover? | Sampling less often, the program still found the middle frame but chose the wrong force law. |
| Can we infer the rules of a universe from its physical laws? | Three multiplication rules gave exactly the same limiting speed. Averaging erased the differences between them. |

I came away from those few days feeling I understood physics a lot better.

In school, I learned many of the laws of physics by heart. I rarely stopped to wonder why they held.

This time I could change the rules of a universe myself. I was surprised by how much familiar physics I could derive from a few simple rules, even on a small grid.

Whenever a familiar law turned up, I went back to the code. Had we written it into the equations ourselves? If we changed one rule, which laws would survive?

## Part I — Where does mathematics come from?

### 1. How do addition and multiplication arise from states and transformations?

Astra and I started with the simplest operation we could think of. How could we get a physical system to add one?

We had two choices to make. Which **state** of the system would represent each number? What **transformation** would take it from one number to the next?

Imagine a row of numbered grooves with a ball resting in one of them. The number of the groove tells you the reading on the counter. In an early simulation, we wanted each pulse to nudge the ball one groove to the right.

If the pulse was too short, the ball rolled back. We adjusted the pulse width and gave the ball time to settle between pulses. Starting at zero, we could send three pulses, then two more, and read off five.

**Sending one sequence of pulses after another gave us addition.** What about multiplication? Could the system remember the first number and add that much each time?

Inspired by [Stephen Wolfram’s work](https://wolframphysics.org/technical-introduction/potential-relation-to-physics/basic-concepts/index.html), we picked two simple rules.

Mark a point on a sheet of graph paper. Call its coordinates x and y and the reading on a counter z. **Together, these three numbers describe the state of the system.** To keep the number of states finite, we let each number run from zero to four, then wrap around to zero.

We allowed just two transformations.

- **X moves you one step to the right.** It increases x by one.
- **Y moves you one step up.** It increases y by one and adds your current x to the counter.

Start at the origin with the counter at zero. Does it matter whether you go right or up first?

![Both routes end at (1, 1). The counter reads one on the first route and zero on the second.](visuals/wide/order.gif)

Now try multiplying three by two. Go three steps right from the origin. The horizontal position stores the three. Take two steps up and the counter adds three twice. Six wraps around to one.

![Three steps right followed by two steps up compute 3 × 2 modulo five.](visuals/wide/product.gif)

Take *a* steps right and *b* steps up and the counter computes **a × b modulo five**.

There are 5 × 5 × 5 possible triples. Mathematicians call the structure generated by these moves the [finite Heisenberg group](https://www-users.cse.umn.edu/~garrett/m/repns/notes_2014-15/05_finite_heisenberg_ssw.pdf). You can combine any two moves with a single rule, reducing each entry modulo five.

**(x, y, z) · (a, b, c) = (x + a, y + b, z + c + xb)**

To see where the last term comes from, join two walks. The second walk now starts x steps farther to the right. Each upward step adds an extra x to the counter, for a total of xb.

#### How could we turn those moves into a physics experiment?

So far we’ve only specified how to move on graph paper. For waves to travel, we also had to supply space, time and interactions. All our models used continuous time and real-valued fields.

Imagine a row of identical boxes. Each box marks one location in space and contains 125 dials, one for each triple. A dial can show any real number. We choose its starting reading and how fast that reading is changing.

Each dial interacts with the dial bearing the same label in each adjacent box. Within its own box it also interacts with the four dials reached by taking X, Y or their inverses.

![The white value has four internal neighbors in turquoise. The amber link goes to the same label at the next point in space.](visuals/wide/network.png)

In one version of the model, u is the dial reading, v the readings of its spatial neighbors and w those of its internal neighbors. The grid spacing is h and each spatial link has stiffness b.

**d²u/dt² = Σₛ b(v − u)/h² + (u/16) Σᵢ (w² − u²)**

Set every reading to one and every initial velocity to zero, and the system stays at rest. Disturb one number and the disturbance can travel through space and through the arithmetic connections.

The first sum compares the readings directly. The second compares their squares. Doubling a disturbance doubles the first term, but the second can respond differently. This distinction matters when we vary the strength of a wave.

Time is continuous in the equations. We solve them in discrete steps. All times and speeds below are in simulation units.

Where did the multiplication rule go? It’s in the second sum. **Multiplication tells us which oscillators are neighbors. The equation of motion tells us how those neighbors affect one another.**

### 2. Can physical measurements reveal the rules of arithmetic?

Scramble the labels on the 125 detectors and hide the wiring diagram. Tap one oscillator. Which measurements would give away the multiplication rule?

Change the shape of a bell and its pitch usually changes. Could I deduce the wiring from all the frequencies the network could produce?

We built a second network in which X followed by Y gave the same result as Y followed by X. Then we deliberately tuned the couplings until the two networks had [identical frequency spectra](https://doi.org/10.1016/S0024-3795%2803%2900483-X). Even a perfect spectrometer couldn’t tell them apart.

What else could we measure?

We excited two waves together. One measurement of how strongly they interacted ruled out every candidate in which the order of the moves made no difference.

Then we found a third network. Its multiplication rule included a carry, so it took 25 X moves to return home instead of five. When both waves had the lowest nonzero frequency, even their interaction matched the first network’s.

A higher frequency distinguished the two. Then we found a way to do it without changing the frequency at all.

At the lowest nonzero frequency, we measured all 125 amplitudes relative to the oscillator we’d tapped. We gave that oscillator a value of one and used negative numbers for oscillators moving in the opposite direction. Then we sorted the readings.

![Each step represents detectors with equal readings. The comparison here is with a third system, where X takes 25 steps to return home.](visuals/wide/detector.png)

Counting the steps distinguishes the two networks in the figure. We proved something stronger. Given the number of modes at each frequency, the sorted list uniquely determines the group under three assumptions.

Each oscillator has one real variable. The couplings are symmetric. For any two oscillators, exactly one symmetry in the group takes the first to the second.

**I could lose track of which reading belonged to which oscillator and still recover how the operations combined.**

#### What if some detectors break?

A move and its inverse give the same reading. Set the source aside and the readings come in pairs. Whenever a number appears an odd number of times, put one more copy back.

With five broken detectors, that leaves at most two missing pairs. The equations give us the sum of all readings and the sum of their squares. Subtract the known contributions and divide both totals by two. Now we have the sum and the sum of squares of the two missing values.

![A worked example with small numbers. Two numbers add up to 10 and their squares add up to 52. Only 4 and 6 fit both clues.](visuals/wide/recover.gif)

That’s how we could recover **any five missing entries** with exact readings and a known source.

In a related system with 625 sites we needed two frequency bands. We could scramble the labels separately for each band. With noisy readings, some of the candidate systems became hard to distinguish.

I usually use multiplication to calculate how a wave moves. This time **I used the motion of a wave to recover the multiplication rule.**

Scrambling the labels left the relationships between oscillators intact. What would happen to the physics if we changed those relationships?

### 3. Does the emergence of physical laws follow a scaling law?

If I replaced a continuous track with a row of discrete sites, would the same quantities still be conserved?

General relativity and many field theories treat space as continuous. Our simulations used a finite grid. If a quantity drifted slightly, how could I tell whether the grid was too coarse or the equations allowed the drift?

In AI, [scaling laws](https://arxiv.org/abs/2001.08361) describe how prediction error varies with factors such as the amount of computation. Could a similar relationship predict how many decimal places of a conservation law would hold in a discrete world?

A meter reads 1.000000 throughout a run. Is the quantity conserved, or is the change too small to see?

This time each box holds five dials in a ring.

![The pulse travels down the track. Watch a single box and the peak reading moves around its ring.](visuals/wide/propagation.gif)

If we rotate the pattern in every box by the same angle, will the wave still obey the same law?

![The outlines mark the original sites. A 72-degree turn lines up all five positions. A 20-degree turn misses them.](visuals/wide/rotation.gif)

A 72-degree turn gives each oscillator its neighbor’s part and leaves the equations unchanged. Only certain angles work. Physicists call this discrete rotational symmetry.

The more dials we put on a ring, the smaller the angle to the next position.

![The orange dot moves from the top to the next site. A uniform continuous ring looks the same at every angle.](visuals/wide/spacing.gif)

What if the action stayed the same under rotation by any angle? Noether’s theorem associates a conserved quantity with that continuous symmetry. We call it the charge. Here it measures internal rotation and has no known connection to electric charge.

With only discrete symmetry, how much would the charge change? We divided its largest departure from the starting value by that value.

#### Does a finer grid improve conservation?

We returned to the ring track with 125 oscillators per site and links of varying stiffness. We fixed the track length and initial wave and used the linearized equations for weak waves.

![Each step right doubles the number of cells along the same length of track. Both axes use logarithmic scales.](visuals/wide/resolution.png)

A finer grid fit more repeats of the link pattern into the track. We also shortened the time step. The fractional drift fell more than **400-fold**.

An observer on the track could turn down the transmitter. With unequal link stiffnesses, the fractional drift eventually stopped shrinking as we weakened the wave.

![The programmer can add grid points. A physicist on the track can turn down the transmitter.](visuals/wide/controls.png)

#### What scaling law could someone inside this world discover?

We fixed the grid and used uniform links. On each five-site ring we excited a single weak mode, one cycle around the ring, and watched for 100 time units.

Halving the amplitude cut the fractional drift eightfold. Why eight?

Astra derived a prediction from the equations. We wrote down the factors for rings of seven, nine and eleven oscillators before running the simulations.

![The factors show how much smaller the drift got when we halved the amplitude. Each dot is a simulation. Both axes use logarithmic scales.](visuals/wide/scaling.png)

Each ring gave us an almost straight line on the log-log plot. **Adding two oscillators raised the exponent by about two.**

#### Why should the number of oscillators affect the drift?

Interacting waves generate new patterns. A wave that cycles five times around a five-site ring completes a full cycle between neighbors.

![The five gold samples all have the same height. At those positions a five-cycle wave looks exactly like a constant. The hollow dot repeats the first detector.](visuals/wide/sampling.png)

Let the ring have N oscillators. Our initial wave of amplitude A makes one cycle around the ring. Generating N cycles through its own interactions takes at least N factors of A. On the odd rings we tested, the first term that changes the charge appears at that order.

The initial charge scales as A squared. Dividing by it subtracts two from the exponent. For this single weak mode over a fixed time, **the peak fractional drift scales as A to the power N − 2.**

If we launch a second mode with several cycles, fewer factors can suffice.

On a 15-site ring, adding a five-cycle wave meant that halving both amplitudes merely halved the drift. With a six-cycle wave, it cut the drift to a quarter.

If my meter read 1.000000 throughout the experiment, I might conclude the charge was exactly conserved. Then one day I’d turn up the transmitter and see the last digit move.

The tiny drift I’d missed could tell me how many oscillators were in the ring. **For the odd rings we studied, I could excite the simplest mode at low amplitude, measure the exponent and add two.**

## Part II — Where do the laws of physics come from?

Just two extra oscillators changed how closely the charge was conserved. Could any law survive a change as drastic as replacing the entire arithmetic?

### 4. Why is there a speed limit for signals?

On our track each site could push only its neighbors. To send a message to someone far away, I had to pass a disturbance along the line. How fast could I do that? Would a shorter pulse get there sooner?

We started with a race.

Identical links would give every wave the same speed scale from the start. We chose five stiffnesses. A track made of the stiffest links was over three times as fast as one made of the softest.

We shuffled equal numbers of each kind into a table. A walk through the table using X and Y assigned different sequences of links to different signals. We started one pulse on the fastest link and another on the slowest.

![The top pair shows what happens on uniform tracks. Watch the bottom pair race through two different sequences of links.](visuals/wide/race.gif)

The pulses nearly tied. Why did they travel at the same speed? And could another signal travel faster?

Pull on a chain of springs. Each carries the same force, so the softer springs stretch farther. Add up the extensions to get the total.

![Rearrange the springs and pull just as hard. Each spring stretches by the same amount as before, so the effective stiffness stays the same.](visuals/wide/springs.gif)

Over a long distance, each pulse encounters the five kinds of links in nearly equal proportions. The links come in different orders, yet both tracks have the same effective stiffness and hence the same long-wave speed.

#### Could a shorter wave outrun them?

Could a sufficiently sensitive detector pick up a faint disturbance ahead of the long wave?

On a grid with finite spacing it could. We drew a line starting at the leading edge of the pulse and moving just a little faster than a long wave. As we refined the grid, how much energy got past the line?

![The dashed line starts at the front of the pulse and travels slightly faster than a long wave. The orange tail beyond it is exaggerated to illustrate the trend.](visuals/wide/wavefront.gif)

This was the same question we’d asked about conservation. Would the discrepancy vanish on a finer grid?

We compared the energy in each frequency with the rate at which it could cross a point. For these tracks and initial conditions, **if the line moves even slightly faster than a long wave, the energy beyond it tends to zero as the grid spacing tends to zero.**

Slow the line down just below the long-wave speed and a sufficiently broad pulse can overtake it. The two calculations pin down the same limit.

We replaced our arithmetic with two other systems where the order of moves made no difference. Both gave the same limit. **Measuring that speed alone would never reveal the hidden multiplication rule.**

#### Does speed depend on direction?

Imagine sitting in a windowless room with a ring of detectors. If I sent a pulse from the center, could the arrival times tell me which way the room was oriented relative to the grid?

On a two-dimensional grid with independently arranged rows, long waves traveled equally fast in the directions we tested. Then we repeated the pattern along diagonals.

![Both fronts expand for the same length of time. Only the arrangement of the links changes.](visuals/wide/fronts.gif)

The nearly circular wavefront stretched into an ellipse. The first two detectors to register the pulse picked out the fastest axis.

#### Can different modes converge on a common speed?

On an unstretched track, we let the 125 links between neighbors exchange energy reversibly at fixed mean stiffness. We compared the frequency shifts of all 125 modes in response to long waves.

![The dots show the largest disagreement among the 125 responses as we speed up the exchange. Both axes use logarithmic scales.](visuals/wide/exchange.png)

Doubling the exchange rate roughly quartered the largest discrepancy.

I’d set out to measure one speed. I ended up with three questions. **How fast can energy travel? Does the answer depend on direction? Does it depend on the kind of wave?**

### 5. Can we tell time from motion?

To measure wave speed, I’d looked at a clock and worked out how fast the wave traveled. Could I turn that around? Take away the clock and watch the wave. How much time has passed?

#### Which picture came first? Which came last?

I took three snapshots from a simulation, removed the timestamps and shuffled the pictures. I’ve also left out the intervals between shots.

![All three pictures show the same stretch of track. The bright dots mark the crests.](visuals/wide/snapshots.png)

Follow the crest from left to right and the order is A, B, C. But who said the wave was traveling to the right? If it went left, the order would be C, B, A.

**Both readings put B between A and C.**

What if several waves overlap and I lose track of the crest? We wrote a program that used the equation of motion to put the pictures in order.

There are six ways to arrange three pictures. Each order and its reverse have the same middle frame. That leaves three choices to test.

Suppose A comes in the middle. Can we find two intervals that let the equations account for the motion of every nearby oscillator? Each oscillator feels a different force, but the camera captures them all at once. **If no pair of intervals works for all of them, we can rule out both orders with A in the middle.**

![Each row pairs an order with its reverse. For these snapshots only B fits in the middle.](visuals/wide/sequences.png)

The program had readings from nearby oscillators and knew how the forces depended on position. It ruled out four orders, leaving **A → B → C and C → B → A**.

We tried different waves and observation sites. With frequent, noise-free readings, the program found the right middle frame in all 480 trials. When we spaced the pictures ten times farther apart, only 54 of 240 trials with overlapping waves gave a unique correct answer.

#### Can we tell how long the intervals were in seconds?

I retrieved the timestamps for these three pictures to check the estimates.

![The top row shows the inferred intervals. The bottom row shows the recorded intervals. Both use simulation time units.](visuals/wide/duration.gif)

The recorded gaps were one time unit between A and B and 0.875 between B and C. **Their ratio was eight to seven.** Even in reverse, A and B were farther apart in time than B and C.

That gives us relative durations. But how could we tell eight seconds and seven seconds from four seconds and three and a half?

In a separate experiment, I showed two observers the same three pictures. Each estimated the intervals from a different stretch of the track. Their answers agreed to within one part per million.

Then I multiplied the forces in the equation by four without changing a single picture. Both observers halved their estimates.

![An illustration using the recorded intervals above. Four times the force halves both intervals.](visuals/wide/forceclock.gif)

Play a film at twice the speed and velocity changes by twice as much in half the time. The acceleration quadruples. At the same mass, that takes four times the force.

**Quadrupling the forces halved both intervals, leaving their ratio at eight to seven.** To infer absolute durations in seconds, we’d need to know the strength of the forces as well as the form of the force law. Here we’re assuming we know the masses and distances.

#### Could we tell past from future if we kept every frame?

I’d assumed that given enough frames I could eventually tell whether A or C came first.

Think of a ball thrown straight up. Play the film forward and the ball rises and slows down. Play it backward and the ball falls and speeds up. The acceleration points down either way.

The same holds for our waves. Reversing the film reverses velocities but leaves accelerations unchanged. The positions in each frame stay the same, so the forces calculated from them stay the same too. **Even with every frame in hand, the entire film fits the equation of motion in reverse.**

We tried it in the simulation. We let the system run for 400 time units, reversed all the momenta at once and waited another 400. The oscillators returned almost exactly to their starting positions.

#### Could entropy tell us where the film begins?

I thought of the second law of thermodynamics. Film a drop of ink spreading through water and play it backward. I’d recognize the reversal immediately. Could I just pick the end with lower entropy and call it the beginning?

We tried a simple test. We divided the vibrations into three groups and recorded each group’s share of the kinetic energy. The more microscopic motions fit those readings, the higher the entropy we calculated. This measures only the division of kinetic energy, one small part of what we’d need to describe the thermodynamic entropy of the whole system.

We put almost all the kinetic energy in one group. The other two soon picked up some of it, and the entropy rose sharply. Picking the end with lower entropy worked.

But why start the film at that particular moment? We called it time zero, used the equations to reconstruct what came before it and added that footage to the film.

![From left to right, the entropy of the kinetic energy split falls and then rises. We chose the low-entropy state in the middle in advance.](visuals/wide/timearrow.gif)

Now the lowest frame was in the middle. Even in reverse, entropy fell and then rose.

Entropy really did decrease on the left. Imagine stipulating that the ink must form a drop at noon, then working backward to find how every molecule had to move before noon. In an ordinary glass of well-mixed ink and water, the chances of finding that coordination by accident are negligible. This distinction is central to the [statistical interpretation of the second law](https://plato.stanford.edu/entries/time-thermo/).

**I thought entropy alone had told me where the film began. I’d also used something I knew about the experiment. We’d prepared a very unusual low-entropy state at the start.**

#### Is the order of events just a convention?

Draw A, B and C in a line on a sheet of paper. Look through the paper from the back. Left and right swap places, but B still lies between A and C.

I can choose which direction to draw the time axis. The observations determine whether B belongs between A and C. And whichever way I draw the axis, ink routinely spreads and almost never gathers itself back into a drop.

I’d always assumed that to describe motion I had to know the time. It turned out I could also work backward from motion.

**We could infer which event fell between the other two and even estimate how far apart they were. The equations alone still couldn’t tell us which end was the past and which was the future.**

### 6. What keeps a particle stable?

We’ve been following a crest as it travels along a track. Could waves gather in one place and stay together long enough to behave like a particle?

#### How long could a wave packet last?

Physicists have studied long-lived concentrations of oscillating fields called oscillons. [Fodor and colleagues](https://arxiv.org/abs/0906.4160), for example, calculated how slowly they can radiate energy. I wanted to see what our arithmetic connections would allow.

We started with a smooth cloud of waves and set the internal values rotating. We left the final shape for the equations to work out. Then we repeated the launch with the interactions that could hold the cloud together switched off.

![The same initial cloud evolves two ways. The circles mark a radius of 50. The bright specks visualize energy density in a slice through each cloud.](visuals/wide/formation.gif)

Some energy escaped. The rest gathered into a small oscillating core.

We launched three wave packets with the same energy. One began at rest, one rotated in a random internal direction, and one used the pattern we expected to last longest.

By the time the first core had lost nearly half its energy, the third looked almost unchanged.

At ten million time units, that third core still held over 99% of the energy it had just after it formed. Had we stopped there, I might have called it stable.

We let the simulation run ten times as long.

![The orange dots mark 10 million and 100 million time units. Energy is measured against the core after it formed.](visuals/wide/survival.gif)

The energy dropped sharply. At a hundred million time units the core held about 78% of its early energy. The drop shifted when we changed the time step, so this spherically symmetric simulation gave us no precise lifetime.

#### Could the equations rule out complete dispersal?

Even if the core survived another tenfold increase, we’d still have only a lower bound on its lifetime. I thought back to the nearly conserved charge in Section 3. If we made it exactly conserved and the packet dispersed, where would the charge go?

We changed the interactions to give internal rotations continuous symmetry. The charge that drifted in Section 3 was now exactly conserved.

Suppose the entire core dispersed into weak, freely traveling waves. Together those waves would have to carry away all its charge. The equations put a lower bound on the energy that free waves need to carry a given charge.

![Both rotating cores lie below the minimum energy that free waves need to carry the same charge.](visuals/wide/threshold.png)

**Even if we spent their entire energy budget on free waves, the waves couldn’t carry away all the charge.** The cores could still split or radiate some energy.

In Section 3 I’d used symmetry to predict how far a meter reading could drift. Now, without running the simulation a single step further, **a conservation law could rule out one way for matter to come apart.**

### 7. Why do different clocks measure the same elapsed time?

In Section 5 we inferred elapsed time from a wave. Would a different vibration give us the same answer?

Suppose I set a mechanical watch and an atomic clock to the same time and take them on a spaceship. We accelerate, slow down and eventually come home. Will the clocks still agree?

One counts the swings of a balance wheel. The other uses the frequency of an atomic transition.

In the simulation we used two vibrations of the same wave packet as clocks. That way we knew they followed the same path.

Relativity tells me how much time an ideal clock should record along a path. The [clock hypothesis](https://iopscience.iop.org/article/10.1088/1742-6596/2482/1/012009) says the path suffices even during acceleration. How could the moving parts inside a clock know about that path?

#### How much should a moving clock slow down?

I started with a wave at rest. We used relativity to set the positions and timing of a moving copy.

![In the same laboratory interval the resting wave completes three cycles and the moving wave about two. We supplied the transformation at launch.](visuals/wide/dilation.gif)

The moving clock slowed by the expected amount. Since we had used relativity to prepare it, this left open how a clock would behave if it accelerated from rest.

#### Does it matter how the clock accelerates?

We calibrated two rhythms at rest and varied the interaction across space to push the clock. The equations determined its speed.

![The two curves show the small errors relative to the elapsed time predicted from the path. The vertical unit is one thousandth of a time unit.](visuals/wide/driven.png)

Relativity predicted **77.924** time units. The rhythms recorded **77.920** and **77.919**.

We applied the push to a different set of internal connections. The final speed barely changed, but the largest disagreement between the clocks grew nearly a hundredfold.

The same force that moved the clock could also disturb the vibration we used to tell time. Could we separate those effects?

#### The clock still ticks. Does it keep good time?

We built a wave clock in three dimensions and asked the question from Section 6 first. Could it hold its energy near the center?

![We measured how much energy stayed near the center of a bound clock and a freely spreading wave.](visuals/wide/retention.png)

A pulse passed through the clock. The core held together but the clock ran fast. A second pulse should have canceled the error according to our simplified model. One reading stayed ahead.

All three predictions Astra made with that model missed by over 80%. We’d set a limit of 20%.

Astra went back to the full equations and sent a weak pulse twice, flipping the waveform upside down the second time. Part of the timing error changed sign and part stayed the same. Adding and subtracting the two readings let us isolate the two contributions.

For three new waveforms, Astra measured both contributions with weak pulses and predicted the timing errors for pulses **20 times stronger**. We saved the predictions before sending the strong pulses.

![The turquoise curves predict the first rhythm’s timing error after two different disturbances. The gold dots show measurements. The full comparison used readings every half unit.](visuals/wide/drift.png)

All six forecasts passed, with errors of about 1% to 17% on the finer grid. All three waveforms failed the original test of the clock itself. **We’d learned to predict the error in a clock that still kept poor time.**

#### What would keep different clocks in step?

Suppose a clock ticking twice a second gains two ticks. Another ticking ten times a second gains ten. **Both have gained one second.**

What kind of interaction would change four different rates by the same fraction? We built a separate spherically symmetric model with two clocks, each with two rhythms.

We ran the experiment twice, using the same rule for how the stiffness of the background field changed. In the first run, inertia varied in proportion to stiffness. In the second, inertia stayed fixed. At rest, the clocks behaved identically.

Keeping the ratio of stiffness to inertia fixed preserves the local wave speed. In the first model a symmetry also lets us describe the pulse’s effect on all four rhythms with a single change of time coordinate.

After the pulse, both sets of clocks disagreed by more than our tolerance. We halved the grid spacing and kept the time step fixed.

![Each world gets the same finer grid. The numbers show the largest difference in rate changes between any two rhythms.](visuals/wide/symmetry.png)

With the symmetry intact, the disagreement fell to a quarter of its previous value and passed our test. With fixed inertia it barely changed. Longer GPU runs confirmed the result.

In a shorter test, we reduced the inertia coupling by 10% and measured the extra timing error. Suppose a clock gained one extra tick. Would it lose one tick if we set the coupling 10% above its original value?

![One clock pair from the shorter experiment. The line is the prediction from the opposite change in coupling. The dots are the new measurements at the outer sensor.](visuals/wide/reversal.png)

We used that sign change to predict the timing differences for all six pairs of rhythms. The combined relative error was below 0.6% on each grid.

Back on the spaceship, if my watch fell a minute behind the atomic clock, I’d know at least one clock had drifted. If every process I could use to tell time slowed by exactly the same fraction, what could I compare it with?

In Section 3 a symmetry gave us a conserved quantity. Here a symmetry let four rhythms share a time coordinate. **When the duration of a trip no longer depends on which clock I take along, I can start to think of it as a property of the journey itself.**

### 8. Why does matter attract matter?

In general relativity, the geometry of spacetime affects both clocks and the motion of matter. Could a single field in a simpler model change the rate of a clock and pull two bodies together?

We used a different set of equations here. We placed two cores at rest some distance apart, with no separate force of gravity.

![The drawing magnifies the motion. The graph tracks the distance between the two centers.](visuals/wide/gravity.gif)

They moved toward each other. Why attraction rather than repulsion?

Square the readings at each site, add them and take the square root. That gives the field magnitude. Approaching the core from far away, the magnitude falls.

In a static field, the equation of motion tells us that a slow-moving probe accelerates toward smaller field magnitudes. Here that means toward the core.

#### What happens when we double the distance?

Far away, the departure from the background value falls approximately as the inverse of the distance. Acceleration depends on how rapidly that field changes with position. Doubling the distance should therefore cut the acceleration to about a quarter. We tested that prediction at seven initial separations.

![The dots show the runs. The dashed line uses an independently calculated strength for inverse-square attraction.](visuals/wide/inverse.png)

Newton’s inverse-square law gives an exponent of two. We fitted **2.016** on the finer grid. The seven initial separations ranged from 200 to 320. We imposed axial symmetry, and the estimate varied with the measurement interval.

#### How much gravity does a body produce?

An inverse-square law tells me how much weaker the attraction gets when I move two bodies apart. To predict the force at a given distance, I still need to know how strong a field each body produces.

Does energy in the internal vibrations count? If two bodies bind together and radiate energy, does the object left behind produce a weaker field?

For a body with periodic internal motion and a static exterior, we could work this out two ways. We derived the source strength from the field far away. Independently, we added up the energy in the fields that made up the body.

In our units, **the strength of the gravitational source averaged over one cycle equals the body’s total rest energy.** That includes internal motion, binding energy and even the energy in the field outside the body.

I could learn how much energy a body held at rest just by measuring the field it produced at a distance.

#### Would the field that attracts matter also bend light?

In the smooth scalar model the field magnitude sets the scale of both rulers and clocks. [Girelli, Liberati and Sindoni](https://arxiv.org/abs/0806.4239) derived a related geometry.

In the aligned exterior field the length and time factors cancel. The neutral signal obeys the free wave equation. **Zero deflection follows from the equations.** No finer simulation could bend that ray.

If I could only follow the two bodies, I might have been quite pleased with 2.016. To distinguish this theory from general relativity, I’d learn more by watching a single beam of light pass one of them.

### 9. Why do we live in three spatial dimensions?

When I simulated two wave packets attracting each other, I set the number of spatial dimensions to three. If I changed that parameter to two or four, would the packets themselves hold together?

#### How do you count dimensions without coordinates?

Go back to our first experiment. Suppose I know my current state and which moves I can make. How could I tell how many dimensions I live in?

Pick a starting point and count the places you can reach in at most ten steps. Then allow twenty steps. If two routes take you to the same place, count it once.

![Each step moves one site along a single axis in either direction. The count includes the starting point.](visuals/wide/growth.gif)

On a long line, doubling the step limit roughly doubles the count. On a square grid it multiplies the count by four, and on a cubic grid by eight. The approximation improves as we take more steps, provided we stay clear of the boundaries.

This gives us a way to measure **dimension by volume growth**. If the number of places within r steps grows like r to the power d, we call d the volume growth dimension.

There’s a catch. On our graph paper, the counter could show different numbers at the same point. Include the counter and we’d be counting states. To measure space, we first have to decide which states describe the same place.

#### Could a wave packet hold together in another dimension?

In Section 6, charge conservation ruled out complete dispersal for two packets. In Section 8, a packet produced a field around it. What would happen to the packet and its field if we changed the dimension?

We chose a simplified model with an exactly conserved charge. We assumed the packet looked the same in every direction and varied only the number of spatial dimensions.

Does conservation of charge keep a packet together? Think of a drop of ink in water. The amount of ink stays the same as it spreads. We wanted to know how much charge would stay close to the center.

In four dimensions our first packets dispersed. Then we increased the starting charge and saw a packet hold together. In one run, an average of about 96% of the charge stayed within 30 units of the center over the second half of the simulation.

In two dimensions the charge stayed put, but the surrounding field kept drifting.

![We also solved for packets that hold their shape. A bound state keeps the wave localized. A static exterior means the field outside the packet stays constant in time.](visuals/wide/binding.png)

Only when we looked at the packet and its surroundings together did three dimensions stand out. **Of the integer dimensions we studied, three alone allowed both a static exterior field of finite energy and bound states carrying arbitrarily little charge.** That result depends on the interaction we chose.

I’d also tried approaching the question through symmetry. Suppose the equations keep their form under a particular family of spacetime transformations called conformal transformations. For the equations we studied, a fourth-degree potential then requires three spatial dimensions. A sixth-degree potential requires two.

I’d started by asking why space has three dimensions. Now I had a more concrete question. **Which properties of familiar matter would we lose if we changed the dimension?**

## Part III — Why do we observe these laws of physics?

As Astra and I talked this over, I wondered about those packets in four dimensions. Could you build an instrument out of them to measure the dimension of space? Could they eventually give rise to someone who could build that instrument?

This is where the [anthropic principle](https://plato.stanford.edu/archives/sum2024/entries/fine-tuning/) comes in. In a universe that could never produce observers, nobody would be around to measure the dimension of space.

To use that argument to explain a particular law, we’d have to ask whether observers could exist without it.

### 10. What kind of universe could produce an observer?

I don’t know how to turn a collection of particles into someone who can do experiments. So I started with an ordinary part of doing science. To compare two measurements, you have to keep the first result until you make the second.

I’d been saving the readings on my computer. Inside the simulation I’d have to store them in whatever matter that universe could supply.

We went back to the original model with 125 oscillators at each site. We stored a bit by setting a wave rotating one way or the other. A nearby detector had to read both directions reliably, even long after launch.

For each direction we required at least 96 correct readings out of 101 late observations and no reversals. Faint signals counted as blanks.

In one dimension we could read the bit with a boundary 800 or 1,600 units away. At 3,200 we couldn’t.

How far away would the boundary have to be before we could rule out its influence? We moved it to 44,000 units from the center and removed the absorbing layer.

![Time runs upward. The distance scales differ. At the continuum wave speed, a signal from the boundary on the right cannot reach the detector before the experiment ends.](visuals/wide/horizon.gif)

Every late reading came back blank. The nearby boundary had helped keep the bit readable.

Two and three dimensions gave the most consistent results. For both ways of preparing the wave, we could still read the bit late in the experiment.

Four dimensions gave us a different surprise. A wave that passed on a coarse grid failed on a finer one. Then we adjusted the starting width so the energy distribution had the same characteristic radius across dimensions. Four dimensions passed again.

![In these refined tests, two and three dimensions supported both preparations. Four supported one. Five supported neither. A pass requires both rotation directions to remain readable.](visuals/wide/memory.png)

Then we took away the minimum signal strength. The detector could now read the direction of rotation however faint the signal became. Even a freely spreading wave passed in all five dimensions.

**How long a memory lasts depends on both the medium and the reader.**

### 11. How do an observer’s abilities affect the laws they discover?

Imagine two civilizations in the same universe watching the same wave. One can take ten thousand pictures a second. The other can take one. Would they infer the same equation of motion?

We gave the same program two views of the simulated motion, one sampled less often than the other.

#### What do you miss between frames?

In Section 5 we supplied the form of the force law and asked the program to infer the intervals between pictures. This time we supplied the interval and asked whether it could identify the force law.

The program saw three shuffled snapshots of three adjacent sites. It had to find the middle frame, recover the wiring and choose between two force laws.

With consecutive frames it passed on all 32 tracks with varying stiffness. With frames four steps apart, it still found the middle one every time.

![The shaded window stays fixed. The lines show which sites could influence its center between observations. Passing requires all three tasks.](visuals/wide/window.gif)

On all 32 tracks it missed the wiring and picked the wrong force law. All 16 controls with constant stiffness along each channel still passed.

At every step the program could use the two neighbors to account for what happened at the center. In four steps a disturbance from outside the picture could reach the center too.

**The same three frames still told the program which one came in the middle. They no longer told it which force law to choose.**

#### Could we still do these experiments if waves traveled at different speeds?

Back in Section 4, we’d struggled to get all the waves to travel at the same speed. Could observers distinguish signals and infer forces only in worlds where wave speeds were nearly equal?

Astra suggested leaving speed out of the selection process. First pick the worlds in which an observer could do both tasks. Then compare the wave speeds.

We restored frequent observations and added a second task. Could a detector tell whether two pulses had opposite signs? At our starting noise level none of the 32 reached the accuracy target. Then we halved the noise.

![Each point is a track. The farther right it sits, the more its wave speeds differ. Compare which tracks pass as the noise falls.](visuals/wide/observer.png)

Thirteen passed both tests. Some had nearly equal speeds. Others had gaps above 10%. We compared the average speed gap before and after selection. Leaving out one family of tracks could reverse the result.

An observer could do both tasks without a common wave speed. Whether the successful worlds tended to have more similar speeds was a different question.

I’d spent a lot of time thinking about how to select observers. I’d hardly noticed that I’d already made a selection when I chose which universes to simulate.

### 12. Can we infer the rules of a universe from its physical laws?

Suppose I lived in the simulated universe of Section 4 and had worked out how wave speed depends on the stiffness of the links. Could I work backward and figure out which multiplication rule the builder of my universe had used?

We tried three rules. Each put the links in a different order, but all three tracks had the same proportion of each kind of link. To calculate the limiting speed, I needed only those proportions and the stiffnesses. The order never entered the calculation.

No increase in precision could tell me which rule we’d used.

Yet in Section 2 we’d recovered a multiplication rule by watching waves. What had we done differently?

We’d changed what we measured. At first we measured only frequencies and found that two networks with different wiring could have identical spectra. Then we picked one frequency and measured the amplitude and phase of each of the 125 oscillators. That was where the difference in wiring showed up.

**One reason a law can describe so many systems is that some details make no difference to its predictions. When we try to work backward, those may be the very details we need.**

Running the simulations gave me an unusual advantage. As an observer, I had to infer the wiring from the vibrations. As one of the people who built the model, I could open the source code and check my answer.

I went back through the experiments to see which assumptions we’d built in and which results we’d derived or discovered along the way.

| Subject | What we specified | What we learned | What remains open |
|---|---|---|---|
| Arithmetic | A group rule for wiring and a symmetry assumption. | One vibration pattern revealed a rule the spectrum hid. | Why should the network have that symmetry? |
| Conservation | One weak, single-cycle wave on an odd ring. | The exponent of fractional charge drift was the ring size minus two. | Does drift accumulate over time? |
| Speed | Local interactions and link stiffnesses. | Different link orders gave the same speed limit. | What could make all modes equally fast in every direction? |
| Time | A known form of the force law and three shuffled snapshots. | We could estimate the intervals but could not distinguish the order from its reverse. | What else would tell us which end was the past? |
| Matter | An interaction with continuous rotation symmetry. | Two cores lacked the energy to radiate all their charge as free waves. | Can the cores resist distortion and splitting? |
| Clocks | Stiffness and inertia varying in proportion. | Four rhythms agreed within tolerance on the finer grid. | Could simpler interactions generate this symmetry? |
| Gravity | Two cores coupled through a scalar field. | Attraction was nearly inverse square. A neutral ray went straight. | What field could also bend light? |
| Dimensions | Same interactions and conserved charge across dimensions. | Packets with enough charge held together even in four dimensions. | What sets the number of spatial dimensions? |
| Memory | A bit stored in rotation and a fixed read threshold. | The bit stayed readable in two and three dimensions. | Could this matter make a device that reads and writes? |
| Observers | A window of three adjacent sites. | Wider time gaps hid the wiring but left the middle frame identifiable. | What could a wider view recover? |

At school I studied mechanics, heat and optics in separate chapters. I memorized the formulas that way too. **Looking back at the experiments, I was struck by how closely those laws fit together.**

- We started with states and transformations and built addition and multiplication.
- We used multiplication to decide which oscillators interacted.
- The symmetries of those interactions told us which quantities were conserved.
- Conservation laws ruled out some ways a particle could come apart.
- Whether a particle could hold together also depended on the dimension of space.
- When we built clocks out of matter, the equations governing that matter determined whether the clocks agreed.
- With matter that could store a record and oscillations that could keep time, an observer could compare two experiments.
- And from the readings of 125 detectors, an observer could recover the multiplication rule we’d started with.

My physics knowledge is roughly at the undergraduate level. A few years ago, I’d probably have started with a few books on theoretical physics.

Now, with GPT-6.3 Astra, I can change the rules of a simulated universe, work through the equations and design experiments to see which laws still hold.

There’s a lot of debate about whose jobs AI will replace. I’m more interested in another question. **What can we do and understand with AI that was once beyond our reach?**

I spent the past few days studying how an observer’s abilities shape what they can learn about their universe. Looking back, I was one of those observers, and AI was expanding the limits of my own understanding.

If the universe is a computation, then the emergence of human beings, the invention of artificial intelligence and our efforts to understand the universe are all part of that computation.

**How much can a universe understand about itself?**

https://github.com/bojieli/arithmetic-emergence
