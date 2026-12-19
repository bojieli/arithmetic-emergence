# Absolute time response of the folded doublet

The common frequency and the initial projection ratio in fold.md do not predict how the two excitations behave over an entire binding time. If they travel as two equal passive masses in the approximately static field s of the packet, their slow motion has an absolute parameter-free prediction. This approximation is tested first against observed R16 and R20 spectra and prospectively against R28 and R40 point histories. The changes in preparation test whether the signal belongs to the initial mismatch or a permanent forced mode.

Each transverse component at rest has frequency Ω. The seven-node interpolation makes its primitive piece momentum independent through sixth order at the period-five carrier. The five-step rows supply a common leading +|k|² to squared frequency. A slowly varying uniform scalar s shifts the local frequency by Ωs to leading order. Ignoring time dependence of s, tides, back reaction and other nonlinear couplings gives

    i∂ₜ χ = [−Δ/(2Ω) + Ω s] χ,
    s=−W(ξ)/(m²ℓ²),   ξ=r/ℓ.

Thus radial y=ξχ evolves under H=−∂²_ξ−2(Ω/m)²W with time argument t/(2Ωℓ²). The free alternative removes W. The immobile reference fixes χ at its initial value, leaving only the rest oscillation. The launch residual is proportional to ψ²∝(u/ξ)². Let M(t,r)=χ(t,ξ)/χ(0,0) starting from χ(0,ξ)=(u/ξ)². Include the known time-step shift Ω_h=2 asin(hΩ/2)/h in the carrier and divide the slow time argument by √(1−(hΩ/2)²), its frequency derivative. This does not correct all finite-step effects on forcing coefficients.

For the center, with d and p projections in fold.md and e₀=g(0), e₂=z(0), predict

    Pⱼ(t) = η(0)² eⱼ Ω [ −i Aⱼ M exp(−iΩ_h t) + i Bⱼ conjugate(M) exp(iΩ_h t) ],
    Aⱼ=(dⱼ+i pⱼ/Ω)/2,   Bⱼ=(dⱼ−i pⱼ/Ω)/2.

For r>0 replace e by the corresponding residue and use the radial M. There is no calibration against a trajectory, including no phase offset or rotation-rate fit. Compare the complex Fourier coefficients of predicted and observed P in a fixed Hann band [.345,.46] on [1,4] tB. Use relative norm error and band amplitude ratio, with both references evaluated identically. A driven 2ω component, unrelated low-frequency motion and finite-size shifts can leak into this band. At larger R the expansion predicts the propagation model should outperform both references at the center. For small R the coherent phase error may be large even if the amplitudes agree. The free outgoing tail must stay away from the numerical outer radial boundary. Test a finer mesh and spectral cutoff.

For a separate check, diagonalize H to predict negative eigenvalue frequencies Ω_h+λ/[2Ωℓ²√(1−(hΩ/2)²)]. These are predictions for spectroscopy near an existing localized carrier, not additional elementary particles.
