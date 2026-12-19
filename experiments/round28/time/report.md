# When can a causal interval serve as a clock?

A uniform event density lets an observer estimate ratios of elapsed proper times in flat spacetime without knowing the density. The absolute unit requires calibration. If the density can vary freely, identical observations can correspond to proper-time ratios of 1.5 and 3.497.

## What the order tells us

Mark two timelike endpoints. Their causal interval contains all events after the first and before the second. The target is maximal proper time between the endpoints, measured along the straight inertial path in flat spacetime. The elapsed time along a general moving observer's path requires additional information.

A finite ordered set already reveals its size. To isolate what the arrangement contributes beyond the count, sample 64 interior events uniformly in a unit interval and triple all coordinates, endpoints included. The condition for causal order, future orientation with $Δt^2 ≥ |Δx|^2$, is unchanged. Every comparison and longest chain agreed in all 30 paired trials in each of 2, 3 and 4 spacetime dimensions. This equality follows exactly from dilation symmetry. Under uniform sampling conditioned on the count, even the probability law of the arrangement is independent of interval duration.

## What a calibrated count adds

Assume a known dimension D, light speed one, flat metric, and a homogeneous Poisson process with rate ρ per unit spacetime volume. In the rest frame of the endpoints, a slice a time s from the center has spatial radius $T/2-|s|$. Integrating the volumes of these balls gives

$$
V_D(T)=C_D T^D, \qquad C_D=\frac{π^{(D-1)/2}}{2^{D-1}D\,Γ((D+1)/2)}.
$$

The interior count N has mean $ρC_DT^D$. Thus $\hat T=(N/(ρC_D))^{1/D}$. A common unknown rate cancels from the ratio $(N_2/N_1)^{1/D}$. This estimator is consistent as density increases. At finite density the nonlinear root and random denominator can bias it. The leading relative standard deviation of a single time estimate is $1/(D\sqrt{E[N]})$. Increasing all lengths by a factor a and dividing ρ by $a^D$ preserves the entire observed law. An absolute time unit remains unidentified.

## Sampling experiment

Use disjoint intervals centered at times 0 and 2 with durations 1 and 1.5. For each dimension and density run 500 independent pairs. Choose rates giving 16 or 256 expected events in the first interval under constant sampling. Compare these counts with an inhomogeneous process of rate $ρg(t)$ where $g(t)=1+t^2/3$. The latter uses Poisson thinning with uniform spacetime proposals. Angular positions can be integrated out because the rate depends only on time. The code checks all mean counts or weighted sums against their analytic expectations within five Monte Carlo standard errors.

With 256 expected baseline events the results were as follows. The correction column uses the sum of inverse sampling factors $1/g(t_i)$ in place of each count. It requires independently supplied timestamps and a known rate profile.

| Spacetime | Uniform mean ratio | Uniform ratio RMSE | Varying rate mean ratio | Corrected mean ratio |
|---|---:|---:|---:|---:|
| 1+1 | 1.5056 | 0.0548 | 2.2924 | 1.5013 |
| 2+1 | 1.5043 | 0.0385 | 1.9942 | 1.5037 |
| 3+1 | 1.5004 | 0.0268 | 1.8538 | 1.4999 |

For 1+1 dimensions the uniform single-time root mean square error on the first interval decreased from 0.1299 to 0.0308 as expected counts increased sixteenfold. For the varying rate, more events sharpen the wrong answer. Averaging the sampling factor over an interval centered at c gives

$$
\bar g(c,T)=1+\frac{1}{3}\left(c^2+\frac{T^2}{2(D+1)(D+2)}\right).
$$

The uncorrected ratio converges to $1.5(\bar g_2/\bar g_1)^{1/D}$, yielding 2.2907, 1.9893 and 1.8538 respectively. Agreement with the measured means identifies the source of bias.

## Exact ambiguity even with infinitely many observations

Consider a flat metric η and a second metric $g(t)^2η$ using the same positive function above. Every causal relation is identical because multiplying the metric by a positive scalar preserves the light cones. The volume element gains a factor $g(t)^D$. Give the second world an event rate $ρ/g(t)^D$ per unit physical volume. Its Poisson intensity in the common coordinates equals that of the uniform flat world point by point. Even the complete sampled orders, with all counts, have the same distribution.

In the second world, the maximal duration between spatially stationary endpoints is $\int g(t)\,dt$ because any spatial velocity reduces the integrand. For these intervals that gives 1.02778 and 3.59375, a ratio of 3.49662. No statistic of the shared observations can distinguish this from 1.5. This counterexample allows both geometry and rate to vary. The earlier flat-space count estimates assume a fixed metric family.

Run python3 run.py to regenerate results.json. A clean repeat reproduced the file byte for byte. These experiments supply causal structure, dimension and a sampling law. They test time reconstruction under those assumptions and leave their microscopic origin open.
