# What the marginal mode can measure

**The tuned four-step half-cycle has an exact ordinary static pole. An energy coupling preserving field reversal has zero linear overlap with that pole.** An additive source proportional to an externally specified energy density can excite it, but this chooses a new interaction odd in the field. The distinction concerns the symmetry of the interaction, independent of the name of the source.

## Independent certificate for the sampled background

Use the [top-band graph](../topband/report.md) with positive Laplacian L, microstep weights .25, strides five of weight one along x,y,w, and the original shift of z along Y. The checkerboard S=(−1)^(x+y+w) requires even spatial periods. It changes sign across every edge, including stride five. The spatial eigenvalue C=15 equals twice the weighted degree. Thus SLS=C−L, and every spatial eigenvalue, including the counter-dependent sectors, lies in [0,C]. The earlier odd x,y slab does not support this S.

Let u=SU and use the centered time step h. Set D=h⁻² and consider

\[
 U_{0:3}=A(1,r,-r,-1),\qquad U_{n+4}=-U_n.
\]

The equations at the first two sites of this sequence give

\[
 D=\frac{-.2\log r}{2+r-1/r},\qquad
 A=\exp(5[16-(1-r)D]).
\]

With time operator \(H=-\delta_{tt}-.8+.2\log|U|\), a tangent at spatial eigenvalue λ satisfies \((λ-H)v=s\). Resolve the four-tick periodic problem by reflection around the first midpoint peak. Its even block and odd block are

\[
 P=\begin{pmatrix}rD+15.2&-D\\-D&(1/r-2)D+15.2\end{pmatrix},
 \qquad P+2D I .
\]

For four-tick antiperiodic boundary conditions the even block is \(P+\operatorname{diag}(0,2D)\), the odd block \(P+\operatorname{diag}(2D,0)\). The even antiperiodic ground eigenvalue is exactly 15.2 with vector (1,r).

The replay brackets a zero of det P in (.4152118408,.4152118409). It bounds −log r by 23 positive terms of the series for twice the inverse hyperbolic tangent of y=(1−r)/(1+r), with remaining tail ≤2y⁴⁷/[47(1−y²)]. All endpoint comparisons use rational arithmetic. The determinant is below −5.49×10⁻⁵ at the left and above 2.34×10⁻⁵ at the right. D decreases on this interval. The odd antiperiodic block minus 15 I has positive first diagonal and determinant above 5 throughout. Consequently some root gives a simple lowest periodic eigenvalue zero and a first antiperiodic eigenvalue strictly above 15. The other periodic eigenvalues exceed 15 as well. The resulting values are approximately

|h|A|First antiperiodic eigenvalue|
|---:|---:|---:|
|0.1967156786731|84.79449546|15.07569556|

All samples exceed 35 in magnitude so the floor is inactive. This certificate establishes existence on the modified graph at a tuned h. It gives no pole theorem for the original h=.2. The calculation is independent of numerical searches over the period.

For the determinant-one four-tick propagator M, tr M−2 and tr M+2 vanish at the periodic and antiperiodic eigenvalues respectively. The periodic secular determinant is D⁴(tr M−2), as follows by eliminating successive recurrence values or matching roots and leading coefficient. Hence for 0<λ≤15, −2<tr M<2. At zero tr M=2 and the periodic eigenspace has dimension one. Thus M=I+N with N²=0 and N nonzero. No exponential instability occurs in these spatial sectors, but the system fails bounded linear stability. On a finite graph the uniform mode is present. In infinite volume that mode need not be square summable and estimates uniform in the long-wave limit still require separate care.

## Static susceptibility and finite observation time

For the artificial additive source s=1 on a spatial eigenmode, the normalized four-tick mean response has residue

\[
 \lim_{λ\downarrow0}λ\chi(λ)=
 \frac{(1+η)^2}{2(1+η^2)}=0.99999710774\ldots,\qquad
 η=(rD+15.2)/D.
\]

