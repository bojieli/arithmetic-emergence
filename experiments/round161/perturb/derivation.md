# Why does the impulse scale as γ²?

Use the real five-component field A at a site, its counter average μ, and its zero-mean part a=A−μ. Magnetic transport along each bond is a permutation of the five components. Let D=1−L₀/C and S=Dμ. The applied nonlinearity uses B=S/√(1+S²), and its bond differences are those of a+S. Write P for counter averaging. For interaction weights Eᵢⱼ the two local quantities are

    tᵢ=Σⱼ Eᵢⱼ (Bᵢ+Bⱼ) [(aᵢ+Sᵢ)−Tᵢⱼ(aⱼ+Sⱼ)]
    mᵢ=½ Σⱼ Eᵢⱼ [(aᵢ+Sᵢ)−Tᵢⱼ(aⱼ+Sⱼ)]² .

The square acts componentwise. The real-model forces in addition to the free linear evolution are γ(1−P)t on charged components and D[γ P(t+B′m)−S⁵] on the mean. The factors here apply at unit refinement. Counter averaging removes the charged differences in Pt. In Pm it removes the cross terms linear in a. Thus each free charged harmonic contributes its own squared difference independently. The reciprocal identity for Re[Z exp(2πirk/5)] is

    P[(Re[Z exp(2πirk/5)])²] = |Z|²/2, r=1,2.

For zero initial mean, simultaneously reversing μ and γ leaves each charged force unchanged and reverses the mean force. At fixed finite time the updated fields are analytic near γ=0. This follows by induction from finite sums, products, and the analytic saturation near zero. Hence the charged fields are even and the mean is odd in γ. At first order the mean receives only Pm, with coefficient ¼ per oriented bond. The next charged correction uses the linear S both on the site and the neighboring endpoint. Its first omitted order is γ⁴. The mean's first omitted order is γ³. These powers do not establish uniformity as the observation time increases.

For a second-harmonic detector the paired active-minus-detector-alone correction at order γ² uses only the mean radiated by the first harmonic. The detector self-term cancels. At the same order, writing p for the free complex detector and r for its paired correction, the density and its coefficient are

    ρ = Im(conj(pₙ) pₙ₋₁)/.2
    ρ₂ = Im(conj(rₙ) pₙ₋₁ + conj(pₙ) rₙ₋₁)/.2 .

The code restores the factor ¼ for absolute comparison with the full field's Fourier coefficient. Each forward and backward axial bond contributes to the current derivative

    ½ Δxᵢⱼ { Lᵢⱼ Im[conj(rᵢ)pⱼ+conj(pᵢ)rⱼ]
              − Eᵢⱼ (S₁ᵢ+S₁ⱼ) Im[conj(pᵢ)pⱼ] } .

Here Lᵢⱼ denotes positive hopping weight, S₁ the first Taylor coefficient, and Δx uses the same periodic cut as the centroid. With I the integrated current, Q the integrated density, the response is I₂/Q−I Q₂/Q². We retain the second term to measure numerical error although charge conservation predicts Q₂=0. For displacement replace I with Σ xρ and average the adjacent slices per endpoint. A signed impulse is the change of this velocity across the observation interval. The detector-weighted gradient uses S₁ times the free density because the background gradient vanishes at γ=0.
