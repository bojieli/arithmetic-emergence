---
title: What can light tell us about the shape of space?
subtitle: A numerical experiment with echoes, symmetry and whole numbers
lang: en
---

# When a wave repeats, has the light come back?

Imagine a detector floating in an otherwise empty universe. It records a steady rhythm. The electric field turns through a full circle, the magnetic field turns with it, and both return to their starting values. The detector sees this happen again and again.

Has the light travelled all the way around the universe?

In one of the worlds we simulated, the energy has gone only halfway around. In another, it has completed a circuit. **The detector sees the same rhythm in both.**

To see how that can happen, picture a ring of lamps. Light up every other lamp, then shift the pattern one place at a time. After two shifts the display looks exactly as it did at the start. A single bright mark moving with the pattern would still have most of the ring to go.

We wanted the electromagnetic equivalent of that mark. In a computer simulation we disturbed the field in one small region and recorded what came back. We could then ask a more ambitious question. How much of the surrounding space could an observer reconstruct without ever leaving that region?

## Why this is also a question about numbers

A space can have a measurable size and a whole number of symmetries. Those properties need different kinds of evidence. A short echo might mean the universe is small. It might also mean there is a shortcut home. Several equally short routes could bring signals back at once.

We found that the returning field can tell us how many such routes contribute. With sufficiently precise data it reveals something more abstract, too. It tells us how many independent patterns can fit the rules of the space. Some apparently different ways of making a pattern turn out to produce no new freedom at all.

That gives us a concrete way to investigate an old intuition about whole numbers. **Which integers are forced on us by the geometry, and which did we put into the model ourselves?**

We used Maxwell’s equations, the laws governing how electric and magnetic fields evolve, in four hypothetical spaces. All the readings below come from those calculations. Whether our universe has any of these shapes is a separate observational question.

\newpage

# Four spaces, one clock

Start with the surface of a globe. You can travel straight ahead along the equator and eventually come home without encountering an edge. A **three-sphere** works similarly, with three independent directions of travel instead of two. Call the time the original field takes to repeat once $T$. For the wave we chose, energy travels halfway around a great circle in that time.

Now change one rule. Let every point and its opposite stand for the same physical place. Half a circuit now brings you home. Mathematicians call this **projective space**. The wave still takes $T$ to repeat because its local motion has stayed the same.

We also tried two more elaborate ways of joining up the same space. In both, 120 points on the original sphere represent each physical location. The arrangements differ. One gives the **Poincaré homology sphere**, the other a **prism space**. They have equal volumes and the same local curvature. Can a detector tell them apart?

We launched the same short pulse in each world, subtracted the steady background and measured the returning field at the source. We repeated the launch in three perpendicular orientations and combined the readings. The pulse was free to spread in all directions.

|Space|Centre of first echo|Electric reading at time $T$|
|:---|:---:|:---:|
|Three-sphere|$2T$|Zero|
|Projective space|$T$|Full return|
|Poincaré homology sphere|$T/5$|Full return|
|Prism space|$T/30$|Full return|

![](early.pdf){width=94%}

*Early electric signals at the launch point. A reading of 1 would equal the initial signal. The three-sphere and projective space both give zero throughout this interval.*

At time $T$, three worlds look alike. Earlier, the prism space has already produced several echoes before the Poincaré space produces its first. The difference survives even when we hold the size of the universe fixed.

\newpage

# Counting the routes home

There is a convenient way to keep track of all those journeys. Draw the source on the original three-sphere. Wherever another point stands for the same physical location, draw a copy of the source. In this enlarged picture, a journey home can end at any of the copies.

The travel time tells us the distance to a copy. How do we know when several copies lie at the same distance?

Our combined detector reading has a useful property. Each copy at a given distance contributes the same signed waveform. If one copy would give a particular rise and fall, twelve copies give twelve times that rise and fall. We calculated the response of one copy at each candidate distance, then measured how much of it was present in the simulated record.

Here is the result for the Poincaré space. The first entry is the launch point itself.

|Time in units of $T$|0|1/5|1/3|2/5|1/2|3/5|2/3|4/5|1|
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Copies|1|12|20|12|30|12|20|12|1|

The entries add to **120**. Yet the largest group, the 30 copies half a period away, almost escaped detection.

![](hidden.pdf){width=94%}

*The electric and magnetic signals around half a period. Multiplying the magnetic field by the speed of light, $c$, puts both readings in the same units.*

The magnetic peak here is about 49 times as large as the electric peak. We tested how much that matters by adding random measurement errors with a standard deviation of one thousandth of the initial signal. Electric readings alone recovered every count in **52 of 5,000 trials**. Recording both fields succeeded in **all 5,000**.

We gave this method a head start. It knew the pulse shape and had a list of 31 possible travel times spaced $T/30$ apart. Could we recover the number 120 without supplying that list?

\newpage

# What can fit in a space?

We can count the copies a second way. Just as a chord can be separated into notes, the returning signal can be separated into frequencies. To see what each frequency tells us, start with a simpler question. Which patterns can we draw on a space?

Suppose we paint a number at every point of a globe. Give each point its height above the equator, with negative values in the south. If we declare opposite points to be the same place, our instructions now conflict. The north and south poles would need different numbers at one location. Squaring the height fixes the conflict. Both poles now get the same value.

The four simulated worlds apply this same consistency test to more complicated patterns. Every copy of a place must receive the same value.

## What counts as a new pattern?

We used patterns built by multiplying coordinates together and adding the resulting terms. The number of factors in each term is its **degree**. Height has degree one. Height squared has degree two. We count two patterns as independent if neither can be made by rescaling the other. With several patterns, we ask whether any can be made by adding rescaled versions of the rest.

