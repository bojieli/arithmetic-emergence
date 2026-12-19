# A bound on scalar control of the acoustic speed

For the balanced tour and the rotor, no choice of the microscopic spacing gives a logarithmic axial speed sensitivity above **0.15509** on the long-wave branch. While this limits one possible mechanism for changing the causal cone, it does not limit clock shifts from internal mass scaling or deflection of massive particles.

## Assumptions

Take the quadratic cell functional in [R777](../../round777/null/report.md), fixed positive label-dependent bonds, connected internal graph with positive semidefinite Laplacian M, uniform kinetic term, scalar background ρ>0. The parameter is t=(hρ)². The long-wave limit is taken at fixed cell and t before varying t. Define K(t)=v² and α=d log v/d log ρ=tK′/K. This measures a local response in a uniform background, applicable as a ray approximation only when the background varies slowly.

## Proof

After imposing zero spatial mean for each label, let H=DᵀbD on the corrector space, D the periodic difference, and g=Dᵀb1. H is positive definite. Let J be the positive semidefinite cell graph penalty and use normalized inner products. Completing the square,

    K(t) = ⟨b⟩ − ⟨g,(H+tJ)⁻¹g⟩.

Diagonalize H⁻¹ᐟ² J H⁻¹ᐟ². For positive eigenvalues λᵢ write wᵢ for the squared projections of H⁻¹ᐟ²g. Zero eigenvalues contribute a constant. With A=K(0), B=K(∞),

    K = A + Σ wᵢ zᵢ,    zᵢ=tλᵢ/(1+tλᵢ),    Σ wᵢ=B−A.
    tK′ = Σ wᵢ zᵢ(1−zᵢ) ≤ (K−A)(B−K)/(B−A).

The inequality follows by nonnegativity of the weighted variance of z. Divide by K and maximize at K=√(AB). Hence

    0 ≤ α ≤ (√B−√A)/(√B+√A) < 1.

When B=A the response vanishes. For a layer stack A is the arithmetic mean over labels of the individual harmonic stiffnesses. In the infinite-penalty limit all labels share the same corrector, giving B equal to the spatial harmonic mean of the label-averaged stiffness. This proof also works for a general finite quadratic cell with H positive on the constrained space and a background-independent source term. No assumption of equal harmonic stiffness is required.

## Numerical checks

[sweep.py](sweep.py) solves the three cell problems directly at 13 spacings each. Results (`results.log`) give residuals and test the tighter pointwise inequality. The source tables were used in R769, R770 and R771. Spacing and background appear only in the combination hρ.

| Layout | √A | √B | bound | α at hρ=.04 | α at hρ=1.28 |
|---|---:|---:|---:|---:|---:|
| 125-step tour | .712768 | .974423 | .155083 | .005723 | .104184 |
| 250-step rotor | .712768 | .974423 | .155083 | .006703 | .105171 |
| 10-step XY | .739483 | .974423 | .137079 | .000817 | .100567 |

In particular, raising the coupling or enlarging the period in physical units within a fixed table trades stronger cone response for a shift in the vacuum speed. At hρ=.04 the rotor and tour have similar but distinct low-frequency speeds, while XY is already offset at t→0. In these experiments transverse stiffness was imposed and has zero sensitivity. A theory with background-dependent stiffness, changing cell geometry, nonuniform inertia or additional propagating modes requires a new analysis. This bound concerns the acoustic limit only.
