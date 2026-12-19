# Conditioning a point clock on the observed packet

This study uses [the R369 launch and update](../motion/methods.md). The original moving aperture remains a secondary check. The primary measurement here is the local phase of $Z=mQ_1+iP_1$ on the centerline x=y=N/2, interpolated between adjacent W sites at the centroid of the positive first-harmonic action. This is the same point signal recorded by the primary solver. Its angular rate is the fitted slope of the negative unwrapped argument.

## What was added

At each sample, capture the real field and centered momentum at all five internal labels, at 13 consecutive W positions about the measured centroid and at five transverse locations. These locations are the central site and the shifts by ±5 along X or Y, preserving the cell label. The extra readout does not change the trajectory. Reconstruct Q and the spatially local internal harmonics on the CPU. Check that the interpolated point signal agrees with the independently reduced CUDA diagnostic.

Here s is the mean of the real q over the five labels, u the measured centroid velocity from centered differences, and

$$
k=\frac12\arg[Z(W+1)\overline{Z(W-1)}].
$$

We interpolate before taking the argument. This estimator assumes the local angle change over two sites has magnitude below π. The envelope curvature estimate is

$$
D=\frac{6|Z|-\sum_{a}\left(|Z_{+5a}|+|Z_{-5a}|\right)}{25 |Z|}.
$$

This is a scalar curvature of the amplitude profile in the chosen coordinates. It is unrelated to spacetime curvature.

## Clock approximations

First compare to the same speed-only rate as in the main study. Then evaluate the local frequency approximation

$$
\Omega=\frac{2}{\delta}\arcsin\left[\frac{\delta}{2} C(s)
\sqrt{m^2+L_{\rm prim}(k)+V(s)(L_{\rm row}(k)+D)}\right]-u k.
$$

The primitive and row terms are the two parts of the free W dispersion in the linked methods. If scalar and envelope are constant, linearizing around a constant s gives an overall factor $C(s)$ and a row coefficient $V(s)$ for the restoring force. The last term accounts for following the moving phase rather than measuring at a stationary site. This approximation discards local variation of the nonlinear coefficients and mode conversion. The finite-width term is an additional approximation using a five-site centered second difference. The primitive stencil, transverse cell and phase curvature can also matter.

Three estimates use the formula. The free dispersion uses C=V=1 and D=0. The local scalar version retains C and V with D=0. The shape version also retains D. Free-control runs force C=V=1 in all three. To match a phase slope, use cumulative trapezoidal integration of the instantaneous estimate followed by least squares over the same final-half time window. Normalize estimates by the corresponding estimate for a stationary launch in the same family. The observed ratio uses the corresponding measured stationary phase slope.

## Empirical stationary calibration

Ten stationary R=16 nonlinear preparations supply training data. For each one, regress measured frequency minus local-scalar estimate against seven summaries. They are scalar level, amplitude curvature, global second-harmonic fraction $2\sum A_2/\sum A_1$, local opposite-rotation ratio $|mQ_1-iP_1|^2/|Z|^2$, RMS breathing speed, signed breathing speed and inverse squared core radius. Breathing speed is the logarithmic derivative of the radius measured about the local action center within 2R. All summaries use the same integration and slope weights. Standardize columns on the training set, fit an intercept without penalty and use ridge penalty 0.1 on the sum of squared residuals. No moving data or R=20 data enter the coefficients.

For each held-out trajectory, add this empirical residual estimate to the local scalar approximation. As above, normalize by the similarly estimated matched rest value. This calculation uses contemporaneous field observations. It gives a conditional estimate and cannot predict a trajectory from initial data alone. Seven predictors on ten preparations make this a small exploratory fit. It is evaluated separately from the analytical approximations.
