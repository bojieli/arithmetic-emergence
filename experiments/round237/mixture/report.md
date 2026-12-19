# Can a fixed mixture restore both binding and light response?

Let a be the fraction of the original full bond potential and 1−a the fraction of the revised one/four potential. Keep the free equation, counter and coupling strength fixed. We assume a single reciprocal scalar interaction, a smooth prescribed gradient for transport, and a separate weak three-dimensional traveling bound profile at fixed action for the binding calculation. The transport test compares current response in a weak gradient. It does not use a measured gravitational bending coefficient.

## Eliminating the mixture parameter

Write β=v/c, Γ=(1−β²)^(−1/2). In the smooth wave limit the [transverse response calculation](../../round235/transverse/current.md) gives the full response 1 and the revised response 1−β². To first order the driving force is linear in the interaction. Hence

    R(β) = 1 − (1−a) β²,     R_light = a.

For binding, the [dilute profile reduction](../../round129/boost/report.md) has coupling ratios Γ and Γ⁻¹ respectively. Both have equal rest normalization. The mixed ratio is aΓ+(1−a)/Γ = ΓR. In stretched coordinates the longitudinal and transverse kinetic coefficients reduce to a common 1/Γ factor and the unit-action density picks up Γ. If the interaction strength at fixed speed is multiplied by j, the dilute binding potential scales as j² because it is emitted and received. At fixed action a dilation of radius R changes a gradient term as 1/R² and attraction as −j²/R. Optimizing the radius gives binding proportional to j⁴. This argument omits finite-action terms in the profile equation.

Relative to the purely revised interaction j=1+a(Γ²−1). The magnitude ν of the binding correction relative to the desired moving rate is therefore

    Γν(v)/ν(0) = [1 + R_light β²/(1−β²)]⁴.

At .8c, keeping this ratio within 1% forces a≤.00140101. Thus the smooth gapless response in this normalization cannot exceed 0.141% of the full response. At .95c the cap is .00026908. The relative error refers to the **binding correction**, which can be a tiny part of a clock frequency. It is not the relative error of the entire clock.

For a different diagnostic, demand the full gapless response as well as exact binding slowdown. For 0≤a≤1 the two errors are monotone in opposite directions. Bisection at .8c gives a=.09807 and a minimum worst error of .90193. This is a benchmark internal to this two-law family. General relativity does not supply the unit normalization used here.

## Direct check of the interpolation step

The simulation combines the two nonlinear bond energies and forces before each update. The free propagation, filter and saturation are unchanged. R235’s two endpoint records supply predictions for the centered signed transverse measurements with a=.001 and a=.5. Across three harmonics, two momenta, two mixtures and two times, the largest absolute discrepancy was 3.12×10⁻⁸. This is an independent evolution for the mixtures but shares launch design and solver code with the endpoint runs. It tests weak interpolation at finite spacing. It does not directly simulate moving bound clocks or a dynamical gravitating source. R129 and the envelope scaling supply that separate, conditional part of the calculation.

Run sh replay.sh to generate the two mixed laws, rerun the real field trajectories and check the scores. The original endpoint data are included.
