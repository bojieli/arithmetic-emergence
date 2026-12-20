# Is the Universe a Computation? I Simulated Several Universes with GPT-6.3 Astra and 32 GPUs

If the universe is a computation, could we discover its rules by doing physics?

Last Sunday, GPT-6.3 Astra and I were talking about [Levent Alpöge’s proof of the Riemann hypothesis with Claude](https://alpo.ge/remark.pdf). The conversation turned to the relationship between addition and multiplication.

Astra brought up the numbers eight and nine. Think of eight as two cubed. To multiply it by four, or two squared, just add the exponents. Three plus two gives us five, so the product is two to the fifth power.

But what happens when we add one to eight? Nine is three squared. Even the prime has changed.

In this representation, multiplication is easy and adding one is awkward. What if we started with just the operation of adding one?

I asked Astra to simulate a physical system that follows the same rule each time it moves to the next state. Label the starting state 0. Take one step and label that state 1. Take another step and label it 2. Could we get addition and multiplication out of those transitions alone?

Later we turned the question around. We used a multiplication rule to build a simulated universe. Now imagine living inside it, able to do experiments but unable to read the source code. **Could we recover the multiplication rule we’d started with?**

Over the next few days, Astra and I ran more than 10,000 simulations across several model universes, using up to 32 GPUs at once.

I came away from those few days feeling I understood physics a lot better.

In school, I learned many of the laws of physics by heart. I rarely stopped to wonder why they held.

This time I could change the ground rules of a universe myself and see which laws still held and which ones changed.

What surprised me was how much familiar physics I could derive from a few simple rules, even in a tiny universe where space consisted of discrete points on a grid.

**Main findings**

| Research question | Main finding |
|---|---|
| How can simple arithmetic give us a physical world? | Repeated addition gives a product modulo five. We used that arithmetic to decide which oscillators interact. |
| Can physical measurements reveal the rules of arithmetic? | Given certain symmetries, comparing vibrations at one frequency revealed the multiplication rule. |
| Do emerging physical laws follow scaling laws? | For weak waves, charge drift followed a power law. Its exponent depended on the ring size and the modes we excited. |
| Why is there a speed limit for signals? | Energy had to pass between neighbors. Long waves approached the upper bound on energy transport. |
| Do the laws of physics give time a direction? | The wave equation let us measure elapsed time. It allowed the same motion in reverse. |
| What keeps a particle stable? | Some cores had too little energy to disperse into free waves while conserving charge. That rules out one decay route. |
| Why should different clocks agree? | A symmetry built into the model made the same disturbance shift different clock rates by the same fraction. |
| Why does matter attract matter? | Each core changed the surrounding field in a way that drew the other toward it. The attraction was nearly inverse square. |
| Why do we live in three spatial dimensions? | A bit could survive in two dimensions as well as three. This simple memory requirement did not single out three. |
| What kind of world lets an observer do experiments? | Observers could distinguish signals and infer forces even in worlds where wave speeds differed by more than 10%. |
| Can we infer the rules of a universe from its physical laws? | Three multiplication rules gave exactly the same limiting speed. Averaging erased the differences between them. |

## Part I — Discovering mathematics through physics

### 1. How can simple arithmetic give us a physical world?

Suppose every step takes us to a state we’ve never visited. To add two to three, start at the third state after zero and take two more steps. To multiply three by two, take three steps twice from zero.

What if we come back to a state we’ve seen before?

In one of our earliest experiments, we simulated three dials with two, three and four positions. All three hands started at zero. Each step moved every hand forward one position, wrapping around to zero after a full turn.

After seven steps the dials read 1, 1, 3. After nineteen steps they read 1, 1, 3 again. Every twelve steps all three hands returned to their previous positions.

I knew how many steps had passed because I could check the program’s step counter. **If all I could see were the dials, how would I tell step seven from step nineteen?**

To keep an exact count, I’d need somewhere to record the number of full turns. For now, I settled for a smaller problem. A five-position dial shows the remainder when you divide the step count by five. Could we use such dials to multiply two numbers and read off the remainder after division by five?

Inspired by [Stephen Wolfram’s work](https://wolframphysics.org/technical-introduction/potential-relation-to-physics/basic-concepts/index.html), we picked two simple rules.

Imagine a piece of graph paper and a counter. Your horizontal position is x, your vertical position is y and the number on the counter is z. All three count from zero to four, then wrap around to zero.

You can make two moves.

- **X moves you one step to the right.** It increases x by one.
- **Y moves you one step up.** It increases y by one and adds your current x to the counter.

Start at the origin with the counter at zero. Does it matter whether you go right or up first?

![Both routes end at (1, 1). The counter reads one on the first route and zero on the second.](visuals/wide/order.gif)

Now go right three steps and up two. The counter adds three twice. Six wraps around to one.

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

Change the shape of a bell and you usually change its pitch. Would changing the wiring change the frequencies?

Astra and I built a second network where the order of the moves made no difference. It had exactly the same set of frequencies as the first. Different networks can have [identical frequency spectra](https://doi.org/10.1016/S0024-3795%2803%2900483-X).

We then measured how two waves interacted. That ruled out every candidate on our list in which the order of the moves didn’t matter.

A third network had a carry rule. It took 25 X moves to return to the start instead of five. Even the interactions matched when both waves used the lowest nonzero frequency.

A higher frequency settled it. Then we found a way to stay at the original frequency and change what we measured.

At each detector we isolated the lowest nonzero frequency. We set the tapped oscillator’s amplitude to one, expressed all the others relative to it and gave opposite phases a minus sign. Then we sorted the 125 numbers.

![Each step represents detectors with equal readings. The comparison here is with a third system, where X takes 25 steps to return home.](visuals/wide/detector.png)

Counting the steps distinguishes these two examples. The full list does something stronger. For 125 sites we proved that only one group can produce it under our assumptions. You can rename the moves, but the way they combine is fixed.

We assumed symmetric couplings, one real value per site and exactly one symmetry in the group taking any given site to any other. We also knew how many modes shared each frequency.

The spectrum told us which notes the instrument could play. To learn how it was put together, we had to pick one note and listen to how each part vibrated.

#### What if some detectors break?

A move and its inverse give the same reading. Set the source aside and the readings come in pairs. Whenever a number appears an odd number of times, put one more copy back.

With five broken detectors, that leaves at most two missing pairs. The equations give us the sum of all readings and the sum of their squares. Subtract the known contributions and divide both totals by two. Now we have the sum and the sum of squares of the two missing values.

![A worked example with small numbers. Two numbers add up to 10 and their squares add up to 52. Only 4 and 6 fit both clues.](visuals/wide/recover.gif)

That’s how we could recover **any five missing entries** with exact readings and a known source.

In a related system with 625 sites we needed two frequency bands. We could scramble the labels separately for each band. With noisy readings, some of the candidate systems became hard to distinguish.

I was used to doing multiplication to predict how a wave would move. Here I could **watch a wave move and recover the rule for multiplication.**

### 3. Do emerging physical laws follow scaling laws?

In school, I memorized the laws of conservation of energy, momentum and angular momentum. Now I wanted to know what would happen if I changed the rules of a universe just a little. Would the same quantities still be conserved?

General relativity and many field theories treat space as continuous. I usually simulate fields on a grid. If a quantity is only approximately conserved in a simulation, is the grid too coarse or is the discrepancy part of the model?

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

We switched to uniform links and five oscillators per ring. On a fixed grid we excited one weak mode, a single cycle around the ring, and watched for 100 time units.

Halving the amplitude cut the drift eightfold. Why eight?

Astra worked out how the factor should depend on the number of oscillators. For rings of seven, nine and eleven, we recorded the predictions before running the simulations.

![The factors show how much smaller the drift got when we halved the amplitude. Each dot is a simulation. Both axes use logarithmic scales.](visuals/wide/scaling.gif)

On the log-log plot, the points fall almost exactly on straight lines. **Two more oscillators added about two to the slope.**

#### Why should the number of oscillators affect the drift?

Interactions generate new patterns of oscillation. Imagine a wave that makes five complete turns as you go around our five-position circle. By the time you reach the next detector, the wave has come all the way back to the same part of its cycle.

![The five gold samples all have the same height. At those positions a five-cycle wave looks exactly like a constant. The hollow dot repeats the first detector.](visuals/wide/sampling.png)

Start with a weak wave of amplitude A that makes one cycle around a ring of N oscillators. Generating a pattern with N cycles through the wave’s own interactions takes at least N factors of A. On the odd rings we studied, the first term that can change the charge appears at precisely that order.

The initial charge is proportional to A squared. When we divide by it to get the fractional drift, we subtract two from the exponent. Over a fixed observation time, **the fractional drift scales as A to the power N − 2.**

Launching two patterns together changes the calculation. If the second pattern already makes several turns around the ring, fewer factors are needed.

On a 15-site ring, adding a five-cycle wave meant that halving both amplitudes merely halved the drift. With a six-cycle wave, it cut the drift to a quarter.

On the very same track, with the very same meter, a different choice of wave made the violation much easier to see.

On the uniform track, we could use the same meter to see a violation of conservation simply by sending a stronger wave.

That scaling law gave an observer a way to count oscillators they couldn’t see. **Excite the simplest rotating mode alone, measure the slope and add two.**

## Part II — How much familiar physics can emerge?

Changing the number of oscillators changed the law we measured. If we went further and replaced the arithmetic itself, which laws would survive?

### 4. Why is there a speed limit for signals?

If I send a signal down a track, how soon can someone at the far end receive it? Could I get it there sooner with a shorter pulse or a different mode of vibration?

Identical links would give every wave the same speed scale from the start. We chose five stiffnesses. A track made of the stiffest links was over three times as fast as one made of the softest.

We shuffled equal numbers of each kind into a table. A walk through the table using X and Y assigned different sequences of links to different signals. We started one pulse on the fastest link and another on the slowest.

![The top pair shows what happens on uniform tracks. Watch the bottom pair race through two different sequences of links.](visuals/wide/race.gif)

The pulses nearly tied. Why did they travel at the same speed? And could another signal travel faster?

Pull on a chain of springs. Each carries the same force, so the softer springs stretch farther. Add up the extensions to get the total.

![Rearrange the springs and pull just as hard. Each spring stretches by the same amount as before, so the effective stiffness stays the same.](visuals/wide/springs.gif)

Over a long distance, each pulse encounters the five kinds of links in nearly equal proportions. The links come in different orders, yet both tracks have the same effective stiffness and hence the same long-wave speed.

#### Could a shorter wave outrun them?

Energy must pass from neighbor to neighbor. For this arrangement of links we bounded the speed of energy transport by comparing the energy carried at each frequency with the amount that can pass a point per unit time.

![The dashed line starts at the front of the pulse and travels slightly faster than a long wave. The orange tail beyond it is exaggerated to illustrate the trend.](visuals/wide/wavefront.gif)

For the launches we studied, the energy beyond that line tends to zero as the grid gets finer. Broad pulses can approach the long-wave speed arbitrarily closely.

**The bound on energy transport and the speed we could approach with a real pulse gave us the same number.**

We replaced our arithmetic with two other systems where the order of moves made no difference. Both gave the same limit. **Measuring that speed alone would never reveal the hidden multiplication rule.**

#### Does speed depend on direction?

In two dimensions we assigned independent patterns to neighboring lines. Long waves traveled equally fast in every direction we tested. We then gave the two directions a shared diagonal pattern.

![Both fronts expand for the same length of time. Only the arrangement of the links changes.](visuals/wide/fronts.gif)

The wavefront stretched along one axis. We could now distinguish directions by timing the wave.

#### Can different modes converge on a common speed?

On an unstretched track, we let the 125 links between adjacent sites exchange energy reversibly. Their stiffnesses varied around a fixed mean. We compared how long waves shifted the frequencies of all 125 modes.

![The dots show the largest disagreement among the 125 responses as we speed up the exchange. Both axes use logarithmic scales.](visuals/wide/exchange.png)

Each doubling of the exchange rate roughly quartered the disagreement.

Local energy transport limits the speed of a signal. In our original race, the two tracks also had the same effective stiffness. That’s why they shared **the same limit**.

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

So why did I pick the ripples spreading outward?

A single pebble will set off an expanding ring of ripples. For waves to converge on one spot, they’d have to start out in just the right places, moving in just the right directions.

**I guessed the film was running backward because I knew how ripples usually start.**

### 6. What keeps a particle stable?

Waves tend to spread out. If a particle is made of waves, what keeps it together? And how could we tell whether it was stable or just very slow to decay?

Physicists have studied long-lived concentrations of oscillating fields called oscillons. [Fodor and colleagues](https://arxiv.org/abs/0906.4160), for example, calculated how slowly they can radiate energy. I wanted to see what our arithmetic connections would allow.

We started with a smooth cloud of waves and set the internal values rotating. We left the final shape for the equations to work out. Then we repeated the launch with the interactions that could hold the cloud together switched off.

![The same initial cloud evolves two ways. The circles mark a radius of 50. The bright specks visualize energy density in a slice through each cloud.](visuals/wide/formation.gif)

Some energy escaped. The rest gathered into a small oscillating core.

We launched three wave packets with the same energy. One began at rest, one rotated in a random internal direction, and one used the pattern we expected to last longest.

By the time the first cloud had lost nearly half its early core energy, the third looked almost unchanged. We extended the run from ten million to a hundred million time units.

![The orange dots mark 10 million and 100 million time units. Energy is measured against the core after it formed.](visuals/wide/survival.gif)

The sharp drop came long after we’d planned to stop. Its timing shifted with the time step.

For this long run we imposed spherical symmetry. The graph starts at 100% when the core forms. At ten million time units it still held over 99% of that energy, about four fifths of what we’d launched.

#### Could a conservation law keep the wave from dispersing completely?

A tenfold extension let us catch a decay. If we’d seen none, how could we have told whether decay was possible?

We changed the interactions to give internal rotations continuous symmetry. The charge that drifted in Section 3 was now exactly conserved.

Suppose the entire core dispersed into weak, freely traveling waves. Together those waves would have to carry away all its charge. The equations put a lower bound on the energy that free waves need to carry a given charge.

![Both rotating cores lie below the minimum energy that free waves need to carry the same charge.](visuals/wide/threshold.png)

**Even if we spent their entire energy budget on free waves, the waves couldn’t carry away all the charge.** The cores could still split or radiate some energy.

#### What happens to entropy as the core forms?

Our wave movie made sense in either direction. If we look for an arrow of time in rising entropy, what happens as energy gathers into a core?

We tracked where the energy went and how the kinetic energy was shared among modes.

![Read downward through time. The left panel tracks energy by location. The right tracks how motion is shared among internal patterns.](visuals/wide/entropy.png)

Energy concentrated in space while kinetic energy spread from one mode to three. More microscopic arrangements of momenta could produce those totals. **By this count, entropy rose as the core contracted.**

Watching a core survive tells me how long it has lasted. To explain its stability I have to work out how it could come apart, and which of those possibilities the conservation laws forbid.

### 7. Why should different clocks agree?

A mechanical watch counts swings of a balance wheel. An atomic clock uses an atomic transition. Why should taking them on the same trip affect such different mechanisms in exactly the same proportion?

We used two oscillations in a single core as our clocks. That way, both clocks took exactly the same path.

Relativity tells me how much time an ideal clock should record along a path. The [clock hypothesis](https://iopscience.iop.org/article/10.1088/1742-6596/2482/1/012009) says the path suffices even during acceleration. How could the moving parts inside a clock know about that path?

#### How much should a moving clock slow down?

I started with a wave at rest. We used relativity to set the positions and timing of a moving copy.

![In the same laboratory interval the resting wave completes three cycles and the moving wave about two. We supplied the transformation at launch.](visuals/wide/dilation.gif)

The moving clock slowed by the expected amount. Since we had used relativity to prepare it, this left open how a clock would behave if it accelerated from rest.

#### Does it matter how the clock accelerates?

We calibrated two rhythms at rest and varied the interaction across space to push the clock. The equations determined its speed.

![The two curves show the small errors relative to the elapsed time predicted from the path. The vertical unit is one thousandth of a time unit.](visuals/wide/driven.png)

Relativity predicted **77.924** time units. The rhythms recorded **77.920** and **77.919**.

We changed which internal connections felt the push. The final speed barely changed, but the worst disagreement between the rhythms grew nearly a hundredfold. The readings depended on how the clock had accelerated.

![We measured how much energy stayed near the center of a bound clock and a freely spreading wave.](visuals/wide/retention.png)

In three dimensions a pulse passed through a clock. The core held together, but one reading gained time. A second pulse should have canceled the shift in the ideal calculation. Long afterward, the reading was still ahead.

Could we predict how far the clock would drift before sending the pulse?

Astra made three forecasts with a simplified model. We’d set a 20% error limit. When we checked against the full simulation, the relative error exceeded 80% in all three cases.

Astra tried two runs of the full model with a weak pulse, flipping the waveform upside down for the second run. Half the difference between the two timing errors isolated the part of the drift that reversed sign. That still left large errors for individual pulses.

What if we averaged the two errors? That gave us precisely the part we’d canceled by subtracting. For three new waveforms we used both contributions, saved the forecasts, then ran the simulations with pulses **20 times stronger**.

![The turquoise curves predict the first rhythm’s timing error after two different disturbances. The gold dots show measurements. The full comparison used readings every half unit.](visuals/wide/drift.png)

All six forecasts passed, with relative errors of about 1% to 17% on the finer grid. Yet none of the three waveforms passed our original test for accurate timekeeping. **We could predict how far the clocks would drift. They still drifted.**

#### Does a common speed limit guarantee that clocks agree?

Suppose a clock ticking twice a second gains two ticks. Another ticking ten times a second gains ten. **Both have gained one second.**

Could a pulse change the rates of different clocks by the same fraction? We used two clocks with two rhythms each. In one model we multiplied stiffness and inertia by the same factor. In the other we changed only inertia.

Scaling stiffness and inertia together preserves the local wave speed. In this spherical model the equations also admit a single change of time coordinate that describes the pulse’s effect on all four rhythms.

We compared the shifts in all four rates, taking the worst disagreement over intervals of at least 32 time units. Both models missed the target. We halved the grid spacing and kept the time step fixed.

![Each world gets the same finer grid. The numbers show the largest difference in rate changes between any two rhythms.](visuals/wide/symmetry.png)

The clocks met our tolerance in the symmetric model. In the other model the disagreement barely changed. The longer GPU runs confirmed the shorter calculation.

In a separate, shorter test we turned the inertia coupling down by a tenth. Could we predict the effect of turning it up by the same amount just by reversing the extra drift?

![One clock pair from the shorter experiment. The line is the prediction from the opposite change in coupling. The dots are the new measurements at the outer sensor.](visuals/wide/reversal.png)

Across all six pairs together the prediction missed by less than 0.6% on both grids. Reversing the change in coupling reversed the extra timing error while leaving its size almost unchanged.

One clock tells me how many times it oscillated. **When a different mechanism measures the same elapsed time along the same path, I have a reason to associate that time with the path itself.**

### 8. Why does matter attract matter?

Imagine a universe with just two bodies, initially at rest relative to each other. What makes them start moving closer together?

Could the field that changed the rate of a clock also pull two bodies together? We added no separate force of gravity.

We placed two wave concentrations side by side and let go.

![The drawing magnifies the motion. The graph tracks the distance between the two centers.](visuals/wide/gravity.gif)

They moved toward each other. Why attraction rather than repulsion?

Square the readings at each site, add them and take the square root. That gives the field magnitude. Approaching the core from far away, the magnitude falls.

In a static field, the equation of motion tells us that a slow-moving probe accelerates toward smaller field magnitudes. Here that means toward the core.

Far away, the departure from the background value falls approximately as the inverse of the distance. Acceleration depends on how rapidly that field changes with position. Doubling the distance should therefore cut the acceleration to about a quarter. We tested that prediction at seven initial separations.

![The dots show the runs. The dashed line uses an independently calculated strength for inverse-square attraction.](visuals/wide/inverse.png)

Newton’s inverse-square law gives an exponent of two. We measured **2.016**. The fit covered a short range and assumed rotational symmetry around the line joining the bodies. The estimate also shifted with the measurement interval.

For a periodic body with a static exterior field, its average strength as a source equals its total rest energy in our units, including binding energy and the exterior field’s energy.

#### Would the field that attracts matter also bend light?

In the smooth scalar model the field magnitude sets the scale of both rulers and clocks. [Girelli, Liberati and Sindoni](https://arxiv.org/abs/0806.4239) derived a related geometry.

In the aligned exterior field the length and time factors cancel. The neutral signal obeys the free wave equation. **Zero deflection follows from the equations.** No finer simulation could bend that ray.

If I could only follow the two bodies, I might have been quite pleased with 2.016. To distinguish this theory from general relativity, I’d learn more by watching a single beam of light pass one of them.

## Part III — What can observers learn from inside a simulated universe?

I had supplied the detectors, the clocks and the computer that stored the readings. Observers living inside a simulated universe would have to make their instruments out of whatever their world provided.

### 9. Why do we live in three spatial dimensions?

In my simulations, switching from three spatial dimensions to two or four took a change of one parameter. What sets the number of dimensions in our universe?

In the gravity model, two terms scale together in three dimensions if the interaction is quartic. A sixth-power interaction picks out two dimensions. Why choose the fourth power?

I thought back to those three dials. Steps seven and nineteen looked identical. It had been easy to say I’d keep a separate record of the full turns. If I lived inside this universe, what could I make that record out of?

Could three dimensions be the only setting in which matter can hold on to information?

We stored a bit by setting a wave rotating one way or the other. A nearby detector had to read both directions reliably, even long after launch.

For each direction we required at least 96 correct readings out of 101 late observations and no reversals. Faint signals counted as blanks.

In one dimension we could read the bit with a boundary 800 or 1,600 units away. At 3,200 we couldn’t.

How far away would the boundary have to be before we could rule out its influence? We moved it to 44,000 units from the center and removed the absorbing layer.

![Time runs upward. The distance scales differ. At the continuum wave speed, a signal from the boundary on the right cannot reach the detector before the experiment ends.](visuals/wide/horizon.gif)

Every late reading came back blank. The nearby boundary had helped keep the bit readable.

Four dimensions gave us a different surprise. A wave that passed on a coarse grid failed on a finer one. Then we adjusted the starting width so the energy distribution had the same characteristic radius across dimensions. Four dimensions passed again.

![In these refined tests, two and three dimensions supported both preparations. Four supported one. Five supported neither. A pass requires both rotation directions to remain readable.](visuals/wide/memory.png)

Then we took away the minimum signal strength. The detector could now read the direction of rotation however faint the signal became. Even a freely spreading wave passed in all five dimensions.

**How long a memory lasts depends on both the medium and the reader.**

### 10. What kind of world lets an observer do experiments?

Suppose you can keep a record of each experiment. How do you get from those records to a law of physics? In our wave experiments, that meant telling signals apart, working out the order of events and testing competing explanations for the motion.

I asked Astra about the [anthropic principle](https://plato.stanford.edu/archives/sum2024/entries/fine-tuning/). Could some laws look universal because only worlds with those laws can support observers?

Astra pointed out a trap. Require observers to build a relativistic clock and of course every world we select will have one.

It suggested leaving wave speed out of the test. Select worlds where observers can distinguish signals and infer forces. Only then compare the wave speeds.

#### How often does an observer need to look?

Our observer was a program. From three shuffled snapshots of three neighboring sites it had to find the middle frame, recover the wiring and choose between two force laws.

We used 256 launches for training and 64 for testing. The scrambled labels stayed fixed and the sampling interval was known.

With consecutive frames the program passed on all 32 tracks with varying stiffness. With the frames four steps apart, it still found the middle one every time.

![The shaded window stays fixed. The lines show which sites could influence its center between observations. Passing requires all three tasks.](visuals/wide/window.gif)

None of the 32 passed the wiring test or picked the right force law. Yet all 16 controls, where each channel’s links stayed constant along the track, still passed the whole test.

Our method assumed the local readings were enough to explain changes at the center. Over four steps, disturbances from outside the window could reach it. The result tells us where this method fails. An observer with a wider window might do better.

#### Do these experiments require a common wave speed?

We restored frequent observations and added a second task. Could a detector tell whether two pulses had opposite signs? At our starting noise level none of the 32 reached the accuracy target. Then we halved the noise.

![Each point is a track. The farther right it sits, the more its wave speeds differ. Compare which tracks pass as the noise falls.](visuals/wide/observer.png)

Thirteen passed both tests. Some had nearly equal speeds. Others had gaps above 10%. Whether selecting these tracks raised or lowered the average speed gap depended on which families of tracks we included.

An observer could do both tasks without a common wave speed. Whether the successful worlds tended to have more similar speeds was a different question.

I’d spent a lot of time thinking about how to select observers. I’d hardly noticed that I’d already made a selection when I chose which universes to simulate.

### 11. Can we infer the rules of a universe from its physical laws?

When two theories fit the same observations, my first thought is to measure more precisely.

Our two wave experiments convinced me that choosing what to measure can matter more than gaining a few decimal places.

In the first experiment, two networks had identical spectra. We picked one frequency and measured which oscillators moved together, which moved in opposition and by how much. Even after we scrambled the detector labels, we could recover the multiplication rule.

Later, we measured the limiting wave speed. Three multiplication rules arranged the links in different orders, yet all three gave exactly the same limit. **Even the hundredth decimal place couldn’t tell the rules apart.**

I used to wonder how we discovered such precise laws of physics when we still knew so little about the microscopic structure of matter.

Take our tracks. To calculate the speed limit, we needed to know the stiffness of each type of link and how often it occurred. We never needed to know which individual links were stiff and which were soft. No wonder we couldn’t work out their order from the speed limit.

**Perhaps we can discover simple laws so early because so many microscopic details make no difference at the scales we can measure.**

| Subject | What we learned | What remains open |
|---|---|---|
| Arithmetic | A vibration pattern revealed how operations combine. | Why should the assumed symmetry hold? |
| Conservation | Discrete symmetry set the scaling exponent for a single weak mode. | Does drift accumulate over long times? |
| Speed | Long waves approached the bound on energy transport. | Why would all matter share one limit in every direction? |
| Time | The wave measured duration but gave no direction. | What else could we measure to tell which frame came first? |
| Matter | In the modified model, some cores could not disperse into free waves. | Can they resist distortion and splitting? |
| Clocks | A shared symmetry let different clocks measure the same time. | Could simpler interactions generate that symmetry? |
| Gravity | A field gradient explained attraction. The neutral ray went straight. | What interaction could explain both attraction and bending? |
| Dimensions | A readable bit did not require exactly three dimensions. | What else might constrain the number of dimensions? |
| Observers | The sampling interval and field of view shaped what we could infer. | Which limits could better instruments or methods overcome? |

I keep coming back to those 125 detectors. We used a multiplication rule to decide how the oscillators would interact. Then we recovered that rule from the detector readings.

But we supplied the detectors. We chose which oscillations would keep time. We even wrote the observer into the program, right down to the procedure for inferring the multiplication rule.

We’d seen how an observer could discover multiplication. Where would the observer come from?

In our own universe, the materials we use to build detectors, the atoms in atomic clocks, the brains of physicists and the 32 GPUs Astra used to run these simulations all obey the very laws we’re trying to discover.

If the universe is a computation, then every experiment we do, every equation we derive and every law we discover is part of that computation.

**What’s the simplest set of rules that could give rise to an intelligence capable of discovering those very rules?**

https://github.com/bojieli/arithmetic-emergence
