# R467 — Static clocks pass, moving composite clocks fail in R465

**Finding.** At gradient exponent B=2, exact equality of scalar tail charge and rest energy coexists with a strict excess of inertial mass over rest energy for every nontrivial spherical rotating profile of the stated type. The difference depends on binding strength. It spoils universal free fall for these extended bodies in an adiabatic external field. The moving phase also fails the common metric prediction at order v². This is an analytical small-velocity response calculation with numerical coefficients. It does not establish existence or stability of a finite-velocity nonlinear branch.

## Static consistency

I used R465's radial solver for profiles, then integrated the static equations separately and solved an independent linear response problem. The action is

    2L = s_t² − |∇s|² + |φ_t|² − C |∇φ|² − exp(2s)|φ|²,
    C = exp(2B s),   φ = u exp(iωt).

Use integrals divided by 4π, and denote the integrals of ω²u², exp(2s)u², C|∇u|² and |∇s|² by K, M, D and F. The scalar equation is Δs = exp(2s)u² + B C |∇u|². It gives s<0 with s(∞)=0 and tail −A/r, A=M+BD. The u equation gives K=M+D. Rescale both profiles by replacing r with r/λ at fixed ω. The integrated Lagrangian is [λ³(K−M)−λ(D+F)]/2. Stationarity forces F=2D. The rest energy E=(K+M+D+F)/2=K+D=M+2D. Thus **A=E at B=2**. The exterior energy A²/R in F matters. At scaled radius 30 and 12,000 phase elements across all tested B and amplitudes, relative source and virial discrepancies were below 2×10⁻¹⁰ and 3×10⁻¹².

An asymptotic shift c of s maps the static B=2 solution to

    s_c(r)=c+s(exp(−c)r), u_c(r)=exp(−2c)u(exp(−c)r), ω_c=exp(c)ω.

The conserved charge Q=K/ω stays fixed. E_c=exp(c)E, giving passive coupling dE_c/dc=E. The transformation is a checkable exact solution, not evidence for selection of the scaling. At c=±.1 and u(0)=.005,.02 the energy ratios were .904837418 and 1.105170918, and Q ratios unity within 1e−15. Direct differencing of transformed radial equations decreased scaled residuals by 16 on quadrupling resolution. Thus these static clocks agree on redshift for a locally constant ambient field.

## The independent kinetic coefficient

Let y=x−vt ẑ. Take a traveling profile with phase θ=ωt−vωζ(y) and ζ=zeta(r)cosθ_polar. By parity and time reversal the first-order correction is in phase. The amplitude and s adjust at order v². Their variation drops out of the stationary action to that order. At fixed Q the same coefficient follows by Legendre transformation of ω. The integrated action along the family, after subtracting ωQ, is −E(Q)+I(Q)v²/2+O(v⁴), with

    I=(D+F)/3 + ω² max_ζ ∫u²[2∂zζ−C|∇ζ|²] d³x/(4π).

The maximum is the moving charge continuity equation ∇·(Cu²∇ζ)=∂z(u²). A constant phase offset is immaterial. Restricting the trial function to ζ=kz and optimizing k gives

    I ≥ D + K / ⟨C⟩,     ⟨C⟩ = ∫Cu² / ∫u².

For B=0 this is saturated and I=E. At B=2 the factor C is below 1 wherever s<0, **proving I>E**. A velocity-dependent phase adjustment is essential. Translating only the static amplitude misses most of the inertia.

For numerical response I solved −(r²Cu² zeta')'+2Cu² zeta=−r²(u²)' with linear radial elements, regular origin, natural outer flux, and midpoint coefficients. The variational maximum equals ∫ζ[−∂z(u²)] at the solution. The empirical ratio in the last column below is obtained from centered differences along the stationary family, using Δu(0)/u(0)=.002. The identity dE/dQ=ω is satisfied within 3.1×10⁻⁸. Increasing that step to .01 changes dI/dE by at most 1.4×10⁻⁵.

| u(0) | lower bound I/E | computed I/E | passive acceleration / test acceleration | dI/dE |
|---:|---:|---:|---:|---:|
| .001 | 1.00368946 | 1.00368993 | .99632363 | 1.01109 |
| .005 | 1.01839952 | 1.01841115 | .98192170 | 1.05579 |
| .020 | 1.07291614 | 1.07309945 | .93188008 | 1.22825 |
| .050 | 1.17923841 | 1.18035381 | .84720361 | 1.59726 |

Increasing scaled domain from 20 to 30 and elements from 2000 to 12000 changes I/E by less than 1.2×10⁻⁸. B=0 gives unity within 4×10⁻¹¹. Its tail ratio A/E differs from one since B=0 does not have the B=2 static identity.

In a slowly varying exterior with negligible tidal effects, initial acceleration is −(E/I)∇s at B=2. At fixed Q the comoving phase rate is −∂L_eff/∂Q=ω−v² I'(Q)/2+O(v⁴). Therefore the fractional dilation coefficient relative to the usual v²/2 is dI/dE. The predicted fractional differential rate between the .005 and .020 profiles at v=.1 is ≈8.62×10⁻⁴ at leading order only. The finite-speed remainder has not been measured. As binding vanishes, the discrepancy shrinks.

The original mediator has constant characteristic speed 1, while matter has speed exp(2s). Replacing s_t² by exp(−4s)s_t² matches those cones. It adds the strictly positive integral of [exp(−4s)−1]|∇s|²/3 to I at unchanged E. For u(0)=.005 and .020, I/E then becomes 1.01842596 and 1.07332671. Common characteristic cones alone cannot restore boost universality here.

## Static post-Newtonian comparison

For short-wavelength matter E_p²=exp(4s)p²+exp(2s)m². With U=A/r and s=−U the effective static metric is g_tt=−exp(−2U), g_ij=exp(2U)δ_ij. The coefficients of −1+2U−2β_PPN U² and 1+2γ_PPN U give β_PPN=γ_PPN=1 for this exterior. These are test-ray static coefficients only. There is no g_0i response in this prescription, and the full preferred-frame PPN parameters are not inferred from this comparison.

The optical index is n=exp(2U), versus n=(1+U/2)³/(1−U/2) in isotropic Schwarzschild coordinates. For x=b/r and t=A/b, ray bending is 2∫dx / sqrt(n(tx)²−x²) up to x₀=n(tx₀), minus π. Substituting x=x₀ cos θ removes the endpoint singularity. Equivalently setting y=x/n converts the integral to the flat measure dy/sqrt(1−y²) multiplied by 1/(1−d log n/d log x). For n=1+2U+cU² this multiplier is 1+2ty+(4+2c)t²y²+O(t³). Thus bending is 4t+(2+c)πt². The scalar exponential gives **4π** instead of **15π/4** at second order. At t=10⁻⁵ numerical coefficients after subtracting 4t were 12.56685 and 11.78140, tending to 12.56637 and 11.78097. The B=0 control is zero.

The phenomenological matter cone and mass couplings are imposed. The consequential failure is already present in slow composite motion in vacuum, independently of how precisely one matches leading lensing.

## Replay

Run `OPENBLAS_NUM_THREADS=1 ../../round417/relational/.venv/bin/python audit.py` from this directory. Output in results.txt includes all resolutions, both derivative increments, lensing quadratures and background residuals. The last matched_I/E column is the exp(−4s) mediator intervention, meaningful for cone matching only at B=2.
