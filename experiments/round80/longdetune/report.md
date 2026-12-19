# A short successful force law can mask a delayed instability

The same local gradient that stayed within 2% of the inverse-square prediction in [the short test](../detuned/report.md) failed later in all four detuned launches. Both tuned controls stayed within tolerance. A neutral external drive cancels its own spatial mean. It does not prevent the nonlinear field from developing a mean.

## A prediction independent of box size

Let σ alternate on all edges and write the unforced field as σU. At κ = .25 the spatial Laplacian has eigenvalue −15 on σ. The actual two-sample rule gives

    U[n+1] − 2U[n] + U[n−1] = h² U[n] (.1 log U[n]² − 16).

For a spatial perturbation of eigenvalue −λ the linearized recurrence is

    x[n+1] − 2x[n] + x[n−1] = h² x[n] (.1 log U[n]² − .8 − λ).

At λ = 0 the spatial perturbation adds the same amount everywhere. Its equation contains no box size. With x[−1] = x[0] = 1 the absolute displacement after 24,576 ticks is 1 at the tuned launch and approximately 7.61 × 10⁹ and 6.84 × 10¹⁰ for the −.1% and +.1% launches. These values describe infinitesimal gain, not the expected size of a finite wave. For the first axial mode of each tested box the sampled peak stays below 1.036. This contrast motivated the prospective test. It leaves open how the uniform mode gets excited and whether other modes grow. A finite-time gain alone does not prove asymptotic instability.

## Nonlinear check

We kept the balanced external source, ramp and exact centered gradient measurement and extended the post-ramp duration to 24,576 ticks. The first 2,048 ticks after each ramp reproduce the six corresponding short trajectories byte for byte at all measured sites. We tested every remaining eight-tick cycle, with no selection for favorable late windows. The recorded times below count from launch.

* For N = 400 the maximum RMS gradient errors at −.1%, tuned and +.1% were 4.935%, 1.376%, 17.142%. The two failures first crossed 2% at ticks 20,408 and 4,680.
* For N = 600 the same three errors were 20.457%, .652%, 5.434%. The detuned failures first crossed at 22,008 and 21,000.
* The absolute spatial mean, sampled every 32 ticks, first exceeded .001 at ticks 14,304 and 13,056 for N = 400 and at 14,496 and 13,472 for N = 600. Its peak ranged from 3.00 to 10.74. The tuned peaks were below .000006.

Both predictions passed. One crossing of the 2% gradient threshold preceded any measured large mean. A uniform shift cancels directly from a gradient. To test whether nonlinear feedback through the mean matters, it is necessary to intervene during evolution. The late amplitudes are sensitive to seed disturbances and floating-point error. Exact timings are properties of these runs.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. The binary arrays hold gains .999, 1 and 1.001, then 24,576 post-ramp ticks and six axial samples per tick in order 39,41,49,51,59,61, as little-endian doubles. Logs give the spatial mean in the same format as the short run. CUDA reproduction uses `sh launch.sh 400` then `sh launch.sh 600` on cloudml GPU 2. Run `python3 prefix.py` with the short and R79 raw files available for the cross-checks.
