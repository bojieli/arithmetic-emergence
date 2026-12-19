# Which parts of the canonical model have precedents?

This targeted literature review identifies shared mathematical mechanisms. Priority for the complete Hamiltonian remains unverified. The [canonical protocol](../../round372/canonical/protocol.md) specifies the choices that enter the comparison.

## Binding and the status of matter

Set Q = S + q with S uniform. Write q² for the elementwise square. Since M annihilates constants, the exact interaction is

    F(Q)ᵀ M F(Q)/2 = (1+S)² qᵀ M q/2
                      + (1+S) qᵀ M(q²)/2 + (q²)ᵀ M(q²)/8.

For a normalized real mode of M with eigenvalue m² and G eigenvalue zero, the quadratic term has the same mass dependence as the interaction h φ² |χ|² with φ = 1+S in [Levin and Rubakov](https://arxiv.org/pdf/1010.0030), after normalizing the mode. [Loiko, Perapechka and Shnir](https://arxiv.org/abs/1805.11929) study stationary objects with a long-range massless field. These models have an exact continuous phase symmetry for a complex field. Our [vacuum analysis](../../round373/vacua/report.md) and finite-time localization tests do not imply such a symmetry. The two higher-order terms can transfer amplitude between modes. A spatially varying S also introduces gradient effects. A Q-ball stability argument cannot simply be transferred.

## Gravity

[Giulini](https://arxiv.org/abs/gr-qc/0611100) examines scalar gravity and zero light deflection. [Deruelle](https://arxiv.org/abs/1104.4608) explains how strong equivalence can survive in Nordström gravity. [Girelli, Liberati and Sindoni](https://arxiv.org/abs/0806.4239) obtain Nordström gravity for perturbations under specific conditions. The common feature here is narrower. In units with limiting speed one, the canonical leading dispersion ω² = k² + m²(1+S)² is the mass shell of a conformal metric (1+S)² η. The background changes the rest frequency while leaving the massless rays straight in this approximation. No equation for that metric follows from this identification alone. See the [moving binding calculation](../../round371/inertia/derivation.md).

A decisive diagnostic is the ratio α = ∂ ln E_rest / ∂S at S = 0 along a stationary family with the same internal invariants. A universally rescaled energy would give α = 1 even as the binding fraction changes. Compare against the independently measured far-field charge and passive acceleration. Verify stationarity and quantify action leakage before interpreting discrepancies.

## Relativity and clocks

[Barceló, Liberati and Visser](https://arxiv.org/abs/gr-qc/0111059) analyze conditions for one propagation geometry across modes. [Anber and Donoghue](https://arxiv.org/abs/1102.0789) study flow toward a shared limiting speed in interacting quantum theories. Neither establishes equal ticking for nonlinear bound objects. [Barceló and Jannes](https://arxiv.org/abs/0705.4652) describe dynamical contraction in a medium. [Todd and Menicucci](https://arxiv.org/abs/1612.06870) construct sound clocks. [Paige, Plato and Kim](https://arxiv.org/abs/1809.01517) show sensitivity to launch operations in a quantum model. The latter suggests a control, with no assumed equivalence to a classical packet.

In our [matched runs](../../round373/matched/report.md) and [half-step repeat](../../round373/strong/report.md), changing launch amplitude mattered. Separate inertial ticking after relaxation, accumulated phase during acceleration, and differential gravitational redshift. For the last, adapt the [NIST differential clock test](https://www.nist.gov/news-events/news/2018/06/nist-atomic-clock-comparison-confirms-key-assumptions-einsteins-elevator) by comparing changes in ln(ν₁/ν₂) as S changes. A null differential result also needs an absolute check since both frequencies could ignore S.
