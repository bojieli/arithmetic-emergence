# Recoil violates the retained constraint at cubic order

**The quadratic matter source alone fails in the nonzero transfer channel.** All 384 launches tested have a nonzero analytic coefficient of the cubic tensor inconsistency. The leading failure is spatial for the specified equal intensities. Changing only the initial constraint cannot remove it.

There is a restricted variational repair. Adding a term quadratic in the tensor and quadratic in the scalar amplitudes, and separately adjusting the two starting slices, removes this defect through cubic order on stationary leading fields. The measured remaining constraint scales as the fifth power of the coupling. The construction depends on the retained momentum and the free pair frequencies. It is neither a local completion nor a proof of nonlinear gauge symmetry.

## 1. What consistency requires

Use R283/backreaction/dynamics.py. All quantities below are in its dimensionless block units and R263 orthonormal components. Let d be the three real spatial differences at the retained transfer, L=d·d=2(1−zT)>0, and U the symmetric trace-reversed tensor. Mixed components carry a half time offset. The divergence has components

    (D U)⁰ₙ = U⁰⁰ₙ₊₁ − U⁰⁰ₙ + i dᵢ Uⁱ⁰ₙ,
    (D U)ʲₙ = U⁰ʲₙ − U⁰ʲₙ₋₁ + i dᵢ Uⁱʲₙ.

For L_T Uₙ=Uₙ₊₁−(2−L)Uₙ+Uₙ₋₁=g Fₙ the constraint C=D U obeys L_T C=g D F. This follows by commuting constant differences. If D F is nonzero, no choice of initial data gives C=0 for all times. A symmetric identically conserved addition to this same source cannot cancel D F at fixed scalar dynamics.

Each pair has equal free frequency θ with t=exp(−iθ), w=sin θ/θ and z=cos θ. Write the scalar residual as

    Rₓ[n]=xₙ₊₁−2z xₙ+xₙ₋₁,

and analogously for y. The pair's source is F(X,Y) for X=(xₙ,xₙ₊₁) and Y=(yₙ,yₙ₊₁), linear in X and conjugate-linear in Y. Matching the four temporal signs fixes this two-slice bilinear uniquely since t differs from its conjugate. It imposes conservation on every pair of free solutions by superposition.

There is an exact identity even for driven histories. Set A X=(xₙ₊₁,2z xₙ₊₁−xₙ) and B X=(2z xₙ−xₙ₊₁,xₙ). For the advanced pair define u=(0,Rₓ[n+1]) and v=(0,Rᵧ[n+1]). Then

    (DF)⁰ₙ=[F(u,AY)+F(AX,v)+F(u,v)]⁰⁰.

For the backward pair set u=(Rₓ[n],0), v=(Rᵧ[n],0). Then

    (DF)ʲₙ=−[F(u,BY)+F(BX,v)+F(u,v)]⁰ʲ.

Indeed replacing the advanced and backward samples by their free continuations makes D F vanish exactly. Only the changed time-difference entry remains. Random complex histories checked both identities to 4.24×10⁻¹⁶.

## 2. Analytic coefficient of the failure

Use the four free vertices P=F₊₊, Q=F₋₊, S=F₊₋, where the subscripts are the temporal signs of x and y before complex conjugation of y. The fourth vertex is fixed as well but enters only in the product of the residuals. Mixed entries of Q and S include their R283 half-time phases. Let ℛ be trace reversal with both indices lowered in the √2 off-diagonal packing. It is Hermitian and ℛ²=I. Each launched pair has xₙ=a tⁿ, yₙ=b tⁿ at zeroth order. The stationary leading field and individual recoil factors are

    U=g V+O(g³),      V=Σ_pairs a b* P/L,       e=P† ℛ V/w.

The scalar Euler–Lagrange equation gives Rₓ[n]=g² b tⁿ e+O(g⁴), Rᵧ[n]=g² a tⁿ e*+O(g⁴). In the x equation the current and preceding action terms combine to the conjugate of the calibrated positive-positive vertex because V is constant. The weight w comes from the scalar kinetic term. This expansion concerns fixed times as g tends to zero.

Substitute in the exact residual identities. Writing Δ=t−t*, the result D F=g² J(V)+O(g⁴) for one pair is

    J⁰ = e [ |b|²(P⁰⁰−Q⁰⁰) + |a|²(S⁰⁰−P⁰⁰) ] / Δ,
    Jʲ = e [ |b|²(P⁰ʲ−t² Q⁰ʲ) + |a|²((t*)² S⁰ʲ−P⁰ʲ) ] / Δ.

The two slots carry opposite phases. In particular Q⁰⁰=S⁰⁰, so J⁰ vanishes at equal intensity. An earlier preliminary time-component estimate omitted the phase from the other slot. The direct check supports the cancellation. The mixed-sign conservation laws with their half-time phases give the sharper equal-unit-intensity diagnostic

    d·J_space = 2i cos θ Q⁰⁰ P† ℛ V / w.

The forced divergence in the tensor equation is g³ Σ J(V)+O(g⁵). The predicted nonzero spatial component is time independent at this order.

