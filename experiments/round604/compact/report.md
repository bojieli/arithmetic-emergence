# R604 · From point readings to future clock timing

The projected three-station method passed all five blind trials. It recovered the integer start, common gain, distance and both source multipliers while predicting timing on a later interval. The same test with just the two axial stations passed three cases and the positive axial station alone passed one. The reduced methods still met both timing thresholds on every trial. With waveform calibration from 20 earlier cases, either individual axial station passed all five.

**The center illustrates a limit and a useful distinction.** Left-right reflection makes the ordered input pair unidentifiable there. Yet one predeclared calibrated inversion using the center alone forecast timing within .01118 ppm and the matched correction within .00508 ppm in all five cases. It failed the ordered input test in every case.

## Experiment

A foreground A oscillator has two B sources at ±D. Each trial has independent complex initial multipliers L,R of the exterior k1 sector. Distance D is continuous in [262,288] excluding distances closer than 1 to 280. Each of 361 unit-spaced readings gives gain times X−1 in internal row 0, counter 0 at four fixed grid sites ordered by negative pole, center, positive pole and equatorial point. The poles lie at z=±40, and the equatorial point at cylindrical radius 40, z=0. Start time t400…520 and common positive gain .8…1.2 are independent hidden parameters. Data end by t880. Each probe subset uses only its specified channels.

The reference is the R596 matched clock rate over t900…1100, after same-scale uniform subtraction, kinetic term and incoming field evaluated on R88. Correction compares the reference minus predicted exterior contribution to a separate both-zero launch with the same D. The controls and trajectories are withheld until scoring. A matched j0 common shift, probe orientation, spatial and temporal scales, profile family, relative source placement and common gain are known design assumptions. This test supplies neither native detector dynamics nor a proof of universal clock behavior.

## Blind performance

The [primary method](../local/methods.md) subtracts the axial poles and subtracts the equatorial value from the axial mean, eliminating the common part. Its CPU templates retain degrees through eight. The secondary compact inversion ranks candidate starts from the dominant carrier before fitting the response waveform, detailed in [secondary.md](secondary.md). All maxima below are over five independent launches. The empirical methods used 20 prior axial records from R563, R572, R579 and R590. Those calibrations use multiple stations during training even for single-station inference. Timing coefficients remained projected in all methods.

| Method | Joint passes | D error | Complex error | Timing ppm | Correction ppm |
|---|---:|---:|---:|---:|---:|
| Strict thresholds | | 1 | .02 | .025 | .025 |
| Projected three stations | 5 | .19285 | .01291 | .00910 | .00736 |
| Projected axial pair | 3 | .10425 | .02068 | .01533 | .01360 |
| Projected positive pole | 1 | .08567 | .03763 | .01846 | .01276 |
| Projected compact negative pole | 0 | .09514 | .02943 | .01770 | .01760 |
| Calibrated positive pole | 5 | .00670 | .01864 | .01374 | .00985 |
| Calibrated compact negative pole | 5 | .00923 | .01081 | .00927 | .00957 |
| Calibrated compact center | 0 | .00022 | .69414 | .01118 | .00508 |

All rows recovered every integer start, gain error <.02 and relative gain error <1%. The three-station method had the largest gain error in the table, .00331. Extra predeclared variants appear in scores.csv (`scores.csv`). The raw three-station predictions use no fitted axial correction, though earlier axial measurements guided method selection.

| Case | True D | Start | True gain | R88 actual ppm | Projected three ppm | Calibrated negative pole ppm | Calibrated center ppm |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 265.3783 | 458 | 1.135681 | -0.078558 | -0.069454 | -0.074404 | -0.067381 |
| 1 | 273.4083 | 459 | 1.163523 | 0.03751 | 0.045086 | 0.046386 | 0.043576 |
| 2 | 281.39 | 482 | 1.191504 | -0.075377 | -0.067653 | -0.074409 | -0.072873 |
| 3 | 281.017 | 476 | 1.1519 | -0.260658 | -0.256739 | -0.251387 | -0.255867 |
| 4 | 275.3381 | 402 | 0.947211 | 0.109451 | 0.113302 | 0.113028 | 0.114399 |

## Why the center can predict timing without identifying the pair

Define u=(L+R)/2 and v=(R−L)/2. Swapping L,R leaves a center trace exactly unchanged and reverses v. The worst error over this indistinguishable pair for either ordered input is at least |L−R|/2 by the triangle inequality, between .384 and .606 for these five trials. Even allowing a swap, the largest complex error from the calibrated center fit was .694. The projected timing formula uses only Re u, Im u, |u|² and |v|². A post-reveal decomposition (`invariants.txt`) of the frozen estimates found maximum errors .00316 on u and .00275 on |v|². Keeping distance fixed at each estimated value and changing only these inputs to truth altered projected timing by at most .00292 ppm. The complex phase of v was poorly constrained. The alternative center fit imposing v=0 missed timing by up to .27743 ppm. This provides evidence for estimating the symmetric combinations directly. It does not show that all higher-order timing terms are independent of the phase of v.

A simpler frozen center-only carrier-frequency estimate using the leading static scaling underestimated D by 2.02 to 3.29 units. A quadratic prior calibration on the same frequency statistic reduced the maximum absolute D error to .776, with no attempt to infer either source multiplier.

## Integrity, numerical checks and reuse

The five public D260 replays reproduced earlier phases, positions and sampled shell fields exactly. The measurement kernel added one equatorial read to the unchanged evolution and extracted the other three values from its axial record. Initial placement verification recovered centers to 4.1e−6 on the h=2 mesh. Halving shell quadrature nodes or doubling the derivative step changed R88 rates by at most .000095 ppm and .000011 ppm. R80 and R96 scores differ appreciably from R88. The result is specific to its reference aperture.

The label commitment, protocol and forecasts are recorded in prereg.sha256 (`prereg.sha256`), secondary.sha256 (`secondary.sha256`), frozen.sha256 (`frozen.sha256`) and projection.sha256 (`projection.sha256`). Both geometry and compact forecasts were frozen before unsealing. The single-member archive reproduced exactly. Run `python verify.py` with NumPy and SciPy to check the files, recompute timing and regenerate scores. Use `python runfit.py` for the compact estimates and `python invariants.py` for the symmetric decomposition. Verification output (`verification.txt`) includes all variants, shell checks and reflection bounds. The projected templates and earlier labeled compact replays are retained. Source files also include exploratory development scripts. Only the frozen methods entered the blind comparison.
