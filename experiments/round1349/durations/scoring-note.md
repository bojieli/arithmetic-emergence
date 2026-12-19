# Precision of the training comparison

The initial R1344 check required bitwise equality of the fitted λ and B across paired pulse amplitudes. On seeds 145,146,147,150 at h=1, dt=.125, direct checks of the hashed raw training positions gave maximum differences of 1.11 × 10⁻¹⁶, 2.22 × 10⁻¹⁶, zero and 1.11 × 10⁻¹⁶. The largest fitted discrepancy was 7.78 × 10⁻¹⁶ or less. The incoming shell is outside the continuum training cone. The finite difference scheme does not guarantee identical training samples.

Use absolute tolerance 10⁻¹⁰ on the fitted parameters for R1344 and R1349. Report the maximum observed difference. Keep exact comparisons of graph acceptance, correctness and missing values, the original 10⁻⁷ unforced control comparison, all scientific gates, and all raw data. The original scoring code is preserved in score.original.py. The simulation, estimator and protocol hashes are unchanged.
