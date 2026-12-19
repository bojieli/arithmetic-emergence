---
title: Does the universe compute?
subtitle: What light can tell us about space, time and arithmetic
lang: en
---

# When a wave repeats, has the light come back?

Imagine a detector floating in a universe filled with a light wave. It records a steady rhythm. The electric field turns through a full circle, the magnetic field turns with it, and both return to their starting values. The detector sees this happen again and again.

Has the light travelled all the way around the universe?

In one of the worlds we simulated, the energy has gone only halfway around. In another, it has completed a circuit. **The detector sees the same rhythm in both.**

To see how that can happen, picture a ring of lamps. Light up every other lamp, then shift the pattern one place at a time. After two shifts the display looks exactly as it did at the start. A single bright mark moving with the pattern would still have most of the ring to go.

We wanted the electromagnetic equivalent of that mark. In a computer simulation we disturbed the field in one small region and recorded what came back. We could then ask a more ambitious question. How much of the surrounding space could an observer reconstruct without ever leaving that region?

## What would count as computation?

Imagine two devices. One rings at a frequency fixed by its shape. The other accepts two independently chosen tones and returns a tone whose frequency is their sum. You can learn a number by listening to either device. Only the second has demonstrated an addition rule across inputs you control.

The distinction matters when people say the universe computes. A computer can simulate a wave. A physical wave can also be used to calculate something. The much stronger claim is that computation is what gives rise to space, time and physical law in the first place.

We can test part of that claim by following the integers. Where do they enter the description? Can we recover them by measuring light? When the mathematics says two numbers add or multiply, what must physically happen to the waves?

We simulated Maxwell’s equations, which govern electricity and magnetism, on four fixed geometries. We found a direct link between the shape of space and the rhythm of light. We also found an instructive failure. Multiplying two wave signals gives the right spatial pattern at the wrong frequency.

\newpage

# Four spaces, one clock

Start with the surface of a globe. You can travel straight ahead along the equator and eventually come home without encountering an edge. A **three-sphere** works similarly, with three independent directions of travel instead of two. Call the time the original field takes to repeat once $T$. For our wave, the local energy flux points along great circles. Its speed is the speed of light $c$. With radius $R$, one period is $T=\pi R/c$, enough time to travel half a great circle. This describes the flow of energy. No individual photon has been tagged.

Now change one rule. Let every point and its opposite stand for the same physical place. Half a circuit now brings you home. Mathematicians call this **projective space**. The wave still takes $T$ to repeat because its local motion has stayed the same.

We also tried two more elaborate ways of joining up the same space. In both, 120 points on the original sphere represent each physical location. The arrangements differ. One gives the **Poincaré homology sphere**, the other a **prism space**. They have equal volumes and the same local curvature. Can a detector tell them apart?

We launched the same localized disturbance in each world, subtracted the steady background and measured the returning field at the source. We repeated the launch in three perpendicular orientations and combined the readings. The pulse was free to spread in all directions. A full return means the combined electric reading is back at its initial value, including its sign.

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

Our combined detector reading has a useful property. Each copy at a given distance contributes the same signed waveform. Twelve copies give twelve times the response of one. This works here because each identification moves every point the same distance, a special feature of our four geometries. We calculated the response of one copy at each candidate distance, then measured how much of it was present in the simulated record.

Here is the result for the Poincaré space. The first entry is the launch point itself.

|Time in units of $T$|0|1/5|1/3|2/5|1/2|3/5|2/3|4/5|1|
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Copies|1|12|20|12|30|12|20|12|1|

The entries add to **120**. Yet the largest group, the 30 copies half a period away, almost escaped detection.

![](hidden.pdf){width=94%}

*The electric and magnetic signals around half a period. Multiplying the magnetic field by the speed of light, $c$, puts both readings in the same units.*

The magnetic peak here is about 49 times as large as the electric peak. We tested how much that matters by adding random measurement errors with a standard deviation of one thousandth of the initial signal. Electric readings alone recovered every count in **52 of 5,000 trials**. Recording both fields succeeded in **all 5,000**.

We gave this method a head start. It knew the pulse shape and had a list of 31 possible travel times spaced $T/30$ apart. What can we learn from the same record if we drop that list?

\newpage

# How an echo can rule out a pattern

Paint a number at every point on a globe. Give each point its height above the equator, with negative values in the south. If opposite points stand for the same place, our instructions conflict. The north and south poles would need different values at one location. Squaring the height fixes the conflict.

The same test applies to patterns on a three-sphere. Every copy of a point must agree. A useful trick is to average over the copies. Opposite heights cancel. Squared heights survive unchanged. We want to count how many independent patterns survive, meaning how many we can vary without repeating a combination of the others.

## Exactly which patterns?

