# A bounded change of the spatial interaction with a positive integrated source

The [saturation test](../../round112/filter/report.md) protected a strong launch but introduced a sign problem. For a varying mean S and b(S)=S/√(1+S²), the new neutral source summed over the lattice is proportional to Σ b′(Sᵢ) wᵢ(Lw)ᵢ. Although b′ is positive, wᵢ(Lw)ᵢ can be negative at individual sites. The sum is no longer guaranteed positive.

On a 10³ graph with the standard five-counter twist, let t denote axial site, z the counter, and set

    Pu = 1.5 − 2.25(−1)^t
    w = [1 + (t mod 2)] cos(2πz/5).

The neutral smoothing leaves S = 0 on even sites and 3 on odd sites. The original mean source density before the coupling factor was +1.12673, falling to −.44856 with saturation. The direct graph witness in witness.py checks every site.

## Changing where the gradient energy is assigned

Write cᵢⱼ for the symmetric positive link weights and let each site receive half the contribution of every incident bond.

    Mᵢ = ½ Σⱼ cᵢⱼ(wᵢ−wⱼ)² = wᵢ(Lw)ᵢ − ½[L(w²)]ᵢ
    ΔV = −γ Σᵢ b(Sᵢ)Mᵢ.

Since Σ L(w²)=0 this preserves the integrated unweighted source. The neutral acceleration is γ T[b′(S) P M], where T=I−L/C. The charged acceleration is γ times the counter deviation of Σⱼ cᵢⱼb(Sᵢ)+b(Sⱼ) (`wᵢ−wⱼ`). The integrated source now has the sign of γ for every nonzero charged state because b′>0 and the graph is connected. The witness gives +.42945. At uniform S the charged force from the added term is 2γ b(S)Lw, just as before. Nonuniform fields can produce different responses.

For b(S)=S/√(1+S²/R²) the total charged gradient energy is

    ½ Σ_edges cᵢⱼ [1−γ(b(Sᵢ)+b(Sⱼ))] (wᵢ−wⱼ)².

At R=1 and γ=.001 the bracket lies between .998 and 1.002 for all fields. This controls the spatial quadratic form. It does not bound the original logarithmic potential, ensure numerical stability or make the source equal to total energy.

## Dynamics

In the same 800-site axially localized, transversely repeated model used in R112, both amplitudes 35 and 70 and both signs of the interaction survived 1,600 ticks at R=1. At amplitude 70 the maximum field magnitude was 176.42. The final mean squared charged deviation was 74.94 against 73.71 at zero coupling, a difference of 1.67%. With amplitude 35 it changed by .98%. The measured source before the coupling factor stayed positive. The R=4 and R=16 variants also survived, although the R=16 final charged mean square at amplitude 70 exceeded the reference by more than 10%. Finite differences of the edge potential agreed with force contraction to within 8.1 × 10⁻⁹ relative. Localization and the behavior of the new rule in three dimensions remain separate questions.

Run python3 witness.py and python3 edge.py. The latter builds the modified solver from the archived R112 implementation, replacing the force computation. In results.json indices 5,6,7 denote R=1,4,16.
