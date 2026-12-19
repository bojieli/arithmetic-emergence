# A 360-unit separation suppresses the late timing error in the full model

**The forward phase passes on both signs at both resolutions over the complete interval 0–3072.** With separation 360 the largest rate error including the two-clock difference was 284.49 ppm and the largest individual age error was .01758 or less. At separations 0 and 720 every driven record missed both limits. Raw ordinary phase became unreadable on every run, including rest. This transfer requires local field velocity and a calibrated forward projection.

## What transferred

The [protocol](protocol.md) and checksums (`freeze.sha256`) specify the transfer from [R1254](../../round1254/echo/protocol.md) before running these records. Use the [R1249 profile](../../round1249/exact/protocol.md) stationary in the reduced scalar-feedback equations, then evolve all 25 labels under the complete [original force](../../round1244/cycle/shell.cpp) in spherical symmetry. The original equations need not keep this launch stationary. No further adjustment to either frequency, profile or delay was made. At h=1 and .5 take dt=h/4. Continue the initial scalar Coulomb tail beyond 1024. Undriven references on the same grids run to 3104. The driven central records run through 3072 with sampling every .5.

Let F(t) be a quintic rise over 112–208 and a fall over 368–464, unit height between the two. Set the empty central scalar to 1±.01[F(t)+F(t−L)]. The initial value and momentum of the incoming spherical wave implement the cycle, with no later driving. Its integrated clock offset is ±5.12 for all three delays. L=0 reproduces a single ±.02 cycle. L=720 controls for splitting the input into two smaller, separated waves. L=360 was chosen using the slow response of the reduced system and preserves the cancellation predicted there. The half-period interpretation concerns a possible physical mechanism. These three cases do not determine the entire response kernel or an optimal delay.

## Actual signs and the rate test

Use q, the complex ordinary or central projection at the first radial site. The forward signal is (q+i q̇/m)/2 with the same two vacuum masses as R1254. Its negative phase is inverted against the matched unforced record by monotone cubic interpolation, without extrapolation. Subtract the prescribed empty scalar integral from each indicated age. The pair residual is the difference of those residuals. Score both the maximum absolute age (.05 limit) and maximum absolute secant error (500 ppm) across every qualifying interval of predicted duration at least 32. [score.py](score.py) reuses R1254's short-secant search exactly. A secant spanning at least 135 half-unit steps splits into two qualifying subintervals because every step advances by at least .489. Its slope is a weighted mean. Repeated subdivision suffices for an exact discrete maximum. This is a statement about the sampled endpoints.

| h | Delay | Positive peak ppm | Negative peak ppm | Worst individual age | Worst pair age | Worst terminal individual |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 706.95 | 698.71 | .15543 | .06666 | .11771 |
| 1 | 360 | 284.49 | 279.66 | .01757 | .01457 | .00887 |
| 1 | 720 | 611.14 | 598.83 | .12876 | .06344 | .08411 |
| .5 | 0 | 696.42 | 692.31 | .15615 | .06647 | .12007 |
| .5 | 360 | 283.82 | 278.83 | .01690 | .01431 | .00779 |
| .5 | 720 | 605.48 | 591.09 | .12966 | .06327 | .08673 |

Rate columns include the pair. Age columns maximize over signs. From 1200 to 3072 the largest rate at 360 is 239.96 ppm. See all scores (`scores.csv`) and summary (`summary.txt`).

## Prospective late response

Take half the difference between the two signed residuals, with laboratory time in the denominator. The predeclared test asks whether the ordinary late RMS age at 360 is below .2 times both controls on each mesh. It is .090 and .108 times the two controls on the coarse grid, .078 and .093 on the finer grid. Peak values below use exactly 32 laboratory units, separately from the all-interval gates above.

| h | Delay | Ordinary RMS age | Ordinary ppm | Central ppm | Pair ppm |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | .059324 | 483.68 | 286.87 | 575.89 |
| 1 | 360 | .005343 | 120.35 | 107.72 | 185.15 |
| 1 | 720 | .049621 | 475.17 | 263.24 | 495.26 |
| .5 | 0 | .059934 | 478.70 | 278.75 | 570.26 |
| .5 | 360 | .004670 | 117.70 | 107.37 | 184.18 |
| .5 | 720 | .050197 | 469.92 | 249.47 | 495.73 |

The reduced h=.5 calculation at 360 gave .002902 ordinary RMS and 74.95, 97.34 and 167.57 ppm in the three channels. The preference for that delay transfers more accurately than the predicted residuals. The full h=.5 sign-even late error at 360 reaches 72.90 ppm or less over all eligible intervals. The individual-sign results thus matter independently of the odd response.

## Raw phase failure and controls

First invalid ordinary raw sample times, ordered positive then negative in each driven column. An invalid step is outside (0,π) or has amplitude ≤.05 of launch.

| h | Rest | Delay 0 | Delay 360 | Delay 720 |
|---:|---:|---:|---:|---:|
| 1 | 2731.5 | 2646.5 / 2736.5 | 2646.5 / 2816.5 | 2646.5 / 2768.5 |
| .5 | 2539.5 | 2838 / 2880 | 2806 / 2656.5 | 2838 / 2880 |

Phase checks (`phase.csv`) exclude these inversions. Failure times vary appreciably with grid. The forward signal remained above .615 of initial amplitude with phase turns between .149 and .217 radians. Radius-24 nonneutral energy at 360 stayed above .665 of launch and .670 of current energy on both grids. Neither a claim of persistent equilibrium nor a unique phase standard follows. This is a finite-duration test of a prepared radial clock with access to field velocity and an independent rest history.

Energy and launch checks (`checks.csv`) show relative total energy drift below 3.12×10⁻⁶ coarse and 1.98×10⁻⁷ fine. Lag-zero and rest launch channels, projected velocities, mean and nonneutral energies match the shorter [R1251](../../round1251/stationary/protocol.md) archives within 1.1×10⁻¹² across their common times. Run sh replay.sh for saved records or sh replay.sh full to repeat the 14 local evolutions. Saved replay passed. Files occupy about 14 MB.
