# Conserved action and its translated moments

For the actual R129 deviation u=μ+Re(ψe^{2πiz/5}) at ε=1, let L⁰ and L¹ be the neutral and charged Laplacians, and let tᵢⱼ denote the unit complex phase of an oriented link. A signed Y displacement h carries t=exp(2πihx/5), with t=1 on the other axes. Put S=Tμ, T=I−L⁰/C and b(S)=S/√(1+S²). The one/four bond weights dᵢⱼ are .8K or .2K on each directed length-one or length-four link. Counter averaging gives the following three quantities exactly.

    Mᵢ = ½ Σⱼ dᵢⱼ [(Sᵢ−Sⱼ)² + ½|ψᵢ−tᵢⱼψⱼ|²],
    Jᵢ = Σⱼ dᵢⱼ (bᵢ+bⱼ)(Sᵢ−Sⱼ),
    (Bₙψ)ᵢ = Σⱼ dᵢⱼ (bᵢ+bⱼ)(ψᵢ−tᵢⱼψⱼ).

In addition to the free Laplacian and affine checker slope fₙ, the neutral acceleration is T[γ(b′M+J)−S⁵] and the charged acceleration is γBₙψ. No higher counter harmonics are generated in this subspace. This is exact for the specified force within the affine interval because M is counter averaged before it contributes, b and S are counter independent and the perturbation on the charged field is linear for prescribed S. We monitored |μ|+|ψ|≤1 at all sites and updates. The sign change γ↦−γ together with μ↦−μ preserves the ψ equation and reverses the μ equation. Initial μ on both slices is zero. This is an exact symmetry even with nonuniform neutral fields.

The charged recurrence is ψₙ₊₁=Hₙψₙ−ψₙ₋₁ with Hₙ=2I+.04(fₙI−L¹+γBₙ). At every update Hₙ is Hermitian because opposite links have conjugate phases and equal real endpoint weights. For any fixed linear operator R define

    A_R(n) = [⟨ψₙ,Rψₙ₋₁⟩ − ⟨ψₙ₋₁,Rψₙ⟩]/(2i),

using the conjugate-linear first argument. Substitution gives

    A_R(n+1) − A_R(n) = ⟨ψₙ,[Hₙ,R]ψₙ⟩/(2i).

This identity is algebraic and does not need Hₙ to be independent of the state. With R=I one obtains a conserved signed action A. For R a five-site translation, L¹ commutes with R and the right hand side reduces to .04γ⟨ψₙ,[Bₙ,R]ψₙ⟩/(2i). In that axis's Fourier representation A_R is the first moment of exp(5ik) against the signed action in momentum space. The measured drift is max |A_R(n)−A_R(0)|/|A(0)|. These three moments can miss changes among momenta separated by 2π/5 and other redistributions. Their conservation is much weaker than conservation of a complete spectrum.

A quantitative bound follows by writing the commutator as (B(b)−B(Rb))R. The sum of incident interaction weights is 6K, so the Hermitian difference has row sum of absolute values at most 24K‖b−Rb‖∞. Therefore

    |ΔA_R| ≤ .48 |γ| K ‖b−Rb‖∞ ‖ψₙ‖².

Uniform neutral shifts cannot cause this translated action to change. For a small launch of amplitude a at fixed time and zero neutral initial data, μ=O(γa²). Thus normalized translated drift is at most O(γ²a²) for fixed nonzero normalized initial action. The estimate is at fixed time and need not be uniform at arbitrary horizons. In particular a factor of nine on tripling the amplitude would be compatible with a leading quadratic term.

[identity.py](identity.py) directly checks the one-step commutator equality on five mixed states of a 20³ graph with all three translations and the identity. It assigns random b fields to test the algebra and does not presume a particular neutral history. [check.cpp](check.cpp) evolves all five real fields with the specified neutral history and compares the actual dynamics to the GPU reduction.
