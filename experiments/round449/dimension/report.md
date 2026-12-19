# R449 — Can spatial directions compete, and what if the force is screened?

**Result.** The classical harmonic free energy in the extension tested here drives the system to one active axis. Adding a symmetric stiffness penalty produces a switch to all available axes. Three can be locally stable but never wins among four or more available axes in the grids tested. Separately, screening removes the arbitrarily weak three-dimensional binding premise of R412 in the nonrelativistic dilute theory. There is an all-profile lower bound on the charge needed to bind.

## Conductance experiment

The spatial graph in R372 has fixed dimension. As an additional hypothesis allow D interchangeable cyclic spatial directions with nonnegative conductances w summing to one. Zero conductance disconnects copies of a lower-dimensional graph. Each spatial site has the original 625 internal fields, with the same harmonic spectrum for orig and rev. Assuming rapid classical thermal equilibration and adiabatic changes in w, minimize the free energy per mode in units of half the temperature,

    F = mean log(δ + m² + Σ wᵢ qᵢ) + λ Σwᵢ²/2.

Here m² ranges over the exact harmonic cell spectrum (trace M² checked), q is 4 sin²(πj/n) or its fourth-order replacement q+q²/12. The mean is over all internal and spatial modes, δ is an IR mass-squared regulator, and λ≥0 is an introduced stiffness. The spatial operators here are separable. This tests the common harmonic limit with adjustable spatial gradients, excluding the additional finite-spacing twists of the microscopic solver. The equilibration assumption is imposed. Free waves by themselves do not thermalize.

**Reduction to finitely many candidate states.** Hold the sum of two positive weights fixed and write them as a±x. Pair each term in the free energy with its spatial momentum exchange. The combined logarithm is log(C²−x²(qᵢ−qⱼ)²), strictly concave in x² after averaging. The penalty adds a linear function of x². No minimum can occur strictly between x²=0 and x²=a². Therefore every local or global minimum is uniform over its active axes. At λ=0 the derivative in x² is strictly negative, so only a single active axis can minimize. This proof holds with arbitrary internal masses.

**Switch with stiffness.** Let fₖ be the unpenalized value with k equally active axes. The crossing penalty with one axis is 2(fₖ−f₁)/(1−1/k). In every row of large.txt this decreases strictly from k=2 to k=8. Thus for each tested D from 4 to 8 the all-axis state beats the one-axis state before any intermediate rank can do so, and always wins thereafter. Selected crossings for δ=.01:

| Period | Stencil | k=2 | k=3 | k=4 | k=8 |
|---|---|---:|---:|---:|---:|
| 5 | second | .43754 | .42645 | .41869 | .40513 |
| 51 | second | .40051 | .39520 | .39039 | .38073 |
| infinite | second | .40051 | .39520 | .39039 | .38073 |
| infinite | fourth | .50422 | .50090 | .49605 | .48477 |

Direct multinomial summation and independent Laplace integration agree at period 5. The infinite-period second-order kernel uses exp(−2t) I₀(2t). Fourth order uses 1024-point quadrature. These are infinite cycles at fixed spacing. The same ordering holds at δ=.0001. Replacing the internal multiplet with a single field of m²=0 or 1 also fails to produce a three-axis minimum at n=5, δ=.01.

**Dynamics and metastability.** At n=5, second order and δ=.01, the three-axis state is stable to splitting tangents above λ=.32985 and activating extra axes below λ=.39735. It never beats both rank one and rank eight (its crossing bounds .42645 and .33688 are reversed). As a stress test take λ=.381666, the midpoint of these incompatible bounds. Projected descent with step .2 from 32 Dirichlet starts each converged to these ranks:

| D | rank 1 | rank 2 | rank 3 | rank D |
|---|---:|---:|---:|---:|
| 4 | 2 | 3 | 6 | 21 |
| 6 | 0 | 0 | 1 | 31 |
| 8 | 0 | 0 | 0 | 32 |

At λ=0, 96/96 reached one. At λ=2, 96/96 reached D. This is a test of the stipulated gradient flow, with exact stationary states characterized above. A nonzero weight is a connectivity criterion. The diffusion return observable −2 d log P/d log t at t=1000 on n=501 yields 1.00013, 3.00113 and 6.00451 on the respective faces. At n=5 finite-size saturation removes this plateau.

**Scope.** No topological dimension has been derived for the original Hamiltonian. This minimal extension includes a dimensional ceiling, a fixed conductance budget and a thermal environment. It does show why an axis-symmetric harmonic mechanism can yield robust collapse without selecting three. A meaningful follow-up would compute the response of populated nonlinear states to anisotropy, including the energy cost of losing weak binding, and test whether the crossing order reverses for a range of densities.

## Screening and weak binding

