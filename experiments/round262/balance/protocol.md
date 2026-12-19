# Where does the transverse momentum enter the beam?

This follows inspection of the R260 weak-wave simulation and precedes the R260 microscopic beam run. The same projected continuum dynamics give two independent ways to calculate the integrated transverse stress on the detector. The first reads the outgoing beam as in R260. The second adds the entering flux through W=−8 and the source terms within the intervening slab, then subtracts the change in stored momentum. Verify the exact discrete relation on spatial meshes .5, .25 and .2 at physical timestep .4 times the spatial mesh. Retain the R260 ±10 gate and extend its lower endpoint back to launch in a separate comparison. Compare waveforms at W=20 through agreement of the integrated X angle with R260.

Let U be the free wave, and let u=U+γ²(V+Z+J) satisfy □u=γ²F in the weak calculation. On each X,Y plane write ⟨a,b⟩ for the plane sum of a times b, and Dₓ for the centered derivative. Periodic summation makes Dₓ skew and the X and Y second differences commute with Dₓ. Thus ⟨Dₓu,Δₓᵧu⟩=0. With mesh h and time step k define

    Pₙ₊½ = −⟨Dₓuₙ,uₙ₊₁⟩/(c²k),
    Tⱼ₊½ =  ⟨Dₓuⱼ,uⱼ₊₁⟩/h.

The differences across adjacent half steps and faces give

    (Pₙ₊½−Pₙ₋½)/k + (Tⱼ₊½−Tⱼ₋½)/h = −γ²⟨Dₓu,F⟩/c².

Use half weights on W=−8 and 20 to make the boundary terms the centered products observed at each plane. Use differences uₙ₊₁−uₙ in the P product for conditioning. Normalize all integrals by the outgoing integrated normal stress. Expect balance to 10⁻⁶ relative to the outgoing angle. Test a vacuum control, and keep each of the direct, charge-feedback and saturation forcing terms separate. A failure of numerical closure invalidates interpretation.

## Separating boundary and bulk

For the direct term write S=m̂₀ B₀ and κ=α₃(1+K₀). Then Fd=−2κ[∇·(S∇U)+UΔS]. Integration by parts for the term containing DₓU predicts

    −∫ Fd ∂ₓU = 2κ[∫ S ∂ₓU ∂_W U]in^out
                 + κ ∫ [(∂ₓS)|∇U|² − (∂ₓΔS)U²].

The direct source also contains the order-γ⁴ correction from Dₓ(u−U). Measure it separately. Test this smooth integration by parts identity using centered spatial derivatives and require discrepancy below 5% of the outgoing angle on the finest mesh. Predict inward distributed forcing, with its gradient-energy component contributing over half the outward-plane signed tilt in the extended gate, larger than either the boundary term or the curvature derivative separately. Use no fitted coefficients. This is a momentum identity of the forced weak scalar wave. The scalar plus matter system's complete energy-momentum balance requires more fields than this diagnostic.
