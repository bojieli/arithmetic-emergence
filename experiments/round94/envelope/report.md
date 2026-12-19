# Does allowing a Gaussian packet to change width explain its phase?

[Round 93](../../round93/phase/report.md) tried adding a uniform nonlinear frequency shift to the linear phase of a spreading Gaussian packet. The predictions failed for most strong launches. A more consistent approximation allows the width, local intensity and phase to evolve together. We froze an alternative before the enlarged width-9.5 strong cases in round 90.

## Model

Assume a complex envelope a satisfying

    i ∂ₜa = −½ Σᵢ Dᵢ ∂ᵢ²a + f(|a|²)a.

The transverse curvatures are equal. Compare f=0, the weak cubic response f(I)=gI and the intensity-dependent shift inferred from the unmodulated upper plane waves in round 91. For the third choice interpolate their measured frequency shifts linearly in intensity, after the same small change of carrier as round 93, and include f(0)=0. A predicted amplitude above 160 is outside the measured range and counts as failure. The empirical response function is an assumption. Its time dependence and dependence on preparation in round 91 limit its transferability.

Restrict the envelope to the form

    a = √I exp[−½ Σᵢ xᵢ²/sᵢ² + i(½ Σᵢ bᵢxᵢ²−θ)].

Use coordinates relative to the moving center. At fixed norm N=π^(3/2)I s₁s₂s₃, the peak intensity is I=α²s³/(s₁s₂s₃), with all initial widths s and all initial width velocities zero. Define V(I) as the integral of f from zero to I, density ρ=|a|², μ=∫ρf(ρ)/N and P=μ−∫V(ρ)/N. All integrals are over space.

The variational Lagrangian divided by N is

    θ′ − ¼ Σᵢ [bᵢ′ sᵢ² + Dᵢ(1/sᵢ²+bᵢ²sᵢ²)] − ∫V(ρ)/N.

Varying the chirps gives sᵢ′=Dᵢ bᵢsᵢ. Variation of widths and of N in the original Lagrangian gives

    sᵢ″ = Dᵢ²/sᵢ³ + 2DᵢP/sᵢ,
    θ′ = Σᵢ Dᵢ/(2sᵢ²) + μ + 3P/2.

For the cubic response μ=gI/2^(3/2) and P=μ/2. This reproduces the initial width acceleration in round 89. For the measured response the Gaussian-weighted integrals are evaluated over each interpolation interval using the error function. The ordinary differential equations are integrated with fourth-order Runge–Kutta. The free prediction is compared to the exact Gaussian spreading formula and arctangent phase.

## Forecast and controls

The [protocol](protocol.md) specifies four primary tests. Each uses the 723.2-unit enlarged simulation of width 9.5 and a different strong amplitude. Before those launches the free-wave check exposed a [missing square in the phase expression](correction.md). The code was corrected to the predeclared formula. Earlier numerical forecasts are retained as superseded. No width predictions were affected. The final data reduction compares final axial and transverse widths relative to launch, each to within 0.10, and the slope of Θ to within 0.001. This slope removes the geometric phase using the observed center, as in round 93, and includes the model's own predicted phase from changing width.

## Outcomes

None of the four strong cases passed all three requirements for any model. The empirical shift model did predict the slope of the central phase to within 0.001 in three of four strong cases, at amplitudes 60, 70 and 80. Its absolute phase errors at 50, 60, 70 and 80 were respectively 0.00155, 0.000736, 0.000280 and 0.000022 angular units per time. All four axial predictions failed. The measured final axial width ratios were 1.386, 1.341, 1.388 and 1.450. The predicted ratios were 0.635, 0.798, 0.808 and 0.795. Only the highest amplitude passed the transverse test.

The free model and both nonlinear approximations passed for the enlarged amplitude-0.2 reference. The pure cubic evolution at amplitudes 70 and 80 reached the numerical small-width stopping criterion before the end. The model using measured shifts avoided that behavior. Its underestimated widths suggest that a single evolving Gaussian cannot capture the entire profile of these packets. A localized core plus dispersing radiation is one explanation deserving an independent test.

The phase agreement in three cases is evidence for a restricted effective prediction. The assumptions of a single Gaussian, an amplitude-dependent instantaneous shift and conserved envelope norm do not follow from the microscopic rule. In particular the measured plane response varies with duration. These simulations leave open whether a self-consistent, stable localized solution exists.

## Replay

Run sh replay.sh with Python 3 to rebuild all three forecasts and compare them with recorded observations. setup_inputs.py reconstructs the input catalog from the earlier rounds and extract.py reconstructs the observations from packet data and the phase reduction. The original superseded forecast files are isolated in their own directory. The forecast hash pertains to the corrected pre-observation calculation.
