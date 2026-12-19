# R1158 | Spatial refinement of the k2 W70/φ clock at .3

The moving field passes the [registered test](protocol.md). The largest absolute timing error is **22.84844 ppm**, below the forecast ceiling of 100 ppm. The worst interval is unchanged from h=1. All 12,263,628 integer event pairs with ≥1000 proper units in 2000…8000 pass 500 ppm. The clock uses the stationary k2 W70/φ [R1142 reference](../../round1142/spatial/protocol.md) and the nominal path z=.3t.

|Result in ppm|h=1 R1124|h=.5 R1158|
|---|---:|---:|
|Worst ≥1000, 4333–5382|+18.79332|+22.84844|
|Worst ≥3000, 4383–7990|+10.67424|+13.45277|
|Whole 2000–8000|+7.03082|+9.49562|
|Slope at matched ages|+6.25080|+8.65534|
|Slope at equal lab times|−8.29488|−5.89124|
|RMS over intervals ≥1000|6.79892|9.13440|

The largest common-interval change is +4.14920 ppm at 4351–5400, slightly larger than the difference between separate peaks. The early phase ratio through 100 lab units rises by 1.204 ppm, consistent in sign with the free axial estimate +1.026. The apparent change reaches +2.265 through 2000, so the free carrier alone does not explain it. The independent [R1149 radial rest substitute](../../round1149/joint/methods.md) changes any indicated interval by at most .00367 ppm. That test also changes the stencil. The h=.5 resting cylinder has longer axial walls (±7000 vs ±6000), which prevents isolating the grid effect exactly. Two grid spacings cannot establish convergence order.

The minimum moving amplitude in the scoring window is 2.163 times its launch value and all clockwise phase steps lie between .6202 and .6435 radians. Late median E100 is .81338 of launch, 21 of 21 positive-current samples exceed .1, and the late median relative k1 amplitude is .00514. These checks are distinct from the inverse phase error.

## Reproduction

Raw audit (`k2.audit`) checked all 10 launch channels, discrete energy (−6.24×10⁻¹³ relative), the full nominal sensor against independent interpolation and all three apertures. The cloudml3 GPU0 launch completed with 81 progress entries. The large 914,856,416-byte output remains in /dev/shm/r1158. The raw hash (`k2.raw`) and compact hashes (`k2.sha256`) are local. Run bash replay.sh for CPU checks including a prefix-bound verification of rate extrema. Sensors (`sensors.csv`) · All intervals (`intervals.csv`) · Log (`score.log`) · Next joint forecast (`../../round1156/refine/k2-forecast.log`)
