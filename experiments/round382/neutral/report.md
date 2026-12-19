# What the projection removes besides conversion

At λ=1 a single counter harmonic cannot generate the other harmonic. It also loses a positive quartic energy cost that grows rapidly during compression. These changes are inseparable in the [original intervention](../../round381/project/protocol.md). The sign of the lost cost is exact on the single-harmonic subspace. The claim that it explains contraction remains to be tested.

## An identity for any neutral field

Let Q(z)=S+u exp(2πirz/5)+conjugate of the oscillatory term, with r=1 or 2. Both u and S may vary across space. The counter inner product is an average and the spatial inner product a sum. Write M_j for the primitive operator on counter harmonic j. Put ε=1−λ. The only nonredundant components of Fλ are

    F₀ = S+S²/2+|u|²
    Fᵣ = (1+S)u
    F₂ᵣ = ε u²/2.

The three components are orthogonal in the energy because M commutes with counter translation. The gradient and kinetic terms do not change. Thus for identical coordinates and velocities

    Eλ − E₁ = (ε²/4) ⟨u²,M₂ᵣu²⟩ ≥ 0.

The equality is independent of S. Minimizing over the same set of S at fixed u leaves precisely the same difference, even with nonuniform neutral response. The difference changes the force on the carrier immediately. At fixed u it makes no contribution to the neutral force. The argument assumes the other charged pair remains unexcited in Q itself. Once it is excited the identity no longer describes the entire energy difference.

At unit amplitude the exact seven-hop sums for the two resting R20 profiles give 0.01476249 and 0.00567657. These correspond to 2.90% and 2.00% of the respective nominal weak binding scales A/t_binding. For the moving launch gradients .115 and .15 the terms become 0.01480418 and 0.00573285. The strong amplitude 1.2 multiplies these values by 1.2⁴. The predicted resting differences 0.03061150 and 0.01177094 match the recorded differences 0.03061145 and 0.01177081. They are only 0.098% and 0.050% of the initial total energies.

For a smooth envelope of fixed squared norm, compression by c rescales the local fourth-power integral by c³. Resampling the actual envelope as c^(3/2) ψ(cr) and retaining its cell modulation gives factors 8.02 and 8.02 at c=2. The discrete norms drift by less than 0.001%. This experiment compares trial shapes. It does not prove a moving solution follows the rescaling. The numerical sums cover the compact charged profile, with zero exterior, valid at launch before the boundary region. The static comparison used a real resting profile and the moving comparison included the doubled phase of u².

## Why relaxing the second harmonic is different

On the repeated five-column cell with S=0, write u=a y where y is the real unit lowest eigenvector of Mᵣ with eigenvalue μ=m². Permit an additional component B in Q at 2r of order a². For the eigenvectors v_j and eigenvalues ν_j of M₂ᵣ define h_j=⟨v_j,y²⟩ and f_j=(μ+ν_j/2) h_j. Up to quartic order, the terms depending on ε or B are

    ε² a⁴ Σ ν_j h_j²/4 + Σ (ν_j |B_j|² + 2 ε a² f_j Re B_j).

The minimizing static B_j is −ε a² f_j /ν_j. Hence the effective quartic coefficient of ε²a⁴ becomes

    Σ [ν_j h_j²/4 − f_j²/ν_j] = −Σ (μ + μ²/ν_j) h_j² < 0.

This reversal holds for a static cell calculation, with the oscillating coordinate frozen. A carrier oscillating at m instead forces B at 2m. Solving for the periodic particular response replaces ν_j in the denominator by ν_j−4μ. In the rotating quadratic functional the same replacement comes from subtracting 4μ‖B‖². This is a stationary value, not an energy minimum. There is no exact continuum phase symmetry assumed at λ=0. The reduction ignores free transients and requires small amplitudes away from a zero denominator. Terms above fourth order include aliases under the five-counter rule.

The direct, statically relaxed and rotating coefficients are respectively +0.022997, −0.108452, +0.101066 for the first species and +0.028266, −0.200576, +0.556245 for the second. Near resonance makes the second rotating coefficient large. A direct evaluation on real cell fields at a=0.00003 agrees with the two relaxed values within 0.06% for both species. This verifies the weak expansion. It does not justify applying the large-amplitude extrapolation to a collapsing packet.

## Decisive control

At full projection add the energy

    E_add = ¼ Σ_{r=1,2} ⟨uᵣ²,M₂ᵣ uᵣ²⟩.

This restores exactly the original potential on either isolated character pair with arbitrary S. Each term is invariant under its own phase rotation. The other pair cannot be excited from zero. For Vᵣ=M₂ᵣ(uᵣ²), the additional gradient at each counter label is

    Re Σ_{r=1,2} exp(2πirz/5) conj(uᵣ) Vᵣ.

On 100 random cells, centered differences agreed within 3.7×10⁻¹¹. Adding the squared norm of the full centered h² instead would reintroduce mixed terms through modular aliases. Test the corrected force at the same launch profiles, with the projected trajectories and unmodified rule as controls. A remaining discrepancy from the unmodified rule isolates the effect of allowing the other harmonic to participate, including its virtual response.

Reproduce the archived comparison with bash replay.sh. See calc.py, cost.py, results.txt and cost.txt. The recorded initial energies are from R379 and R381 runs. These scripts only perform CPU computations on cloudml.
