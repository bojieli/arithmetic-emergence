# R1179 · What fast reversible exchange does to finite strains

**Fast exchange leaves a nonlinear stress.** At fixed spatial grid and finite time, the slow field sees stiffness B−P(g²)/2, where B is the conserved label mean on each physical bond, g is its strain and P removes that mean. The freely oscillating contrast survives in the microscopic bond variables. In the slow field its net effect is small.

This distinction affects propagation. An exact label-uniform affine equilibrium of slope s has limiting squared principal speeds B for the mean and B−s² for the contrasts. For B=.95 and s=.5 the speeds are .974679 and .836660. A larger slope can produce exponential instability at every exchange rate despite positive microscopic stiffness. Equalization near zero strain therefore does not supply a universal nonlinear cone.

## Equations and reduced energy

Use the [R1178 dynamics](../../round1178/exchange/protocol.md) with fixed finite spatial difference G, strain g=GX+c for time-independent boundary vector c, and connected internal M=D*D on each bond. Distinguish the scalar cutoff function b(q), equal to q for q≥.1, from the bondwise means B. Use ordinary Euclidean norm, componentwise products and the same spatial weights in adjoints. The site potential is U=Σ⟨X²,M X²⟩/8. Write w=D* p=q̇/Ω. Then w is a contrast and any divergence-free component of p is constant. While every q exceeds .1,

    Ẋ=v,    v̇=−∇U(X)−G*(q g),
    q̇=Ωw,   ẇ=−ΩM(q+g²/2).

Let P project orthogonally onto contrasts, R=M† the inverse there extended by zero, C(X)=P(g²)/2, Q(X)=B−C(X), and y=q−Q(X). The effective equations are

    Ẋₑ=vₑ,    v̇ₑ=f(Xₑ),    f(X)=−∇U(X)−G*(Q(X)g).

These use the original slow initial data. Completing the square on a fixed-mean leaf gives the conserved microscopic energy, omitting the constant mean and divergence-free energies,

    H=‖v‖²/2+U(X)+⟨B,g²⟩/2−‖P(g²)‖²/8 + (‖y‖²+⟨w,Rw⟩)/2.

The terms before the last parenthesis generate the effective dynamics. The negative quartic term is valid inside the stated cutoff region only. Global extrapolation would allow arbitrarily negative energies. Peak temporary softening can occur where the static q values are positive.

## Fixed-grid convergence with an explicit sufficient condition

Assume bounded initial X,v,q,p independent of Ω, a fixed grid and existence of the effective solution on [0,T] with bounded Xₑ,vₑ. The following condition can be checked without solving the full fast problem. For each bond e set

    Aₑ²=‖yₑ(0)‖²+⟨wₑ(0),Rwₑ(0)⟩.

Here e subscripts on y,w,A denote individual bonds, while Xₑ,vₑ above denote effective fields. Require every component of Q(Xₑ(t)) on bond e to be at least .1+Aₑ+δ throughout the interval for some δ>0. A sharper condition may use the actual worst componentwise free-oscillator envelope. No positive lower bound independent of Ω is assumed of the unknown microscopic trajectory.

For all sufficiently large Ω the exact trajectory stays above cutoff and, uniformly on [0,T],

    X=Xₑ+O(Ω⁻¹),   v=vₑ+O(Ω⁻¹),
    q=Q(Xₑ)+Y(t)+O(Ω⁻¹),    w=W(t)+O(Ω⁻¹),

where (Y,W) solve the free contrast equations Ẏ=ΩW, Ẇ=−ΩMY starting at (y(0),w(0)). In particular

    Y=cos(Ωt√M)y(0) + sin(Ωt√M)R^(1/2)w(0).

The free term may have order-one amplitude forever. Its absence requires appropriate initial preparation. The proof also gives convergence of the tangent flow in these variables for bounded initial variations with fixed G,M,Ω. When means vary, differentiate B as a conserved input.

**Proof.** On the contrast space use z=(y,R^(1/2)w), with skew matrix J having blocks (0,√M;−√M,0). Its inverse norm is a=1/√λ₁ for the smallest positive eigenvalue λ₁. Then

    ż=ΩJz+F,     F=(P(g Gv),0).

Stop at the first cutoff contact, at unit joint distance of the slow state from its effective trajectory, or at unit distance of z from exp(ΩtJ)z(0). On this compact tube all bounds below are independent of Ω. The free flow preserves the norm separately on each bond. In particular g,Gv,v̇ are bounded, and Ḟ=(P((Gv)²+g Gv̇),0) is bounded without differentiating q. Integrating the Duhamel formula once by parts yields

    ‖z−exp(ΩtJ)z(0)‖ ≤ a(2 sup‖F‖+T sup‖Ḟ‖)/Ω.

