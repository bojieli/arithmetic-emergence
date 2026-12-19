# Six rise durations distinguish the reduced clock from the original equations

[Stationary initial data](../../round1249/exact/report.md) for the reduced scalar-feedback equations pass all 36 tested records in that model and none of 36 using the complete potential. Both readouts give the same classification. This concerns a specific finite interval. The 96-unit duration repeats the previous test.

Use [R1246](../../round1246/adiabatic/report.md) without retuning. The two starts at 112 and 368 are fixed. Each ramp lasts d. Measure through time 368+d+304. At each d compare both signs of a 2% change at h=1,.5,.25 with step h/4. Check all intervals lasting at least 32 predicted units, with individual and pair rate tolerance 500 ppm. Require final age errors ≤.05, both energy fractions ≥.50 and readable phase signals throughout. The six rows vary physical duration. Mesh refinements test the numerics of those cases.

| d | Reduced worst ppm | Reduced maximum final age error | Full worst ppm |
|---:|---:|---:|---:|
|24|490.69|.04752|666.57|
|48|487.61|.04419|616.64|
|96|474.90|.03644|602.72|
|144|455.31|.02753|558.68|
|192|433.38|.01833|563.63|
|224|425.83|.02044|556.11|

These are forward-detector results. The smallest full-equation peak among individual runs is 536.25 ppm. The worst raw result in the reduced equations is 494.07 ppm. The margins are small and the thresholds are conventional. The unfiltered mean dynamics in the complete equations need not start stationary.

At a common absolute end time 896, all reduced forward rates in the 608–896 window stay within tolerance but three terminal ages fail. Extending the standard cycle exposes later rate failures too. See [R1253](../../round1253/late/report.md). The all-pass claim cannot be extended indefinitely.

[Design](protocol.md) · Detailed records (`scores.csv`) · Independent check (`verify.log`) · [Replay](replay.sh). Verification reconstructs all post-return phase increments and evaluates every eligible post-return interval using laboratory time, equal to predicted elapsed time on that window.