Four real coordinates locate a point on a three-sphere. Group them in pairs as two complex numbers z and w. Our family consists of polynomials built from z and w alone, without their complex conjugates. Degree counts how many factors appear in each term. At degree two the building blocks are $z^2$, $zw$ and $w^2$. All survive the projective rule because reversing both signs leaves every product unchanged. In the Poincaré space, none of their nonzero combinations survive.

The restriction matters. At degree 12, our family has one independent pattern on the Poincaré space. The larger family of scalar spherical harmonics, the natural standing-wave shapes of a scalar field, has thirteen. We will see why our smaller family is useful for describing polarized light.

## A cancellation you can check

The detector adds the contributions of copies. Mathematically, each copy rotates the coordinates. At degree two, in a suitable basis, that rotation gives the three patterns phase shifts of $2\theta$, zero and $-2\theta$ respectively. Their combined weight is $1+2\cos(2\theta)$, where $\theta$ is the travel time in units of $T$, multiplied by $\pi$. Average this weight over the 120 copies and you get the number of surviving patterns.

|Fraction of a period|Copies|Combined weight|
|:---|---:|---:|
|0 and 1|2|6|
|1/2|30|−30|
|1/3 and 2/3|40|0|
|1/5, 2/5, 3/5 and 4/5|48|24|

The sum is zero. The 30 copies that were hardest to hear in the electric field are exactly what cancels the other contributions. Leave them out and the calculation fails.

\newpage

# Two views of the same signal

We can do the same calculation without locating the echoes individually. Just as a chord can be separated into notes, we can separate a signal into frequencies. The echo times and the strength of those notes are two ways to describe the same record.

At each instant we take a weighted sum of the electric and magnetic readings. After putting them in the same units, multiply the electric reading by $\cos(\pi t/T)$ and the magnetic reading by $\sin(\pi t/T)$, then add. This removes a rotation common to these signals. For each frequency we also correct for how strongly our known pulse excited it.

For our four spaces the corrected component at frequency number $d+1$ in a record of length $2T$ equals the number of copies times the count of surviving patterns at degree d. This is the same averaging calculation as before, expressed in terms of frequencies.

At degree zero, a constant pattern always survives. So the first corrected component gives the number of copies. Using the known geometry scale and pulse calibration, the clean Poincaré record gave **120.000009**. Dividing by 120 and rounding reproduced the mathematical counts for degrees 0 through 240.

The near-integer is meaningful because our model assumes a whole number of copies. The first component is very weak. Noise of just one hundred-thousandth of the launch signal makes this estimate unreliable. The earlier method was more robust because it used the list of possible travel times.

## Where addition enters

The first positive degrees with surviving patterns in the Poincaré space are 12, 20, 24 and 30. Why 24? Square a degree-12 pattern. The result still agrees at every copy of a point, and every term has 24 coordinate factors.

Call the patterns at degrees 12, 20 and 30 $A$, $B$ and $C$. Multiplying patterns adds their degrees. Counting every recipe gives the right number up to degree 59. At 60 we have $A^5$, $B^3$ and $C^2$, yet the count is two.

