# Detector miscentering

Moving the receiver by .001 spoils the odd cancellation. At D100, baseline peaks over the pre-arrival fit window are 1.64–6.85×10⁻⁷, above the original trigger. A correction using only initial tap amplitudes worsens the residual.

Regress the tap difference on the current and preceding tap mean with coefficients quadratic in time over D−40…D−10. Extrapolate through D+20. At both resolutions the largest null late peak is below 5×10⁻⁸ while the smallest signal peak exceeds 3.97×10⁻⁶, including both signs. The original 10⁻⁷ threshold separates all nine pairs under this analysis. Scores (`results.log`). This method assumes an approximate arrival window and a known sampling cadence. Choosing the polynomial degree was exploratory and the test assumes noiseless samples. A prospective rolling detector would remove the timing-window prior.
