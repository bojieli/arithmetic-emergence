# First grid, before the midpoint runs

At h=1, dt=.125 all eight training angles were complete for both directions. The 192 checks against available peak drifts across grids agreed exactly. Four files in forecasts/ hold arrays of shape (3,4,30001) as little-endian float64 in C order. The first dimension gives orders 1, 2 and 3. The second gives 22.5°, 202.5°, 112.5° and 292.5°. Verify predictions.sha256 for the current collection or the individual .sha256 files. Further meshes are sealed separately as training data arrive. The R1493 collector checks for both probe forecasts before retrieving a corresponding R1494 signed history.

In the learned unforced direction at 7500, order three predicts peaks .00055774, .00104442, .00086438 and .00079014. Only 202.5° crosses .001. In the orthogonal unforced direction all four are below .001. By 15000 every predicted unforced peak exceeds .001. Relative to the peak predicted odd signal at 15000, the third harmonic contributes .08877 for learned and .10706 for orthogonal. These are predictions. No midpoint trajectories were available at this stage.

The synthetic checks exercise harmonic projection through order three, cancellation of the fourth cosine at midpoints, zero denominators, 24 order-three verdicts, repeated scoring and rejection of a damaged forecast file.
