# R499 — Operational conformal clocks, propagation delay and tides

**A first-derivative theorem.** In the classical canonical smooth quartic theory, any local history of a clock can be given exact freely falling Cauchy data matching an external vacuum's value and gradient. Its central phase then reads conformal proper time through this order. This works even for a nonperiodic history if the reference record is used as a whole. It does not require the rev symmetry. The leading correction to the instantaneous *companion field* in R496 raises the predicted rate, by about 32 ppm for the compact identical pair and 11 ppm for the broad pair late at initial separation 220. Measured trajectories were not used to generate those predictions.

## 1. What is operationally determined

Assume the smooth R404 action in 3+1 dimensions with common canonical derivative terms, V homogeneous of degree four, and uniform flat direction X=ρ1. For orig, every direction related by independent signs works equally well. Denote the **external**, self-field-subtracted vacuum amplitude by ρ. In a vacuum region □ρ=0. This ρ is not the value of the total field at a core's center. Only in the small-body and well-separated limit is this split unambiguous.

In these flat coordinates the null characteristics are η-null for every field. Perturbations along the uniform direction in a pure vacuum obey the free wave equation. Two-way light coincidence data fix the causal cone, invariant under η→ρ²η. In a uniform vacuum a history F(t,x) maps to ρF(ρt,ρx) and Lorentz boosts give the exact moving version. The corresponding co-moving clock parameter satisfies

    ds = ρ(x(t),t) √(1−v²) dt.

Its normalization is fixed by choosing one rest standard at ρ=1. Light alone cannot determine this scale. Geometric-optics rays are straight as unparametrized curves, independent of ρ. Massive wave packets with local dispersion ω²=k²+μρ² give a Hamilton-Jacobi point action −√μ∫ds. An isolated periodic bound object of fixed internal state has rest energy ρE₁ by the same scaling, so the adiabatic point action is −E₁∫ds. In particular its rest-frame center acceleration is −∇log ρ. In general coordinates dv/dt=−(1−v²)(∇log ρ+v ∂t log ρ). These statements require no partner-dependent force fit. They do require the canonical common kinetic terms and ordinary notion of local Lorentz boosts.

## 2. Exact first-gradient transfer for nonlinear histories

Take signature (−,+,+,+), origin at the event in question, already boosted to the instantaneous rest frame. Set ρₑ=ρ(0)>0, b_μ=∂μρ/(2ρₑ), d=1−2b·x+b²x² and

    Ω=ρₑ/d,         y=Ω(x−b x²),         X(x)=Ω(x)F(y).

On a patch where d>0, ∂μy·∂νy=Ω²ημν, □Ω=0, and 2∂Ω·∂y+Ω□y=0 by differentiation. Hence □X=Ω³(□F)(y). The cubic force scales by precisely Ω³. The whole history, including nonlinear interactions and radiation, transfers exactly for the background Ω. Its vacuum agrees with the desired background through one derivative. The mapped worldline y_space=0 has acceleration −∇ρ/ρₑ at the origin and dy⁰=Ω√(1−v²)dt along it. A phase invariant under positive field rescaling therefore reads the same sequence of events versus ds. Ratios of local positive scales, zero crossings, and a central nonzero counter phase qualify. A laboratory fixed-site phase, or an amplitude with a fixed absolute threshold, need not.

This is a **local** result. If an external field matches Ω only through the first derivative, the difference in the field starts at second order in patch radius. A finite clock prediction additionally requires correspondingly mapped Cauchy data throughout the portion of the past light cone used for comparison, no large unmodeled incoming disturbance, and no secular amplification of small errors over the window. Singularities of d prevent global use. A matched gradient at one event alone imposes no constraint on the state of an arbitrary clock at that event. For a radiating packet such as an R466 native core, compare with its unaccelerated reference at the accumulated ds, not a fitted constant rate unless the reference phase is linear.

