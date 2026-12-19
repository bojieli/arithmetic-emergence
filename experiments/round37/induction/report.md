# What can an observer infer about an unknown wave update?

**The same spatial interactions can be recovered without knowing the coordinates or the exact force law, provided the disturbances vary independently across the network.** On a restricted set of waves three different graph laws agree with the simulator indefinitely. Changing the launch gives an experiment that separates them.

## What the learner sees

There are 35 real-valued sensors with fixed, randomly permuted identifiers. The observer gets 360 four-frame movies from independent resets. It receives no positions, graph, step duration, velocity field, weights or equation. Fit each output channel separately by Householder least squares. An observation is the first one, two or three lagged frames immediately preceding the predicted frame, with choices compared on the same target. The learner can assign any linear coefficient to any allowed channel at each lag. There is no constraint enforcing a wave equation, locality, reciprocity or shared coefficients.

The most flexible tested model adds five odd piecewise linear functions per present channel, including every remote channel. Each has the form $\operatorname{sign}(x)\max(|x|-k,0)$ at knots 0.05, 0.15, 0.35, 0.65 and 0.85. This model has 280 predictors per sensor. It assumes a time-independent additive map and finite memory. It cannot discover every nonlinear interaction.

For each output, the largest nonlinear coefficient pointed to its own present sensor. The weakest of these 35 peaks was 0.0222 and the largest remote coefficient magnitude was 0.00527 or less. This supports restricting the nonlinear dictionary to that channel. The broad model still gave 140 spurious directed connections at the fixed linear-weight cutoff of 0.006. Flexible prediction alone is a weak test of graph recovery.

## Competing laws and new disturbances

Compare models including a two-frame fit with eight local piecewise linear functions, at knots 0.02, 0.04, 0.08, 0.15, 0.25, 0.4, 0.6 and 0.85. This fit recovered **all 210 directed nearest interactions** and no extras using the same cutoff on absolute present-frame off-diagonal weights. Their mean fitted values in the three true weight classes were 0.0187495, 0.0281245 and 0.0499996. The previous-frame coefficient on the target sensor averaged −0.999997. Its largest off-site counterpart was below 0.000029. The cutoff is a reporting choice. It does not affect prediction, which uses every fitted coefficient.

On 128 fresh random resets, next-frame root mean square error was 0.0000382. A purely linear two-frame model achieved 0.00260, adding a local cubic gave 0.00116 and adding a hyperbolic tangent gave 0.000971. The broad three-frame fit gave 0.000179. A one-frame model with the actual force feature gave 0.261. A two-frame model restricted to the target sensor alone gave 0.0413.

The extrapolation test starts with 35 single-site displacements and 32 smooth waves with varying phases. The forecaster receives the starting three frames, then iterates its own predictions. After 24 predicted steps, RMS error over sensors and launches was 0.000407 for the local piecewise linear model, 0.00224 for the broad model and 0.0413 for the linear model. These are endpoint errors. None of these three models was given a logarithm.

A second comparison explicitly includes the true nonlinear feature $x\log(x^2)$, continued by zero. This tests identification within a supplied dictionary. The two-frame model reached endpoint RMS error below $8×10^{-15}$. Adding a third frame gave no improvement and its largest coefficient was below $1.1×10^{-13}$. Providing incorrect graph masks even with the true feature gave endpoint errors of 0.0942 with only axial edges, 0.0948 with a reflected diagonal and 0.260 with longer vertical edges. These comparisons allow independent coefficients on every permitted edge and lag.

## Simulator disclosed for audit

The hidden grid is a periodic 7 by 5 rectangle. Each site has two horizontal neighbors of weight 0.8, two vertical neighbors of weight 0.45 and two diagonal neighbors in opposite directions along $(1,1)$ of weight 0.3. With x the current field and y the preceding field, the next value is

$$2x_i-y_i+\frac1{16}\left[\sum_j w_{ij}(x_j-x_i)-1.3x_i+0.1x_i\log(x_i^2)\right].$$

The true linear self coefficient is 1.725 and the nonlinear coefficient 0.00625, both recovered to rounding by the logarithm fit. These observations establish the products of the timestep squared and the force parameters. A simultaneous timestep rescaling and inverse-square rescaling of the forces leaves the sampled recurrence unchanged.

For a random reset choose x uniformly in [−1,1] per site and $x-y$ uniformly in [−0.35,0.35]. Generate two further frames by the hidden rule. A stronger perturbation triples x before defining y. Single-site starts use a unit displacement and zero first difference. Smooth starts sum a horizontal cosine and a vertical sine with a smaller diagonal first difference. The same test cases are used for each model. These are synthetic comparisons in a selected family.

## Two limits on inference

**Unexcited directions.** If both initial frames depend only on horizontal position, every subsequent frame does too. Vertical springs vanish on this subspace. Diagonal springs become horizontal ones. Thus the following changes are invisible, even with infinitely long noiseless records of these waves.

* Combine the horizontal and diagonal weights into horizontal edges of weight 1.1 and remove the diagonal.
* Reflect the diagonal from $(1,1)$ to $(1,-1)$.
* Replace vertical hops by length-two vertical hops of weight 0.9.

Over 20 stripe launches for 24 steps the largest difference from the original law was below $1.6×10^{-15}$. A single localized unit displacement at rest distinguished every alternative on the next frame. The peak absolute discrepancies were 0.01875, 0.01875 and 0.05625. Sensor identities must stay fixed. The reflected lattice alone is isomorphic under a coordinate reflection.

**Unvisited amplitudes.** A second simulator adds $-2\operatorname{sign}(x)\max(|x|-2,0)^3$ inside the force brackets. This change was exactly invisible in training and validation. On 48 large-amplitude launches the maximum next-frame discrepancy reached 0.0598. Even exact recovery of an update on observed states leaves its continuation outside that range uncertain.

## Noise and reproduction

With independent additive Gaussian noise of standard deviation 0.001 in all four training frames, the eight-function fit still recovered the graph at the same threshold. Its endpoint error on clean test starts rose to 0.0116. At standard deviation 0.01 it missed one edge, added 344 false connections and gave endpoint error 0.115. These are individual seeded noise tests. The threshold and models were designed for this experiment. No claim is made that a physical observer can see every state variable or reset the universe.

Run `python3 run.py` with a C++17 compiler. The script includes its least-squares solver and writes fitted coefficients, reconstructed adjacency, errors and control results to `results.json`.