Use rev, the imposed rotating charge J, and a dilute nonrelativistic amplitude ψ with ∫|ψ|²=J. Work at ambient amplitude 1, m=.41562694 and mediator μ=.09115289 (unit-coupling reference in the handoff). Integrating out the static attractive scalar gives

    E−mJ = T/(2m) − m² I/2,
    T = ∫|∇ψ|²,    I = ∫ρ(x) Gμ(x−y) ρ(y) dx dy,
    ρ = |ψ|²,       Gμ(k) = 1/(k²+μ²).

No other contact, relativistic, or higher-order terms are included. The Gaussian ρ=J exp(−r²/R²)/(π R²)^(d/2) has negative energy shift above

    Jcrit = d(2π)^(d/2) R^(d−4) / [2m³ Fd(μR)],
    Fd(s) = ½ ∫₀^∞ (1+t)^(−d/2) exp(−s²t/2) dt.

At μ=0, Fd=1/(d−2) for d>2, reproducing the R412 argument. In d=3 doubling small J quadruples fractional binding. At J=38.396 the Gaussian gives 1.478% vs R406's full 1.604%. At μ>0 the static exterior has finite far-field energy for every d. For μR≫1, Fd→1/(μR)² and Jcrit grows as R^(d−2). At μR=10⁴, measured log₂ ratios under doubling R are −1, 0, 1, 2, 3, 4 for d=1..6 (errors below 10⁻⁶). Thus one dimension allows arbitrarily small J by broadening. Two is marginal. In three the threshold increases at large R. This is a long-wavelength statement, and the small-radius d>4 formal collapse is outside this model's validity.

### All-profile lower bound in three dimensions

Let Ψ(X,r)=ψ(X+r/2)ψ(X−r/2) with X the pair center and r the relative vector. Then ∫|∇ᵣΨ|²=(JT−|∫ψ*∇ψ|²)/2 ≤ JT/2. For each X and solid angle, set u(r)=rΨ. The radial gradient integral is ∫|u′|²dr, and angular gradients are nonnegative. For smooth localized functions, u(0)=0, hence u(r)=∫₀ʳ u′(s)ds. Define the operator B taking u′ to √V u with V(r)=exp(−μr)/r. The kernel of BB* is √V(r) min(r,s) √V(s). Its squared Hilbert-Schmidt norm is

    2∫₀^∞ e^(−μr)/r dr ∫₀ʳ s e^(−μs) ds = (2 log 2−1)/μ².

The operator norm is bounded by this norm's square root. Using Gμ=V/(4π) gives I ≤ √(2 log 2−1) JT/(8πμ). The inequality extends to finite kinetic energy by approximation. Thus a negative energy shift requires

    J > 8πμ / (m³ √(2 log 2−1)) = 51.3381.

This excludes negative binding energies at J38 and J44 for this functional, even allowing arbitrary shapes. It does not exclude relativistic binding or finite-lived localized states.

### Numerical upper estimates

The Gaussian suffices above J=86.48185, μR=1.16153. Schwinger integration and the erfcx formula agree to 10⁻¹⁰ relative. Doubling μ at fixed other parameters doubles the threshold and halves the radius, seen over a factor 64. In fact rescaling all lengths by 1/μ removes μ from the ratio of kinetic to attraction terms except for a single prefactor μ, so this scaling is exact for the variational infimum.

Optimizing radial trial shapes gives a lower numerical upper estimate. Use x=μr, unit-normalized reduced radial function u, T̃=∫u′² and U solving (−∂²+1)(xU)=u²/x with zero endpoints. Set Ĩ=∫Uu². Minimize 4πμ T̃/(m³ Ĩ) by iterating u ∝ (−∂²+T̃)⁻¹[2(T̃/Ĩ)Uu]. Three starting widths .5, 1 and 4 converge to the same values.

| Outer x | Step | Trial threshold | rms radius |
|---:|---:|---:|---:|
| 20 | .05 | 83.09036 | 17.08526 |
| 40 | .05 | 83.09036 | 17.08526 |
| 40 | .025 | 83.13144 | 17.11077 |
| 40 | .0125 | 83.14169 | 17.11713 |
| 40 | .00625 | 83.14426 | 17.11872 |

Second-order extrapolation gives 83.14511. This is a numerical trial estimate, with no proof of global optimality. R445 reports a relativistic local-mass branch threshold near 60.017 at full μ, 38.56 at half μ, compared with 83.145 and 41.573 here. The discrepancy shrinks toward the weak-screening regime. The full theory must be solved for a quantitative threshold.

## Replay

Run in this directory with Python, numpy and scipy. From the workspace use the interpreter recorded in host. Set OPENBLAS_NUM_THREADS=1 and run each of axes.py, large.py, screen.py, radial_nr.py. Each script prints its matching .txt file. R412/dimension and R406/lift provide the classical reference. The units across d are fixed code conventions and the physical comparison is between scaling exponents.
