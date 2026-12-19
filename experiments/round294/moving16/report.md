# Doubling the moving-packet experiment

Use `corrected_results.json` for the R302 spatial-reception convention. At normalized mesh .5 and dt=.0625, all ten L=16 geometries agree with the assigned signed impulse prediction to .00369 of |U| or better. In the primary subset the RMS discrepancies are .001964 for full coupling and .001615 for the blend, compared with .001436 and .000467 for the reversed harmonic and width family. The tensor benchmark has RMS errors above 1.19 in every group.

The stronger prediction of a twofold RMS improvement when doubling L from eight to sixteen failed for all four absolute comparisons. In the primary full-law subset, the discrepancy increased from .001804 to .001964. The two stationary preparations gave the largest L=16 deviations, .002884 and .003681. The normalized ratio converged more consistently. The primary ratio RMS fell from .001222 to .000307. The reversed-family ratio RMS fell from .0000805 to .0000176. A more accurate ratio does not bound every absolute error.

The maximum change in the twenty signed primary-step comparisons was .002236 of |U|. In the eight additional reversed-family controls, reducing dt from .0625 to .03125 changed the measurements by at most .000559. Measured orders were between 1.9999 and 2.0021. Second-order extrapolation gave an RMS residual .000621, with maximum .001273. No extrapolation was used for the primary result. Source energy differed from its prescribed value by at most 2.23×10⁻¹⁶ relatively.

R302 fixed the spatial normalization before these runs. The misplaced factor in the archived uncorrected response would have produced full-law errors near eight percent at the moving detector. Run `sh replay.sh` to check both versions. This is a finite-time continuum experiment at leading paired order.