For ρₑ=1 let H=ρ_t and g=∇ρ at release. The Cauchy differences relative to F(0,x)=X and F_t=P, to first order in H and g, are

    δX = (g·x)X + [(g·x)x − g r²/2]·∇X + H r² P/2
    δP = 2(g·x)P + [(g·x)x − g r²/2]·∇P
         + H[X + x·∇X + r² (ΔX−∇V)/2].

For initial ρₑ≠1 use the uniformly scaled reference first and divide H,g by ρₑ. This gives R501's actual PDE acceleration prescription for temporal changes. A purely spatial gradient produces the odd corrections (g·x)(X+rXᵣ/2) and (g·x)(2P+rPᵣ/2) on spherical profiles. When the external vacuum is already superposed, subtract the vacuum piece in X. The spatial derivative of the proper-time rate does not disappear from the Cauchy data simply because the clock's center is instantaneously at rest.

conformal.py checks the full PDE with independent temporal and spatial b on a null wave and a nonlinear 25-component oscillator integrated separately. The maximum nonlinear residual falls from 1.12×10⁻⁴ to 4.36×10⁻⁷ on four spacetime halvings. Omitting the coordinate map retains .04966 error. On the ±40 axial intensity aperture, R496's constant-scale release omits a special-conformal deformation with relative field and momentum norms .000189 and .000471 for aa at D=220. The predicted centroid shift from the missing deformation is −.00228. For bb the values are .000166, .000449 and −.00446. The negative offset points away from the partner. These are template differences, not direct rate errors.

## 3. A timing correction with no fitted orbit

For a stationary exterior in the chosen normalization A=E₁/(4π). The source action −E₁∫ρ ds_flat couples linearly to ρ. There is no additional factor of the partner's local amplitude multiplying the monopole. Equivalently a rescaled deviation ρ[−A/(ρr)] has the same exterior. A moving source contributes A/γ per unit coordinate time, and evaluation of the retarded Green function gives

    ρ = 1 − A / [γₛ R (1−n·vₛ)],    R=|x−z(t−R)|.

For motion on the line of centers, D denotes the instantaneous separation and u,a,j the source speed, acceleration and jerk toward the target, all at the observation time t. Treat u as first order, aD second and jD² third in slow motion. Then

    R = D + uR − aR²/2 + jR³/6 + …
    R(1−u_ret) = D + aR²/2 − jR³/3 + …
    ρ_ret − (1−A/D) = A/D [u²/2 + aD/2 − jD²/3 + O(v⁴)].

The linear velocity term cancels, including the cross term u aD at third order. For constant velocity the on-axis correction is exactly (A/D)(1−√(1−u²)), while the transverse field has no correction at equal instantaneous separation. For a pair released into free fall, continue the companion as static at its initial position on the negative-time half-line. Before the change reaches the detector use ρ=1−A/|x(t)−z(0)|. Do not extrapolate a Taylor series through the launch discontinuity.

With A/D counted as second order the total clock rate to fourth order is

    1−A/D−v_target²/2 + (A/D)(v_target²+u²+aD)/2 − v_target⁴/8.

There is no bare (A/D)² term from squaring the metric lapse. An acceleration-dependent correction of that size is already present. This expansion presupposes the point-monopole description and does not include radiation, self-force, source evolution, tides or orbit errors.

derive.py uses only the R466 profiles, inferring A from the same isolated shell as R496. Values a=.394591845 and b=.407 give 1.45258993 and .90859257. It integrates the two Newtonian accelerations A_partner/D² from rest and computes the retarded field without expansion. All columns below are slopes of integrated rate differences in ppm relative to the isolated rate. The clock is the first letter. Second and third indicate slow-motion orders *inside* the bracket.

