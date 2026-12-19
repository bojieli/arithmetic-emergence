# R1033 · A zero-area drive that separates the R1027 corrected clocks

**W and P disagree by 1935.50 microtime in the odd response, versus 136.86 for the earlier R1008 drive.** Calibration and detector coefficients stay fixed. The drive maximizes a linearized objective on the restored preparation. Its full nonlinear signal is 0.10% below the linear forecast.

Use the [protocol](protocol.md), the [R1027](../../round1027/rate/report.md) dense causal readout and the R1008 restored isolated trajectory for each species. Measure mean corrected age over integer times 2096–2176. The odd W−P gap is half the difference of the two W−P gaps for opposite inputs. The incident age integral is common and cancels. It vanishes at late times for every drive here. All numbers below are microtime.

## Linear detector and adjoint

Let φ be the unwrapped argument of the launch projection onto Fourier index two. The isolated reference gives age y(φ), five normalized features and channel mean μ(φ) via local degree-15 interpolation. At isolation yᵢ=i and feature residuals xᵢ are zero. With the launch projection fixed, δφ is the imaginary part of the projected perturbation divided by the isolated projection. Then

    δy = y′ δφ
    δx₀ = (mean δz − μ′ δφ)/(1+μ)
    δx₁:₅ = Dfeatures·δz − features′ δφ.

A prime denotes the derivative of the isolated interpolant with respect to phase. A stencil changes at a knot. I average the two one-sided slopes, appropriate to a symmetric odd derivative. There is no claim of a two-sided Fréchet derivative of the switched implementation. The launch signal at the center does not change.

Write w for the normalized late-window weights. The trapezoidal integral has nodal weights a from adding half the sum of w at j≥i to both endpoints of each interval [i−1,i]. The lag regressors are current x and differences xᵢ−x(yᵢ−d), with d=1,2,4,8,16,32,64,128. The equilibrium residual vanishes identically. Derivatives of the lag positions and of the integration measure therefore multiply zero. If S_d takes index max(i−d,0), the adjoint of the dense corrected mean is

    c = a β₀ᵀ + Σ_d (a−S_dᵀ a) β_dᵀ
    δscore = Σᵢ (wᵢ δyᵢ − cᵢ·δxᵢ).

[detector.py](detector.py) implements this transposition. For random center perturbations of scale .001 and symmetric difference step 10⁻⁵ the absolute discrepancies are 3×10⁻⁹ W and 3×10⁻⁸ P. See W (`l.log`) and P (`p.log`).

The field adjoint sums the 125 sensor gradients into 65 orbit representatives. Starting from the R1002 transpose of leapfrog, inject this observation at each saved frame and propagate backward with the transposed radial stencil and folded graph adjacency. Isolated checkpoints and replayed frames stay in memory. For step zero the dependence on initial velocity is Δt, while the acceleration uses Δt²/2. Sum the resulting displacement and velocity adjoints over channels at each positive radius and divide by twice the radius. This gives two arrays acting directly on the initial primitive H(r) and waveform b(r), matching the actual nonlinear launch. No free-propagation approximation enters the new objective. The old feature nulls in the secondary test still use their original R1008 kernels.

## Optimization and checks

Use the 78 translates of (1−x²)⁴ on |x|≤1 with width parameter 50 and centers 205,225,…,1745. The coefficient sum vanishes. Enforce a continuous peak of .0031655 by bounding the degree-eight Bernstein coefficients on each unit subinterval. Relax to the integer samples for a numerical upper bound. Direct evaluation at all segment derivative roots checks the feasible waveform. The two linear programs (`design.log`) bracket the maximum at **1937.420–1937.491**. The old 30 feature constraints on both preparations reduce that bracket to **288.585–288.782**. These bounds are floating-point estimates for a fixed linear score. They do not optimize nonlinear or random-cadence responses.

On the original R1008 waveform the new adjoint predicts W and P odd corrected ages −4.77 and −142.14, compared with measured −5.00 and −141.86. For the new primary waveform (`free.npz`), the full nonlinear signed W−P gaps are +1558.75 and −2312.25. The primary corrected odd gap comes from W +104.35 and P −1831.15. On the more constrained waveform (`null.npz`), correction increases the odd disagreement.

| Design | Step | Strength | Raw odd gap | Corrected odd gap | Linear forecast at .0625 |
|---|---:|---:|---:|---:|---:|
| Primary | .0625 | Full | 7841.68 | 1935.50 | 1937.42 |
| Primary | .0625 | Quarter ×4 | 7856.86 | 1937.32 | 1937.42 |
| Primary | .04 | Full | 7841.69 | 1986.29 | 1937.42 |
| With 30 nulls | .0625 | Full | 214.69 | 288.46 | 288.59 |
| With 30 nulls | .04 | Full | 219.79 | 292.73 | 288.59 |

Nonlinear scores (`results.log`). The second step uses a matching isolated calibration without redesign. It changes the primary corrected gap by about 2.6%. The nulls only apply to the design step. Both signed histories pass the strictly positive increment check. These results expose preparation-dependent residuals of this particular trained estimator across two species. They leave open a different detector, a different preparation or a point-body limit.

## Replay

From this directory run `shasum -a 256 -c freeze.sha256` and `../../round417/relational/.venv/bin/python summarize.py`. For full regeneration in a sibling copy run `sh kernel.sh && sh run.sh && sh secondary.sh`. The first script builds the adjoint from R1002, the second freezes the new designs and simulates both signs, and the third adds the step sensitivity. Only compact kernels, drive coefficients, logs and scores are stored. The nonlinear simulations stream the center trajectories to the detector.
