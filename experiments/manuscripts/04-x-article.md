# Is the Universe a Computation? I Simulated Several Universes with GPT-6.3 Astra and 32 GPUs

If the universe is a computation, could we discover its rules by doing physics?

Last Sunday, GPT-6.3 Astra and I were discussing [a short note by the mathematician Levent Alpöge](https://alpo.ge/remark.pdf). In it, he says he believes he and Claude found a proof of the Riemann hypothesis. We got to talking about addition and multiplication.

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
| Do the laws of physics give time a direction? | The equations were reversible. From a specially prepared state, the entropy of the kinetic energy split rose in both time directions. |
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

![The factors show how much smaller the drift got when we halved the amplitude. Each dot is a simulation. Both axes use logarithmic scales.](visuals/wide/scaling.gif)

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

### 5. Do the laws of physics give time a direction?

Drop a pebble into a pond and ripples spread outward. Play the film backward and waves come in from all sides, meeting at precisely the same spot.

Even if I couldn’t see the pebble, I’d guess the film was running forward when the ripples spread out. What gave it away? Do converging waves violate a law of physics, or do I happen to know how the ripples got there?

When we measured wave speeds, we used the simulation’s clock. Here are three equally spaced snapshots of a wave, shuffled and stripped of timestamps. Which came second? Which came first?

![The dots show a single component of the wave. The highlighted dot marks its crest.](visuals/wide/snapshots.png)

My eye follows the crest. **The crest in A lies between the crests in B and C.** But the wave could be traveling either way. Both B → A → C and C → A → B put A in the middle.

#### Can we tell how much time has passed without a clock?

Watch a single point move and it’s hard to tell whether a large force acted on it or a long time passed. But a snapshot gives us many points. The forces vary from place to place. The time between photographs is the same for all of them.

We gave the program the form of the two terms in the force law and let it estimate their relative strength. It tried each frame in the middle, looking for a pair of time intervals that could account for the motion at all the neighboring sites at once. The two intervals could differ.

![A traveling wave illustrates how readings at three sites constrain the gaps between frames. Times are in relative units.](visuals/wide/duration.gif)

With closely spaced, noise-free observations, the program found the middle frame in all 480 trials. We then spaced the shots ten times farther apart. In the field with many oscillations superimposed, only 54 of 240 trials gave a unique correct answer.

Once we knew which frame came second, could we tell how far apart the shots were?

In a separate experiment we supplied the full force law and the order of the frames. Two observers at different sites estimated the intervals independently from their local readings. For a coherent wave, their estimates agreed to within one part per million.

I gave them the same pictures and quadrupled the force in the equation. **Both observers now said that half as much time had passed.**

![The lower wave reaches the third position in half the time.](visuals/wide/forceclock.gif)

At twice the speed, the velocity changes by twice as much in half the time. That gives us four times the acceleration.

The ratio of the two intervals stayed exactly the same. The pictures could tell us how many times longer one interval was than the other. To express either one in seconds, we needed a time standard.

#### What if we kept every frame?

Play a film backward and velocities reverse, but accelerations stay the same. Think of a ball thrown straight up. In one direction it rises and slows down. In the other it falls and speeds up. Either way, the acceleration points down.

In this simulated universe the field at any instant determines the forces at that instant. Reverse the film and each frame still has the same field, the same forces and the same accelerations. **Even with every frame in hand, we could play the film either way and satisfy the equation of motion throughout.**

#### Could we make the waves retrace their steps?

At the pond I can’t reverse every current at once. In the simulation I could multiply every oscillator’s momentum by −1.

We let the system evolve for 400 time units, reversed all the momenta and waited another 400. The oscillators returned almost exactly to their starting positions, moving in the opposite directions.

Then we made one extra change at the turnaround. We flipped an internal component of the motion in a way that left the kinetic energy at every site unchanged. This time the system missed its starting point by a wide margin.

**Knowing how much energy there is at every point on a pond wouldn’t tell me how to send a ripple back to the pebble.** I’d also need to know how all the currents fit together.

#### Can entropy tell us which way time runs?

In school I learned to associate the direction of time with increasing entropy. If the equations work equally well backward, how does entropy know which way to increase?

On a track of 128 sites, we divided the internal vibrations into three groups. Suppose I tell you only how much kinetic energy each group has. How many different microscopic motions would fit that description?

Put almost all the energy in one group and the other two have to be nearly still. Share it among the three and there are usually far more ways to arrange the motion.

We used this count to define an entropy for the division of kinetic energy among the three groups. It leaves out much of what we’d need to know about the thermodynamic entropy of the whole system.

We put almost all the kinetic energy into one group and called that instant zero. From this one state we calculated what would happen next and what would have happened before.

![We calculated the two sides independently. The curves show changes from the starting value over the first 60 time units in each direction.](visuals/wide/timearrow.gif)

**Moving away from zero in either direction, the entropy rose sharply.** When we chose the initial momenta in random directions instead, we saw almost no such change.

We also tried starting with the kinetic energy spread evenly along the track. Energy gathered in a few places even as the motion spread across more kinds of vibration.

![Read downward through time. The left panel tracks energy by location. The right tracks how motion is shared among internal patterns.](visuals/wide/entropy.png)

Back at the pond, a single pebble can start an expanding ripple. To get the waves to meet at one point I’d have to arrange the initial water level and currents with extraordinary care.

I could guess which way the film was running because I knew how ripples usually start. Look again at the two curves. **In both directions entropy rose as we moved away from the state we’d carefully prepared. The equations alone couldn’t tell us which way was the future.**

### 6. What keeps a particle stable?

After a clap of thunder, the sound spreads in all directions. Yet we’d just seen waves concentrate energy in a few places. If that energy stayed together, could we get something like a particle?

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

Suppose I set a mechanical watch and an atomic clock to the same time and take them on a spaceship. We accelerate, slow down and eventually come home. Will the clocks still agree?

One counts the swings of a balance wheel. The other uses the frequency of an atomic transition. Why should such different processes give me the same duration for the trip?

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

Our program saw three shuffled snapshots of three adjacent sites. It knew the sampling interval. It had to find the middle frame, recover the wiring and choose between two force laws.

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

When two theories fit the same observations, my first thought is to measure more precisely.

In the experiment with the two networks, no improvement in precision could have helped. Their frequency spectra were identical. What finally gave away the multiplication rule was watching how the individual oscillators moved at a single frequency.

The speed limit is another example. To calculate it for our tracks, I only needed to know how stiff the links were and what fraction of the links had each stiffness. Their order never entered the calculation.

**Even if I could measure the speed limit to a hundred decimal places, I couldn’t tell which of the three multiplication rules we’d used.**

The same thing that made the law useful across so many different tracks made it useless for recovering the wiring. The order of the links had dropped out.

**Perhaps part of discovering a physical law is learning which details we can ignore and which ones change the answer.**

That brings me back to the question I kept asking as I read the code. Which laws had we put in ourselves, and which had we discovered?

| Subject | What we specified | What we learned | What remains open |
|---|---|---|---|
| Arithmetic | A group rule for wiring and a symmetry assumption. | One vibration pattern revealed a rule the spectrum hid. | Why should the network have that symmetry? |
| Conservation | One weak, single-cycle wave on an odd ring. | The exponent of fractional charge drift was the ring size minus two. | Does drift accumulate over time? |
| Speed | Local interactions and link stiffnesses. | Different link orders gave the same speed limit. | What could make all modes equally fast in every direction? |
| Time | Most kinetic energy in one group of modes. | The entropy of the energy split rose in both time directions. | What could produce that initial state? |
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

My physics is roughly at the undergraduate level. A few years ago, if I’d wanted to understand these questions, I probably would have started with a stack of theoretical physics textbooks.

With GPT-6.3 Astra, I could change the underlying rules of a simulated universe and see which laws still held. When I wondered whether a particle could hold together in an extra spatial dimension, Astra and I could work through the equations, design an experiment and compare the results in three and four dimensions side by side.

There’s a lot of debate about whose jobs AI will replace. I’m more interested in two other questions. **What can I do with AI that I couldn’t do on my own? What can I now understand that was beyond me before?**

As I write this, I keep thinking about the experiment in Section 11. Given snapshots of a wave taken too far apart, the observer picked the wrong force law. With more frequent snapshots of the same wave, it chose correctly.

I’d been asking how much an observer’s abilities shape what it can discover. It took me a while to realize that I was an observer, too. **Over those few days, Astra had expanded the range of questions I could explore for myself.**

If the universe is a computation, then the evolution of human beings who can study its laws is part of that computation. So is our invention of an artificial intelligence that can study those laws with us.

**What’s the simplest set of rules that could give rise to an intelligence capable of discovering those very rules?**

**How much of the universe could such an intelligence eventually understand?**

https://github.com/bojieli/arithmetic-emergence
