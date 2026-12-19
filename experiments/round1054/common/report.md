# One calibration nearly matches four on the longest pulse

For all six pairs of R1047 clocks, pool the two signs and all active times. On the width 2880 pulse the RMS disagreement falls from 249.106 to 37.106 microtime with the previously chosen +.046 correction. Retuning a common coefficient to +.046395 gives 37.047. Tuning one per clock gives 35.719, a further 3.7% reduction relative to the fixed rule. Against the nominal incident age the individual RMS falls from 166.029 to 35.241. This second check matters because agreement alone permits a shared timing error.

At width 1440 the pairwise results are 623.106 raw, 122.644 fixed, 119.012 common and 67.789 separate. The four fitted coefficients from that duration give 52.633 on the longer pulse. The extra freedom helps fit the faster signal but transfers poorly.

Scores (`results.log`) from limit.py, [design](protocol.md). This retrospective comparison bounds performance only for constant multipliers of the specified integrated amplitude feature. It requires profile-specific free calibration. The incident age is the leading scalar prediction. Neither this target nor the chosen readout independently establishes proper time. The four profiles are deterministic preparations, and the six pairs share records.
