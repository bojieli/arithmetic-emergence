# Can a noisier detector use the elapsed-time calibration?

Sections 2, 5 and 7. The R1508 external reference greatly reduces common drift at low noise. But a phase error in the initial rate measurement is multiplied by the ratio of the observation horizon to the calibration interval. An early discrepancy may fit the detector's endpoint error instead of internal dynamics.

Use the original R1434 and R1479 high-noise streams at 29400 including graph inference, original detector, readout and physical gates. Replay at .003, .006 and .01 only. Check every raw hash, accepted and readable verdict and uncorrected individual and pair rates against the original. First-site ages are unchanged between noise levels. Repeat R1508 midpoint and elapsed targets, fixed and prefix-fitted coefficients. No high-noise training. Report the same peak errors and rates plus the original readout coverage, keeping all missing cases in denominators.

Predict at .01 that the elapsed target with prefix fitting retains at least six of eight passes on each group and that median peak late individual error is less than .05. Compare within-direction changes in the inferred coefficient and median error against R1508. Explicitly separate failures in observation from failures of the timing correction. The Gaussian width does not enter.