This follows by projecting the constant vector onto the periodic zero eigenvector (1,η,η,1). At λ=0 a periodic forced solution does not exist. For initial rest, writing b for the forced displacement over four ticks, the state after m blocks is \(m b+\tfrac12m(m-1)Nb\). The coefficient Nb is nonzero because otherwise b belongs to the range of I−M, contradicting the projection test. The unforced state can grow linearly and the switched forcing quadratically. For any fixed number of ticks the initial-value response is a polynomial in λ and has no pole as λ→0.

|Four-tick blocks|Unforced first component from (1,0), λ=0|Driven from rest, λ=0|Driven from rest, λ=10⁻⁸|
|---:|---:|---:|---:|
|16|64.78|80.36|80.36|
|64|256.13|1270.84|1270.84|
|256|1021.53|20273.86|20273.18|

The periodic mean at λ=10⁻⁸ is instead about 10⁸. It is a boundary-value response. No damping or relaxation mechanism has been supplied. The direct numerical inverse at the smallest λ loses several digits to tuning and cancellation, so the residue above uses the eigenvector. The table solves only the tangent equations with unit source, outside the domain of a finite-amplitude linear approximation once perturbations become large.

## The source and detector selection rules

Suppose a static scalar density ρ couples to an energy functional of the field which is even under u→−u. Assume time-translation covariance and differentiability at the sampled background. Its variational derivative changes sign under field reversal. Since the background returns with opposite sign after four ticks, this source is antiperiodic. Its overlap with the periodic pole vanishes by pairing ticks n and n+4. Likewise an even observable linearized on the background and evaluated on a periodic perturbation has zero full-period mean. This argument covers gradient and velocity terms with the same symmetry. For a homogeneous, slowly varying density the checkerboard further transfers a spatial mode of energy μ to C−μ for ordinary translation-compatible couplings. The temporal selection alone suffices. Here even the antiperiodic channel is separated from the entire spatial spectrum.

Two explicit controls give the size of the remaining response.

1. Add potential ρu²/2. For Lρ=μρ the linear source is −SρU. The exact identity HU=(C+.2)U gives the particular perturbation \(SρU/(.2+μ)\). It remains finite as μ→0. This argument also holds in continuous time away from crossings and through them by continuity. The code tests the nonlinear recurrence restricted to x,y checkerboard dependence, with a W cosine of physical period 20, 80 or 320 and amplitude ±10⁻⁴ to ±10⁻⁶. Both initial levels include the predicted first-order response. Over 16 ticks the symmetric derivative agrees within 10⁻¹⁰ for amplitude 10⁻⁶. This verifies a prepared particular solution, without testing attraction.
2. Perturb the discrete action by subtracting the static density times the full local energy. Use forward-time kinetic energy, onsite V and one quarter of the weighted squared difference summed over all neighbors at each site, so each undirected edge is shared equally. Variation of the kinetic term contributes ρδ_tt u. On the checkerboard the weighted bond force contributes −Sρ(C−μ)U. Including the potential and using the background equation gives \(Sρ(2δ_{tt}U+μU)\). Define \(K=-\langle U,δ_{tt}U\rangle/\langle U,U\rangle\). Projection of the antiperiodic response onto U, per unit density and relative to its norm squared, is \((2K-μ)/(.2+μ)\). The direct two-dimensional solve gives 151.37804 at μ=0 and 151.37728 at μ=10⁻⁶. A large finite response can be mistaken for a singularity.

Conversely an externally imposed term proportional to ρu in the action gives a direct additive drive. Calling ρ energy does not prevent this mathematical construction. Such a term explicitly breaks reversal of u for fixed ρ. The unmodified scalar recurrence contains no such matter interaction. A source switched on at a finite time also breaks temporal periodicity and can produce transients. The selection rule addresses the persistent static pole in linear response. It does not decide nonlinear symmetry breaking, externally phase-locked couplings, or the stability of every driven state.

In continuous time an antiperiodic phase mode at λ=C needs its own check. For a time-independent variational coupling the integrated source paired with the uniform phase derivative vanishes by differentiating the action over a full period under a common time shift. For the two controls above it also vanishes by reflection about a peak. An arbitrary dynamic source need not share this property. No conclusion about a universal attractive force follows from either susceptibility.

Run `python3 run.py` using only the standard library. The rational test certifies the tuned root and spectral inequalities. The reported response amplitudes and finite-time controls use ordinary floating point.
