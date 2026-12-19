---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
---

Take three steps east, two north, three west and two south. Have you returned to the start?

Your position on a map says yes. A device that records the signed area enclosed by your path says you have changed its reading by six. Now suppose that reading helps determine where a signal goes next. Should we count it as part of space?

That choice has quantitative consequences. In the model we tested, **the same rule that gives $3\times2=6$ determines how fast the number of reachable locations grows and how a wave changes phase.** We can calculate both effects and check them by simulation. We can also ask where the resemblance to physics ends.

**TL;DR** We recovered a continuous geometry and a finite speed of influence from discrete rules. The geometry has three coordinates, yet its volume grows like the fourth power of distance. A wave on it exhibits the phase pattern of a uniform magnetic field. It lacks the two independent polarizations of ordinary light. Raising the wave energy has zero effect on the travel of a second signal. The tests explain how some physical features can arise in a computation. They give no evidence that our universe runs this computation.

## What would count as emergence?

A [preprint about light in a closed universe](https://zenodo.org/records/24616012) motivated this investigation. It considers electromagnetic waves in a space where a path can close without a mirror. In that calculation the geometry already determines what a straight path is and how the electromagnetic field evolves. A returning signal can reveal that geometry. To show that light produces the geometry, we would also need to explain how the field determines those rules.

We tried the reverse construction. Start with reversible operations. Ask whether their relations give a continuous space, why it would have three dimensions, how fast disturbances travel, whether the disturbances obey Maxwell’s equations and whether their energy changes the geometry.

These five tests concern a deliberately simple mathematical system. We use different operations from the preprint and supply a wave equation ourselves. Each step below identifies what that choice already assumes.

\newpage

# How multiplication changes distance

Call the two operations $X$ and $Y$. Each has an inverse. Perform $X$, then $Y$, then undo $X$, then undo $Y$. Call the result $Z$. Impose just one kind of restriction on this sequence. It must have the same effect whether performed before or after either operation. Allow every distinct power of $Z$.

We treat two histories as the same location if these rules turn one into the other. This is the main physical hypothesis. A computer can easily store many different values at one point in space. Here we are testing the consequences of treating distinguishable transformation histories, after applying the equivalences, as places.

Every location has a unique description by three signed integers. Starting at zero, use the following updates.

$$
X:(x,y,z)\mapsto(x+1,y,z),\qquad
Y:(x,y,z)\mapsto(x,y+1,z+x).
$$

Why the extra $x$? Interchanging $X$ and $Y$ changes the result by one $Z$. Moving a new $Y$ past $x$ copies of $X$ therefore contributes $x$ to the last count. This system is called the integer Heisenberg group.

![](loop.pdf)

The two northward steps each add three. On the way south, $x$ is zero. The final state is $(0,0,6)$. For any integers $a,b$ we get

$$
X^aY^bX^{-a}Y^{-b}=Z^{ab},\qquad Z^aZ^b=Z^{a+b}.
$$

This distinction matters for arithmetic. We compose shifts to add their exponents. We multiply by putting the inputs on two different operations and comparing their order. The answer comes out on a third operation. We cannot feed that answer directly into another multiplication by the same procedure. There is a reason to care about that limitation, which we will return to at the end.

\newpage

# How many dimensions would an observer measure?

Give each move unit cost. Count the locations reachable within $r$ moves, then double the budget. On a large flat plane the count increases by about four. In ordinary three-dimensional space it increases by about eight. What happens here?

From two moves to four, the count goes from 17 to 135. The ratio is 7.94. **Stopping here would give almost exactly the answer we hoped to find.**

![](dimension.pdf)

By radius 256 we counted 1,846,075,905 locations. Doubling the radius from 128 now multiplies the count by about sixteen. The reason is multiplication. Each of the first two readings can vary over a range proportional to $r$. A rectangle of perimeter $r$ can change the third reading by an amount proportional to $r^2$. Combining two rectangles fills in the intermediate values. The three ranges together give growth proportional to $r^4$.

The distinction survives when individual steps become invisible. Shrink horizontal steps by $h$ and area increments by $h^2$. Shortest paths converge in distance to a continuous geometry in which changes obey $dz=x\,dy$. It takes three real coordinates to specify a point. Its volume dimension is four.

Two controls help explain why this matters. If the area reading wraps around after 64 values, the large-scale dimension falls to two. Alternatively, give a device a rotating selector and a separate count at each setting. With three settings it produces dimension three. With five it produces five. The number of commands alone selects neither result.

A simulated random walk gave a dimension of 4.030 from return probabilities at steps 128 and 256. The ordinary cubic control gave 3.005. Diffusion and wave echoes here depend on the same operator, so their agreement is a consistency check.

\newpage

# What can be recovered without clocks or addresses?

We created a record of update events, removed every time and location label, and preserved only directed links specifying which events had to precede others. Could an observer recover enough information to predict the arrival of a new signal?

In this experiment, yes. Repeatedly removing events with no remaining predecessors recovered successive layers. To track a site across two layers, we counted the four-edge loops through each link, ignoring direction for that count. A link continuing the same site participated in four loops. A link to a neighbor participated in one.

Across three finite systems this recovered all 2,394 spatial links from 11,970 events. In a control where every site connected to every site in the next layer, all matches tied. The method could no longer identify a persistent location.

We then sent pulses. At each site $i$ the next wave amplitude is the current amplitude plus the average over four neighbors, minus the previous amplitude.

$$
u_{t+1}(i)=u_t(i)+\tfrac14\sum_{j\sim i}u_t(j)-u_{t-1}(i).
$$

With perfect sensitivity, the first signal arrived at the predicted shortest-path distance for **all 664,715 ordered pairs**. The reason is exact. Each shortest path of length $d$ contributes $4^{-d}$ at the first possible tick. All contributions have the same sign.

### Two qualifications change the physical interpretation

**Order gives a sequence.** We supplied an oriented, regularly layered dependency graph. Ninety legal reorderings of its operations agreed. Reversing a dependent pair changed the result in all 90 trials. This tells us which sequencing constraints suffice. It gives no duration in seconds and no explanation of why the links have a direction.

**Sensitivity changes measured distance.** Set a detector to register amplitudes of at least $1/256$ of the emitted pulse. Four steps along $X$ took four ticks to detect. Eight steps took seventeen. With a fresh transmitter halfway, the two legs took only eight ticks in total. Direct threshold times violate the triangle inequality.

For smooth waves the continuum equation has speed $1/2$ in horizontal path length measured with the Euclidean norm. At any point only two independent directions appear in its highest spatial derivatives. Reaching the third coordinate requires a sequence of moves. This gives a finite cone of influence with a different shape from the light cone of ordinary three-dimensional space.

\newpage

# A magnetic phase from integer multiplication

A wave repeats after one cycle. If a change of seven units in the area reading gives one complete cycle, advancing that reading by one unit advances the phase by $2\pi/7$. Our three-by-two rectangle advances it by six such units.

To perform this test we made each coordinate periodic and ran a **real scalar wave** on the full system. At each planar location we separated the wave into repeating patterns along the third coordinate. This is the same Fourier analysis used to separate frequencies in a recording. A pattern with $k$ cycles in $q$ positions acquires the following factor on an oriented rectangle.

$$
\text{loop factor}=\exp(2\pi i\, k\,ab/q).
$$

For example, with $q=7$ and $k=1$, a $3$ by $2$ loop and a $6$ by $1$ loop give identical phases. Reversing either loop conjugates the phase. At $k=0$ the effect disappears.

The product $ab$ is the same integer as before. Now it determines a phase that affects interference. In the reduced two-dimensional equation the phase per unit area is constant, exactly the mathematical form of a uniform magnetic field acting on a lattice wave.

We used the unit square to predict larger loops. Across 7,584 checks the largest complex discrepancy was below $4\times10^{-14}$. We also predicted 24 ticks of wave evolution. Keeping the phases gave relative error below $5\times10^{-15}$. Removing them gave error above 1.42 in every nonzero sector. Both predictions used the same starting wave.

### Is this light?

The loop phase is fixed once the repeating pattern is selected. In a vacuum electromagnetic wave the field itself must propagate. For a given direction of travel one can independently prepare two transverse polarizations, each with the same low-frequency speed.

Our scalar model has one independent oscillation per ordinary plane-wave mode. We also tested two extensions with variables on links and an explicit rule for measuring circulation. At a small sampled wave number, the cubic Maxwell control produced two frequencies of 0.00343. The larger extension produced 0.0000235 and 0.500024. One falls quadratically with wave number and the other stays above zero.

The phase effect survives this failure. It demonstrates precisely how an arithmetic relation can appear in wave dynamics, while leaving the origin of electromagnetic radiation unexplained.

\newpage

# What keeps energy together?

Energy has two roles in the proposed theory. It should generate evolution, and a localized concentration of it might behave like a particle. The two claims require different experiments.

We found a quantity built from displacements and velocities at nearby sites that stays exactly constant. We checked it for 96 steps with rational arithmetic. To generate continuous motion between recorded frames, we also had to choose a clock and a convention relating velocity to momentum.

With those choices, an oscillation advancing by angle $\theta$ per tick needs its conserved quadratic energy weighted by $\theta/\sin\theta$ to generate that angle on the simplest continuous branch. Slow oscillations barely change. At a quarter turn per tick the factor is $\pi/2$. Other choices add whole rotations between observations. The recorded frames cannot distinguish them.

### Can a pulse remain localized?

We started a pulse at one site. At each tick we searched for the most concentrated region anywhere, allowing the center to move. We measured the fraction of squared displacement in a site and its four neighbors over two consecutive frames. This avoids mistaking a zero crossing for disappearance.

![](packet.pdf)

Over ticks 33 through 48 the best region held 1.51% on average. When we added a restoring force at the starting site, it held 93.30%. A small disturbance at a neighbor left the comparison at 1.485% versus 89.44%.

The mathematical analysis also excludes a permanently bound free mode and a packet repeating its shape under a fixed translation on the infinite graph. A marked site can bind an oscillation. The free rule fails this particular test for a self-sustaining particle. Nonlinear interactions and quantum particles lie outside the test.

\newpage

# Does the energy change the geometry?

Place a source two steps away from a probe. Run the source alone, the probe alone and both together. Subtract the two individual records from the joint record. If the source changes how the probe travels, the difference can reveal it.

We varied the initial source energy from zero to 128 model units. At all 343 sites through 32 ticks, **the difference was exactly zero**. The wave equation is linear on fixed links, so superposition proves this for every amplitude and time. When we explicitly changed the restoring force at the source, the difference first appeared at tick three.

Changing a force can scatter a wave without changing causal order. We therefore ran another test. Count the events that can both receive a signal from a source and send a reply by tick nine. The count stayed at 422 with a passive source. When we imposed increasing delays near the source, it fell to 58 and then 26. A separate measure of how neighboring distributions spread changed locally too. Those delays were supplied by us.

Even adding a static scalar potential gave a warning. Over distances 8 to 24 along one axis, the force proxy fell approximately as $1/r^{3.04}$. The ordinary cubic control gave $1/r^{2.01}$. This finite-range test agrees with the dimension measurements. No gravitational field equation follows from it.

## Does the universe compute?

There is a useful constraint on the idea. Suppose each nonnegative integer has a distinct location in a group of reversible moves, addition is composition, and a fixed sequence of operations multiplies two encoded integers and returns the result in the same form. Then the number of locations reachable within a given cost must eventually grow faster than **every** fixed power of that cost. 

Here is why. Suppose we can reach every integer from zero to $N$ in at most $R$ moves. Any number up to $N^2$ can be written $Nq+r$ with both $q$ and $r$ at most $N$. A fixed multiplication recipe using copies of the two input sequences and fixed moves, followed by addition, costs at most $cR+d$ moves for fixed constants $c,d$. Repeat this construction. The move budget grows at most exponentially in the number of rounds while the range of integers keeps **squaring**. No fixed power of the budget can contain that many distinct locations.

That result makes the distinction between a physical location and a stored value essential. A finite-dimensional universe can contain computers because different memory states can occupy the same region. Identifying every computational distinction with a spatial distinction is a much stronger claim.

Our experiments show how to derive distance, continuous geometry and a magnetic phase from specific rules. To claim that computation explains our spacetime, a theory still owes us a reason for three large spatial dimensions, two polarizations of light and a universal response of geometry to energy. Here we can point to exactly where each prediction fails.
