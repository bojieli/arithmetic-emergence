# R1170 | Intermediate spacing and detector transfer

The h=10/13 dt=.025 grid places the sensor at ρ=10 exactly. In z, the nominal moving path at speed .5 falls on a grid site every 20 lab time units. Axial interpolation at other events uses the original eight sites. The matched stationary reference has the same physical geometry and discretization. All primary scores include every pair in 2000…8000 separated by at least 1000 proper units, with an additional cutoff at 3000.

## W70 k2 transfer from the finer mesh

R1165 records supply the k2 fields. The [receiver rules](receiver.md) are frozen before testing. The delay, gain, mass-dependent velocity estimate, thresholds and phase calibration recipe follow [R1143](../../round1143/recenter/report.md). The two fractional offsets come from [R1167](../../round1167/offset/report.md), where they were selected using h=.5 dt=.05.

|Detector|Worst ≥1000 ppm|Worst ≥3000 ppm|Whole ppm|
|---|---:|---:|---:|
|Nominal|+1148.33|+430.07|+45.44|
|Direct centroid|+731.01|+507.86|+370.24|
|Delayed|+405.97|+165.01|+71.94|
|Aligned Z=3.364322|+463.82|+212.13|+76.18|
|Zeroed Z=2.730277|+485.53|+207.58|+76.12|

The delayed receiver passes at both duration thresholds. Its maximum on 6595–7751 changes by less than .0005 ppm when increasing to 12 interpolation sites. It follows an observed trajectory with 14 units of phase acquisition delay, so its horizon ends at 7986. The transferred fractional offsets pass here, even though the zeroed offset fails at h=.5 for both time steps. Z=3 aligned also passes with a +434.92 ppm maximum, the only integer offset in −8…8 to pass under either convention. Independent prefix checks verify 29 usable 8-site rows. All detectors (`k2-receivers.csv`) · Logs (`k2-receivers.log`)

## W70 k1 at speed .5

The light packet passes the [registered test](protocol.md). The worst nominal error is **+31.54590 ppm** at 5845–7424, the interval predicted from the two other spacings and the prior R1156 forecast. The whole-span error is +.37496 ppm and the matched slope error is +2.44131 ppm. Every one of the 11,744,281 nominal intervals passes 500 ppm. Late median E100 at rest and moving is .82484 and .82340 respectively. Both objects have 21 positive-current hits and their minimum scored amplitudes exceed 1.29 times launch. The moving carrier advances by .3460 to .3612 radians per sample. Sensor checks (`sensors.csv`) · Raw audit (`axial.audit`)

|Detector|Worst ≥1000 ppm|Worst ≥3000 ppm|Whole ppm|
|---|---:|---:|---:|
|Nominal|+31.55|+10.53|+.37|
|Direct centroid|+9.24|+3.68|+2.32|
|Delayed|+9.03|+3.49|+1.06|
|Aligned Z=3.364322|−25.92|+10.30|−1.80|
|Zeroed Z=2.730277|−39.63|−11.64|−4.29|

All 39 usable eight-site rows pass the independent prefix-extremum checks. All k1 controls (`k1-receivers.csv`) · [Replay](replay.sh)

## Testing the spatial order

Hold dt=.025. Interpolate the two measured phase histories separately between h=1 and h=.5 in hᵖ before applying the nonlinear inverse. In the original [forecast](predict.md), the h=.5 signal was itself predicted from R1156 before measuring it. Its forecast with p=4 gave peak +31.71160 ppm and whole +.36039 ppm at h=10/13. Evaluate every common interval against the actual h=10/13 run. The p=4 treatment is more accurate under all three comparisons below.

|Information and combination|Max absolute residual, p=4 ppm|p=2 ppm|
|---|---:|---:|
|Prospective phase forecast|.18070|1.55055|
|Measured endpoints in h, phase combination|.05030|1.62111|
|Measured endpoints in h, age combination|.05042|1.62115|

For the whole-span and matched-slope statistics, assume f(h)=a+b hᵖ and solve the ratio of successive changes. The respective effective exponents are 3.9948 and 3.9823. This supports the leading spatial behavior for these signals at fixed dt over this range. Three points exactly determine the three parameters. This is not a truncation bound or a claim about the heavy clock. Recorded forecasts (`forecast.log`) · Observed orders (`score.log`) · Signed interval residuals (`differences.csv`)
