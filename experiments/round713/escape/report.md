# R713. The native adjacent pair radiates and builds an extended halo

In the larger runs a wave near the second harmonic transports energy beyond radius 2400. At the same time, energy accumulates much closer to the center. The pair's loss inside 150 overstates the amount leaving the simulated system. This distinction matters when using central persistence to define a localized object.

[Protocol](protocol.md) · Frozen score (`results.log`) · Shell and time checks (`comparison.log`) · [Reproduction notes](reproduce.md)

![Outward energy across the absorber onset in four domains](escape.svg)

## Prospective comparison

Keep the R669 native 125-field Gaussian preparation at energy about 14 with its original common perturbation. As in [R709](../../round709/halo/report.md) vary the location of a 400-wide cubic damping layer, now starting at radius 2400 or 3200. Each domain is an independent run with h=1, dt=.05. D is E150 loss using 100k averages around .25M and 1.25M. All currents below are signed transfers over that interval, including 4π. H and L count energies in the .81765 mass band near the second harmonic above and below the vacuum dispersion threshold .817707. Here the detector lies at the respective absorber onset.

| Preparation | Onset | D | Total crossing | Carrier | H | L |
|---|---:|---:|---:|---:|---:|---:|
| Adjacent | 2400 | .73713 | .45109 | .24352 | .20183 | .00498 |
| Adjacent | 3200 | .72643 | .46999 | .28176 | .18349 | .00373 |
| Selected | 2400 | .01278 | .18798 | .17438 | .00803 | .00485 |
| Selected | 3200 | .01074 | .18806 | .17762 | .00825 | .00127 |

**All frozen criteria pass.** H exceeds .10 for the pair and is 25.1× and 22.2× the selected value, above the required 3×. Its L is below .10 and half H in both larger domains. H differs by .01834 across domains and D by .01070, within the prespecified .08 and .12 tolerances. D exceeds .40 for the pair and stays below .15 for selected. The selected preparation still sheds appreciable energy from its outer cloud, mostly in the carrier band. For example, in the 3200 run the energy in the shell 150–400 falls by .2190 over the exact interval.

With both preparations losing energy through the distant detector, consider their difference. At 2400, the pair exceeds the selected total outgoing energy by .26310, of which .19380 (74%) is excess H. At 3200 the corresponding difference is .28193, of which .17524 (62%) is H. This exploratory subtraction compares two separately evolving solutions.

## Where the energy goes

The difference between incoming and outgoing integrated currents agrees with the directly measured change of stored energy in each shell. Here exact times replace endpoint means so the flux and storage windows coincide.

| Onset | Shell | Measured ΔE | Flux difference | L difference | H difference | Carrier difference |
|---|---|---:|---:|---:|---:|---:|
| 2400 | 400–1200 | .30257 | .30300 | .31936 | .00845 | −.02566 |
| 3200 | 400–1200 | .30238 | .30280 | .34160 | −.00159 | −.03656 |
| 2400 | 1200–2400 | .03614 | .03614 | .03535 | −.00196 | .00289 |
| 3200 | 1200–3200 | −.00316 | −.00315 | .00672 | −.00577 | −.00387 |

For the adjacent pair the near-equality of the first two measured entries is striking. The subthreshold current falls sharply across the 400–1200 shell. Only the sum over fields obeys this shell accounting exactly in the continuum. Nonlinear conversion can move energy between bands. Confinement beyond this time interval remains unknown.

At the absorber, H changes little under Hann weighting of each 100k block, from .20183 to .19179 and .18349 to .17750 respectively. This is a sensitivity check. The integrated amount declines substantially between the two halves of the experiment. At 2400 H falls from .14871 to .05312 and at 3200 from .13594 to .04755. The R692 light-band sideband in these measurements accounts for only .000044 and .000052, even though it grows across the two halves.

The peak frequencies (`frequencies.log`) are exploratory. The strongest above-threshold second-band peak near .8188 measured in the first five 100k bins at radius 400 follows the peak at the onset to within one FFT bin for both domains. Across all ten bins they agree within two bins in nine cases for 2400 and seven for 3200. Frequency spacing on the padded grid is .0000479. At either aperture peaks can broaden or switch. This comparison does not account for propagation time.

## Scope

The predictions were conditioned on the 400 and 1200 results and the early [R701 spectra](../../round701/native/report.md). Two larger domains are enough to show that the order of magnitude of the above-threshold wave survives this domain change. They do not establish convergence with respect to time, radial resolution, noise realization or angular perturbations. Nor do these runs prove that the halo will eventually return or that the wave will continue indefinitely. A useful next test is repeated shell accounting in consecutive later windows of the same large domains, particularly across the onset of late potential oscillations near 2.5M.
