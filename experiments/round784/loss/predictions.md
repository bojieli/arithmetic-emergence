# R778 forecast for R784

[The frozen R778 forecast](../../round778/relax/predictions.md) applies to the common-sponge .05 run. Z should reach its first sustained 1% E100 drop at 39.354M ±10%, earlier than matched W at 51.210M. The quantitative criterion uses the first 65M of the 100M trajectory. The forecast was finalized while R784 was queued, before consulting any Z results beyond the CPU pilot. The .025 case and both 10% times test the directions in the [R784 protocol](protocol.md) separately.

The solver and initial data match the R778 hashes (`../../round778/relax/hashes.sha256`) byte for byte. The E100 column, baseline, output times and trailing-mean criterion in score.py match R657. See [R778 analysis](../../round778/relax/report.md) for carrier drift from the common sponge and other limits.

## Secondary .025 sensitivity estimate

After dispatch, before seeing any R784 histories, a separate timestep-matched CPU pilot (`../../round778/relax/fine.log`) with R641 rates and powers gives **37.4857M** at .025. Use the same ±10% diagnostic as the .05 primary. Expect .025 to cross earlier than .05 for Z, reversing W's timestep ordering. The weak component has cosine .351 against its target spatial mode under the common sponge so this is a fragile estimate. The .05 primary remains unchanged.
