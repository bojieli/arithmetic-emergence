# A positive source from localized internal waves

The proposed cubic interaction produces an ordinary response of the same sign for opposite charged waves. Its direct total force equals **twice γ times the charged spatial difference energy**. Eighteen unforced packet trials reproduce the predicted source and first spatial harmonic within the preregistered 1% tolerance. The proportionality to total packet energy is approximate and depends on the mode and on the energy convention.

This result requires a change to the dynamics. The added potential explicitly breaks the inversion symmetry behind the [R73 sign obstruction](../../round73/selfsource/report.md). The sign of the coupling is an input. No externally held source, neutral compensator or damping is present.

## Exact gradient and source normalization

Use [R104's graph](../../round104/clocks/force.cu), oriented stride-one moves in x, y, W with the y move shifting z by x modulo five, and stride-five moves. The positive difference operator L has short weight K = .20890894205034952 and long weight 1. Write C = 12(1+K), P for averaging over z and replicating the mean, Q = I−P, D = I−L/C. These self-adjoint operators commute. The tuned checkerboard u₀ = σU has σ = (−1)^(x+y+W), U = (A,B,−B,−A,−A,−B,B,A), A = 84.79318771573914 and B = 35.209983648649875. Consequently Q u₀ = D P u₀ = 0.

Put w = Q u and S = D P u. Varying the additional potential −γ Σ S w Lw gives the following extra acceleration, with pointwise multiplication implicit.

    γ { D P(w Lw) + Q[S Lw + L(S w)] }.

The simulation includes both terms at every step. The first is neutral. The second acts back on charged modes. Summing over all sites including z eliminates the second and preserves the sum of the first, yielding γ Σ w Lw ≥ 0. The total is strictly positive for nonzero charged data on this connected graph. Individual sites need not have positive force. Since P includes the factor 1/5, this sum equals five times the sum of the visible means. We use the full unweighted sum throughout, with no cell-volume multiplier. The resulting dimensionless energy ratios are unchanged if both quantities receive a common volume factor.

For the tested launch there is no initial neutral deviation. Charged motion begins at order ε, the neutral response at ε², and charged backreaction from this potential at ε³. Therefore the leading contrast between γ = .001 and zero follows from independently propagating the ordinary tangent equation for the charged input a. The logarithmic interaction also has a quadratic term. It cancels from this contrast at that order. This is why the control is paired.

## A dynamical prediction before measuring the response

The update uses h = dt = .2 and the exact log remainder about u₀. Let f′_n = −.8 + .2 log |U_n|. The periodic vector e = (1,r,r,1) with r = 1 + dt² f′₀ is the [uniform temporal ground state](../../round72/topband/report.md), normalized at the first tick. For the summed deviation X, define W_n = e_(n−1) X_n − e_n X_(n−1). The predicted paired impulse per tick is

    [ΔW_T − ΔW_0] / (T dt²) = γ mean_n [ e_n Σ_i a_i (La)_i ] + higher orders.

Here Δ denotes the γ contrast, and T counts ticks. The right side uses a separate linear run with both initial slices identical to those of the nonlinear perturbation. For the first W harmonic multiply by exp(−2πiW/N) before summation. Propagate the predicted complex response from two zero slices using

    δ² X_q = (f′_n − λ_q) X_q + γ (1−λ_q/C) Σ exp(−iqW) a La,
    λ_q = 4K sin²(q/2) + 4 sin²(5q/2).

This follows by projecting the exact neutral gradient onto the spatial harmonic. It measures the time-dependent response to the packet, including the transfer factor of D. No fit to measured shifts enters either prediction.

## Unforced CPU results

Each visible direction has 30, 40 or 50 sites and every visible site has five counter values. The R104 lower magnetic cell is multiplied by a Gaussian along all three axes. We use harmonics 1 and 2 separately, wave number 0 or .12 radians per site, amplitudes .0075, .075 and .75, widths .8 or 1.2, phase rotations .73 and π, and a one-site W shift in the control matrix. The earlier slice includes the R104 Floquet phase and envelope displacement. Runs cover 16 or 24 ticks. These are compact finite-volume tests. They include possible periodic returns. The linear prediction uses the same finite volume.

* In the reference 30³ launch with harmonic 1, zero momentum, width .8 and amplitude .075, the predicted projected source is .00187983201158. The measured contrast is .00187983201018 and the zero-coupling signal is 1.55 × 10⁻¹⁴. The final summed field contrast is .01028661925. Increasing to 40³ changes the measured source by about .49%.
* All 18 nonzero trials yield a positive contrast. The largest relative impulse error is 1.18 × 10⁻⁷ or less. Worst relative waveform errors in the Euclidean norm over time are below 1.88 × 10⁻⁷ for the uniform sum and 2.49 × 10⁻⁷ for the first W harmonic. The γ = 0 control has magnitude below 1.61 × 10⁻⁹ of the predicted contrast in these trials. These unusually small residuals concern subtraction of paired, weakly nonlinear runs with a shared stencil.
* Reversing sign, rotating phase and translating by one site preserve the response at the displayed precision for both resting harmonics. Scaling the amplitude by ten changes the source approximately one hundredfold. The blank produces exactly zero deviation. A centered derivative of the added polynomial on independent mixed data agrees with the full gradient to relative error 3.91 × 10⁻¹¹ at step 10⁻⁵.

## Why total energy is only an approximation

Use the time average of the quadratic tangent energy

    E₂ = ½ Σ [ (central time difference of a)² + a La − f′_n a² ].

This is a specified diagnostic for a periodic background. It need not be conserved. The measured impulse per E₂ spans .00101419 to .00102255. An independent exploratory plane-wave check in bands.py gives .00100229 for resting harmonic 1 and .00100279 for harmonic 2. Multiplying the first spatial mode by the checkerboard replaces λ by C−λ. On that higher branch the value reaches .00107834, about 7.6% above the first resting mode.

For a Floquet mode of fixed λ with periodic squared norm after the z sum, discrete summation by parts gives

    mean E₂ = mean Σ [ (λ−f′_n) − (dt²/8)(λ−f′_n)² ] a².

The numerator instead weights a² by γ e_n λ. The script checks the energy identity independently. Even instantaneously a perturbation with zero displacement but nonzero velocity has positive kinetic energy and no direct source on that slice. A neutral perturbation alone has w = 0. The coupling therefore selects a particular component of energy.

A positive integrated source in a periodic box excites the marginal uniform mode. One cannot infer a bounded static response to net forcing from these runs. They establish neither a distant inverse-square force nor universal motion of probes, stability of the nonlinear carrier, or a self-sustained localized source.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py` and `python3 bands.py` here. Only a C++17 compiler and the Python standard library are required. The temporary executable writes raw.txt and the Python analysis writes results.json. The raw columns are case, γ (−1 denotes the linear control), tick, current and previous sums, summed log remainder, summed added force, Σ a La, summed squared central velocity, summed squared deviation, complex first W harmonic of the deviation, and complex first W harmonic of a La. Here a in nonlinear rows denotes the actual deviation. Final rows only contain state observables. bands.json records the exploratory plane control. The 1% criterion applies to the paired source and waveform tests, not to universality of the energy ratio.
