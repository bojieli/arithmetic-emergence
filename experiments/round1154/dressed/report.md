# How much of the charge variation is reversible?

The [short test](protocol.md) passed on both graphs for both directions of secondary rotation. The [long prediction](long.md) at full amplitude failed for one of four preparations.

The [R1153 torque](../../round1153/mixed/torque.md) includes a leading contribution −5m²(r+1/2) Im(q z²) when the mean field is one. Split each mode at adjacent time levels into its two free rotation directions. For q these midpoint components are

    [(q_next+q)/(2cos(ω/2)) ± i(q_next−q)/(m dt)]/2,

where ω=2 asin(m dt/2). Use the corresponding second mass n and angle ν for z, with r=n²/m². For each product P of a q branch and two z branches, let δ be their signed sum of angles. Add to J the integral of

    5m²(r+1/2) dt Re(P) / [2sin(δ/2)].

Count both orderings when z branches differ. Under free temporal rotation the difference of successive midpoint real parts equals 2sin(δ/2) Im(P) at the center. This cancels the leading torque in that approximation. The formula changes only the measured quantity. It ignores spatial dispersion, higher interactions and changes of the background. Compare peak changes relative to the initial sum of absolute weighted modal charges.

At width 70 with equal amplitudes A/8 the peak through time 100 fell by factors 466.61 and 86.07 on the two graphs. Reversing the secondary rotation gave factors 554.13 and 64.77. Halving the step to .025 changed each factor by less than .1%. The frequency scan (`resonance.log`) explores a mathematical extension outside the allowed graph mixture. As n/m approaches .5, one denominator approaches zero in the continuum. At .501 the correction already worsens the peak in both directions. At .5 the finite step leaves a small denominator and a very large error.

| Launch | Original W70 | Second W70 | Original W80 | Second W80 |
|---|---:|---:|---:|---:|
| A, secondary .1A | 3.095 | 2.252 | 2.356 | .978 |
| A, secondary zero | 1.329 | .0535 | 1.273 | .0527 |
| A/8 each | 449.42 | 86.07 | 372.54 | 99.02 |

Entries give raw divided by corrected peak through time 8000 at dt=.05. Below one indicates deterioration. At width 80 on the second graph with .1A secondary the peak rose from 383 to 391 ppm. Starting with zero secondary amplitude makes other torque terms equally important and can worsen the result about nineteenfold. These data support an approximate correction for weak mixed waves under the tested conditions. They provide no exact conservation law.

Run `sh replay.sh` after [R1151](../../round1151/charge/report.md). Short results (`results.log`) · Long results (`long.log`). Long columns give graph, width, secondary ratio, amplitude divisor, two short peaks, two long peaks, gain and both signed means from 6000 through 8000.
