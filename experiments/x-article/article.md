# Does the universe compute?

*What light can tell us about space, time and arithmetic*

**TL;DR**

Light can perform arithmetic under specific physical conditions. In our simulations, returning light pulses distinguished four different geometries, but overlapping two waves in vacuum did not add the numbers they represented. Whether computation gives rise to space and time remains open.

## What would count as computation?

If you measure the time it takes a pulse of light to return, you can calculate how far it travelled. Who performed the calculation?

To test whether a physical system adds, choose two inputs independently. Specify in advance how each number is represented and how to read the result. Then change the inputs and check whether the same device returns their sum.

We applied that distinction to light. First we asked which whole numbers we could infer from a returning pulse. Then we asked whether the field itself could operate on two such numbers.

Our starting point was a steady wave described in [a preprint about electromagnetism and the Poincaré homology sphere](https://zenodo.org/records/24616012). We simulated Maxwell’s equations, the laws governing electric and magnetic fields, on four fixed geometries. We did not measure cosmic echoes.

## When a wave repeats, has the light returned?

A three-sphere of radius R is the set of points at distance R from the origin of four-dimensional space. It is a three-dimensional space with finite volume and no boundary. A straight path returns to its start after a length 2πR, which is one great circle.

In the preprint's wave, energy moves along great circles at the speed of light c, and the fields oscillate with angular frequency 2c/R. The fields at any point therefore repeat after T = πR/c. In that time the energy covers only half a great circle. A detector at one point records the period T and cannot tell from it whether the energy has completed a circuit.

We used three further spaces built from the three-sphere by treating several of its points as one physical location. The three-sphere is then called the covering sphere, and a copy is a point of the covering sphere that represents the same location as a given point.

Projective space has 2 copies per location, each point and its opposite. The Poincaré homology sphere and a prism space each have 120, arranged differently. These two have equal volume and the same local curvature. The steady wave has period T in all four spaces.

## First return times

To distinguish the spaces we added a short pulse in a small region, subtracted the steady wave and recorded the remainder at the source. An echo is an electromagnetic pulse that returns to the point where it was emitted. We repeated the run with three perpendicular pulse orientations and combined the records.

[FIG 1]

The first echo is centred at 2T on the three-sphere, T in projective space, T/5 in the Poincaré space and T/30 in the prism space. On the three-sphere the pulse travels a full circle. In the other spaces it can return sooner by reaching another copy of the source. Two spaces of equal volume and curvature give different records.

## Counting copies from echoes

A pulse returns to the source location whenever it reaches any copy of the source. A copy at angular distance θ on the covering sphere lies at distance Rθ, so its echo arrives at t = θT/π. In these four spaces every copy at a given distance contributed the same waveform with the same sign. The echo size at each arrival time, divided by the size for one copy, is therefore the number of copies at that distance.

[FIG 2]

The nine groups in the Poincaré space add up to **120 copies**, including the source itself. The largest group, 30 copies at T/2, was the hardest to measure. After multiplying the magnetic field by c to put both readings in the same units, its peak was about 49 times the electric peak.

[TRACE]

We modelled random errors with a standard deviation of 0.1% of the launch signal. Using only the electric field, we recovered all counts correctly in **52 of 5,000 trials**. Using both fields, we succeeded in **all 5,000**. Both calculations assumed a known pulse shape and 31 possible arrival times.

## Which spatial patterns are allowed?

A point of the three-sphere can be specified by two complex numbers z and w. A pattern is a sum of products of these coordinates, and its degree is the number of coordinate factors in each term. The degree-two terms are z², zw and w². A pattern exists on one of the smaller spaces only if it has the same value at every copy.

For example, in projective space we identify (z, w) with (−z, −w). Each of z², zw and w² keeps its value when both signs change. All three are allowed.

The Poincaré space imposes many more conditions. To check them all at once, average each pattern over the 120 copies. The result agrees at every copy. An already compatible pattern stays unchanged.

How many independent patterns remain? A pattern counts as independent if you cannot make it by adding scaled versions of the others.

For a copy at angle θ, we can choose coordinates in which z and w rotate by opposite angles, θ and −θ. So z², zw and w² rotate by 2θ, zero and −2θ.

The two opposite rotations have equal cosine components and opposite sine components. Their sine components cancel, leaving 2cos(2θ). The unchanged term contributes 1. Their sum is the weight of that copy. Averaging these weights counts the independent patterns because the averaging operation acts as 1 on each independent direction it keeps and 0 on the rest.

We know θ from the measured echo time t. That gives the weight **1 + 2cos(2πt/T)**.

[FIG 3]

The total is 6 − 30 + 0 + 24 = 0, and 0 divided by 120 is 0. No nonzero degree-two pattern in this family exists there. The 30 copies with the weak electric response supply the −30 that makes the sum zero.

## Reading counts from frequencies

Frequency is the number of cycles per unit time. We give each component of a record lasting 2T a frequency number, the number of cycles it completes in 2T. We combined the electric and magnetic records, removed a steady rotation common to all components and divided out the pulse's own frequency content. In the corrected record, the component with frequency number d + 1 equals the number of copies times the number of independent patterns of degree d in this family.

Degree zero has one pattern, a constant, so frequency number 1 gives the copy count with no list of arrival times. The noise-free simulation returned **120.000009**. Dividing the corrected coefficients by 120 and rounding gave the theoretical counts for degrees 0 through 240. Noise of one hundred-thousandth of the emitted signal makes the reading unreliable.

## Addition of degrees

The nonconstant patterns in this family begin at degrees 12, 20, 24 and 30. Multiplying two patterns adds their degrees, so the degree-24 pattern is the square of the degree-12 one. Call the patterns of degree 12, 20 and 30 A, B and C.

At degree 60 the products A⁵, B³ and C² exist, yet only two are independent. Why? [Klein’s invariant theory](https://math.dartmouth.edu/~doyle/docs/icos/icos.pdf) gives the relation C² + B³ = 1728A⁵ for one choice of scale.

Each pattern of degree d also defines a polarized solution of Maxwell's equations in the model, whose field completes d + 2 turns in time 2T. These turns measure how the electric field rotates in time at a point where it is nonzero. The steady wave is the case d = 0. These are frequencies of actual field modes. The corrected numbers d + 1 above belong to a processed pulse record.

Adding 12 and 20 requires the degree-32 pattern AB, whose wave must turn 34 times in 2T.

[FIG 4]

When the two waves overlap in vacuum, the field is their sum and contains only the original frequencies, 14 and 22 turns in 2T. Maxwell's equations in vacuum are linear, so no new frequency appears.

Multiplying the complex amplitudes adds their phases, the angles describing their rotations. That gives 14 + 22 = 36 turns. Each input includes two turns from the steady wave, so we counted that rotation twice. Subtracting the phase of the steady wave once gives 36 − 2 = 34. **We did both steps in software.**

## What light can do in the laboratory

There is a related experiment with laser beams. Here the **winding number** counts how many full cycles the phase completes as you move once around the beam axis. This is a spatial measurement, distinct from counting turns over time.

In [nonlinear optical experiments](https://opg.optica.org/josab/abstract.cfm?uri=josab-32-3-407), a material mixes two beams to produce an output proportional to the product of their fields. Their winding numbers add. For example, inputs of 2 and 3 would give 5. The material provides an interaction absent from the vacuum simulation.

## Multiplication and its limits

[Other optical elements multiply a winding number](https://www.nature.com/articles/s41377-019-0222-2) by a factor built into the device. A factor of 3 applied to winding 2 gives 6. The second number is fixed by the hardware, so only one input is freely chosen.

Could one fixed device multiply two independently chosen integers? Return to the simulated wave family. Even when both inputs have the same degree d, each wave turns d + 2 times and the product needs d² + 2 turns.

Suppose each step can add signals or multiply up to three of them, with fixed reference frequencies. One step can produce at most 3(d + 2) turns plus a constant from the reference beams. A fixed sequence of k steps gives at most 3^k (d + 2) plus a constant, which grows in proportion to d. For large d, d² + 2 exceeds it.

A fixed finite sequence of such steps therefore cannot multiply exactly for all inputs in this encoding. Devices that repeat steps, change settings, use another encoding or cover a bounded range remain possible.

## Does geometry fix the energy of light?

The preprint proposes steady-wave energies Eₙ = E₀ × n/(n − 1), where E₀ is a fixed unit and n is an integer from 2 upward. The first two are 2E₀ and 1.5E₀. The echoes on these two backgrounds are identical at every sample after subtraction. The equations let the background and the pulse evolve independently. Subtract the background and the same pulse remains.

What excludes an energy between those levels? Energy scales with the square of field strength. Multiply both fields of the 2E₀ wave by √0.85 and you get a valid solution at 1.7E₀. The classical equations used here allow that intermediate energy. The proposed discrete sequence needs another physical explanation.

## What is established and what is open

Physical systems can do arithmetic, as the optical experiments show for specific operations. A stronger test would pass the output of one stage directly into the next, with freely chosen inputs, without measuring the answer and preparing a replacement.

A simulation answers a different question. We computed the echoes by summing over copies and again by summing over frequencies. The results agree, and a detector cannot determine that nature uses either procedure.

**We assumed space, time and physical laws before we started computing.** That leaves the stronger hypothesis untested. A test would need a model that derives distances, time and field laws without assuming them and predicts a measurable difference from standard physics.

*Sources. The steady wave, the symmetry formula and the energy sequence come from version 1 of the preprint. The pulse runs, noise tests and frequency checks are our own computations. The cited optical experiments used laboratory beams in flat space.*
