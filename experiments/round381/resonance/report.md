# The two clock species convert at different rates

A near frequency match is ineffective when reflection symmetry forbids the coupling. This happens for the first species in the seven-term canonical rule. For the second species, the nearest band couples strongly. In weak waves this explains a large difference in the generated second harmonic. The finite-time energy in that harmonic can return to the carrier. It is not a decay rate.

## Prediction

Take a uniform background S and a real wave consisting of A u(x) exp[i(2πrz/5 + kw − ωt)] and its conjugate. Here z is the counter, w is the ordinary longitudinal axis, x has period five, and the wave is uniform in y. The cell vector u has unit norm. In this subspace M is the five-cycle operator

    M_r(k) = [diag(4−2 cos(2πrx/5))−U−Uᵀ]/8
             + [1−Σ_J W_J cos(Jk)] I/4

where U is a one-site shift. All seven lengths J are ±1 modulo five and their weights sum to one. The lowest eigenvalue μ gives ω² = (1+S)² μ + G(k), with G(k) = h/25 + h²/300 and h = 2−2 cos(5k). For each eigenpair (ν,v) at (2r mod 5, 2k), let Ω be the corresponding frequency.

Expanding the force gives the quadratic term −(1+S)[q Mq + M(q²)/2]. Consequently the doubled-frequency amplitude b obeys at leading order

    b″ + Ω² b = −A² C exp(−2iωt)
    C = (1+S)(2μ+ν) 〈v,u²〉/2.

For zero initial b and b′ the predicted amplitude is the convolution of this forcing with sin(Ωt)/Ω. We sum |b′|² + Ω²|b|² over all five output bands, divide by 2ω²A², and average at integer times 80 through 160. The stored strength further divides out A², which cancels in the species ratio. Equal A means equal wave coefficients. Initial energies differ.

The cell operator commutes with x→−x. Its ground vector is even by uniqueness and positivity. Squaring preserves this parity, so an odd v gives C=0 exactly. In fact the full uniform-y, even-x evolution preserves even parity. For species 1 at S=k=0 the closest doubled band is third in order of increasing frequency, with Ω−2ω = −.027457 and odd parity. For species 2 the fourth band has Ω−2ω = −.013604 and even parity with |C|=.099152. It takes 99.02% of the calculated doubled energy. Omitting this band in postprocessing leaves a species 2 to species 1 ratio of about 1.07 instead of 108.61. The modular arithmetic fixes which sector to examine, reflection fixes the zeros, and the chosen dispersion and overlaps fix the numerical enhancement.

## Independent nonlinear checks

The prediction used no fitted parameters. A real site evolution reduced to x and h=(jw+8rz) mod 40, with k=2πj/40, uses RK4 and the full nonlinear force. If only a subset of h is attained, the unused cosets represent additional phase launches. The Fourier readout averages over those phases. Across 16 combinations of two backgrounds, two species and four momenta, the largest relative error in the conversion coefficient was 2.02×10⁻⁶ at A=.00005 and dt=.04. At S=0 the predicted species ratio at rest was 108.61458 and the measured ratio was 108.61445. At k=π/20, π/10 and 3π/20 the measured values were 88.29, 4.61 and 1.80. At S=−.1 they were 74.93, 4.32 and 1.76 with 97.33 at rest. The crossover below ten occurs first at π/10 on this grid. Ten is a reporting threshold. There is no evidence of a ranking reversal here.

A separate leapfrog solver evolved a Gaussian packet along 640 longitudinal sites with periodic x and all five counter values. It averages every ten time units from 80 through 160 and sums all longitudinal momenta in the doubled sector. With A=.0015 and dt=.05 the ratios at k=0, π/20 and π/10 were 108.11, 84.20 and 5.71. At rest, the absolute conversion fractions were approximately .00000208 and .000225, with 99.05% of the second species conversion in its fourth band. At A=.003 and dt=.1 the ratios were 108.63, 84.83 and 5.76. Both amplitude and step changed in this pulse control. The plane-wave checks varied those parameters independently.

## Relevance to the clocks

In six archived three-dimensional R379 comparisons, the global doubled action proxy 2B/A(0) averaged over ticks 80–160 was 8.94–9.49 times higher for the second species at standard launch amplitude and 2.71–3.67 times higher at 120%. Over ticks 210–420 the ranges were 7.45–7.95 and 5.92–7.88. These measurements lack a band decomposition and use unequal carrier profiles. The strong second clock also fails stationary retention. A three-dimensional packet includes transverse momenta and can populate channels excluded for periodic x and uniform y. These data support the direction of the asymmetry. They cannot identify its cause quantitatively. A direct next check would record all five x residues at the core and project the doubled counter field onto the fourth band with a transverse momentum correction.

Run bash test.sh archive, bash test.sh wave and bash test.sh pulse on a machine with ssh cloudml. Logs are archive.txt, wave.txt and pulse.txt. The exploratory scan uses bash test.sh scan.
