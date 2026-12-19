# The Echo That Counts to 120

A detector floats in a small, closed universe filled with a single wave of light. It records a steady rhythm. The electric field turns through a full circle, the magnetic field turns with it, and both return to their starting values. Then it happens again.

Has the light travelled all the way around the universe?

In one of the worlds we simulated, the energy has gone only halfway around. In another it has completed a circuit. The detector sees the same rhythm in both.

A ring of lamps shows how this can happen. Light every other lamp and shift the pattern one place at a time. After two shifts the display looks exactly as it did at the start, yet a bright mark riding on the pattern would still have most of the ring to travel.

So we built the electromagnetic version of that mark. In a computer simulation of Maxwell's equations, we disturbed the field in one small region, subtracted the steady background and recorded what came back. These echoes are predictions from a model. We didn’t record them in the sky.

The steady wave comes from a recent preprint, [The Intrinsic Geometry of Electromagnetism Is the Poincaré Homology Sphere](https://zenodo.org/records/24616012). We used it to ask how much of space an observer can reconstruct without leaving home, and what it would mean to say the universe computes.

## Two devices

One device rings at a frequency fixed by its shape. Another accepts two tones you choose independently and returns a tone at their sum. You can learn a number by listening to either. Only the second has demonstrated addition.

So when the mathematics says two numbers add or multiply, what must the waves physically do?

## Four spaces, one clock

A three-sphere is the three-dimensional cousin of a globe's surface. Travel straight ahead and you come home without meeting an edge. Our wave's energy flows along great circles at the speed of light c. With radius R, the field repeats after T = πR/c, enough time for the energy to cross half a great circle.

Now declare every point and its opposite to be the same place. This is projective space, where half a circuit brings you home. The wave still repeats after T, because its local motion is unchanged.

Two more elaborate gluings let 120 points of the original sphere stand for each physical location. One arrangement gives the Poincaré homology sphere, the other a prism space. They have equal volume and identical local curvature.

We launched the same pulse in all four worlds and listened at the source. We repeated it in three perpendicular orientations and combined the readings.

[FIG 1]

At time T, three of the worlds show a full return of the electric signal, sign included, and the three-sphere shows zero. Earlier, they differ. The first echo is centred at 2T on the three-sphere, at T in projective space, at T/5 in the Poincaré space and at T/30 in the prism space. Two universes of the same size sound different.

## Counting the routes home

Draw the source on the original three-sphere, plus a copy wherever another point stands for the same location. A journey home may end at any copy. Travel time gives the distance to a copy, and in these four geometries every copy at a given distance contributes the same signed waveform. Twelve copies give twelve times the signal of one.

In the Poincaré space we found nine groups, counting the launch point itself.

[FIG 2]

The counts sum to **120**. Yet the largest group, the 30 copies half a period away, nearly escaped detection. In the same units, the magnetic peak there is about **49 times** the electric one.

[TRACE]

We modelled random errors with a standard deviation of one thousandth of the launch signal. Electric readings alone recovered every count in 52 of 5,000 trials. Recording both fields succeeded in all 5,000. This method had a head start, since it knew the pulse shape and a list of 31 candidate travel times.

## The echo that forbids a pattern

Paint each point of a globe with its height above the equator. If opposite points are one place, the poles demand two values at once. Square the height and the conflict vanishes.

The same test applies on the three-sphere. Locate a point with two complex numbers z and w. Build patterns by multiplying these coordinates together and adding the terms. The degree is the number of factors in each term. At degree two the building blocks are z², zw and w². All survive in projective space. In the Poincaré space, no nonzero combination does.

Here’s how to check the degree-two count using the echoes. Each copy at travel time t contributes a weight 1 + 2cos(2θ), with θ = πt/T. The two copies at 0 and T give 6. The 30 copies at half a period give −30. The 40 at thirds give 0. The 48 at fifths give 24.

[FIG 3]

6 − 30 + 0 + 24 = 0. The copies that were hardest to hear are exactly what cancels the rest. Leave them out and the calculation fails.

The same record can be read as a chord. We combined the electric and magnetic signals, removed a common rotation and corrected for the pulse. In a record lasting 2T, frequency number d + 1 then gives the number of copies times the number of independent patterns in our family at degree d.

At degree zero, there’s just one pattern, a constant. So the first frequency gives us the copy count without a list of candidate travel times. The clean simulation returned **120.000009**. After rounding, the counts matched theory for degrees 0 through 240. The reading is fragile. Noise of one hundred-thousandth of the launch signal spoils it.

## Can light do the addition itself?

The first nonconstant patterns appear at degrees 12, 20, 24 and 30. The 24 is the square of the degree-12 pattern, because multiplying patterns adds their degrees. Call the patterns at degrees 12, 20 and 30 A, B and C, respectively. At degree 60 there are three recipes, A⁵, B³ and C², but the echo counts only two independent patterns. [Klein's invariant theory](https://math.dartmouth.edu/~doyle/docs/icos/icos.pdf) supplies the missing relation, C² + B³ = 1728A⁵, with one choice of scale.

Each pattern also shapes a genuine solution of Maxwell's equations in this model. A pattern of degree d makes a wave that turns d + 2 times in time 2T. The original wave supplies the extra two.

Now try to add 12 and 20. The target has degree 32 and must turn 34 times.

[FIG 4]

Let the two waves overlap in vacuum and they pass through each other, turning 14 and 22 times as before. Multiply their complex amplitudes and you get 36, because the original rotation has been counted twice. Remove that rotation once and you reach 34.

The vacuum dynamics produced only the first of those outcomes. We did the multiplying and the correction in software, outside the physics. In real laboratories, [nonlinear materials mix twisted laser beams](https://opg.optica.org/josab/abstract.cfm?uri=josab-32-3-407) so that winding numbers add. The material supplies an interaction that free light in this model lacks. A device for our curved spaces would also have to reproduce the right spatial pattern. We haven’t built one.

## Why multiplication is harder

Two gears turn a pointer twice and three times per turn of a dial. Add their outputs and you get five turns. Feed one into the other and you get six. Composition multiplies.

[Optical elements can multiply a beam's winding number](https://www.nature.com/articles/s41377-019-0222-2) by a chosen factor. The multiplier is built into the optics. For two freely chosen inputs of degree d, each wave turns d + 2 times and the product needs d² + 2. A single mixing step combining up to three input factors reaches at most 3(d + 2), plus a fixed allowance for reference beams. The quadratic target eventually outruns any such bound.

That rules out an exact, unlimited multiplier built from a fixed finite sequence of such mixing steps in this encoding. Machines that repeat steps, change their settings, use another encoding or work over a bounded range remain possible.

**Geometry decides which numbers can label a wave. Interaction decides what waves can do with them.**

## A number the echo cannot reveal

The preprint proposes discrete energies for the steady wave. With E₀ as a fixed unit and n an integer starting at 2, the rule is Eₙ = E₀ × n/(n − 1).

Compare the first two energies, 2E₀ and 1.5E₀. Add the same pulse to each and subtract the steady background. Every sample of the two echoes must be identical. Maxwell's equations obey superposition, so pulse and background never notice each other.

Nothing in the equations forbids the energies in between either. Scale both fields by √0.85 and the wave at 2E₀ becomes a valid wave at 1.7E₀. The geometry excludes a third independent pattern at degree 60. The field equations permit the intermediate energy. A theory of discrete energies would need a further law.

## So, does the universe compute?

Physical systems can compute. Choose inputs freely, check the output, feed the answer onward. The optical experiments demonstrate particular operations. A stronger test is to pass the result directly into another stage without measuring the answer and preparing a replacement.

A successful simulation proves less. We calculated the echoes by summing over copies and again by summing over frequencies. The two algorithms agree, and a detector seeing their shared prediction cannot say that nature ran either one.

Whether computation gives rise to space and time stays open. We handed our model its distances, its clock and its laws before calculating anything.

A wave can reveal an integer without performing arithmetic on it. And a wave that does perform arithmetic still needs an explanation for the space in which it travels.

*Sources. The circulating field, symmetry formula and proposed energy sequence come from the [preprint](https://zenodo.org/records/24616012), version 1. The pulse experiments, noise tests and frequency checks are our own computations. The cited optical experiments used laboratory beams in different settings.*
