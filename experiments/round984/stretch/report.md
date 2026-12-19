# Slowing the drive does not restore accumulated clock agreement

The [primary test](protocol.md) on the mean across opposite pulse signs passes. A clock experiencing a single pulse history still shows substantial errors. Odd contributions grow and depend strongly on the pulse onset. The distinction matters because the mean requires two separate histories.

Use R976's angular perturbation through degree six, first order for the odd response and second order for the even response. All ages below are RMS of late corrected means in microtime divided by the stretch factor. The incident peak is fixed. Every drive has zero area. These are perturbative predictions. The full nonlinear reference for the first row is [R967](../../round967/age/report.md).

| Onset | Stretch | Even | Odd | Each sign scored separately | M−W and P−W per sign |
|---|---:|---:|---:|---:|---:|
|155|1|488|123|503|565|
|155|2|391|359|531|730|
|155|3|193|1716|1726|2158|
|1259|1|426|1393|1457|1813|
|707|2|397|2584|2614|2998|

The last two rows end at the same time as stretch 3. All use a window from 285 through 365 after clearance. The first three absolute even RMS values are 488, 782, 578. Neither longer drive reduces this absolute error below baseline. The signed RMS squares add the odd and even mean squares exactly. The relative deterioration at common onset survives fitting no extra parameters. At matched end it is nonmonotonic.

Angular comparison (`angular.log`) uses matched R982 monopole traces. At triple duration, the angular contribution to the corrected even mean falls to 56 and 50 for M and P from 460 and 400, while W increases from 51 to 423. Odd contributions agree with the monopole within .00003 for each profile. The large sign-sensitive response persists in spherical symmetry. A simple argument that slower fields suppress all finite-size errors is insufficient for these evolving objects. These durations give no asymptotic limit. Changes in body state and in readout sensitivity can both matter.

Individual results (`latest.log`), common end (`aligned.log`), signed and species differences (`combined.log`). Run sh round984/stretch/replay.sh for scoring. In this directory run sh run.sh and sh delay.sh to regenerate plane traces on the R976 coarse grid. This calculation uses the same symmetrized local derivatives and calibration conventions as R976. The separate R982 shell comparison tests finite amplitudes and calibration sensitivity.
