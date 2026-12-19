# Must training and test clocks use the same rate convention?

Sections 5 and 7. R1549 improved some raw readouts while losing all passes. Changing the denominator rescales the entire age trace. Even a small common scale change can accumulate a large discrepancy when a fixed inverse map still expects the old scale.

Recompute the R1541 rate ratio on the original two R1476 training records at .003 and .006. Verify raw hashes and original training arrays. Multiply only the observer training ages by their own ratios before interpolation in strength and spacing. Keep the R1549 test ages, all gains, site knots, launch coefficients and gates. Verify both original and mismatched decisions. Predict at least 27 and 29 full passes at .003 and .01, and lower median peak gaps than R1548 in at least six directions per strength. This correction follows the R1549 failure and is retrospective. No fitted offsets.
