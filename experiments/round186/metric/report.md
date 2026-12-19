# Two clock rates converge while the direct neutral delay disappears

A common local time factor predicts the same fractional shift of both resting frequencies. A common local distance factor then predicts the same fractional change of the coefficient of p² in the squared frequency for each species, including the neutral one. In the axial low-frequency sector of the R129 law, both requirements hold at leading order in the lattice spacing. The neutral speed response vanishes in that limit. At finite spacing it is nonzero and the three speed responses differ.

## What is measured

Use the R150 coupling γ=.032 and the prescribed uniform soft displacement ε eₙ Φ, where e=(1,η,η,1) with η≈1.003522. A shift of Φ changes the local mode frequency Ω. Let

    A = −(1/γ) ∂Φ log Ω(0,Φ),
    G = −(1/2γ) ∂Φ log [∂_(p²) Ω²(0,Φ)],

evaluated at zero bias with axial momentum p. For a fixed mass and a metric with lapse N and axial scale B these imply A=−∂Φ log N/γ and G=−∂Φ log(N/B)/γ. This is a necessary condition on uniform dispersion. No field equation for N or B follows. A species-dependent mass adjustment could give a different interpretation.

## Derivation

The five-site transverse problem has eigenvalue mᵣ² for K₀L₁ at rest. On this cell the fifth step is the identity and the fourth step is the inverse of the first. Along the commuting W direction, the bare spatial operator L and interaction D are simultaneously diagonal in this basis for every p. With x=hεp, h=.2, sⱼ=2−2cos(jx),

    L = ε²mᵣ² + K s₁ + H s₅,
    D = ε²mᵣ² + K(.8s₁ + .2s₄),    K=K₀ε², H=1+K₀−K.

For neutral waves m₀=0 and the coupling has the two additional filters (1−L/C)². In the recurrence, replace L by L−2γ bₙD with bₙ=eₙΦ/√(1+eₙ²Φ²), including these filters for the neutral derivative. The four-tick transfer U gives Ω²=acos²(tr U/2)/(.8ε)². Only the derivative at zero bias is needed for neutral waves. The neutral sextic restoring term starts above linear order in the imposed bias.

At zero mass and momentum the soft eigenvector has entries eₙ. First-order perturbation of the four-step periodic equation weights each tick's change in L by eₙ². Thus define F=Σeₙ³/Σeₙ²=1.001767051. The two filters tend to one at zero momentum. Exactly at finite spacing,

    G₀ = F 4K/(K+25H).

At ε=1 the ratio G₀/F=.033148 approximately, the long-wave factor used in R150. For the charged branches, both L and D at rest equal ε²mᵣ². To leading order the relative change of each squared mass under a prescribed bias is −2γ Σeₙ²bₙ/Σeₙ². The factor mᵣ² cancels. Hence Aᵣ→F and the ratio of resting clock frequencies becomes insensitive even to a small finite prescribed bias. The leading p² term of D is down by ε² relative to the p² term of L. Thus Gᵣ→0. In metric language these observations allow equal fractional changes of N and B, a conformal rescaling, for these branches to this order. It leaves the local coordinate cone unchanged.

## Numerical tests

* From ε=1 to 1/1024 the two A values change from 1.002489 and 1.002733 to 1.001767052 each. The residual difference is 2.32×10⁻¹⁰. At Φ=.1 the fractional change in Ω₁/Ω₂ falls from 7.77×10⁻⁷ to 7.38×10⁻¹³. The negative bias gives the opposite sign. These finite controls prescribe a periodic field, without claiming that it solves the nonlinear vacuum equation.
* The neutral G falls from .0332070 to 2.64150×10⁻⁸. The two charged G values change from .0346523 and .0351408 to 2.77905×10⁻⁸ and 2.82542×10⁻⁸. Although both absolute discrepancies vanish, the final values still differ from G₀ by 5.21% and 6.96% of G₀. A common metric misses this first small correction. The final halving orders for the clock difference, each speed difference and the neutral response all lie within .000001 of two.
* The three vacuum axial speeds at ε=1 are 1.004174, 1.004898 and 1.005142. Refinement changes H and the common limit is about 1.099509 in the chosen coordinates. At ε=1/1024 all three agree within 1.1×10⁻⁹.
* The 76-digit calculation fixes the second checker slope by exact soft-mode periodicity, a change of 4.54×10⁻¹⁶ or less from the decimal parameter. The squared-angle series avoids cancellation. Changing both finite derivative increments from 10⁻¹¹ to 10⁻¹⁴ moved the coefficients by less than 5.04×10⁻²³. The neutral analytic discrepancy was below 1.61×10⁻³⁰. R130 double-precision free frequencies agree to 1.08×10⁻⁸ relative at worst.

## Implications

R129/active and R144/stress already showed suppression of the scalar interaction for smooth radiation. The new constraint is simultaneous agreement of the clock ratio, two kinetic coefficients and neutral speed under refinement. R148/age and R149/speed concern the motion and readout of finite packets. This homogeneous test leaves those questions open. R150/transit can show a real finite-spacing delay. A nonzero continuum delay cannot be inferred by extrapolating its direct uniform speed coefficient. A charged emitter that responds to the passing pulse could still change the detected waveform. That is a different mechanism from the speed of a neutral mode in a prescribed scalar field.

Run `sh replay.sh` in this directory. It uses Python's decimal arithmetic and the R130 refinement reference.

The R130 reference is bundled byte-for-byte as reference.json. The only external dependency is Python 3 with Decimal.ln and JSON support.
