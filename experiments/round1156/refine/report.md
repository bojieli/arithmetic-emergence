# R1156 | Joint grid and time-step tests

At h=.5 and dt=.025 the k2 W70/φ clock at .3 passes every tested interval. Its worst signed error is **+14.99905 ppm** at 4333–5382. The frozen forecast (`k2-forecast.log`) predicted +15.10030 ppm on the same pair. All 12,263,628 intervals of duration ≥1000 in lab 2000…8000 are included.

## k2 W70/φ at .3

|h|dt|Signed worst ≥1000|RMS|Signed worst ≥3000|Whole interval|Matched-age slope|
|---:|---:|---:|---:|---:|---:|---:|
|1|.05|+18.7933|6.7989|+10.6742|+7.0308|+6.2508|
|1|.025|−13.0576|2.3021|−3.9996|+.3879|−.3192|
|.5|.05|+22.8484|9.1344|+13.4528|+9.4956|+8.6553|
|.5|.025|+14.9991|3.2671|+6.2863|+2.8495|+2.0853|

Values are ppm. Reducing the time step and spatial spacing moves the results in opposite directions. Predicting the fourth corner from the first three by adding the separate phase changes gives a maximum discrepancy of .10469 ppm. Combining changes in indicated age instead gives .10956 ppm. The phase prediction's endpoint error is −.00484 ppm and the matched slope error is −.00010 ppm, measured as observed minus forecast. The independent R1149 radial resting reference changes any interval by less than .00367 ppm. The mixed difference of phase histories reaches 2.25×10⁻⁶ radians at rest and 5.52×10⁻⁵ moving.

Late median E100 is .81217 at rest and .81336 moving. Both give 21 of 21 positive-current hits. The moving phase steps range from .62023 to .64354 radians, its minimum scored amplitude is 2.163 times launch, and the median k1 to k2 amplitude ratio is .00516. Sensors (`k2-actual-sensors.csv`) · All signed comparisons (`k2-actual-intervals.csv`) · Primary output (`k2-actual.log`) · Raw audit (`k2.audit`)

A conditional extrapolation with quadratic space and time yields a worst signed interval of +13.69 ppm and endpoint +1.45 ppm. Assuming fourth-order space instead changes the worst to −13.20 ppm and endpoint to +.80 ppm. The signed extreme changes interval. These are sensitivities to assumed orders.

## Methods

See [registered criteria](protocol.md), [forecast protocol](predict.md), [implementation](methods.md) and [CPU replay](replay.sh). The measured fields and forecasts concern the nominal detector. No feedback path or retuning enters the numerical predictions.

## k1 W70 at .5

The second packet passes on all 11,744,281 qualifying intervals. The maximum of **+34.96514 ppm** occurs on 5845–7424 as predicted (`k1-forecast.log`). The prediction of +35.13491 ppm differs by .16977 ppm on that pair. The maximum absolute disagreement across all intervals is .18841 ppm for the phase forecast and .19455 ppm for its indicated-age analogue. For the phase forecast the endpoint error is +.02450 ppm and matched slope error −.00740 ppm. The phase interaction reaches 5.21×10⁻⁸ radians at rest and 6.45×10⁻⁵ moving.

|h|dt|Signed worst ≥1000|RMS|Signed worst ≥3000|Whole interval|Matched-age slope|
|---|---:|---:|---:|---:|---:|---:|
|1|.05|+35.5786|9.0803|+14.3906|+4.9344|+7.0285|
|1|.025|−29.3820|5.8918|−12.9243|−4.5349|−2.6513|
|.5|.05|+46.7086|15.8592|+23.0984|+11.9971|+14.3949|
|.5|.025|+34.9651|7.7511|+13.2023|+2.5516|+4.7077|

The moving carrier steps range from .34601 to .36115 radians. The minimum amplitude during scoring is 1.295 times launch and the late median k2 amplitude is .02165 of k1. Late median E100 at rest and moving is .82483 and .82337 respectively. Both give 21 positive-current hits. The equal-lab slope error +161.62 ppm is much larger than the matched-age slope. Treating those two statistics interchangeably would overstate the discrepancy.

Conditional extrapolation in space at order two gives a peak +34.69 ppm and endpoint +1.77 ppm. Order four gives a peak +31.78 ppm and endpoint −.12 ppm. [R1170](../../round1170/light/predict.md) tests intermediate spatial behavior separately. Sensors (`k1-actual-sensors.csv`) · All comparisons (`k1-actual-intervals.csv`) · Raw audit (`k1.audit`)

For both objects the joint-refinement forecasts passed their registered accuracy tests. This result tests the interaction of two discretization changes on known preparations. It does not estimate continuum error or the accuracy of other objects.
