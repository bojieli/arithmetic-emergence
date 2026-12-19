# R465 — A positive, reciprocal graph force can bend waves. It fails a moving-source test.

**Main result.** Opening a scalar variation of edge strength allows actual wave matter to produce its own attractive field and bend other waves. Within this extension one value of the coupling both equates the static scalar charge to the total energy of bound solutions and gives the desired leading light deflection. There is a preferred frame. The agreement breaks as soon as both sources move in it. A separate fixed-charge trial sequence rules out absolute energetic stability in the unregulated continuum extension.

## 1. Inputs and model

R455 held the weighted degree fixed. Here the weights of the face-diagonal spatial graph scale by exp(β(sᵢ+sⱼ)) along each bond. Its positive vacuum squared-difference form has continuum speed one. A node's mass scale is multiplied by exp(s). The graph is three-dimensional and the scalar s has its own kinetic energy and spatial stiffness. This adds a breathing mode. Anisotropic fluctuations are frozen. At β=0 the mediator persists but leaves the bonds unchanged. There is no dynamical helicity two or tensor gauge.

In vacuum mass units the continuum Lagrangian is

    2L = s_t² − (∇s)²
       + Σ [φ_t² − exp(2βs)(∇φ)² − m² exp(2s)φ²].

The time derivative terms have constant coefficients and the energy is the sum of all corresponding positive terms. Varying the same action gives

    s_tt − Δs = −Σ [β exp(2βs)(∇φ)² + m² exp(2s)φ²]
    φ_tt = div(exp(2βs)∇φ) − m² exp(2s)φ.

The coupling is reciprocal. In particular the source includes gradient energy. Adding a potential only to the matter equations would miss this contribution. The source has two m=1 real fields with identical action, (φ₁,φ₂)=u(r)(cos ωt,sin ωt). A separate infinitesimal probe has m=0. This exact U(1) is an input. These could be degenerate arithmetic eigenmodes in gap units, but the construction neither derives the mass scaling nor preserves the original full quartic. It tests the extended graph model, independently of orig and rev. It bypasses R429 by dropping microscopic boost invariance, including in the continuum.

## 2. Self-sourcing and the special coupling

Let K,M,D,F denote the spatial integrals of squared time derivatives of the matter, weighted squared mass and spatial gradient terms of the matter, and squared spatial gradient of s respectively. Divide integrals and total energy by 4π. Let s→−A/r at infinity. Integration of the equations gives K=M+D and A=M+βD. Stationarity of the time-averaged action under spatial dilations gives F=2D. Hence

    E = (K+M+D+F)/2 = M+2D
    A−E = (β−2)D.

This is an exact identity for smooth, stationary localized solutions of the stated action with static s. The equality selects β=2 whenever D>0. It does not establish passive inertia equal to E. The same selection holds for a further time kinetic prefactor exp(2as) on the matter, with mass and gradient exponents shifted by a to keep the local dispersion fixed. The extra integrated source is a(M+D−K)=0.

The numerical collocation solve specifies u(0)=.005, regularity at zero, u(R)=0 and s(R)+R s'(R)=0, with ω an unknown. Exterior gradient energy A²/(2R) is included. The far boundary assumes the massless exterior, with its coefficient determined by the solution. The code uses R√u(0)=20 and 32 and tolerances 10⁻⁶ and 10⁻⁸.

| β | A | E | Q | ω | A/E |
|---:|---:|---:|---:|---:|---:|
| 0 | .146667 | .147344 | .147515 | .996542 | .995406 |
| 1 | .145595 | .145929 | .146097 | .996562 | .997710 |
| 2 | .144542 | .144542 | .144706 | .996582 | 1.000000 |
| 3 | .143506 | .143180 | .143341 | .996601 | 1.002276 |

At the refined setting the scalar source check has relative residual below 7×10⁻¹⁰. The virial residual divided by E is below 6×10⁻¹² over central amplitudes .001, .005 and .02. At .005 changing domain and tolerance shifts A by less than 4×10⁻⁸ fractionally. All samples have E<Q, where Q=K/ω in the same normalization.

### Independent discrete solution

lattice.py uses the graph itself on one parity component. It reduces the unknowns by exact signed permutation symmetry, without requiring radial equality at distinct lattice orbits of the same radius. The operator is the sum of the twelve weighted neighbor differences divided by 4h². The source uses half each incident edge's weighted squared difference times β/(4h²), plus the local mass term. A sparse Newton solve fits the wave profile, s, ω² and the integrated A. Exterior values are u=0 and s=−A/r. This controls the boundary and precludes an independent exterior-law test. The diagnostic E uses the stationary equations, with F estimated by −∫s times the source for the full field including the exterior.

| h | Radius | A | Relative A error vs continuum | A/E−1 |
|---:|---:|---:|---:|---:|
| 10 | 160 | .126647 | −.1238 | 1.83×10⁻⁴ |
| 5 | 160 | .140204 | −.03001 | 4.49×10⁻⁵ |
| 2.5 | 160 | .143464 | −.00746 | 1.12×10⁻⁵ |
| 5 | 200 | .140205 | −.03001 | 4.49×10⁻⁵ |
| 2.5 | 200 | .143464 | −.00745 | 1.11×10⁻⁵ |