| Pair | D₀ | Time | Kinematic term | Retardation | Second | Third |
|---|---:|---:|---:|---:|---:|---:|
| aa | 120 | 140–320 | −294.35 | +79.88 | +84.49 | +79.27 |
| aa | 180 | 450–600 | −304.48 | +38.09 | +40.38 | +37.88 |
| aa | 220 | 900–1100 | −550.91 | +31.57 | +34.04 | +31.38 |
| bb | 220 | 900–1100 | −198.87 | +10.65 | +11.16 | +10.62 |
| ab | 220 | 900–1100 | −207.11 | +18.75 | +19.93 | +18.69 |
| ba | 220 | 900–1100 | −527.95 | +17.85 | +19.00 | +17.75 |
| aa | 260 | 900–1100 | −259.08 | +19.19 | +20.25 | +19.11 |

R479's earlier aa residuals at D₀=120 were +82,+48,+96 ppm. The retardation scale is comparable. The R496 trajectory-based retarded-minus-instantaneous scalar corrections at D₀=220 in the final window, h=2, dt=.05, j=0, aperture 40, are +31.80,+10.80,+19.03,+17.77 ppm. These compare to the four independently predicted values within .3 ppm. Their close agreement tests the approximation to the trajectory-based correction, not a direct measurement of the field. The corresponding R496 clock residuals after correction are +.22,−9.00,−22.89,+10.77 ppm. The mixed-pair residuals remain important. This single selection does not account for all phase or discretization uncertainties.

## 4. Finite extent, curvature and a release-front caveat

A static harmonic field has exactly its center value when averaged over a sphere that excludes the source. In particular there is no correction proportional to ⟨r²⟩A/D³ from linear averaging over a spherical profile at rest. In a smooth vacuum wave the spatial average in the instantaneous inertial frame has corrections ⟨r²⟩∂t²ρ/6 + ⟨r⁴⟩∂t⁴ρ/120 + …, with derivatives taken along a fixed inertial line through that event. They are not total derivatives along the accelerated trajectory.

After matching Ω as in §2 and pulling back to y coordinates, the corresponding average residual of ρ/Ω starts with

    ⟨r²⟩ [ρ_tt − (3ρ_t²+|∇ρ|²)/(2ρ)] / (6ρ³)
    = −⟨r²⟩ Ric(u,u)/12,

where u is the unit clock tangent in g=ρ²η and curvature sign uses Rμν=∂λΓλμν−∂νΓλμλ+…. This follows from Ω_tt=(3ρ_t²+|∇ρ|²)/(2ρ), vacuum harmonicity and the vanishing zeroth and first derivatives of the residual. The physical radius here is in y coordinates. In a rolling homogeneous ρ=1+Ht the unmatched vacuum perturbation at second order is −H²(3t²+r²)/4 about the origin. The trace-free spatial Hessian can drive nonspherical distortions even when the mean correction vanishes.

The two profiles give intensity moments ⟨r²⟩=446.19 and 1060.25 in three dimensions. Scalar-source estimates from the radial Laplacian give comparable 443.95 and 1059.62 at cutoff 180. The latter calculation treats the mean profile as a static scalar field and is more sensitive to long tails. At D₀=220, t=1000, size.py gives instantaneous rest-frame averages minus central values of −.262,−.152,−.118,−.354 ppm for aa,bb,ab,ba. tidal.py gives conformal residual averages of −.334,−.200,−.141,−.497 ppm. The last set agrees with the displayed Ricci expression within .0003 ppm. The two columns evaluate different slices and normalizations. Neither is an independently derived internal frequency susceptibility. For the sharp release model, averaging across the outgoing front near t≈219 can transiently reach −.99 ppm for aa. These calculations exclude source overlap and persistent radiation.

These numbers test a specific linear spatial-average mechanism. The measured clock phase is a central counter amplitude. Its response can involve resonances, multipoles, launch errors and overlap. A tiny spherical average is not a bound on those effects. The conformal first-derivative map and the point-field prediction should be compared separately from these profile-dependent estimates.

## Replay

Run derive.py, conformal.py, size.py, tidal.py and compare.py from this directory with ../../round408/clocks/.venv/bin/python. Output files share each script stem. compare.py reads R496's retarded.csv, which may expand as simulations complete. All experimental calculations here are local CPU. No trajectories from R496 enter the prediction scripts.
