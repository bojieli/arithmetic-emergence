# Axial concentration during feedback and a three-dimensional obstruction

At delivery time 39.3, the 75 feedback continuations in R178 retained **50.888–50.899%** of their projected intensity in the axial interval |W|≤4 and **50.976–50.979%** of their signed charge there. Extending the same transverse tile by exact repetition across a physical box of side 120 puts at most **0.178%** of the total projected intensity inside a radius-four sphere at the origin. The feedback experiment demonstrates axial concentration. Its own geometry prevents using exact repetition to obtain a compact three-dimensional receiver.

## What was measured

R177 and R178 contain one five-by-five transverse tile with five counter states per site and axial period 120, pitch 1/40. The receiver starts with an axially compact cosine-squared displacement, radius 26.2, phase parameter 34 and zero carrier momentum. It is driven by operand pulses, including a possible intervention at 34.5. In the archived arrays, each trial stores the initial interval and three continuations. [geometry.py](geometry.py) reads the axial ratios in columns 5 and 6 (zero based) of rows at 29.4, 30.3, 38.4 and 39.3. These are the total signed second-character charge ratio and the squared projected clock coefficient ratio, summed inside the interval and normalized by their respective totals. The three branches are correlated by construction. R177 tested five input pairs and R178 tested 25. We keep the omission and alternative input branches. geometry.json (`geometry.json`) gives the separate ranges at all four times. The archived records are copies from the two studies. The copied readout source records the original column definitions.

## Geometry bound

In a 120³ periodic box the 5×5 tile fits 960 times along each transverse dimension. If all initial fields, noise and controls repeat on this tile, the single-tile equations produce the repeated solution because the counter shift is periodic in x modulo five. A sign-alternating background does not alter the squared magnitude of a repeated charged deviation. At any fixed W, a disk of radius 4 around a lattice point can contain only those transverse offsets with i²+j²≤160². For one residue pair (a,b) modulo five, let N(a,b) count the integer points in this disk satisfying i≡a, j≡b. Direct enumeration gives maximum 3222 over the 25 pairs. Changing the center to a different lattice point permutes the residue classes. Therefore for every nonnegative repeated intensity the disk contains at most

    p = max N(a,b) / 960² = .00349609375

of the intensity in that slab. The same bound applies to a projected coefficient counted once per tile, or to the expansion of a projected coefficient onto the tile's mode, since each gives a nonnegative periodic pattern. A ball is contained in this disk crossed with its axial interval. At the fixed origin its fraction is bounded by p times the axial fraction at the same time. Using the maximum observed R178 projected axial ratio .5089903733925855 yields .001779478064 as an upper bound after rounding up. At arbitrary continuous centers, disjoint squares of side .125 around the repeated points fit in a disk of radius 4+.125/√2. Thus π(4+.125/√2)²/120² bounds the fraction for every translated ball, even off the lattice. No positivity assertion is made for signed charge. Failure of intensity alone suffices to fail the joint concentration rule.

## Necessary change to escape the bound

Let F be the repeated field in the norm defining the intensity, normalized to one, and let Π project onto the ball. Suppose ‖ΠF‖²≤q<.5. Any nonzero field G with at least half of its own squared norm inside has ‖ΠG‖≥‖(1−Π)G‖. The reverse triangle inequality in these orthogonal subspaces shows

    ‖G−F‖² ≥ (‖ΠG‖−‖ΠF‖)² + (‖(1−Π)G‖−‖(1−Π)F‖)².

The right side is bounded below by the squared distance from the point (‖ΠF‖,‖(1−Π)F‖) to the half-plane whose first coordinate is at least its second. Consequently ‖G−F‖/‖F‖ ≥ (√(1−q)−√q)/√2. With p alone this is .66406 to five decimals. At the R178 delivery point it is .67665 to five decimals for the projected field. This is a necessary change at the observation time. It is not a lower bound on the size of an initial perturbation without a stability estimate. It does not exclude a genuinely transversely localized preparation.

The companion d=2 three-dimensional Gaussian study uses a different launch, no drives, and samples at 39.2 and 39.6. Those records cannot bound the intervening time or the d=8 driven case. The geometric statement above uses the actual d=8 delivery measurement and the assumption of literal transverse repetition only.
