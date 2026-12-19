# R344. Does linear stability select three spatial dimensions?

**It sets an upper bound of three for the proposed coefficients and equal weight per axis. Two dimensions pass too.** Changing only one weight, without changing the range of the rule or any terms through sixth order in the gapless dispersion, raises that bound to four. A more restrictive condition gives a different answer. If increasing the graph stiffness must always increase the oscillation frequency, the proposed rule passes in two dimensions and fails in three.

The test concerns linear fluctuations around the free background. It does not examine nonlinear stability or supply a rule for which graph forms.

## Why the fourth axis fails

The graph has two axes X,Y whose unit square advances a counter modulo five, and D−2 additional commuting axes. In every direction the law uses a positive stiffness built from the five-step difference and a corrected one-step difference. Denote the sum by Y (distinct from the name of the second axis). The new frequency calculation first applies

    P_h(Y) = Y − .00333398218 Y² + .00000440662620 Y³ − h Y⁴.

Here h is the quartic coefficient magnitude, not the tick duration. The proposed value is .00004. The four-tick recurrence has its first instability at P≈14.582614. Negative P also causes exponential growth. For this choice P reaches only 12.753912 before it turns downward and crosses zero at Y≈28.325887.

The [spectral bound](methods.md) is exact for all five counter characters collectively. In D dimensions at refinement n the largest Y is

    D (7.307182939 + .785866639/n²).

The neutral mode alternating sign at each step attains the bound on even periods. Thus 3D stays below the zero crossing even at n=1. In 4D the top exceeds it even as n→∞. At n=1 the 4D alternating mode has P=−14.90093, with half trace 10.2311 in place of a cosine. The failure survives refinement and larger boxes.

## Which choices change the bound?

* **One coefficient.** Set h=.0000259. The 2D, 3D and 4D graphs are stable at every refinement. The peak P=14.564716 is close to the first instability. The [allowed interval](methods.md) for h in four dimensions is narrow. Five dimensions fail for every h at fixed lower coefficients.
* **Total weight.** Multiplying Y by 3/D preserves the 3D law and stabilizes any number D≥2 of these axes. This changes the uncalibrated low-frequency speed per axis. A choice about which physical units or weights are held fixed matters.
* **Larger range.** A local degree-nine polynomial preserves even the specified Y⁴ term and is strictly increasing on the entire spectrum through D=4. The price is a longer stencil. Agreement at low momentum does not fix the maximum dimension or the ordering of the frequencies.

No quartic in this family simultaneously gives strictly increasing frequency and stability in 3D at all refinements. Stability requires h>2.57954×10⁻⁵, while positive slope at the n=1 endpoint requires h<1.47761×10⁻⁵. Requiring a monotone response would therefore favor two axes among the admissible D≥2 for the original choice. The microscopic dynamics provide no such requirement.

## A measurable distinction at one position

Launch a delta uniform over the five counter values. At that position ask what fraction of its local spectral weight lies within angular distance δ below the highest four-tick frequency. The full neutral branch contributes, including every folded spatial momentum. This test requires access to the high-frequency part of the return spectrum.

In 3D the original P turns at Y≈17.69285. An entire surface of momenta shares the frequency maximum at θ≈2.921622 radians. The frequency changes quadratically in displacement normal to that surface. A window of width δ therefore receives weight proportional to √δ. In 2D the same turning point is out of reach. Only an isolated maximum contributes, giving weight proportional to δ.

The fine-grid measured exponents at n=1 were **0.50013 in 3D and 1.00102 in 2D**. At n=4 they were 0.49988 and 0.99913. The strictly increasing degree-nine control gave 0.99894, 1.49995 and 2.00014 in 2D, 3D and 4D at n=1. The counts (`edges.txt`) use periodic momentum grids and the exact spectral projection at the launch position.

This is a test of the high-frequency law. A square-root edge alone cannot identify three dimensions. For example h=.000058 brings the turning point inside the 2D band at n=1 while keeping 3D stable. With total-weight normalization, the same turning surface is accessible in all D≥2. The measured edge is sensitive to the polynomial and to the bandwidth available to the observer.

[Protocol](protocol.md) · [Derivation](methods.md) · Coefficients and checks (`values.txt`) · [Replay](replay.sh)
