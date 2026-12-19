# Absolute transfer on four new source preparations

This subset contains all 48 tests at γ=.032 in the R162 protocol. Four distinct launches, each evaluated at six detectors under two interactions, share geometry and source histories. They are prospective deterministic tests. They are not 48 independent samples. Additional coupling, sign and null controls are scored in the complete R162 study.

No predicted impulse, displacement or detector-weighted gradient has the wrong sign. Largest relative discrepancies over all 48 are .169%, .0889% and .0575% respectively. Median relative velocity discrepancy is .00230%. The coefficients were frozen before acquiring nonlinear responses. The perturbation calculation retains phases, detector shape, dynamics, periodic boundaries and the explicit bond-current term. This result tests the expansion of a specified model and does not independently validate a gravitational force.

Run `python3 score_primary.py` with the Python 3 standard library to check hashes, reconstruct the forecasts from forecast*.bin, and compare them with the paired nonlinear measurements in packet0 through packet7. The CUDA launchers are separate.