Just as three coordinates locate a point on a globe, four locate a point on a three-sphere. We group them in pairs, written as two complex numbers $z$ and $w$. The degree-two patterns we study are combinations of $z^2$, $zw$ and $w^2$. All three survive the projective rule because reversing the signs of both coordinates leaves each product unchanged. The additional identifications in the Poincaré space rule out every nonzero combination of the three.

## Reading the count from light

Imagine averaging the values of a pattern over all the copies of each point. On the globe, the opposite heights cancel, while the squared heights survive unchanged. Averaging keeps precisely the patterns that agree across copies.

The detector performs a related sum. At each frequency, it adds the contributions from all copies. We undo a known rotation in the two field readings and correct for how strongly the pulse excited each frequency. For this family of spaces, the resulting number, called a coefficient, counts the patterns that survive averaging. The detector sums the contributions, so we still have to divide by the number of copies.

$$
\text{corrected coefficient}
=\text{copies per location}\times\text{independent patterns at that degree}.
$$

At degree zero there is just one independent pattern, a constant. It assigns the same value everywhere. So the first corrected coefficient gives the number of copies directly. With clean simulated data we got **120.000009**. Dividing the other coefficients by 120 and rounding gave the correct counts at every degree we tested, from 0 to 240.

The pulse barely excites this first frequency. Even random errors of one hundred-thousandth of the initial signal make this estimate unreliable. The price of dispensing with the list of travel times is much greater sensitivity to noise.

\newpage

# Where the arithmetic comes from

Here is the beginning of the sequence we recovered for the Poincaré space. Each listed degree admits one independent pattern. Every other degree between 1 and 30 admits none.

$$
12,\quad 20,\quad 24,\quad 30.
$$

Why does 24 appear? Take a degree-12 pattern and square it. The result has 24 coordinate factors in each term. It still agrees at all copies of each location, because squaring equal values gives equal values. **Multiplication of patterns adds their degrees.**

Call the patterns at degrees 12, 20 and 30 $A$, $B$ and $C$. We can now make a prediction. Count every different way of multiplying these three building blocks to reach a given degree. At 32 we can use $AB$. At 36 we can use $A^3$. At 38 there is no recipe. This rule gets every count right up through degree 59.

## The first failure is at 60

|Recipe|Degree|
|:---|:---|
|Multiply five copies of $A$|$5\times12=60$|
|Multiply three copies of $B$|$3\times20=60$|
|Multiply two copies of $C$|$2\times30=60$|

Three recipes. The returning field gives **two independent patterns**. We can express one of the three as a combination of the others. The count tells us that a relation exists, although it cannot tell us the exact coefficients.

That relation has consequences beyond 60. Multiply both sides by $A$ and we have a redundant recipe at 72. Multiply both sides by $B$ and another appears at 80. In general, every recipe of degree $d$ gives a redundancy at degree $d+60$.

We checked the simplest possible correction. At each degree, start with the number of recipes and subtract the original recipe count 60 degrees earlier. For degrees 61 through 240, the original rule matched 105 of the 180 counts. **The corrected rule matched all 180.**

This was a retrospective test. The mathematical formula for these counts was already known. What the simulation adds is a way of recovering them from a local electromagnetic record under stated assumptions. The challenge now is to tell whether every integer we associate with this field has the same status.

\newpage

# A number the echo cannot reveal

So far, changing the way space joins up has changed the returning signal. Now keep the space fixed and turn up the strength of the original wave. Could the echoes tell us which energy levels the wave is allowed to have?

One proposed model assigns the wave a sequence of energies. Pick a fixed unit of energy, $E_*$. Choose an integer $n$ starting at 2. The rule gives the total energy as

$$
E_n=E_*\,\frac{n}{n-1}.
$$

The first two choices give $2E_*$ and $1.5E_*$. Prepare the steady wave at either energy, add the same pulse and subtract the undisturbed wave as before. **Every sample of the resulting echo is identical in the two experiments.**

The reason is a property of Maxwell’s equations called superposition. On a fixed space, the steady wave and the pulse can each evolve independently. Adding their fields gives the combined solution. Subtracting the background leaves the same pulse, however strong the original wave was.

An observer could still measure the background energy directly. The deeper question is whether anything forces that energy to belong to the proposed sequence. Try $1.7E_*$. It lies between the first two entries. Energy scales with the square of field strength. Starting at $2E_*$, multiply both fields by $\sqrt{0.85}$ to reach $1.7E_*$. The result satisfies the same source-free equations and circulates just as before.

That gives us a way to tell two kinds of numbers apart. The geometry **excludes** a third independent pattern at degree 60. The field equations **allow** the energy between the first two proposed levels. A theory of discrete energies would need a further physical law that tells us why the intermediate wave cannot occur.

## How far does the argument reach?

In these models, observing light in one small region can reveal something about how distant parts of space connect. The experiment assumes a geometry at the outset. Recovering features of that geometry from its echoes leaves open whether light itself could give rise to space.

There is a similar boundary for computation. We multiplied patterns to explain the integers in the record. To show that the field itself performs that arithmetic, we would have to prepare two patterns independently and find a physical interaction that produces their product. The ability of waves to add together supplies only part of that story.

---

*Source and scope.* The circulating field, symmetry formula and proposed energy sequence come from [The Intrinsic Geometry of Electromagnetism Is the Poincaré Homology Sphere](https://zenodo.org/records/24616012), version 1, pages 1, 6 and 26. The pulse experiment and noise tests are numerical extensions. The companion methods give the equations, assumptions and reproducibility checks.
