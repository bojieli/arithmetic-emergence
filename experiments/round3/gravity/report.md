# Can several clocks resolve what radar misses?

**Finding.** In the previous one-parameter family, stationary proper-time measurements at known optical radii recover the curvature parameter. A crossover design eliminates constant instrument gains without synchronizing clock origins. Unknown site-dependent bias and unsampled spatial variation give separate, exact counterexamples to unrestricted reconstruction.

## Experiment and identification

On a disk of radius one use units with light speed one and

$$
g=Ω(r)^2(-dt^2+dx^2+dy^2),\qquad
Ω_K(r)=(1+Kr^2/4)^{-1},\qquad r^2=x^2+y^2.
$$

The Gaussian curvature of the static spatial slice is $-Ω^{-2}Δ\log Ω=K$. All these metrics have the same null trajectories in these coordinates. At the origin $Ω=1$. A calibrated central reference measures instantaneous-reflection round trips of duration $2r$ and broadcasts pairs of pulses one central unit apart. A stationary observer times receptions using a clock whose stable, unknown positive rate gain is $b_i$. Its elapsed reading is $b_iΩ(r_j)$ at site j. This ignores all elapsed times during relocation and assumes no post-transport changes to gain or position. No accelerometer or gravitational dynamics is assumed.

Distribute five portable clocks among radii 0, 0.4, 0.6, 0.8 and 1. Rotate the assignment cyclically through five rounds so each clock visits each site. Timestamp origins are arbitrary. Within-pair subtraction removes the origin. The geometric mean of elapsed readings at j divided by its counterpart at zero is $Ω(r_j)/Ω(0)$ because the product of instrument gains cancels exactly. In log space this is a two-way additive model. More generally, if clocks and sites form a connected bipartite observation graph, equal observations force all clock log-gain differences to be a common constant and site log-rate differences to be its negative by following each edge. Fixing the central reference removes that ambiguity.

The decoder receives timing arrays and the site grouping, with no true positions, gains or curvature labels. It estimates r by averaging round trips and halving, then fits $Ω^{-1}-1=K r^2/4$ through the origin. A single calibrated remote rate would suffice in this restricted family. Redundancy tests calibration and model mismatch. Errors on both axes and the nonlinear transformation mean the fit need not be unbiased.

## Simulation

Each condition uses 512 paired trials with seeds 400 through 911. Each timestamp and each round-trip duration receives independent Gaussian error with SD σ in central time units. Offset is uniform on [−10,10] for each instrument placement. There were no nonpositive intervals. All noiseless K fits had RMSE below $10^{-12}$.

|K|Mean ± SD, σ=0.002|Mean ± SD, σ=0.02|Within 0.25 at σ=0.02|
|---:|---:|---:|---:|
|−1|−1.00014 ± 0.00617|−1.00134 ± 0.06179|512/512|
|0|−0.00022 ± 0.00781|−0.00140 ± 0.07828|511/512|
|1|0.99970 ± 0.00982|0.99907 ± 0.09844|508/512|

**Gain control.** In a flat geometry assign instrument i the rate $b_i=Ω_1(r_i)$ of its initial site. Without rotation even noiseless observations coincide with K=1 and perfect instruments. With σ=0.002 the fitted mean is +0.99970. Rotation reduces it to −0.00024 with SD 0.00869. If the factor follows the site instead of the instrument, the fitted mean remains +0.99970 after rotation. In general an unknown site multiplier $s_j$ makes only $s_jΩ(r_j)$ observable. Testing independently characterized clock technologies can challenge particular site effects but cannot exclude a universal multiplier by these data alone.

## A residual ambiguity with perfect clocks

Define

$$
B(r)=r^2\prod_{a\in\{0.4,0.6,0.8,1\}}(1-r^2/a^2),
\qquad \widetilde Ω=Ω_K\exp(λ B).
$$

At every sampled site B vanishes. Every null-path time and every stationary timestamp interval therefore agrees exactly, even with arbitrarily many repetitions. At the center $ΔB=4$ and the true spatial curvature is $K-4λ$. Choosing K=0 and λ=−0.5 hides central curvature +2 behind observations identical to flat space. The code confirms equality using the same noise draws. For any finite positive list of radii the same construction works with the corresponding factors. A clock continuously recording its path between sites would provide additional data outside this argument.

Add an observer at radius 0.25 and repeat with six clocks in six rounds. Hold out this radius from the curvature fit. Reject the fitted response if the absolute held-out rate residual exceeds 0.005. At σ=0.002 the synthetic control rejects 2/512 flat trials and 512/512 perturbed trials. Mean residuals are −0.000058 and −0.013282. The threshold and perturbation are exploratory, and this probe site was chosen to expose the discrepancy. A new bump could hide at the enlarged finite set. Finite clocks test a model class, while arbitrary smooth metric recovery requires stronger regularity assumptions or dense data.

Run `python3 run.py` in this directory. The standard-library script generates results.json. This is synthetic identification in a static geometry. It does not infer a field equation or demonstrate that matter produces the measured geometry.
