from pathlib import Path
p=Path('article.md')
s=Path('../../round362/article/article.md').read_text()
def replace(a,b,new):
 global s
 i=s.index(a);j=s.index(b,i)
 s=s[:i]+new.strip()+'\n\n'+s[j:]
replace('## 14.', '## 15.', '''## 14. Did we assume attraction and light bending?

**Attraction.** The matter experiment began with no external potential. We did choose an interaction energy density −g Φ ρ, where ρ is the matter density and Φ is a field with positive gradient energy. The same coupling g determines how matter produces the field and how another body responds.

    −∇²Φ = gρ,       U = −gΦ
    U(r) = −g² M / (4πr),       aᵣ = −g² M / (4πr²)

These equations apply to a weak static point source of strength M in three dimensions. Reversing g changes both production and response, so the force stays inward. Three spatial dimensions and an unscreened field give the inverse-square dependence. The calculation explains the sign within this model. It leaves the choice of interaction unexplained.

The simulation tested whether the field built up quickly enough to retain part of an initially unbound wave. That outcome depended on the launch. A separate static test found that a constant rest energy per unit action plus binding energy failed to predict the distant field strength across objects of different sizes.

**Beam deflection.** We used a different model for the beam. We assigned different interactions to waves uniform around the counter and waves varying around it. That choice let a source in the second group change the propagation of the first. A wave traveling more slowly on the side nearer the source should turn inward.

We measured the transverse momentum arriving at a detector relative to a source-free run. A weak-wave calculation predicted an inward angle of 2.346 microradians. The simulation gave 2.436. Reversing the offset reversed the shift. Halving the coupling reduced it by a factor of four. These checks support refraction of a scalar beam under the chosen interaction. The calculation and simulation share the same physical assumptions.

Neither experiment explains why arithmetic would require these couplings. To test that stronger claim we need to vary the interaction while keeping the arithmetic fixed.''')
replace('**Does the same interaction bend light correctly?**','## 20.', '''**What changes for a localized source?** We set the displacement to zero and initialized a localized oscillation of width σ = 25 with no wave in the counter average. We computed the first nonlinear contribution to that average, called Q. For a slowly varying field outside a source of energy E, the prediction in three dimensions is

    Q(r) ≈ −E/(4πr),      ∂Q/∂r ≈ E/(4πr²).

Averaged over a time interval centered at 7σ, the measured radial gradients at 3σ, 4σ and 5σ were 1.000, 1.003 and 1.102 times the prediction. The outer result missed our 10% tolerance. Enlarging the box barely changed it. In a follow-up interval centered at 9σ the outer ratio fell to 1.001. The time elapsed since the signal arrived matters. This calculation tested the field around a packet. We have yet to measure the mutual acceleration of two stable bodies in this experiment.

**Does the same interaction predict the correct bending?** Let α describe how a weak background changes a resting clock frequency and β how it changes the long-wave speed. With slow fall fixing the strength GM, a separate ray calculation in a prescribed spherical field gives the angle for a distant ray passing at impact parameter b.

    |θ| ≈ (β/α) 2GM/(bc²)

The shared rule scales both frequencies equally, so β/α = 1. General relativity gives 4GM/(bc²). An extended rule can match this by setting β/α = 2. Both choices preserve the same arithmetic. The missing factor of two shows why producing an inward signal alone is too weak a test of gravity.''')
p.write_text(s)
