# How an internal harmonic changes the carrier phase

**A calculation with no fitted parameters predicts weak-wave phase shifts to within 3% on six new measurements.** The same calculation severely underestimates the shift once the wave remains concentrated. This is a mechanism test for the quiet clock. The independent external-field response is measured in [R1129](../../round1129/strength/report.md).

## Mechanism

[R1127](../../round1127/similarity/report.md) varied the squared frequency ratio r of the secondary mode to the principal carrier without changing the principal mode's linear dispersion. In the field X=1+u, write the complex fundamental coefficient as q and the second harmonic as q₂. With graph Laplacian K, the restoring force is −K u − u K u − K(u²)/2 − u K(u²)/2. The first graph-dependent effect on the principal frequency arises when q drives q₂ at twice its own frequency and the two interact again.

At leading order for a slowly varying carrier of mass m, neglect spatial derivatives of the forced second harmonic. Its forcing is −m²(1+r/2)q². Dividing by m²(r−4) yields q₂≈c q² with c=(1+r/2)/(4−r). Substitution into the fundamental equation gives the graph-dependent cubic coefficient

    C(r) = 2c + r(1+2c)/2 = (2+4r)/(4−r).

The mean perturbation also changes the frequency. It cancels between graphs at this order for the same leading carrier. The predicted phase difference from a homogeneous envelope is m ΔC times the integral of |q|² divided by two. These statements concern the forced branch and omit counterrotation, secondary transients and higher-order backreaction.

## What failed

For the original localized amplitude A=.009208151015845567, the homogeneous estimate (`calc.log`) predicted the signs but overestimated the differences. At weight .25 the measured ratio to the prediction was .677 versus .770 at weight one. The relative ratio misses the 10% goal. At A/8 the uniform ordinary differential equation control agreed within 7.1% at time 1000. The localized Gaussian reached only 66–67% of the prediction at 1000 and 34% at 8000. Our [weak localized forecast](weak.md) failed.

## Including propagation

A small local phase perturbation also spreads. In the leading envelope approximation with W=70, let D=1+i s/(mW²) at source time s. The free field is B exp[−R²/(2W²D)] with B=(A/2)D^(−3/2). Its cubic source has central value B|B|² and inverse width factor g=1/D+2 Re(1/D). From s to T the free propagator changes that source into

    B|B|² H^(−3/2) exp[−R² g/(2W² H)],    H=1+i(T−s)g/(mW²).

Integrate from 0 to T, divide by the final free carrier at R=10, take the real part and multiply by m ΔC/2. The [prediction](spread.md) was frozen after the A/8 results and before generating A/16. The table shows measured phase shift divided by prediction for the new A/16 data.

| Graph weight | Time 1000 | Time 8000 |
|---|---:|---:|
| .125 | .9852 | 1.0274 |
| .625 | .9865 | 1.0282 |
| 1 | .9886 | 1.0283 |

For the final weight the predicted shifts are −.00008200 and −.00008506 radians, with observed −.00008106 and −.00008747. All six pass the 5% forecast target. The weak limit is useful for mechanism identification. At A/8 the late shift exceeds the prediction by 12.6%. At A the measured final difference is −2.938 radians versus −.0218 predicted, roughly 135 times larger. A free envelope cannot describe the concentrated cloud over that duration. One grid h=1 and dt=.05 was used for these simulations. This comparison supplies no independent spatial or temporal convergence guarantee.

[Primary protocol](protocol.md) · Weak controls (`test.log`) · [Propagation calculation](spread.py) · Full comparison (`spread.log`). Run `sh replay.sh` here with the R1127 graph sources and quiet data available.
