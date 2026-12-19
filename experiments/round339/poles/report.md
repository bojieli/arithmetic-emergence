# R339. The first angular Ward defect from elastic data

The antisymmetric derivative in R337 is predictable from the external scalar pole terms alone. With the improved temporal weight, changing the tested recoil paths changes this derivative at order n⁻⁴. Its dominant n⁻² part measures a failure of Lorentz invariance of a particular weighted elastic amplitude. It cannot be supplied by a regular symmetric contact whose limit at the elastic point is independent of direction.

A low-momentum modification of the hard vertex suppresses this defect in an independent diagnostic. This modification does not yet provide a single consistent interaction for all momenta.

## Pole identity

Use the neutral R331 mixed scalar stencil and R337 conventions. Let x=(p₀,cₙ p_space), with cₙ=√g(0)/c in R304 coordinates. The canonical staggered transfer d(R) equals R in these x coordinates up to cubic corrections. For emitted spatial momentum tv in the original coordinates, write r=(−1,v). The canonical transfer is R=cₙ tr+O(t³). Use η=diag(−1,1,1,1).

Let X=(p,k,q,u) in canonical coordinates with signs σ=(−1,−1,1,1). All four external legs satisfy F(x)=0, with F=2(cos(Hx₀)−z)/H². Let X(t) be any smooth recoil path with Σσᵢxᵢ=−R. Denote the temporal weight by w(x), equal to 1 or [1+y/6+19y²/360]² with y=1−cos(Hx₀). Every matter vertex carries √(w(x)w(y′)) on its two scalar legs. Use zᵢ=∇F(xᵢ) below for the gradient, distinct from the half trace in F.

Write A(X) for the hard elastic exchange between the two weighted vertices, using the propagator denominator on the k,u pair. This is a smooth extension to independent scalar arguments when the exchanged propagator is nonresonant. In the diagram emitting from leg i the hard vertex sees Xᵢ*=X(t)+σᵢ R eᵢ, where eᵢ selects that leg. This shifted quartet exactly balances momentum. Either pair therefore gives the same exchange denominator at Xᵢ*. This observation avoids differentiating a nonconserving assignment of momenta.

The exact Ward contraction at the soft vertex, divided by its internal F, gives the contribution to the divergence

    Dᵢ = A(Xᵢ*) b(R) √[w(xᵢ) w(xᵢ+σᵢR)]
         × [ σᵢ j(xᵢ+σᵢR,xᵢ) − η d(R) ] / 4.

Here b is the R331 triangular spatial filter with b(0)=1 and no linear term. The current j is the symmetric divided difference in canonical units before applying the temporal weight. It satisfies j(x,x)=∇F(x). Symmetry and the diagonal identity imply that the derivative on either argument at coincidence is half the Hessian. The regulated transfer and metric factors are even there. The trace subtraction gives the −η d term. The formula has no small propagator division remaining. It extends the contracted answer to a removable singularity by continuity from ordinary nonzero denominators. This does not define a separate collinear radiation amplitude at an exact pole.

## First derivative and its antisymmetric part

Put S=Σ σᵢ wᵢ zᵢ. Write hᵢ=∇²F(xᵢ), aᵢ=∂ᵢA and bᵢ=∇w(xᵢ). Let Yᵢ(r)=xᵢ′(0)/cₙ. Then zᵢ·Yᵢ=0 and Σ σᵢYᵢ=−r. The external contribution at zero is AS/4. Its derivative obeys

    (4/cₙ) D′(r)
      = ∂_Y(AS)
        + Σ wᵢ zᵢ (aᵢ·r)
        + (A/2) Σ zᵢ (bᵢ·r)
        + A Σ wᵢ [ hᵢr/2 − ηr ].

The first line differentiates all unshifted legs on the chosen recoil path. In particular ∂_Y S=Σ σᵢ [wᵢ hᵢYᵢ+zᵢ(bᵢ·Yᵢ)]. The remaining terms come from the virtual shift. Two factors of σᵢ cancel here. The Hessian and trace terms have symmetric matrices, as does the contribution cₙ C r of any extra symmetric contact with a common continuous limit C. The finite tensor-exchange cubic diagram with both propagators away from zero is also regular and symmetric.

For the R337 path the incoming derivatives vanish and the outgoing spatial parts are Y_q=b+aτ and Y_u=−v−Y_q, with a the unit relative outgoing direction and b=0. Set vᵢ=−zᵢ,space/zᵢ,0. Then Yᵢ,0=vᵢ·Yᵢ,space and

    τ = [−r₀+v_u·v−(v_q−v_u)·b] / [(v_q−v_u)·a].

The two added paths normalize a+(.3,−.4,.6) and a+(.6,.2,−.3) respectively, with b=0 and b=−.4v. All three paths depend linearly on r at first order. If two paths are subtracted, the entire variation is the tangential derivative of AS/4 along their difference. A different off-balance extension of A redistributes terms between the first two lines of the formula. Their sum is invariant. Changing the endpoint used for the hard denominator gave a maximum matrix change below 3.56×10⁻¹⁵.

## Why the filtered test diagnoses a different error

Let U=Π√wᵢ and Ã=UA. The two intrinsic gradients combine exactly into

    U⁻¹ Σ (wᵢ zᵢ) (∂ᵢ Ã · r).

