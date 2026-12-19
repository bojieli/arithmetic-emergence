# Direct three-dimensional refinement of neutral transit

R182 observed positive central delay and inward tilt at ε=1. The R196 continuum perturbation in three dimensions predicts a much smaller center response and mixed slope signs. A calculation at a second spatial spacing in the actual nonlinear dynamics is needed to connect them. No continuum force terms are introduced in this run.

## Exact memory reduction

Use the R150 model, whose on-site force around the background is affine. A real field initially in counter harmonics 0, ±1 remains there. Write q=n+Re[c exp(2πiz/5)] at each spatial site. The source is purely charged and the launch is purely neutral. T=1−L₀/C acts on the counter mean and S=T n. The link energy depends on

    ⟨(Δq_filtered)²⟩ = (ΔS)²+|Δc|²/2,

where Δc=cᵢ−Uᵢⱼcⱼ and the Y transport phase is exp(2πi jx/5) for the signed hop j. Consequently the source and weights in the exact equation are neutral. Multiplying the charged field by a neutral weight cannot excite another counter harmonic. The two exact interaction terms in the acceleration are

    F_c = γ Σ w (bᵢ+bⱼ) Δc,
    F_n = T [γ Σ w ((bᵢ+bⱼ) ΔS + b′ᵢ ((ΔS)² + |Δc|²/2)/2) − ε⁴ S⁵].

The normalized variable is q_physical/ε, b(S)=S/√(1+S²), weights .8K and .2K on signed unit and fourth links, and the free operator is K L₁ + H L₅, K=K₀ε², H=1+K₀−K. Only the exact joint inversion of X and Y is used for storage. W is fully periodic. Keep eight real arrays per stored point, with the source checkpoint on host RAM. Abort if peak device allocation would exceed 94% of reported free memory. Limit to GPU2 and the authorized time window.

## Launches, readings and forecasts

Lower harmonic 1 starts at t=0 with amplitude .05 and R150 taper at physical width 12. Use the free predecessor phase at zero axial momentum at each spacing. At t=40 add the same neutral sheet of width 3 and amplitude ±.0002 on both slices centered at W=−20. There is no later drive. Measure the counter mean on the same 317 disk points in macroscopic coordinates at W=18,20,22 and b=0, ±2,…,±26 on X and Y, through 46 units after launch. Compare the odd sender signal with the exact transversely uniform one-dimensional nonlinear vacuum evolution. Include positive uniform .0001 bias in the one-dimensional calculation. Validate uniform and vacuum against full GPU measurements at ε=1. Use the same nominal ±5 fit window based on c_stub=h√(K+25H), the R182 convention. Also check window choices and the soft clock gain. Report both transverse θ=c_stub ∂_b δ and longitudinal excess slowness ℓ=∂_W δ with the original ±2 spatial increments.

1. At ε=1 and N600 cross-check receiver histories and projected quantities against the independent full five-counter R182 small run. Require fitted shifts, tilt and excess slowness at b=8,16,24 to agree within 1% relative or explain any discrepancy. Include a sender-absent record and controls where feasible. A failed validation suspends interpretation.
2. At ε=1/2, N1200 repeat the signed active pair at unchanged physical side 120. Predict the direct contribution to diminish roughly as ε² based on the known long-wave coupling. Require both center delay magnitude and each off-axis tilt magnitude below 60% of coarse. Test, without requiring, agreement within 30% of the simple interpolation from the coarse result toward R196 with weight ε². Preserve the sign of each measured slope.
3. At physical side 104 repeat ε=1,1/2 as image checks and, if time permits, ε=1/3 at N1560. Check convergence of delay and tilt numerically. Compare volume changes against both the coarse values and the smaller refined signals. The nearest reverse sheet at W=20 has center distance 64 and tapered support at distance 55 on the smaller box, beyond the main observation interval at the nominal soft speed. Dispersive tails and periodic source images remain possible.
4. The actual numerical pathway is separate from the question of a continuum metric. At most three spacings in the full nonlinear law can establish a trend but cannot prove a limiting characteristic or the absence of an independent scattering term.
