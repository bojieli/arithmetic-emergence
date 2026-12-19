# How much of gravity can ideal clocks determine?

A clock test can restrict the interaction that binds an object, even for probes that never serve as clocks. It cannot fix the strength of bending on its own. This is a conditional calculation for a class of continuum extensions. The current canonical lattice provides the scalar endpoint at leading order. The tests below use synthetic sources and impose ideal timing as a requirement. They provide no additional measurement of lattice gravity.

## Ingredients and derivation

Use the [stationary approximation](../../round371/inertia/derivation.md) with a single speed-one wave denominator and a real, reciprocal, constant numerator K on symmetric stresses. For a dilute translating packet let the source per unit action be mγ times xx, with x=(1,v) and xx=x⊗x. This neglects internal velocity spread, pressure and field stresses at leading order in weak binding. It additionally assumes the same numerator for exchange and radiation. Normalize attraction at rest to one. The old scalar numerator squared in the energy functional is replaced by K(xx,xx). The rescaling of the longitudinal coordinate is unchanged because the denominator is unchanged. After minimizing the packet size the binding term scales as γ⁷ K(xx,xx)². Matching 1/γ on the attractive branch requires

    K(xx,xx) = (1−|v|²)².

This is much stronger than measuring near agreement at two velocities along one axis. A common cone and the desired ideal clock rate are explicit inputs. An arbitrary anisotropic symmetric K has 55 parameters. The diagonal identity fixes 35. Positivity of the energy carried by every conserved source at the wave pole forces 19 more equalities. See the [independent proof](../audit/report.md) for the full argument and sign assumptions. The surviving family is

    K(xx,yy) = d (x·y)² + (1−d) x² y²,     0 ≤ d ≤ 2.

Dots here are Minkowski products. For a resting source and a unit-energy null probe the result is d. For transverse trace τ and traceless transverse stress H the radiation weight is d ||H||² + (1−d/2) τ². Demanding zero isotropic transverse radiation picks d=2. That demand would be an extra physical input. A measurement of one coefficient predicts the other in this family. Any positive d requires a negative coefficient −2d for the dot product of the momentum densities. A sum of unconstrained attractive scalar exchanges with positive weights is a Gram matrix on all sources and cannot realize that sign. This conclusion concerns the assumed exchange representation.

## Why the source ensemble changes the answer

For k=(1,0,0,1), construct a synthetic conserved source from outgoing minus incoming opposite pairs at equal speed u. Each leg contributes E xx/(1−v_z), using the endpoint of a long straight trajectory. Contraction with k gives E x, so conservation reduces to equal total four-momentum. For a pair the density is ρ=2E/(1−v_z²) and its transverse trace is 2E−(1−u²)ρ. Subtracting pairs gives τ=−(1−u²)ρ. One speed spans five of the six independent conserved components. Two distinct speeds span all six with coherent amplitudes. We verified the ranks numerically. An unrestricted coherent superposition requires phase control and adjustable weights, which remain unproved for lattice collisions.

A deformation b adds b[(tr S)²−S:S] to K(T,T), where S is spatial stress. It vanishes for a single rank-one stress and leaves all clock identities intact. On conserved sources it adds b[2ρτ−2|j_transverse|²+τ²/2−||H||²]. At d=1, b=−0.2, every isolated collision has nonnegative response because ρτ≤0. None of 20,480 isolated tests or 10,240 random complex combinations detected a failure. Yet the response matrix has a negative eigenvalue of −0.08990 in our six coordinates.

An axial source uses outgoing pairs along z minus the average of pairs along x and y, normalized to ρ=1. It cancels H and transverse momentum. Subtract a second axial source with weight 1.46/(1.5−u²), with first speed 0.2 and second speed u. This gives τ=ρ/2, so the response is −0.1ρ². At u=0.31 the coherent value was −0.00015968, whereas incoherent addition gave +1.49713. Phase mismatch above about 0.84 degrees hides the violation. At u=0.8 it remains visible to about 15.34 degrees. The near-degenerate u=0.200001 result lies below the numerical error budget and is inconclusive numerically. Analytically the sign is strict for distinct speeds.

## Independent linear algebra check

The exploratory anisotropy script writes the 55 entries in the symmetric basis of ten stress components. With rest and 80 random directions at each of speeds 0.22 and 0.31, clock rows had rank 35. Adding K(kk,yy)=0 for transverse y and 50 null directions increased rank to 54. The remaining singular vector agreed with the formula to floating point precision. The six signed coordinate axes in the radiation test reached only rank 51. Sampling off-axis directions matters. These are exact synthetic equations, with no inference of precision from a noisy clock measurement. Keeping only the second-order clock law admits d=3 with positive radiation, as checked in test.py and the audit.

Reproduce on cloudml with OPENBLAS_NUM_THREADS=1 python3 test.py and python3 anisotropy.py. The primary test follows protocol.md. The rank check was added after the independent derivation. Logs are results.txt and anisotropy.txt.