Set ε=H²/24. At fixed smooth momenta the mixed stencil yields

    F(x) = (|x_space|²−x₀²) [1−2ε(|x_space|²+x₀²)] + O(n⁻⁴),
    w(x) = 1+4ε x₀²+O(n⁻⁴).

Consequently w∇F=2ηx+O(n⁻⁴) on the smooth free shell, including tangential derivatives away from zero. At elastic balance S=O(n⁻⁴) and ∂_Y S=−2ηr+O(n⁻⁴). The latter leading term is symmetric. Thus the leading antisymmetric matrix is proportional to the simultaneous rotation and boost derivatives of Ã. For example, the temporal-spatial difference contains Σ(xⱼ∂₀+x₀∂ⱼ)Ã. The spatial differences contain Σ(xⱼ∂ₖ−xₖ∂ⱼ)Ã. These vanish for Lorentz-invariant Ã. The inference requires bounded smooth path derivatives and a nonresonant hard exchange. It is an expansion at fixed hard data.

Changing a vertex by regular factors times F on either hard leg leaves this skew unchanged. At the elastic point the derivative of such a term is parallel to zᵢ, producing a symmetric outer product. The path derivative vanishes because the unshifted legs stay on shell. The numerics confirm that reverting the trace replacement preserves the skew. Removing the spatial curl changes the skew and retains an n⁻² error.

## Comparison to the angular observations

The derivative calculation uses the elastic point, analytic shell gradients, and complex-step derivatives of regular symbols with step 10⁻²². The hard transfers in these samples have no zero spatial component. Columns in derive.txt are maxima of absolute entries of M−Mᵀ, followed by the two changes under altered paths, endpoint check and zero-frequency norm. Matrices use the incident index first. Separate maxima need not add.

At n=64 with the temporal filter, the predicted skew is .000281564308 and R337's smaller-step extrapolation gives .000281564538. The intrinsic hard-gradient skew is .000244586838 and the external filter term .0000381433284. The two path pieces reach only 1.30×10⁻⁸ and 2.10×10⁻⁸. Changes of path give 1.03×10⁻⁸ and 2.05×10⁻⁸, shrinking by about 16 upon doubling n. Without the filter the corresponding path changes are 1.60×10⁻⁵ and 1.29×10⁻⁵, shrinking by about four.

In predict.py the zero-transfer regular terms are added only to predict the complete derivative. On all six R337 axes, both signs, both weights, both Richardson steps and five resolutions, the maximum ray error is below 1.45×10⁻⁹. The largest skew-matrix discrepancy is below 1.36×10⁻⁹. In direct.py the external diagrams alone are evaluated on two new rays, both signs and both new recoil paths at n=8,32,64. Extrapolation from .001, .0005 and .00025 gave worst error 2.12×10⁻⁸. The unextrapolated .001 estimate could miss by .00754.

## A controlled change of the hard interaction

On the cyclic R337 collision, replacing A by the Lorentz-invariant continuum amplitude divided by U reduced the predicted skew at n=64 to 2.55×10⁻⁸. Its hard exchange has zero temporal transfer at the elastic point. Additional tests use the first twelve balanced random configurations from R335, where exchange generally has nonzero energy. Retain the original lattice propagator.

For canonical hard transfer D and staggered transfer d, the mixed scalar metric gives

    d = (D₀−εD₀³, D_space−ε|D_space|²D_space) + O(n⁻⁴).
    α = 1−ε(D₀²+|D_space|²).
    Λ = I with off-diagonal entries Λ₀ⱼ=Λⱼ₀=−εD₀Dⱼ.

To this order Λ preserves η, dᵀΛ=αDᵀ and dᵀηd=α²DᵀηD. Replace each hard vertex by

    V* = α Λ T_cont(x,y) Λᵀ / √[w(x)w(y)].

Here T_cont is the usual symmetric massless scalar bilinear. Common Λ factors drop out of the trace-reversed exchange contraction through first order. The two factors of α cancel the leading propagator correction. The inverse scalar weights make Ã invariant through this order. The hard on-shell divergence vanishes through the same order because each continuum scalar shell is accurate to O(n⁻⁴).

At n=64 across twelve moving cases, the median maximum free hard divergence was 1.27×10⁻¹⁰, median effective amplitude error 4.57×10⁻¹¹ and median angular skew 5.02×10⁻¹⁰. The corresponding n=32 values were 2.02×10⁻⁹, 6.78×10⁻¹⁰ and 8.03×10⁻⁹. Dropping Λ raised the n=64 divergence to 7.50×10⁻⁷. Dropping α yielded amplitude error 2.43×10⁻⁶ and skew 9.09×10⁻⁷. The original R331 interaction yielded 2.11×10⁻¹³, 2.41×10⁻⁶ and 3.37×10⁻⁶ respectively. These are deterministic samples and do not bound errors at other momenta.

The original vertex has an exact free Ward identity. The replacement is only an asymptotic formula for the hard part of the derivative, with the original scalar poles and soft identity held fixed. Its continuous momenta and inverse weights do not define a finite Laurent vertex as written. At coincident on-shell momenta it agrees with the filtered stress through order n⁻². An exact conserved local completion and a full recalculation with the same vertex on all legs are still needed. Suppression of the skew does not remove a nonzero leading defect or determine the symmetric completion.

Run ./replay.sh. The three protocols distinguish the pole calculation, amplitude controls and transfer correction. The replay reads the stored R337 angular observations and uses R335, R331 and their existing dependencies. All six outputs replayed with matching checksums.
