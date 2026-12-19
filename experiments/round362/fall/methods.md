# R362 derivation, controls and replay

> **Note added by round430 — the fifth-step term below is NOT what the code simulates.**
> This file writes the fifth-step (gradient) term as **(2−V−V*)/25**, equivalently the `4 sin²(5pᵢ/2)/25` of the L(p)
> expansion, whose symbol is k²(1 − (ka)²/12): **second-order accurate**. `lat.py:129-133` implements weights
> **(16, −1)/300 with an explicit 1/h²** — the *fourth-order* central second difference — whose symbol is
> **k²(1 − (ka)⁴/90) to seven digits**. The leading dispersion defect is therefore **O(h⁴), not O(h²)**.
> This discrepancy derailed two independent reviews before it was caught; see `round430/exponent/report.md`.
> Everything in this file about the **hopping** weights is correct and independently confirmed: the signed moments
> μ₁…μ₆ vanish identically (which is exactly this file's O(|p|⁷) remainder), μ₀ = 1/8, and μ₇ = −66528.

## Interpolated stiffness

For an axis let U be the unitary one-step shift, V=U⁵ and f(v)=Σ wⱼvʲ. The real Lagrange coefficients at 1/5 on nodes −3,…,3 are

    (−231,2016,−9240,73920,13860,−2464,264)/78125.

Use the sum over axes of

    L_axis = (2−V−V*)/25 + 2−U f(V)*−f(V)U*.

This is the spatial operator specified for R362, with the [R344 interpolation](../../round344/dimension/methods.md). It omits R344's other transfer polynomials and time modulation. For one axis, U commutes with f(V). On the unit circle, setting t=2−v−v*, one finds

    1−|f(v)|² = 924 t⁴/1953125 + 14784 t⁵/244140625 + 60984 t⁶/6103515625.

Consequently ||U f(V)*||≤1 and L_axis≥0. For the three-node version the weights are (−.08,.96,.12) and 1−|f(exp(iφ))|²=.0384(1−cos φ)². The two-node version is a convex sum. Both full operators are nonnegative despite the negative pair weights of the three- and seven-node cases.

Write the Bloch shift U=exp(ip)R with R⁵=I. In charged XY cells R is a cyclic shift or diagonal phase matrix. For the seven-node interpolant

    exp(ip) f(exp(−5ip)) = Σ wⱼ exp[i(1−5j)p] = 1+O(p⁷)

because the first six centered moments vanish. The charged cell therefore has the matrix expansion

    L(p) = L(0) + Σᵢ 4 sin²(5pᵢ/2)/25 I + O(|p|⁷).

Every band has the same quadratic coefficient one. Each band is even under reflection of one momentum at the cell center by the magnetic-cell reflection combined with complex conjugation or a change of label gauge. In particular the first unshared change of a simple eigenvalue on an axis is of order p⁸ or higher. The matrix estimate alone is enough for curvature equality. For three nodes the interpolation error starts at order p³, again sufficient.

The two-node interpolant uses .8 of U and .2 of U⁻⁴. Its centered second moment is 4. Along W the curvature is 5, while along X it is 1+4 Re⟨vⱼ,R_X vⱼ⟩ in a normalized zero-momentum eigenstate vⱼ. For f=1 the fifth and unit curvatures add. For the unit-only control the axial coefficient is one and the transverse one is 25/Π_{k≠j}(λ_k−λⱼ) as in R361. Here λ are the five eigenvalues of the transverse zero-momentum cell at counter character r. The finite differences (`curvature.txt`) use four Bloch evaluations via evenness and Richardson extrapolation of (λ(p)−λ(0))/p² at p=.001 and .002. Additional columns use .1 and .3 to expose finite dispersion.

## Why positive homogeneous pair springs cannot give the same result

Allow any finite collection of arithmetic paths P repeated homogeneously, with displacement d_P, real nonnegative coefficient w_P and internal charged-cell unitary R_P. The Bloch operator is the sum of w_P[2I−exp(i p·d_P)R_P−adjoint]. For a direction ξ, compare the neutral acoustic curvature A₀ with the mean curvature of all five charged eigenvalues, computed by differentiating the trace. The neutral plane wave sees the path phase without any counter twist. Hence

    A₀(ξ) − meanⱼ Aᵣⱼ(ξ) =
      Σ_P w_P (ξ·d_P)² [1−Re tr(R_P)/5] ≥ 0.

Curvature means half the second derivative, with the cluster sum defined by trace even if bands cross. Equality for every ξ requires each positive-weight spatial path to have R_P=I, since its eigenvalues have modulus one. In the unit-area arithmetic graph at r=1 or 2 the cell matrix is a cyclic shift by d_X times a counter phase linear in the residue of x with slope r d_Y, up to an overall phase. Identity requires d_X and d_Y both divisible by five. Any purely internal loop leaves the spatial coordinates fixed. Such paths cannot connect different x or y residues modulo five. Thus a connected graph in this class cannot have the neutral acoustic curvature in every charged band.

This obstruction assumes a fixed scalar inertia on the uniform background, homogeneous path-pair couplings and the full set of charged bands. Positive total operator energy alone is weaker. The trace check (`linear.txt`) for straight X links gives the curvature deficit as Σ_{s not divisible by 5} w_s s². For the unit, unit-plus-fifth, two-node, three-node and seven-node controls the deficits are 1,1,4,0,0. With signed coefficients the second moment can vanish. However, equality of every charged increment to the neutral dispersion on a momentum interval would force the trigonometric polynomial Σ_{5∤s} 2w_s(1−cos sp) to vanish identically. For the straight axial family this eliminates all the non-fifth links after combining equal lengths. The finite interval condition is stronger than matching the curvature.

## Energy center and field evolution

The Hamiltonian is Σ exp(2 tanh qᵢ)pᵢ²/2 + qᵀLq/2. Qᵢ=g xᵢ is an exact static background in the infinite lattice or with its values fixed outside the computational interior, since paired positive and negative shifts annihilate a linear function including for signed coefficients. With C=diag(exp(tanh Q)) and physical displacement perturbation δq=Cw, the tangent equation is

    ẅ=−H w,    H=C L C.

For propagation along X, p_Y=p_W=0 and character r make the transverse terms the onsite potential 2−2cos(2πrx/5). The initial velocity is the real zero-momentum cell eigenvector repeated every five sites times exp[−x²/(4σ²)]. Along W the transverse mode separates exactly, giving the constant onsite λⱼ and an ordinary Gaussian envelope. A complex character and its conjugate reconstruct real counter displacements. Set w=0 initially and normalize the velocity to unit norm. This common convention fixes the initial quadratic energy at ½. There is no phase ramp, moving initial condition, Lorentz transformation or force applied after release.

In the longitudinal coordinate, a primitive term j is a signed spring at separation |1−5j| with weight wⱼ, and the fifth term has weight 1/25. The primary energy center assigns each spring's quadratic energy to its midpoint. Bonds crossing the edge of the computational interval are included with zero continuation of the perturbation. A second assignment uses local density [ẇᵢ²+δqᵢ(Lδq)ᵢ]/2. The first moments agree because each undirected length occurs equally in both directions and the diagonal contributions cancel on summation. Signed contributions need not be nonnegative site by site. The center is a signed energy moment divided by positive total energy. Under this convention the two measured centers agreed within 1.3×10⁻¹³ in position units across the tests.

Read the center X_E at t=0,80,160,320 and report −2[X_E(t)−X_E(0)]/(g t²). The comparison target is the band coefficient A because C(0)=1 and C′(0)=g. At zero gradient the same displacement is divided by the nonzero reference 5×10⁻⁶ instead. Reversing the gradient changed normalized values by at most 4.3×10⁻¹². Doubling it changed the final coefficient by at most .000113. The main spatial half-width is 7σ+720. The controls double the padding to 1440. The largest change on doubling padding was below 1.8×10⁻¹⁰ and the largest change between 1024 and 1536 Chebyshev terms was below 6.6×10⁻¹¹. Order and padding comparisons used the seven-node law at σ=160. We report them as convergence checks rather than formal error bounds.

The solver approximates cos(t√H) and sin(t√H)/√H on a positive spectral interval with upper endpoint max(C)²(max diag L+2Σ |w|)+.01. A discrete cosine transform gives polynomial coefficients. propagate.cpp applies Chebyshev recursion directly to each real-space velocity vector. The independent operator entries in check() are powers of a five-site cyclic shift with the actual hop phases, rather than the series from the curvature derivation. The unit-edge and f=1 comparisons have finite-time discrepancies up to .131 across all bands. The direct finite-packet numbers should not be identified with exact curvature coefficients.

## Follow-up. A scalar acceleration formula at finite time

For an exactly separated scalar band λ(p) and an initial velocity with normalized real Fourier envelope f(p), the first-order-in-gradient center prediction is

    lim_{g→0} −2X_E(t)/(g t²)
       = ∫ |f|² [λ″−(λ′)²/λ] [1−sinc²(t√λ)] dp / 2,

using a normalized integration measure and center initially at zero. This holds for W. It excludes mode mixing and is only a comparator for X. The scalar law here is λ(p)=λⱼ+Σ_s 4w_s sin²(sp/2).

To derive it, write X=i∂ₚ. At g=0 the derivative of H=C L C is {X,λ}. For a smooth scalar function F of H the derivative acting on f is i[B_F ∂ₚ+B_F′/2]f, B_F=2λ ∂_λ F. This follows first by the product rule on polynomials and then by the convergent propagator series. Put P=cos(t√λ), S=sin(t√λ)/√λ and G=λS. The center numerator normalized by twice the energy is the real part of the two position matrix elements with function pairs (P,P) and (S,G). In differentiating them, the squared-envelope derivative terms cancel by P²+SG=1. Integration by parts of the remaining f f′ term gives

    dX_E/dg = ∫ |f|² [(λ′)²−λλ″] T dp,
    T=(∂_λ P)²+(∂_λ S)(∂_λ G)=[t²−S²]/(4λ).

At long wavelength λ=λⱼ+p²−25p⁴/12+… . The momentum factor in the acceleration is 1−(25/2+2/λⱼ)p²+… . The Gaussian has mean p² approximately 1/(4σ²), explaining the common width bias. Finite time also leaves the displayed sinc term. linear.py integrates the scalar prediction on 131072 momenta at t=320. The maximum axial error at width 160 is .0000372 at the tested gradient, falling below 3.0×10⁻⁷ for [4A(g)−A(2g)]/3. At width 4 this scalar formula still tracks W within .000022 but misses X by as much as .2202.

## Replay and output

Run `sh replay.sh` to transfer and execute the calculations in a new cloudml directory and verify retrieved checksums. All numerical work was run on cloudml CPU. The stencil labels are L7 for seven nodes, L3 for three, L2 for two, L1 for f=1 plus the fifth term, and unit for the primitive link alone. field.txt (`field.txt`) columns are law, counter character, zero-based band, direction, width, gradient, polynomial order, padding, target curvature, acceleration coefficients at the three times, largest sampled energy error, discrepancy between the two center assignments and largest magnitude of w or its velocity in the outer 20 sites. curvature.txt (`curvature.txt`) gives law, character, band, direction, predicted curvature, extrapolated curvature and the finite increments at .1 and .3. summary.txt (`summary.txt`) covers the raw propagation checks. score.txt (`score.txt`) compares directions and resolution. The phrase “max extrapolation error” in score.txt denotes the largest difference of the finite release estimate from the target curvature at the primary settings.