To give explicit slow bounds write H(t)z=−G*(g y). Denote upper bounds for ‖H‖,‖Ḣ‖,‖z‖,‖F‖ by H₀,H₁,Z₀,F₀. One can take H₀=‖G‖ sup‖g‖∞, H₁=‖G‖ sup‖Gv‖∞ and Z₀=‖z(0)‖+1. Substitute z=J⁻¹(ż−F)/Ω to get

    sup‖∫₀ᵗ H z‖ ≤ a[2H₀ Z₀+T(H₁ Z₀+H₀ F₀)]/Ω.

Multiplying the numerator by exp(T Lip(v,f)) on the slow tube gives a bound Cₛ for Ω times the joint slow error by Gronwall. Call the first numerator C𝓏. It suffices to take Ω greater than Cₛ,C𝓏 and (Lip(Q)Cₛ+C𝓏)/δ. Then none of the stopping conditions is reached. All Lipschitz bounds can be taken on the convex hull of the corresponding slow tube. This local argument avoids assuming global bounds for the quartic reduced energy.

For the tangent result differentiate the slow equations and the z equation. The only Ω-scaled derivative is ΩJδz, skew and constant. The joint norm of the slow and fast variations is bounded by its initial value times exp(T times a bound on the remaining Jacobian). In the differentiated Duhamel estimate δF and δḞ use only variations of X,v,v̇. They remain bounded. In the slow estimate use Hδz+δH z, whose integrated form needs δḢ but no derivative of δz except inside the same integration by parts. The difference between the slow Jacobians along the exact and effective trajectories is O(Ω⁻¹). A second Gronwall estimate gives the stated derivative convergence. This argument gives no control on the derivative of the unscaled q̇.

## Why zero exchange momentum can improve the rate

Let w(0)=0 and define L(t)u=G*(g Ru). Since y=−Rẇ/Ω,

    v̇=f(X)+L ẇ/Ω,
    v=v(0)+∫₀ᵗ f(X(u))du+L(t)w(t)/Ω−Ω⁻¹∫₀ᵗ L̇(u)w(u)du.

The last integral is O(Ω⁻¹) by w=q̇/Ω and bounded q,L̇,L̈. L̈ uses only v̇. Likewise ∫ Lw is O(Ω⁻¹). Integrate the velocity identity again and compare the displacement equation against the effective trajectory. The convolution of f(X)−f(Xₑ) has kernel t−s bounded by T, so Gronwall gives

    X−Xₑ=O(Ω⁻²),    v−vₑ−L(t)w(t)/Ω=O(Ω⁻²).

With y(0)=0 as well, the first fast estimate gives w=O(Ω⁻¹), hence uncorrected velocity also converges at second order. With nonzero w(0) the endpoint term −L(0)w(0)/Ω generally produces an order-one-in-1/Ω displacement correction. Divergence-free p need not be zero for the improved result.

## Background-dependent speeds and stability

The linearized effective gradient stress matrix on one bond, with m labels, is

    K(g)=diag(Q)−diag(g)P diag(g)
        =diag(B+mean(g²)/2−3g²/2)+gg*/m.

The full displacement Hessian is U″+G*KG, where the site block is U″=diag(MX²)/2+diag(X)M diag(X). For general backgrounds K determines the frozen spatial principal symbol, while U″ and gradients of K still affect propagation and stability at finite wavelength. A sufficient condition for positive K is min Q>max g². Exact positivity for Q>0 requires the largest singular value of P diag(g/√Q) to be below one. For example a strain a on a single label gives one eigenvalue B−3(1−1/m)a²/2 and m−1 eigenvalues B+a²/(2m). Positive microscopic stiffness does not guarantee convexity.

There is also an exact equilibrium showing the splitting without imposed label contrast or fast motion. Fix both ends of a one-dimensional chain to a linear profile and take Xⱼ=xⱼ1 with xⱼ=a+s jh, B constant, q=B, p=0. Every site force and exchange derivative vanishes even on the original microscopic system. Then U″ⱼ=xⱼ² M and

    K=B I−s²P.

The mean channel has no mass, while a contrast eigenmode of M with λ>0 sees a varying lower-order potential λ xⱼ² and spatial stiffness B−s². The characteristic speeds quoted above refer to the continuum principal coefficients of the reduced equation. They are neither exact finite-grid support speeds nor small-k fits to the spectrum of an inhomogeneous chain. At fixed Ω the exchange cannot track arbitrarily fast spatial oscillations.

