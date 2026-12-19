# One path, two incompatible explanations of multiplication

**Discriminating example.** For a rectangle of width 3.25 and height 4, two proposed devices give exactly the same mean of 13. One always returns 13. The other returns 12 or 16, and never 13. Distinguishing the mechanisms requires the distribution or a controlled displacement. The calculation below connects a lattice winding to a continuous area without identifying them on individual trials.

## Construction

Traverse a rectangle from zero up by b, right by a, down by b and back. Use clockwise sign. Give two detectors exactly the same closed polygon γ, with no operand labels.

1. A geometric integrator returns $A=\oint y\,dx$. On the rectangle this is ab. It agrees with the discrete path accumulator in the area chapter.
2. Place one simple phase defect at each point of the unit square lattice shifted by U. On the measurement curve sample the complex phase $F(z)=\prod_p (z-p)/|z-p|$. For any bounded experiment use a finite patch covering the whole bounding box. Defects outside it contribute zero net winding. The decoder takes the negative total unwrapped phase change divided by $2\pi$. It returns $W_U=\sum_{p\in\mathbb Z^2+U}w_\gamma(p)$, with clockwise winding $w_\gamma$ and a null result if a defect is on the path. This last identity follows by multiplying unit complex numbers and summing lifted arguments. No count of enclosed defects enters the phase decoder.

For the first test the lattice is an 8 by 8 patch centered at the origin, U=(1/2,1/2). Sweeps are confined to its usable region except for the deliberate outside control. The phase texture is prescribed. It can be viewed as the phase of a complex polynomial with simple roots at the prescribed defects. This is not a derivation of a spontaneous vortex lattice from Maxwell dynamics.

## Why averaging erases the difference

**Proposition.** For any closed polygon, including retraced or self-intersecting paths, if U is uniform on the unit square, then

$$
\mathbb E_U W_U=\int_{[0,1)^2}\sum_{m\in\mathbb Z^2} w_\gamma(m+u)\,du
=\int_{\mathbb R^2} w_\gamma(z)\,d^2z=\oint_\gamma y\,dx .
$$

Only finitely many summands can be nonzero. Translated unit cells tile the plane, giving the middle equality. For the last, connect an auxiliary point to all vertices to form an oriented triangle fan. Interior edges cancel as chains. Winding and the line integral are both additive, and for one triangle each integral equals its signed area. Defects on edges form a set of offsets of measure zero. The result needs a full covering patch and uniform translation, not statistical independence between different defects. There is no claim that every polygon has the same variance.

For a positive axis-aligned rectangle with side lengths a,b and fractions f,g, each axis count is the integer part plus a Bernoulli variable of parameter f or g. The two shifts are independent, so their product has variance

$$
a^2g(1-g)+b^2f(1-f)+f(1-f)g(1-g).
$$

Thus a=3.25,b=4 gives 12 with probability 3/4 and 16 with probability 1/4. The variance is 3. Uniform translations of an exactly 3 by 4 rectangle give 12 almost surely. Testing only integer examples can conceal both the difference in mechanisms and the difference in precision.

## Numerical predictions and controls

DUALFIGURE

- All 81 pairs from −4 through 4 agreed for aligned rectangles. The 161-point width scan at height 4 gives A=4a and W=4 times the nearest integer width. The singular widths 2.5 and 3.5 are recorded as undefined. Sampling exactly a phase zero does not define a winding.
- At 3 by 4, move each vertex independently by up to 0.3 on each axis. The straight-line interpolation stays in edge strips clear of all half-integer defects. Of 128 seeded paths, W remained 12 in all 128 at 128 phase samples per edge and bounded angle noise of 0.15 radians. A ranged from 10.127 to 14.100 and rounded to 12 in 49 cases. At eight samples per edge, none of the winding answers was correct. This is a measurement failure, not a change of topology.
- Removing one enclosed defect left area 12 but changed winding to 11. Conjugating the field changed it to −12. Moving beyond the finite patch or using a constant field gave zero. Reversing traversal changed both signs.
- An independent ray-crossing decoder used a 64 by 64 midpoint grid of offsets per path. Rectangular moments exactly matched theory at the chosen binary fractions. For a distorted quadrilateral the measured offset average was 11.85254 versus area 11.85275. For a self-intersecting bow the average was 1.49219 versus 1.5. Quadrature error is expected at jump boundaries. For six paths and 20 further random offsets per path the phase and ray decoders agreed on all 120 certified trials. The ray test uses only sites in the bounding box, which can change the local phase but not net winding. Grid points landing exactly on an edge use a half-open counting convention in that quadrature alone.

**Sampling certificate.** For an edge of length L, N equal intervals, minimum distance $d_p$ from that full edge to each site, and angle error at most η per point, a sufficient condition is

$$
(L/N)\sum_p d_p^{-1}+2\eta<\pi .
$$

The derivative of each argument along a unit tangent is bounded by inverse distance. Under the inequality no increment crosses the wrong branch, and noise telescopes around the loop. Certification uses known defect positions. A real apparatus would need independently bounded locations, phase error, and field gradients. Vortices arbitrarily near the path require finer sampling. Lack of a certificate does not imply an incorrect answer.

## Proposed blinded discrimination

Synthesize or independently map a grid of singly charged phase defects. Use a phase-sensitive reader and independent position metrology. On the same closed scans record the phase winding and analog area. Reserve half-integer-edge scans for singularity checks, not scoring. Use the 3 by 4 rectangle as calibration only. For the primary test translate the lattice by a hidden uniform horizontal offset with vertical offset fixed at 1/2 and scan a 3.25 by 4 rectangle. Use 200 independently assigned offsets. Record the unrounded area and full distribution of winding, including invalids. Under the ideal lattice model the number of 16s has a Binomial(200,1/4) law. The ideal analog output has no such fluctuations. A sharper paired test uses offsets (1/8,1/2) and (5/8,1/2), predicting respectively 16 and 12, with 13 on both analog channels. Randomize the order, remove timestamps, and calibrate position error below 1/16 of the pitch. This keeps both paired paths clear of the nearest defect if the stated bound includes root drift.

Predeclare the joint calibration error budget. If the position and sampling certificates hold, a single inconsistent winding rejects this ideal defect model for the apparatus. Otherwise report uncertified trials separately. Never discard near-boundary failures before estimating the distribution. A finite lattice edge, correlated offsets, phase singularities missed by reconstruction, or a saturating integrator each gives an alternative explanation. The trial design is proposed, not performed or registered.

Reproduce with python3 dual.py and python3 offsets.py. Files width.csv, jitter.csv, dual.json, offsets.json and the two scripts accompany the study.
