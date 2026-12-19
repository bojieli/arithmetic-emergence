# Why adding more ordinary scalar fields cannot fix both clocks and light

A common binding clock and a finite response to light are incompatible in a restricted class of long-range exchanges. The restriction is positive, reciprocal scalar channels with the same massless wave denominator and continuous on-shell couplings. It covers mixtures of the full and rest-only interactions in the weak, dilute envelope limit. It does not apply to arbitrary nonlinear mechanisms, distinct characteristic cones, constrained tensor fields, separate discontinuous rules for different species or finite-range interactions.

## An inequality with no fit parameters

Work in units c=1. Write the energy-normalized interaction between two weak packets with velocities u,v as K(u,v), after factoring out their energies and the common propagator. Set K(0,0)=1. A collection of ordinary positive scalar energies with reciprocal linear couplings gives

    K(u,v) = Σ fᵢ(u) fᵢ(v),       |K(0,v)|² ≤ K(v,v).

The inequality is Cauchy–Schwarz. It applies to a positive quadratic form after diagonalization and any number of real channels. For identical velocities Γ=1/√(1−v²), the absolute vertex per conserved action gains Γ times its energy-normalized value. The moving field contraction contributes the other factor of Γ in the [traveling-envelope reduction](../../round128/composite/report.md). The effective squared attraction in the rescaled energy is j²=Γ⁴K(v,v). In the dilute limit the ratio of binding shift to the universal time-dilation target is j⁴. Exact agreement requires K(v,v)=(1−v²)² for attraction. Hence

    |K(0,v)| ≤ 1−v².

The coupling to a continuous massless limit must vanish. This uses the dilute limit at each fixed v before v approaches one. A detector measuring only one velocity cannot test this theorem. At .68c, imposing the weak static response 1+v² of linear gravity would force a relative factor at least 54.76 (rounded) in the binding test in this scalar class. The inference concerns the small binding deficit. It does not multiply the entire clock rate.

## What changes when momentum and stress contribute?

Consider a point packet of four-momentum P=E(1,u), and another Q=F(1,v). Its stress per unit action has components proportional to PᵃPᵇ/E. For exchange bilinear in those stresses, write the numerator after multiplying back both particle normalizations as E²F²K. Assume rotation invariance, symmetry between packets, parity and no additional derivatives in the numerator. The five possible reduced terms are

    1,   |u|²+|v|²,   u·v,   |u|²|v|²,   (u·v)².

Exact rational boost equations have rank three. Rest calibration leaves one real parameter a. The whole solution space is verified directly by the two Lorentz contractions (P·Q)² and P²Q²,

    Kₐ = a(1−u·v)² + (1−a)(1−|u|²)(1−|v|²).

Every a gives the right equal-velocity binding factor in this approximation. The static source response is Kₐ(0,v)=1+(a−1)|v|². A mass-only scalar is a=0. With a=1 the static response equals that of the original full-edge rule, yet the pair interactions differ. The original rule has K=1 for every velocity pair.

We imposed a second calibration from linearized general relativity. The [light-deflection calculation in Hinterbichler, equations 3.20–3.24 and following discussion](https://arxiv.org/pdf/1105.3735#page=29) gives 4GM/b for a weak static mass with impact b. Fixing the slow rest attraction to GM and using the same coordinates gives a=2. The coefficients are (1,1,−4,−1,2). This input is external to the graph. The [separate gauge analysis](../constraint/report.md) studies when the same trace subtraction follows from extra field constraints.

On 2,178 held-out rational oblique boosts including null momenta the fitted numerator is invariant exactly. The calibrated kernel gives 0, 2 and 8 for parallel, perpendicular and opposite null directions. A ten-probe matrix has six positive and four negative pivots by exact symmetric elimination. It has rank ten. This is an exchange form on sources, not ten propagating polarizations. Realizing it by assigning one independent scalar wave to each direction of that form would give negative energies. Constraint equations and source conservation matter.

## Integrating the rays

In rays.py we integrated Hamilton's equations with H=E−(μ/r)E Kₐ(0,v), E²=m²+|p|², v=p/E and unit impact. μ is the source strength. We used both signs to isolate the odd angle. The linear infinite-path answer per unit μ is 2(1/v²+a−1). A finite path from x=−L to L multiplies it by L/√(1+L²). At L=10⁴, 2,048 intervals and μ=10⁻⁵ the error against that finite-path prediction was below 1.4×10⁻⁷ across four speeds and four couplings. The null answers were 0,2,3,4 at a=0,1,1.5,2. Reproducing the static calibration checks the integration, without independently establishing gravity.

A separate check in lens.py uses a source moving in the plane perpendicular to the impact vector. Put n along the incoming ray. The contracted Green function gives a factor Γ² from normalization and separation squared 1+t² Γ²(1−u·n)². Integrating its transverse derivative at first order and dividing by static bending predicts Γ(1−u·n) for nonzero covariant light response. The energy-only rule instead predicts Γ/(1−u·n). At .8c parallel motion these are 1/3 and 8.3333. At perpendicular motion they coincide. Opposite motion gives 3 and .92593. Ratios compare each law with its own static calibration. All 20 geometries agree with the covariant limit within 2×10⁻⁹ fractionally at L=10⁵. The first quadrature omitted the sinh time transformation while using its Jacobian and failed the finite-window identity. We corrected that variable before recording the results.

This comparison assumes straight unperturbed rays, uniform source motion and a common light cone on infinite space. It is a benchmark for any candidate microscopic theory. No tensor evolution or metric has been derived from arithmetic here.

## Reproduction

Run sh replay.sh. Python standard library only. The initial and moving-source protocols are separately hashed. The three scripts produce exact algebra checks, static trajectories and moving-source integrals.