**Finite-rate stability test.** On the fixed-mean leaf use the contrast coordinates δq=Ω M^(1/2)u, restricted to the positive eigenspace. Since δq̈=−Ω² M(δq+diag(g)GδX), the linearized equilibrium dynamics has unit inertia and symmetric stiffness

    [ U″+G*diag(Q)G          Ω G*diag(g)M^(1/2) ]
    [ Ω M^(1/2)diag(g)G      Ω²M                 ].

The lower block is positive. Its Schur complement is exactly U″+G*KG, so the number of negative directions, hence exponentially growing linear modes, agrees for **every** Ω>0. Positive definiteness gives local energetic stability on the fixed leaf, and zero eigenvalues require further analysis. This argument applies to static equilibria inside the affine stiffness sector. It does not guarantee stability along time-dependent backgrounds.

For the affine example let Tₓ=G*G on the Dirichlet interior. A contrast λ has Schur complement λ diag(x²)+(B−s²)Tₓ. A negative mode exists iff

    s² > B+λ min_{z≠0} ‖x z‖² / ‖Gz‖².

Use the smallest positive λ to test onset. This is a pointwise test of a chosen equilibrium, since x itself changes with s. Under mesh refinement with bounded x, the correction to B is O(h²) or smaller, by a rapidly alternating test vector. In the unstable regime the reduced continuum equation has a high-frequency obstruction. The fixed-grid averaging constants depend on ‖G‖, bounds on the trajectory, T and the spectral gap. These estimates justify no interchange of continuum, high-frequency, long-time and fast-exchange limits. Entering the cutoff region changes the fast subsystem and invalidates the linear-oscillator proof.

## Checks

The [primary check](protocol.md) uses the invariant five-label reduction with the H₅ field depending only on its first internal coordinate. R1178 then gives M=(2I−shift−inverse shift)/8. Direct integration of the second-order q equation retains all physical exchange dynamics with the divergence-free momentum set to zero. Four interior positions have h=.4 with fixed ends at the values of the slope-.5 profile. The initial displacement, velocity and their tangent are nonuniform and random with seed 1179. Initial free contrast norm is .18 per bond. The tangent differentiates the initial equilibrium center, holding the free amplitude fixed. All errors below are maxima over components and 4097 common samples through T=3.

| Ω | X error | v error | q error with free term | q error without free term | Joint slow tangent error |
|---:|---:|---:|---:|---:|---:|
| 32 | .004194 | .026780 | .060420 | .155881 | .035559 |
| 128 | .001115 | .006779 | .016371 | .147072 | .002888 |
| 512 | .000281 | .001706 | .004025 | .143822 | .000443 |

Fitting all five rates gives powers of decrease .977, .991, .994, .031 and 1.586 respectively. The sampled minimum of Q minus .18 was .72688, and the sampled microscopic minimum was .76811. These sampled margins are numerical evidence, not a certified all-time bound. At Ω=512 tightening the solver tolerance changed the reported errors by at most 1.69×10⁻⁶ relative. Absolute energy drift was below 1.58×10⁻⁹.

The [zero-momentum follow-up](second.md) kept either the original initial displacement mismatch or none. Over Ω=128 to 512 the displacement, velocity and velocity after subtracting Lw/Ω had measured powers 2.002, 1.017 and 1.991 with mismatch, and 2.004, 1.983 and 2.001 without. The [full graph feedback study](../../round1181/feedback/protocol.md) uses a different chain and initial preparation.

For the affine stability test I used the full H₅ matrices with four interior sites, five bonds, h=.4 and midpoint value 1. There are 500 displacement and 620 independent bond coordinates. At slope .5 the reduced minimum squared frequency was 1.803954 and no negative modes appeared at Ω=32,128,512. At slope 1.1 the exact equilibrium crosses zero near the left endpoint, which is allowed for the real site fields. The slope instability does not require a zero crossing, since a bounded positive profile with sufficiently fine grid also satisfies the criterion above.

| Slope 1.1 | Ω=32 | Ω=128 | Ω=512 | Effective |
|---|---:|---:|---:|---:|
| Negative squared frequencies | 434 | 434 | 434 | 434 |
| Smallest squared frequency | −5.13815 | −5.66342 | −5.73173 | −5.73636 |

An additional [positive-profile check](positive.py) used the same four interior positions and slope 1.1 at h=.1. All fields lay between .725 and 1.275 at equilibrium. Diagonalizing the independent contrast blocks gave 496 negative squared frequencies at each of the same three rates. This follow-up changes the physical length, so it is a separate example.

Replay with `sh replay.sh` using NumPy and SciPy. Set PYTHON to override the local interpreter. See [nonlinear integration](nonlinear.py), [second-order correction](second.py), [microscopic Hessian](hessian.py) and replay output (`replay.log`).
