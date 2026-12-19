# Origin of the logarithm in the speed estimate

Consider the first-order ray estimate in travel.md at δ=0, where the unperturbed ray travels from the source center to its neighboring image at distance N. Assume the static compact spherical profile is supported inside R_c<N/2, with s(r)=−α/r outside R_c. The switched-on emitter contributes S(τ,τ)=s(τ)−s(2τ). Therefore

    −2∫₀ᴺ S(τ,τ)dτ = −∫₀^(N/2) s(r)dr.

The equality uses the exact inverse-distance tail, including the segment from N to 2N. The receiving copy contributes S(N−τ,τ), equal to zero before (N−R_c)/2 and equal to s(N−τ) after (N+R_c)/2. During the transition the potential is of order α/N for a fixed support shape. Its integral is −2∫₀^(N/2) s(r)dr up to O(αR_c/N) in the delay. The remaining nearest transverse copies contribute only over a length of order R_c, again O(αR_c/N) for N≫R_c. More distant images have no support there asymptotically.

Exchanging the order of integration against the normalized source distribution dμ=4πρ²ψ²(ρ)dρ/A gives

    Δt = 3α [ 1 + log(N/(2R)) − ∫ log(ρ/R)dμ ] + O(α R_c/N).

The factor three comes from one retarded emitter and two halves' worth of static receiving response, in the above units. It would differ if the exterior potential were already present at launch. The estimate scales like log(N/R)/R for this packet family. A larger periodic box delays the return by order N even while its excess over unit travel time changes only logarithmically. This is an asymptotic formula for the linear-field ray model. Finite-width pulse delays in the actual nonlinear system can have additional effects.
