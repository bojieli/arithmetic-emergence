---
title: "Does the universe compute?"
subtitle: "What light can tell us about space, time and arithmetic"
---

**TL;DR** Two simulated sources began with the same energy at every site. A wave sent through each system arrived at nearly the same time. Yet a clock halfway along the route accumulated 16.179 units in one system and 17.727 in the other. In this model a single light travel time misses a measurable difference in the way clocks run.

We also tested whether arithmetic selects three dimensions, whether a localized oscillator can travel, whether integer rules can propagate electromagnetic waves, and whether a detector can recover prime factors. The clearest result across the experiments is that **what an observer can recover depends on which measurements the observer can make**.

# What two clocks reveal

Start with two separated pulses. Reverse the sign of one pulse without changing its magnitude. Initially the energy at every site stays the same. In our model energy drives a field that changes local clock rates. Those rates in turn affect how the source moves. We designed this feedback law, then calculated its consequences.

With a massless source in one spatial dimension, the two directions of propagation separate. The squared amplitudes of the two directional combinations determine the rate field. Reversing one pulse leaves both squares unchanged. The small discrepancy in simulated travel times fell by about four whenever we halved the grid spacing, consistent with the exact continuum argument.

Giving the source a mass term changes the equations. Now the two initial states can produce different energy distributions as they evolve. The difference in travel time even changes sign as we vary the mass. That suggested a test. Could the total travel times agree while local clocks disagree?

![](signals.svg)

We deliberately selected the mass to match the predicted travel times on a coarse grid. We kept it fixed on finer grids, where we also simulated two wave polarizations. On the finest grid the first polarization's peaks differed by 0.00030 units. The second differed by 0.00266. The central clocks differed by 1.54834 units. This is an example selected to reveal a limitation of the measurement. The study makes no claim about how frequently this happens.

Holding just the total energy fixed was easier to distinguish. Moving the two massless pulses farther apart increased the predicted arrival time from 13.166 to 13.979. An observer who knew only the total would miss the change.

# When does arithmetic matter?

Imagine two reversible moves X and Y. A sequence of a X moves, b Y moves and their inverses in that order returns to its original horizontal position. Suppose the remaining change is an internal shift Z repeated ab times. In this system the commutator records multiplication. Repeating shifts in sequence adds their counts.

**Dimension.** If the two moves generate the whole group and the remaining shift commutes with both, the number of distinct locations within r steps cannot grow like the cube of r. An unlimited shift gives fourth-power growth. A finite shift gives at most quadratic growth. A more flexible construction keeps the same observable product while allowing any positive integer dimension. It gives no reason to prefer three.

**Light.** We added an independent third direction and retained products modulo a finite period. An energy based on closed paths can support two polarizations with the same limiting speed. Changing the relative weight of the closed paths separates those speeds. The arithmetic relation is compatible with this form of light propagation, but it does not fix the energy law.

In another experiment a reversible integer rule preserved the discrete electromagnetic constraints exactly modulo an odd number. The two-polarization error fell from 0.02450 to 0.0000942 as we improved both spatial resolution and arithmetic precision. Holding the modulus fixed allowed a nonzero transverse pattern to freeze. Passing the conservation checks alone would have missed that failure.

**Prime factors.** A detector that reports only return to a marked point can recover the factors of a cyclic period. Suppose the period is 36. Try moving in blocks of two, then repeat with larger blocks as needed. The first block size that shortens the return period is its smallest prime factor. Repeating gives periods 36, 18, 9, 3 and 1. The factors are 2, 2, 3 and 3. All 128 clean cases passed. This is an externally controlled way to measure factors, with high pulse costs. It does not show that a physical system spontaneously computes a factorization.

# Which physical claims survived?

**Particles.** A localized oscillator can stay in place and keep time. Giving it a directional kick sometimes moved its peak. None of 102 trials met our criterion for sustained concentrated transport. A separate sine-Gordon model with known traveling solutions reproduced a collision and its relativistic energy relation. It already assumes a relativistic equation. The original arithmetic model still lacks a demonstration of moving particles.

**Gravity.** On a finite arithmetic network we made local energy change clock rates. A route that normally took four units took 6.208 near an excitation and 4.00004 on an offset route. Removing the reciprocal effect gave a similar delay while creating energy in the model. Energy measurements exposed the difference. In a separate wave experiment two probes were assigned the same local coupling. Their arrival times approached a common prediction. A probe with a different coupling passed the empty-space calibration and failed near the source.

These experiments demonstrate which extra ingredients can produce a shared travel-time law. They assume the coupling, the clock convention and the network. They leave open why all matter would couple universally, how gravity in three spatial dimensions would arise, and whether any microscopic computational theory describes nature.

# How to check the results

This study combines distinct synthetic models. The closed-path construction and the one-dimensional feedback test share a wave sector. The clock-rate coupling is an added hypothesis. The dimension, motion, modular field, clock, collision and prime tests have their own assumptions, specified below. The two-pulse comparison and the near coincidence search use the same dynamics with different preparations. They are dependent evidence. No astronomical observations or laboratory experiments were used.

From the extracted round6 folder run **python3 verify.py** with assertions enabled, Python 3.10 or later, c++ and clang++ supporting C++17. It regenerates all eleven datasets from source in temporary directories and compares them with the archived JSON. All eleven matched byte for byte on the build machine. Use **python3 build.py** with Pandoc and rsvg-convert to rebuild the document and archive. Results are exploratory and have not been peer reviewed.
