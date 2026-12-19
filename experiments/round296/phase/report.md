# A prediction for three individual wave phases survives a direct intervention

**On this resonance, the spatial mean accelerates, and the three incoming waves change phase as predicted from that displacement.** At the primary amplitude the sum of their excess phases reached −0.064692 radian, compared with −0.064695 predicted. Reversing just the mean acceleration gave +0.064697 radian. Canceling it left +0.00000295 radian.

![Measured mean displacement and excess phase under three force settings](phase.png)

## Why measure phase directly?

The [R290](../../round290/late/report.md) detector takes a difference between large free energies. A small phase-null residual lay below its conservative sensitivity threshold. The [R291](../../round291/drift/report.md) proposal was that the oscillating waves accelerate the uniform field. The accumulated displacement should grow quadratically with time and the resulting phase shift approximately cubically. [R292](../../round292/intervene/report.md) tested force interventions through the original energy measurement.

Here we read the complex Fourier coefficient on two consecutive slices, project onto each input's free temporal component and compare the measured angle with the predicted phase. This avoids subtracting large energies. The forecast used only the input waves, the period matrix of the linear equation and the leading nonlinear force. No parameters were fitted to the Fourier histories.

## What cleared the sensitivity threshold?

We ran 48 trajectories, with 54 readouts each. Each of four force settings covered ten amplitude multipliers and two initial phase reversals. On a single trajectory we tested the three individual phases, their weighted sum and the uniform displacement. The five quantities are related, with the sum counting the soft input twice.

All 120 nonzero forecasts on the original and reversed settings exceeded their respective resolution floors. Even the smallest was 71 times its floor, defined as twenty times the largest corresponding deviation in the zero-coupling control. The maximum error over the histories of all 240 comparisons, including the two null settings, was below 0.070% of the corresponding original-law endpoint magnitude. The declared limit was 2%.

At the primary amplitude the individual measured excess phases were −0.0321001, −0.00034018 and −0.00015123 radian. Across all amplitudes, the summed phase error stayed below 0.0047% of the original endpoint scale, and the mean displacement error below 0.00035%. The largest projected amplitude variation was 8.58 parts per million or less. Reversing the initial sign of the second short wave changed the endpoint summed excess phase by less than $5.6\times10^{-8}$ of the matching scale.

The cancellation control leaves a small detectable phase residual. The simple mean estimate captures a dominant contribution while omitting smaller terms. No phase magnitude exceeded 0.583 radian in these runs.

## Limits

The two force interventions require an instantaneous spatial average. The observation on the original law concerns one finite ring, one coherent resonance with wavelengths on different scales, and a prescribed time horizon. The direct phase test supports the proposed mechanism under those conditions. It leaves the resolution limit on the earlier signed-energy measurement intact. It establishes neither a conserved interacting energy nor a universal rate for clocks.

[Protocol](protocol.md) · [Methods](methods.md) · [Replay](replay.md) · Vector figure (`phase.svg`)
