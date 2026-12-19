# Does the full visible initial state determine the next visible field?

This is an additional identifiability test motivated by phase.py. It uses the commuting projected model, with independent counter translations. Restrict the observation to the entire spatial z=0 slice of both time levels. Let the two full levels coincide and set

    qⱼ𝓏=pⱼ𝓏=A cos(θj+φ) sin(θz),     θ=2π/5.

Use A=.05√M and .01√M, φ=0 and π/2, and vacuum. All visible inputs vanish exactly. Both nonvacuum preparations have the same total squared field, two-slice differences, and summed spatial bond energy. Their interaction energy vanishes initially. The charged subspace remains proportional to sin(θz) at every position and time. Its value vanishes at z=0. The visible field equals the evolving scalar mean.

The first step should give the exact visible profile

    .04 γ A² ℓ₁/(4 d²) [1−cosθ (1−ℓ₂/(d² C)) cos(2θj+2φ)],

where ℓᵢ and C are defined in the adjacent phase calculation. This comes from averaging the squared bond differences and then applying the neutral filter T. The two global energies match but the local hidden energies differ. Require maximum relative error below 10⁻¹⁰ on the first step. Use independent full real values at each of five positions and five counter labels.

The one-step physical time shrinks with refinement. For a fixed-time test use physical time t=4, resolved by d=1,2,4,8,16,32,64. The leading smooth charged displacement is A cos(ωt) cos(θj+φ) sin(θz), with ω=m₁ and mᵣ²=α₂ℓᵣ. Thus the mean source has a factor cos²(ωt), giving the following weak predictions with Q=γ α₃ A²ℓ₁/4,

    mean = Q [t²/2 + (1−cos(2ωt))/(4ω²)]/2,
    J = [(1−cos(m₂t))/m₂² + (cos(2ωt)−cos(m₂t))/(m₂²−4ω²)]/2,
    visible(π/2,0)−visible(0,0) = 2 Q cosθ J.

The final arguments label phase and spatial index. Require 2% relative accuracy at d64 for both mean and separation. Repeat at γ=0. Any reconstruction obstruction here concerns the specified two-slice observation, with arbitrary allowed initial data, not an unrestricted scalar encoding of every hidden coordinate.
