# R709. Trial of second-harmonic escape at larger radius

Moving the absorber from 400 to 1200 **increased** the native pair's E150 loss from .7596 to .8506. Through 400 the same total second-band energy passed within .03% across the two runs. Its partition above and below vacuum threshold changed radically. An estimate that relocates the boundary while holding the field fixed at 400 misses this feedback. [R701](../../round701/native/report.md) correctly identified a sensitive channel. The [prospective forecast](protocol.md) failed.

## Signed fluxes and losses

Use the native R669 original radial fields and fixed noise realization, dt=.05 and h=1. The 400-onset run matches every archived E150 sample through 1.30M within 4.2e−11. The second run extends the same data by zeros, and delays damping until 1200. Both use 400 units of cubic damping. The two matched orientations each undergo this comparison. Measure integrated outward energy from .25M to 1.25M including 4π. Use the .81765 band at z=1 for the second harmonic, represented by its negative frequency, the .41563 band at z=2 for the carrier, and the .35944 band around absolute frequency .407 for the [R692](../../round692/pair/report.md) check. H and L select the second harmonic window above and below the leapfrog vacuum threshold .817707. The whole band includes a small out-of-window residual. The signed flux at one radius includes inward returns and temporary storage farther out.

| Preparation | Sponge onset | Radius | Total | Carrier | Second band | H | L | R692 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Pair | 400 | 400 | .89916 | .21929 | .68168 | .02660 | .65480 | .0000661 |
| Pair | 1200 | 400 | .91057 | .22996 | .68183 | .25348 | .42831 | .0000495 |
| Pair | 1200 | 1200 | .72399 | .31402 | .41002 | .25677 | .15294 | .0000492 |
| Selected | 400 | 400 | .08362 | .06950 | .01423 | .00297 | .01126 | .00000030 |
| Selected | 1200 | 400 | .17774 | .17222 | .00562 | .00373 | .00189 | .00000039 |
| Selected | 1200 | 1200 | .18041 | .17394 | .00626 | .00381 | .00245 | .00000039 |

The forecast fails jointly. At r400, H exceeds the selected value by factors 8.96 and 68.0 and the R692 channel by factors 402 and 5124. It falls short of .10 for the short domain, passing the first gate only for the larger one. The L ratio .654 of its short value exceeds the predicted upper bound .5. Endpoint-mean losses inside 150 for the selected runs were .05225 and .01945, within the predicted .10. The pair losses increased by 12%, opposite to the predicted decrease of at least 15%. Damping onset is therefore consequential even if the orientation ranking survives it. The comparison of the two short-domain E150 losses was already known when setting the criteria.

The second band accounts for 82% and 85% of the pair's integrated outward flux at 150 using rectangular blocks. Exact-endpoint E150 losses differ from block-mean losses, especially for selected preparations. At onset 1200 the selected E150 net flux is −.02585 while the smoothed endpoint loss is +.01945. Strong temporal fluctuations in the fundamental complicate short-interval inference.

## What changed when the layer moved

The short-domain r400 flux was mostly subthreshold in the second band. Moving the layer increased H by 9.53× there. R701 had suggested an almost unchanged H in a fixed-displacement exterior calculation at earlier times. The full dynamics can change the displacement, local field and mode composition before the wave reaches the detector. The R709 intervention also changes the damping of the massless component and the domain size, so its effects cannot be assigned uniquely to a reflected second harmonic.

The pair's wide-domain energy between 400 and 1200 increased from .207161 to .393708 at the actual endpoints. The integrated flux difference predicts +.186577 compared to +.186548 measured. The subthreshold harmonic's contribution to that current difference is +.27537. The carrier contributes −.08407 and H contributes −.00329. The full balance includes small remaining channels. Current components separately need not equal stored energies in nonlinear fields. The aggregate agrees. Over the last two 100k bins the same subthreshold current difference changes sign and removes .14837 from that shell. This is consistent with a dynamically exchanging halo. See shell accounting (`shell.log`).

The pair's H at 400 in the larger domain is .25348 rectangular and .26655 Hann weighted. L changes from .42831 to .32273. A Hann-only evaluation would put its ratio to the shorter domain just below one half, crossing the second forecast threshold. The rectangular weights in the protocol compute the full interval's net current. Tapering the same adjacent blocks downweights parts of it.

The main native loss over this interval therefore differs sharply from the small light-band sideband of R692. Moving the damping radius changes the inferred partition enough that a further two-domain test at 2400 and 3200 was set up in [R713](../../round713/escape/protocol.md). Even an outward crossing above the vacuum threshold is a finite-radius measurement.

[Protocol](protocol.md) · Scoring (`results.log`) · [Reproduction](reproduce.md)
