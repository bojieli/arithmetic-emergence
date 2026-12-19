# R1196 | What changes when the envelope starts moving?

Keeping the original width instead of contracting it changes the light clock's interval rates by about **3191 ppm RMS**. Adding envelope motion changes them by **3–4 ppm RMS** at either fixed width. Envelope motion has a much larger effect on the initial oscillations of the intensity centroid. All these results use one speed, amplitude, resolution and duration.

## Width and flow

Four runs have identical central wave number m/2, rotation √1.25 m, transverse width 70 and peak amplitude. For each pair of lab samples from 2000 through 8000 separated by ≥1000 nominal proper units, invert the phase of each nominal detector through the same R1159 stationary phase and difference the rates. The factorial comparison (`factorial.csv`) uses all 11,919,403 pairs, including signs at the largest absolute change.

|Change|Peak difference ppm|Whole ppm|RMS ppm|
|---|---:|---:|---:|
|Undo contraction, no advection, R1194→R1182|−6276.22|−2733.97|3190.90|
|Undo contraction, advected, R1185→R1195|−6289.02|−2731.10|3191.40|
|Add advection, contracted, R1194→R1185|−19.75|−2.13|3.96|
|Add advection, original width, R1182→R1195|−13.83|+.74|3.25|
|Difference of advection effects, original minus contracted|−23.08|+2.87|4.91|

The width contrast changes total energy along with the internal profile. These controls alone cannot isolate all causes of the large timing difference.

## Paired forecasts

The [primary model](protocol.md) retained changes to the free forward amplitude and curvature widths only. It used no input from the new moving launches. The light forward peak changes by +.011747% on removing advection at contracted width, −.009403% on adding it at original width. The inferred comoving axial widths are 69.9856 and 78.2753. The model evolves the resulting shape change at rest using [R1189](../../round1189/anisotropy/report.md), then adds that change to the measured control history. Frozen values (`freeze.csv`) · Comparison (`errors.csv`)

This model **failed the sign test for R1194**. Its predicted whole-span change was −1.14 ppm versus +2.13 measured. For R1195 it gave +1.42 versus +.74. Paired RMS errors improved only slightly, from 3.96 to 3.65 and from 3.25 to 2.84. Without a measured control, L=4 gives peaks −4.71 and −6257.52 ppm. Peak residuals on common intervals are 23.88 and 35.23 ppm.

A [secondary model](odd.md) added the small change in bulk velocity predicted from the odd part of the forward spectrum. The forecast (`odd-forecast.csv`) was frozen before either moving result became available. It evaluates the previously measured R1185 or R1182 field along a slightly boosted path and adds the same stationary shape correction. Its precision concerns the difference between neighboring launches. The method depends on a pre-existing moving control. It cannot generate these absolute rates from stationary data alone.

|New launch|Measured peak ppm|Paired forecast ppm|Measured whole ppm|Forecast whole ppm|Predicted / observed centroid slope|
|---|---:|---:|---:|---:|---:|
|[R1194](../../round1194/light/report.md)|+22.9267|+22.9668|+4.7327|+4.7523|.44762842 / .44762799|
|[R1195](../../round1195/light/report.md)|−6265.1196|−6265.0077|−2728.4968|−2728.5056|.44784728 / .44784755|

Both forecast peak pairs match the observed endpoints, 5659–6782 and 6162–7281. These values use twelve interpolation nodes. R1194 needs up to .945 units of extrapolation at the final event. With eight nodes its forecast whole-span result changes to +5.394 and the largest discrepancy reaches 3.51 ppm. The frozen common endpoint 7998 avoids extrapolation for both cases.

|RMS residual on 2000…7998, ppm|No change|Shape only|Boost only|Both|Worst with both|
|---|---:|---:|---:|---:|---:|
|R1194|3.960|3.640|1.681|.02309|−.09252|
|R1195|3.253|2.839|1.670|.02505|−.14795|

Eight-node results on this same range give RMS .02323 and .02522 with worst −.09326 and −.14771 ppm. Correlated discretization errors may cancel strongly in these paired tests. There is no sub-ppm continuum guarantee. Residuals (`odd-errors.csv`) · Direct centroid slopes (`odd-results.log`)

## Early centroid

Omitting advection leaves an odd backward wave. Its interference with the main packet predicts large initial oscillations in the intensity centroid. Using both signs of free dispersion through t=160 yields the following maximum absolute unit steps. R1182 and R1185 were known controls. R1194 and R1195 were forecast separately (`centroid-forecast.csv`).

|Launch|Forward only|Both signs|Measured|
|---|---:|---:|---:|
|R1182|.44639|.87377|.87371|
|R1185|.44649|.48104|.48088|
|R1194|.44628|.87337|.87331|
|R1195|.44656|.48213|.48257|

The largest R1194 step is at index 3 as forecast. R1195 reaches its maximum at 96 versus the predicted 89. The maximum step discrepancies across all 160 samples are .171 and .021. Accurate extrema do not ensure accurate trajectories. The carrier controls (`interference.csv`) show that the earlier phase-only R1174 heavy run has substantial waveform disagreement even with both signs. [Derivation](methods.md) · Full step summaries (`centroid.csv`) · [Replay](replay.sh)
