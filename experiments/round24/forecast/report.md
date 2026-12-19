# Predicting an unseen circumference without decoding the winding

For a fixed clock, let the signed difference between opposite return phases be $P_L=sL$ modulo a full turn. We ask whether this length law alone is predictive, without identifying the slope s. Compare phases measured at the two separate center returns and phases measured at the common nominal time.

## Procedure

Reuse the round 23 circuit solver, one harmonic per run, separate launches at velocities ±0.5, two mesh spacings and twelve labels. For each case simulate lengths 27, 28 and 35, compute every forecast, and only then propagate pulses on lengths 29, 40, 55 and 12. This is a holdout within an existing model. Short-circle errors were known from earlier work.

For input lengths $L_i$, choose integer weights satisfying $\sum w_iL_i=L$ and minimizing $\sum w_i^2$. Integer weights make predictions independent of how angles are unwrapped. Enumeration covers every smaller norm than the returned solution. A second predictor requires $\sum w_i=1$, canceling an unknown common phase offset. Supplying two or three inputs and optionally requesting offset cancellation are different experimental designs.

With independent Gaussian phase error of standard deviation σ for each direction and a common difference offset b, let e be the noiseless prediction error. The expected circular loss against the offset target is
$$1-\cos[e+(\sum w_i-1)b]\exp(-σ^2\sum w_i^2).$$
We checked this expression against 200 simulated readouts per label at nonzero noise. Only training readings receive random errors. The common offset affects both training and target. The reported angular RMS instead wraps each error into the interval from −π to π before squaring.

## Results

For spacing 1/16 and separate return events, the sum of the two phases at lengths 27 and 28 predicts length 55 with RMS error 0.00637 radians across twelve labels. With σ of 0.05 this rises to 0.101. Predicting length 40 from those same inputs needs weights −12 and 13, giving RMS error 1.238 at the same noise level. Including length 35 allows weights 2, 2 and −2, reducing the error to 0.243. With b of 0.3, using the alternative weights 2, −3 and 2 reduces RMS from 0.390 to 0.285.

The length relation works for **any real slope**, even if no integer winding exists. A correct forecast therefore tests phase accumulation along a route. The separate addition study changes the winding at fixed length to test an additional claim.
