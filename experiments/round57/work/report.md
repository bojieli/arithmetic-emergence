# Equal incremental energy for an external write and a blank

**The late advantage survives this control.** In the radius-four and radius-eight preparations the moving region contained at least 67.67 times as much sign-dependent internal contrast as the matched blank at each of three late readings in all three directions. This tests an externally written sign. It does not test the storage of a computed product.

## What is matched

We copied the two-frame writer of round 56. At the instant of the write we computed twice the usual energy estimate,

$$\mathcal E=\sum_i\left[\dot u_i^2+u_i^2(1.1-0.1\ln u_i^2)+\tfrac12\sum_{j\sim i}c_{ij}(u_j-u_i)^2\right].$$

The velocity is the centered difference obtained with the actual force. The coefficients are 0.25 on unit links and 1 on five-step links. Only the change in this diagnostic relative to the undisturbed carrier was matched. The blank begins at zero. We rescaled both written slices on the blank by the same factor separately for each sign, verified the match to relative tolerance 10⁻⁷ and checked a positive local slope with ±0.1% perturbations. The two signs can therefore differ slightly in absolute amplitude. This neither includes the cost of creating the carrier nor establishes exact energy conservation. The output contrast is a squared field and velocity difference with the counter mean removed. It is not a fraction of the injection energy.

## Outcomes

In the 500 × 150 × 500 spatial grid, at elapsed 96, 108 and 120, the moving detector captured at least 59.45% of sign-dependent internal contrast at radius four and 83.88% at radius eight. All six direction and radius combinations passed the planned late gates including the signed pilot comparison. Every late ratio of moving shares exceeded two. The largest fractional work mismatch was below 5×10⁻¹¹.

At 36, 48 and 60 on the smaller grid the radius-four cases missed the half-share test. At radius eight the new absolute advantage criterion passed but the older twofold share ratio failed. Across common sampling times to 60, the maximum absolute moving-share difference between grid sizes, including blanks, was 0.00483. These comparisons leave the longer horizon subject to finite-size effects. Intermittent losses between sample times are addressed in the separate dense experiments.

Run python3 run.py on the archived text files. generate.py builds write.cu from base.cu. launch.py requests fresh GPU runs. The diagnostic is evaluated on the entire discrete field, and each measured direction is deterministic.
