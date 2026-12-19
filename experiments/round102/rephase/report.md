# How much of the apparent deformation comes from a changing carrier?

[Round 97](../../round97/translation/report.md) found that a concentrated pulse changed its spatial phase gradient and lost complex overlap with its own earlier field. This retrospective follow-up repeats its strong standard-layer trajectory, adding the passive axial measurements described in [round 99](../../round99/long/phase.md). All archived lines from the original acquisition reproduce byte for byte. Independently summing the added slice contributions reproduces the complex cross term to within 1.28 × 10⁻¹⁴ of the product of the norms.

Write A and B for the first-harmonic fields on two successive slices, centered on the pulse at T=723.2 and at the later observation. For each axial offset j let Hⱼ be their inner product over both slices and the transverse section. With Δq the change in measured phase gradient per site, use the corrected overlap

    C = |Σⱼ exp(−i j Δq) Hⱼ| / (‖A‖ ‖B‖).

No wave number is optimized against the overlap. The measured Δq at T=1446.4 is −.01961. The correction raises the endpoint correlation from .737 to .973 and lowers the relative residual after a global phase adjustment from .709 to .232. At T=1084.8 the corresponding corrected values are .992 and .131. The worst values over the whole final quarter are .9721 and .2355. These miss the original .98 and .20 thresholds.

The changing carrier accounts for much of the apparent loss of coherence over this interval. Additional changes of shape, amplitude or phase remain. The longer trial in round 99 has a substantially larger corrected residual. The weak clearance failure of the original round 97 layer also remains relevant. Run sh replay.sh with Python 3, grep, cmp and shasum. It checks the archive against the round 97 detector output and reproduces the corrected correlations.
