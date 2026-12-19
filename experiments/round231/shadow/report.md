# Energy accounting in the interacting field improves under refinement

**A correction derived from the update rule brings the remaining imbalance down to 6–18 parts per billion of the energy transferred to nonuniform ordinary waves at refinement 8.** For these smooth launches, halving the spacing and time step together reduces the imbalance by almost sixteen. A separate five-site example still excludes exact conservation of this proposed energy.

![Results for moving packets and six preparations under refinement](shadow.png)

## What the experiment asks

A field on a periodic lattice has a real ordinary component and two complex internal harmonics. An initially isolated harmonic can generate ordinary waves. The oscillating coefficients in the microscopic equation allow work on the field. A positive energy of unperturbed waves is available from the free four-step dynamics. Once the waves interact, this sum changes. How much of that change can be accounted for by a physically specified interaction term?

The [earlier calculation](../../round198/ledger/report.md) added a nonlinear potential, averaged over the four phases at the time-centered position. It left a residual proportional to the square of the step. We wrote the complete four-step update in symmetric canonical coordinates and matched the Taylor coefficients of a continuous Hamiltonian flow through cubic order in step size. This fixes the next energy correction, involving the potential gradient and curvature. The [derivation](derivation.md) subtracts the free part of this correction because the exact free generator already includes it. No coefficient is estimated from the energy histories. We changed only what was measured.

## Tests with moving waves

The six primary preparations combine three moving launches with two interaction stencils. Two launches contain harmonic 2 at wave numbers .33 and .68. The third has separated packets of harmonic 2 at .61 and harmonic 1 at −.35. All use coupling .064 in a slab of period 160 along each visible direction. The initial ordinary component is zero. At refinement n the grid spacing and time step are both .2/n. The experiment measures each candidate's largest absolute excursion from launch at intervals of .8 through model time 40. Its two comparison scales are the maximum nonuniform ordinary energy and the maximum change of the internal harmonic energies. A spatially uniform field can also carry kinetic energy. Its contribution is counted separately throughout.

All six primary preparations exceeded the [specified](protocol.md) 30-fold improvement threshold at both n=4 and n=8. The gains ranged from 1,146 to 2,267 at n=4 and from 4,555 to 9,027 at n=8. Reversing the correction sign made the residual at least 2,291 times larger at these refinements. Truncating the free generator at the same order as the interaction yielded errors 15.8–147.4 times larger than retaining the exact free generator at n=8.

The measured exponents from the ordinary-wave scale ranged from 3.966 to 3.984 on doubling from 2 to 4, then from 3.991 to 3.994 on doubling to 8. All twelve met the prior interval [3.5,4.5]. At n=8 the remaining imbalance was $5.97\times10^{-9}$ to $1.77\times10^{-8}$ of the ordinary transfer and $1.74\times10^{-8}$ to $3.53\times10^{-8}$ of the internal energy change. The transfer itself was only 0.029–0.261% of the initial energy. Comparing to that smaller scale matters.

The uniform kinetic peak was 6.82–9.37% as large as the nonuniform ordinary peak at n=8. At the final time all six had positive accumulated outward energy flux across radius 24. This flux accounted for only 51.6–76.6% of the nonuniform exterior energy measured by the local balance. The moving sources also generate waves outside that radius. Counting all exterior energy as radiation through the surface would overestimate the flux.

## Controls and limits

Strengths .012 and .152 and a halved single-packet amplitude all passed the same improvement and sign tests at n=4 and 8. The longer two-packet runs through time 80 on a box of period 208 retained gains above 5,279 at n=8. All eight reference launches reproduced the previous free and centered energy samples exactly. In the four uncoupled controls the correction vanished and relative spectral drift stayed below $1.61\times10^{-15}$. At n=8 the primary corrected excursions divided by launch energy were at least 1,520 times this free drift.

All 72 scheduled cases completed. No corrected imbalance exceeded 0.016% of either transfer scale. At n=16 the six extra packet trials gave gains of 18,970–41,313, residuals of 0.33–1.06 parts per billion of the nonuniform transfer and apparent orders of 4.06–4.22. These runs had no matched n=16 free control. The smallest excursions were only 1.34 × 10⁻¹³ of launch energy, so small departures from fourth order warrant caution.

Across all runs the launch calibration differed from the spectral detector by at most 7.56 × 10⁻¹³ in relative terms. Relative action drift was below 5.52 × 10⁻¹³. The local work and transport accounts agreed within 2.65 × 10⁻¹⁴ of starting energy and 8.92 × 10⁻¹¹ of nonuniform transfer where that transfer was nonzero. The maximum scaled field bound was .306.

For the [independent five-site counterexample](../../round198/ledger/exact.md) at n=4 and coupling .032, the interval calculation (`cell-certified.json`) bounds the original four-tick change near $8.45822817\times10^{-11}$ and the improved change near $1.49911371\times10^{-13}$. Both intervals exclude zero. Independent high-precision directional differences confirm the result. This rejects exact conservation of this particular corrected expression. It does not establish a general impossibility theorem.

The smooth launches, fixed observation interval, periodic coefficients and reduced slab delimit the result. An expansion in step size at fixed spatial operator need not control waves at the grid scale. Near conservation through time 40 cannot establish exact time-translation symmetry or an emergent physical energy law.

[Reproduction instructions](replay.md) · Raw schedule (`schedule.json`) · Scored records (`results.json`) · Vector figure (`shadow.svg`)