The 96 edges and four phases give 384 launches. The smallest magnitude of the summed longitudinal diagnostic was .0100746 and the smallest full norm was .00584405. The maximum norm was .0505118. Actual D F/g² at the first four interior times differed from the prediction by at most 8.19×10⁻⁶ at g=.004 and 1.28×10⁻⁷ at g=.0005. The recurrence L_T C=g D F held within 1.14×10⁻¹⁸. The uncorrected peak early constraint divided by g³ approached .06757.

## 3. Which additional terms could help?

At this order any effective correction g² F₂ to the matter source, with possible nonlinear tensor contributions moved to the same side, must satisfy

    D F₂ = −Σ J(V)

on this launch family, unless the lower-order recoil itself changes. Products of the retained tensor waves at ±k have transfers 0 and ±2k. They cannot populate k on these edges, where k≠0 and 3k is not a reciprocal vector. A quadratic pure-tensor self-source made only from the retained modes therefore cannot repair this channel. A field-independent cubic tensor nonlinearity also has the wrong amplitude scaling for a family of launches. Under a common scalar rescaling by a factor s the recoil defect scales as s⁴ while V³ scales as s⁶.

Restoring omitted tensor and scalar modes can change the leading recoil and make additional convolutions at k available. The test does not exclude that possibility. A different off-shell extension using more time slices or matter terms proportional to free residuals could also change the result. The separate R263 periodic mean obstruction is untouched. The present failure is already found at nonzero transfer without invoking a mean field.

## 4. A restricted action correction

Factor the preceding formula as J(V)=Σᵢ Iᵢ vᵢ(P†ℛV), with Iₓ=|a|², Iᵧ=|b|². The fixed vectors vᵢ are read from the two slot coefficients including 1/w. For a vector v=(v⁰,v_space) define a symmetric tensor A(v) by

    A⁰⁰=0,       A⁰ʲ=i dⱼ v⁰/L,
    Aⁱʲ=i[(dᵢvʲ+dⱼvⁱ)/L − dᵢdⱼ(d·v_space)/L²].

Its static divergence is −v. The rank-one linear operator Z(U)=A(P†ℛU) therefore generates the required source for one slot at leading order. To obtain an action use its reciprocal partner

    χ(U)=A(P†ℛU)+P(A†ℛU).

The second term has zero static divergence since P is conserved at zero temporal transfer. Also ℛχ is Hermitian. Add to the dimensionless action per step

    g² Σ_pairs Σᵢ |xᵢ[n]|² Uₙ† ℛ χᵢ(Uₙ),

where xᵢ denotes the appropriate x or y field. This contributes g² Σᵢ |xᵢ|² χᵢ(U) to the tensor equation and changes scalar motion only at order g⁴ for U=O(g). It cancels the calculated order g³ tensor defect. The test varies both scalar and tensor terms. No later constraint projection is applied. The directional derivatives of the new action agreed with the update terms to 4.45×10⁻¹⁶. Using the average of the intensities and the sum of the two operators is sufficient for the equal-intensity launches only.

This construction inverts a spatial divergence at one nonzero momentum. It has no regularity guarantee near L=0. The proof uses stationarity of V and the leading intensities. Time-dependent free tensor radiation, superpositions of both frequency signs, several interacting transfers and higher-order gauge relations are open.

## 5. Preparing compatible initial data

Canceling the forced divergence leaves homogeneous constraint waves if the two starting slices remain unchanged. Denote by S₂ the coefficient of g³ in the full tensor right hand side at n=0. Compute it from the free next scalar values with their first recoil perturbations and the contact above. The routine adjust does this before evolution. Write the order-g³ changes in U₋₁,U₀ as A,B. Take

    A⁰⁰=B⁰⁰=S₂⁰⁰/L,      A⁰ⁱ=B⁰ⁱ=Bⁱʲ=0,
    Aⁱʲ=S₂ⁱʲ−i[(dᵢS₂⁰ʲ+dⱼS₂⁰ⁱ)/L−dᵢdⱼ(d·S₂⁰,space)/L²].

Substitution in the recurrence makes C⁰ at −1,0 and Cʲ at 0,1 vanish through cubic order. The divergence recurrence propagates those zeros at this order. These initial data correct the constraint separately from changing the action.

Across 64 equal-intensity launches over 32 blocks, the effective source divergence with the averaged correction fell as g⁴. Without the starting-slice adjustment the peak constraint remained .00666 g³. With the adjustment it was .22669 g⁵ at .004, .22672 g⁵ at .002, .22705 g⁵ at .001 and .23222 g⁵ at .0005. The small-coupling residual is near floating-point cancellation.

For 32 deliberately unequal launches with amplitudes (1,.55) and (1.3 exp(iφ),.8), the original peak effective source divergence divided by g² was .20125 at .0005. The averaged correction left .19887. Separate intensity slots reduced it to 3.11×10⁻⁸ and the peak adjusted constraint to .640 g⁵. These are maxima over a different panel from the equal-intensity tests. The results test perturbative compatibility, not long-time nonlinear stability.

## Replay

Run `sh replay.sh` here with Python 3 and system LAPACK. Scripts import the parent's ../backreaction/dynamics.py and its dependencies read-only. audit.py implements the independent residual and leading-order derivations. checks.py evaluates the panel and the averaged contact. unequal.py tests the separate slots and failed averaging control. variation.py checks the action derivatives on random complex inputs. Hashes of floating-point results are platform-specific.