The final radius-200 grid has 23,888 orbits. Its measured A misses the 0.1% target at finite resolution. Second-order extrapolation gives .144551 versus .144542, and the radius change is below .0002%. The test supports convergence. Lensing below uses the continuum solution.

## 3. Actual wave scattering

For a massless wave of angular momentum ℓ and frequency k use radial field exp(−βs)y/r. The transformed equation is

    y'' + [k² exp(−2βs) − ℓ(ℓ+1)/r² − β Δs − β²(s')²] y = 0.

lens.py integrates it with Numerov. The integration starts in the centrifugal barrier with the regular power law. It estimates a local WKB phase at the exterior radius including centrifugal momentum and its first derivative. Subtract the free phase at the same radius. The deflection estimator δ(ℓ−1)−δ(ℓ+1) is the semiclassical central difference at fixed k=(ℓ+1/2)/b. The logarithmic common long-range phase cancels. These are partial-wave deflections, not trajectories of resolved packets. The source is held at its self-consistent profile in the test-wave limit.

| β | Prediction α/(2A/b) | b=80 | b=160 |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 1.00205 | 1.00178 |
| 2 | 2 | 2.00976 | 2.00640 |
| 3 | 3 | 3.02307 | 3.01380 |

At ℓ=80, b=160 and β=2, the absolute bending is .00362510. The normalized value changes from 2.00751 at ℓ=20 to 2.00663 at 40 and 2.00640 at 80. Halving the integration step at 80 changes it by less than .0001. The matching radius is 6400. Residual weak-field and matching corrections matter below the percent scale. The measured coefficients pass the 2% weak-field target. The β=0 comparison is an identical-operator null test and cannot show an unexplained bending effect.

## 4. What a moving observer would see

E²=exp(2βs)p²+exp(2s)m² yields an eikonal line element −exp(2s)dt²+exp(2(1−β)s)dx² for these matter probes. At fixed energy the local wave number varies as δp/p=−[1/v²+β−1]s. A weak static source thus predicts

    α = (2A/b)[1/v² + β − 1].

This gives the weak static GR velocity law at β=2, including 4A/b for light. A rest clock made of free modes redshifts by exp(s). This eikonal result does not ensure universal composite clock behavior or minimal metric coupling of amplitudes. The original mediator itself travels at unit speed everywhere. Replacing s_t² by exp(−4s)s_t² at β=2 matches the principal cones without changing static solutions. The derivative self-coupling so introduced preserves positivity and leaves a preferred foliation. In this variant the transformation s→s+c, x→exp(c)x, t→exp(−c)t, φ→exp(−2c)φ preserves the action.

For pointlike waves in the vacuum with transverse momentum transfer approaching zero, the single-mediator vertex in relativistic normalization is J=m²+βp². Compare the scalar numerator J₁J₂ to the conserved tensor exchange numerator 2(p₁·p₂)²−m₁²m₂², normalized at rest. Both external normalization and transverse propagator factors cancel in the ratio. With β=2 the ratio is exactly one whenever either particle rests in the preferred frame. With both moving it fails.

| Common speed | Parallel ratio | Antiparallel ratio |
|---:|---:|---:|
| .1 | 1.041 | .962 |
| .3 | 1.435 | .767 |
| .5 | 2.778 | .610 |
| .8 | 20.753 | .512 |

The parallel column is the forward kernel in a common boost of a static source pair. These are leading exchange comparisons, not cross sections. One scalar product of independent vertices cannot reproduce the angular dependence on relative momentum. Matching cones leaves this discrepancy unchanged. Bound-body inertia also requires a separate check.

## 5. Stability limitation

At β=2 choose a spherical core of radius R≪1, s=log R inside, and s=(R log R)/r outside. Take the matter profile to be the regular lowest Dirichlet ball mode and zero outside. Its gradient quotient is π²/R². Choose its initial quadrature momentum and amplitude to minimize the energy at fixed Q>0. This gives

    E_trial = Q R √(1+π²) + R log²R / 2.

The fields have finite energy even at the derivative jumps. Smooth approximations can approach that energy. At the .005 solution's Q, E_trial/Q=.766 at R=.01, .168 at .001, and tends to zero as R decreases. The positive Hamiltonian therefore has no global ground state at fixed nonzero charge in this continuum extrapolation. This does not demonstrate a growing linear mode, a physical collapse rate or a runaway at a fixed lattice cutoff. It uses arbitrarily large field excursions and sub-grid scales.

## Replay

Use ../../round408/clocks/.venv/bin/python with NumPy and SciPy in this directory. Run bound.py, lattice.py, lens.py, boost.py and trial.py to reproduce the correspondingly named text files. The discrete solve uses OPENBLAS_NUM_THREADS=1. No GPU work or queues. Output values carry extra digits for replay. This is a positive scalar action and a working static comparator. Its moving-source and strong-field failures are reasons to test any next geometry on those cases before counting static agreements.