The echoes tell us the dimension. A separate result from [Klein’s invariant theory](https://math.dartmouth.edu/~doyle/docs/icos/icos.pdf) tells us how these products are related. With one choice of scale, $C^2+B^3=1728A^5$. We checked the identity by expanding all three polynomials. The scale factor comes from the chosen formulas, beyond what the echoes measure.

\newpage

# Can light do the addition itself?

The patterns we counted can be used to build actual solutions of Maxwell’s equations in this model. Take the original rotating field. Change its amplitude and phase across space according to one of the surviving patterns. To keep the result a freely propagating wave, the rotation in time has to change too.

For this particular polarization, the rule is exact. A pattern of degree d gives **$d+2$ turns in time $2T$** at any point where its amplitude is nonzero. The original wave supplies the extra two turns. These are frequencies of individual waves. The previous section used a processed detector signal, with a different frequency index.

Think of the degree as the number of turns *in excess of the original wave*. Now try to add 12 and 20. The target pattern is their product, of degree 32. Its wave must turn 34 times.

|Operation on the two signals|Turns in time $2T$|
|:---|:---|
|Let the waves overlap in vacuum|14 and 22 remain separate|
|Multiply their complex amplitudes|36|
|Multiply and remove the original wave’s two turns once|34|

Multiplying the signals counts the original rotation twice. Using the original wave as a phase reference and subtracting its rotation once repairs the mismatch. We checked those frequency lines numerically. We performed the multiplications in software. The vacuum calculation produced only the first row.

## A physical test

In [laboratory experiments with twisted laser beams](https://opg.optica.org/josab/abstract.cfm?uri=josab-32-3-407), special materials mix incoming waves. The phase can wind a whole number of times around a beam’s centre. Under appropriate conditions, the outgoing beam carries the sum of the incoming winding numbers. The material provides an interaction that freely overlapping beams in this model lack.

For our curved-space model, even seeing a new line at 34 would leave a question. Does it have the right *spatial* pattern? A useful experiment would measure the field across space, vary the two input phases separately and block the reference. Then feed the output into a second stage without reading off its degree and preparing a replacement. That would test whether the device can actually reuse the answer. We have not demonstrated such a device.

\newpage

# Why multiplying two integers is harder

If multiplying wave patterns adds their degrees, what multiplies the degrees themselves? A useful answer comes from the difference between a signal and a transformation you can apply.

Imagine two devices that turn a pointer in response to a dial. For each complete turn of the input, the first output turns twice and the second turns three times. Give them the same input and add their output angles. You get five turns. Feed the first output into the second device and you get six. **Composition multiplies the turn counts.** This works even if each pointer’s speed varies during the turn, provided the motion is continuous and the net counts stay fixed.

There is an optical counterpart. [Diffractive optical elements can multiply a beam’s winding number by a chosen integer](https://www.nature.com/articles/s41377-019-0222-2). One number arrives in the beam. The other is built into the optics. The apparatus can double many different inputs without accepting a second unknown beam as its multiplier.

## Why a single mixer has a limit

Suppose we want a single fixed mixer to take two independently chosen degrees and return their product in the same wave family. Let both inputs have degree d. Each turns $d+2$ times. Our target must turn $d^2+2$ times.

A mixer that multiplies at most three input factors together at once can generate at most $3(d+2)$ turns from those inputs, plus a fixed allowance from any reference beams. The same argument works for any fixed limit on the number of factors. Eventually the quadratic target outruns every such linear bound. Even restricting d to multiples of 12 leaves arbitrarily large examples.

This rules out an exact, unlimited multiplier made from a fixed finite sequence of such mixing steps for this encoding. It leaves open machines that repeat steps, change their settings, use a different encoding or handle a bounded range of numbers. Real devices operate over a bounded range.

The distinction is important for the question we started with. The geometry constrains which numbers can label a wave. The interaction determines what the waves can do with those numbers. Knowing the first tells us surprisingly little about the second.

\newpage

# A number the echo cannot reveal

Keep the space fixed and turn up the strength of the steady wave. Can the echo tell us which energies that wave is allowed to have?

The preprint that inspired this experiment proposes a sequence of energies, with fixed energy scale $E_*$ and integer $n$ starting at 2.

$$
E_n=E_*\,\frac{n}{n-1}.
$$

The first two choices give $2E_*$ and $1.5E_*$. Prepare the steady wave at either energy, add the same pulse and subtract the undisturbed wave as before. **Every sample of the resulting echo is identical in the two experiments.**

Maxwell’s equations here obey superposition. The steady wave and the pulse evolve independently. Subtracting the steady wave leaves exactly the same pulse in both cases.

An observer could measure the background directly. But what prevents an energy between the first two entries? Energy scales with the square of field strength. Starting at $2E_*$, multiply both fields by $\sqrt{0.85}$ to reach $1.7E_*$. The result satisfies the same source-free equations and circulates just as before.

That gives us a way to tell two kinds of numbers apart. The geometry **excludes** a third independent pattern at degree 60. The field equations **allow** the energy between the first two proposed levels. A theory of discrete energies would need a further physical law that tells us why the intermediate wave cannot occur.

## Does the universe compute?

**Can physical systems compute?** Yes. We can specify inputs, vary them independently and check whether a physical output represents the right result. The optical experiments give concrete examples. What counts as a working calculator depends on which inputs the device accepts and how its answer can be used.

**Does a successful simulation show that nature performs the same computation?** No. We calculated the echoes by adding the contributions of spatial copies and also by adding frequency components. The two algorithms agree. A detector observing their shared prediction cannot tell us that nature used either algorithm.

**Could computation be the origin of space and time?** This experiment leaves that open. We supplied distances, a clock and equations of motion before we calculated anything. A theory that reverses that order would have to derive how clocks and distances behave from its proposed computation. To tell the theories apart, we would need an observation on which they disagree.

A wave can reveal an integer without performing arithmetic on it. And a wave that performs arithmetic still needs an explanation for the space in which it travels.

---

*Source and scope.* The circulating field, symmetry formula and proposed energy sequence come from [The Intrinsic Geometry of Electromagnetism Is the Poincaré Homology Sphere](https://zenodo.org/records/24616012), version 1, pages 1, 6 and 26. The pulse experiment, noise tests and frequency checks are computations. The cited optical experiments used laboratory beams in different settings. The companion methods give the derivations and replication instructions.
