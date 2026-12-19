# Positive-frequency initial data in the nonlinear evolution

The [free comparison](../branch/report.md) replaces the original constant P/U ratio with the exact positive-frequency ratio on every band. This direct calculation repeats that preparation in the nonlinear evolution. The displacement remains the original independent chirp, with transverse (.30,.65), axial (.20,.90) on d=2 and L=120. It requires a global spectral construction of the initial canonical momentum. A pure frequency band cannot be assumed once interactions are active. The neutral launch and its previous slice vanish.

For each transverse and axial mode the CPU builds the complex canonical momentum coefficient. Three direct GPU Fourier sums invert the transverse Y transform with its five cell components, then X, then W. The previous slice is ψ₋₁=ψ₀−δP₀−.02Lψ₀. Both the previous slice and all subsequent fields receive the full affine guard. The nonlinear force and clocks are the same as in the [primary experiment](../method.md). Free comparison uses independent sphere synthesis and spectral stroboscopic powers from the branch study.

## Result

Both speed labels passed the joint projected-charge endpoint test for all three γ. The enclosure floor takes the minimum of stationary and moving unprojected intensity and charge fractions at T=30. Every moving case passed the relative-delay criterion at 36/75 timestamps only.

| k | γ=0 floor | γ=.032 floor | γ=0 delay ratio | γ=.032 ratio |
|---|---:|---:|---:|---:|
| .125 | .583679 | .583684 | .99473043 | .99473307 |
| .200 | .564001 | .564006 | 1.00098460 | 1.00098723 |

The ratio changes were below .00000265 at γ=.032 and below 2.58×10⁻⁹ at γ=.001. The larger coupling changed the inferred age by at most 4.07×10⁻⁶. The small interaction effects are consistent with a leading charged response proportional to γ² and do not repair the timing history. The projection sensor matched its independent free calculation to 2.49×10⁻¹³ of peak or better, and sphere fractions agreed to 3.03×10⁻¹³ absolute.

## Replay

Use the reserved GPU and environment described in [the parent guide](../replay.md). The original run used CUDA device 3 on cloudml. The source can be regenerated with python3 build.py. In a fresh directory without .txt and .part files, run python3 submit.py z0 and python3 score.py to test the free case, then python3 submit.py a0 and python3 score.py to obtain the active comparisons. Use z1 and a1 for the larger speed, retaining the shared stationary reference from group zero. Stage zero includes k=0 and .125. Stage one includes .20. The horizon is 32, chosen to allow stationary inversion through T=30. See [protocol.md](protocol.md) and scores (`results.json`).
