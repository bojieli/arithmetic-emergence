# Changing the balance between two oscillations at fixed delay

## Prospective design

Keep the [R1255](../../round1255/nativeecho/report.md) steering-free 25-label radial protocol and the candidate delay 360. Compare two different compositions with lag controls 0 and 720. The [protocol](protocol.md) and freeze (`freeze.sha256`) precede both launches. For each, [profiles.py](profiles.py) solves the [R1249 stationary equations](../../round1249/exact/exact.py) with new constraints on the radial integrals of squared amplitudes. The input is an equilibrium of the reduced scalar feedback system. We evolve the full original interaction, where these states need not be stationary. The two squared norms are ∫r²A²dr for the ordinary and central modes, in that order.

| Ratio | Ordinary norm | Central norm | Launch frequencies | Mean deficit at center |
|---|---:|---:|---|---:|
| 2:1 | 13.578269 | 6.789134 | .389905, .339253 | .116012 |
| 1:2 | 6.789134 | 13.578269 | .394610, .342884 | .092278 |

Integrated checks (`profiles.txt`) give the same sum 20.36740326 and relative deviations below 7×10⁻¹³ from the prescribed individual norms. These constraints do not hold total energy or the vacuum profile fixed. The different self-consistent mean wells are part of the intervention.

The empty central scalar is 1±.01[F(t)+F(t−L)], with quintic rise over 112–208, plateau and fall over 368–464 in F. Both cycles have the same sign. The integrated offset after return is ±5.12 at every lag. The full model evolves from this incoming scalar and the two amplitudes above. Each ratio and mesh has a matched undriven reference through time 3104. Use h=1 then .5 with dt=h/4. At radius h and half-unit cadence measure the ordinary and central q by internal projection. The primary signal is (q+i q̇/m)/2 with the original fixed vacuum mass m, and the secondary is raw q. Invert the negative phase through its matching stationary calibration record after checking all increments in (0,π) and amplitudes above .05 of launch.

Use [R1254's scoring](../../round1254/echo/score.py) on 0–3072 and 1200–3072. Require ≤500 ppm individual and pair error over every endpoint pair spanning at least 32 units of prescribed time, ≤.05 maximum absolute age error and both launch- and current-normalized nonneutral fractions ≥.5 within radius 24. The additional cancellation criterion compares ordinary late RMS sign-odd age, half the difference of the two signed age residuals. The R1255 threshold is below .2 times both controls. These are separate tests.

## The 360-unit delay helps both compositions

Each table cell for a delay shows the larger absolute forward rate error across the two individual signals and their difference, in ppm, for positive / negative incoming cycles. The worst errors happen in the late window for all rows. Age is the larger individual absolute error over both signs at delay 360.

| Ratio | h | 0 | 360 | 720 | Maximum age error at 360 |
|---|---:|---:|---:|---:|---:|
| 2:1 | 1 | 795 / 925 | 351 / 341 | 728 / 817 | .02814 |
| 2:1 | .5 | 801 / 938 | 349 / 341 | 729 / 807 | .02653 |
| 1:2 | 1 | 1381 / 1593 | 489 / 514 | 814 / 935 | .02294 |
| 1:2 | .5 | 1314 / 1559 | 462 / 490 | 786 / 927 | .02408 |

The prespecified two-grid transfer passes for 2:1 and narrowly fails for 1:2. [Exhaustive enumeration](verify.py) independently checked the short-secant method using every eligible interval at delay 360. Only the 1:2 ordinary phase on the negative coarse run fails. Eight intervals exceed 500 ppm, all ending exactly at time 3072. The worst spans 3035.5–3072 and falls from 514.12 to 489.74 ppm under refinement. The pair gate remains below 500 ppm in this run. See violations (`verify.txt`) and signed maxima (`extra.txt`).

On 2:1 the raw phase also passes at 360 with worst 483.95 ppm and maximum age .02947. For 1:2 raw ordinary phase fails readability in every record including rest, with first failures between 1696 and 1816. It is excluded from timing comparisons there. Forward amplitudes remain above .717 and .242 of launch respectively. The minimum instantaneous and initial energy fractions over all records exceed .664 for 2:1 and .627 for 1:2. Sampled total energy drift is below 3.24×10⁻⁶ on the coarse mesh and 2.0×10⁻⁷ on the fine mesh.

## The stronger cancellation threshold does not transfer

| Ratio | h | Late odd ordinary RMS, 0 | 360 | 720 | 360 / 0 | 360 / 720 |
|---|---:|---:|---:|---:|---:|---:|
| 2:1 | 1 | .057951 | .017305 | .028360 | .299 | .610 |
| 2:1 | .5 | .058368 | .016041 | .028251 | .275 | .568 |
| 1:2 | 1 | .034453 | .008736 | .032251 | .254 | .271 |
| 1:2 | .5 | .034526 | .008692 | .032265 | .252 | .269 |

Both new ratios minimize late sign-odd ordinary RMS at 360 among these three trials. Neither reaches the predeclared .2 suppression relative to either control. For comparison the original 1:1 profile at h=.5 reached .078 and .093. A preferred delay among three choices does not identify an optimum or a universal response frequency.

2:1 scores (`21/scores.csv`) · 1:2 scores (`12/scores.csv`) · Phase validation 2:1 (`21/phase.csv`) · Phase validation 1:2 (`12/phase.csv`) · Summary (`summary.txt`)

## Direct comparisons after the primary test

The [follow-up](follow.md) compares six forward signals across the three preparations, including the original 1:1. All experience the same prescribed profiles at delay 360 in separate runs. Take the difference of their independently rest-calibrated ages on the original endpoints and divide changes by predicted elapsed time. This tests pair agreement beyond checking each preparation separately.

On h=.5 the ordinary signal in 1:1 versus ordinary in 1:2 reaches 558.00 and 598.46 ppm on positive and negative cycles. Central in 2:1 versus ordinary in 1:2 reaches 509.26 and 527.82 ppm. The other cross-preparation pairs pass. Every direct age difference stays below .0455 on this mesh. The largest rate discrepancy is at the final endpoint, 3035.5–3072 on the negative cycle. Sharing a reference within 500 ppm need not make clocks interchangeable at 500 ppm. These tests concern separate preparations and a common incident input. They do not model mutual interaction. See all pairs (`pairs.csv`) with a for ordinary, b for central.

## Additional 1:2 refinement and replay

After the single coarse-grid failure, repeat lag 360 with both signs and rest at h=.25. The peak on the negative run changes from 514.12 to 489.74 to 483.51 ppm on successive mesh halvings, at the same 3035.5–3072 interval. The positive peak is 455.02 ppm on the finest mesh. Both signs pass, with maximum individual age error .02432. Raw ordinary still fails. Refinement (`fine.txt`) supports a small positive timing margin at this horizon, without a continuum guarantee. The worst case touching the final sample limits any claim beyond 3072.

Run sh replay.sh in this directory to verify the freezes and regenerate all scores from the saved data. This passed locally. Run sh replay.sh full to regenerate the two profiles and 31 local full-system evolutions. It requires the existing R1255 equal-composition data for the direct pair comparison. All local R1256 files occupy about 31 MB.
