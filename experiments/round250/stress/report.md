# What can a free wave supply to a theory of gravity?

[Derivation](methods.md) and [initial protocol](protocol.md). Run sh replay.sh with Python 3 and system LAPACK. The analytic result applies at fixed resolution with five counter values, the specified linear update and sampling at a fixed phase. It gives a symmetric tensor with conserved columns, a nonnegative density and the correct integrated free generator. It requires spatial filtering of unbounded range. It supplies no independent field equation for gravity.

## Checks on the construction

All 1,768 comparisons of energy agreed to relative error below 8 × 10⁻¹³. Omitting the normalization leaves the scalar recurrence and conservation intact but produced errors approaching 100%. On 440 free Fourier pairs the largest normalized divergence was below 4 × 10⁻¹⁵. Deliberately violating the wave equation gave a residual as large as .510, reduced below 10⁻¹⁵ by including the predicted forcing term. The group velocity check agreed within 1.2 × 10⁻⁹. The derivative at zero transfer was approximated with a centered increment of 2 × 10⁻⁶.

We also reconstructed all physical harmonics for 44 mixtures of three waves and sampled five sites per mixture. The largest relative integrated energy discrepancy was 2.36 × 10⁻¹². The largest normalized residual using adjacent staggered samples was below 2 × 10⁻¹⁴. Densities agreed with the sum of squares within 6.2 × 10⁻¹³ of mean energy. Before the change of density one sample gave −18.15 times mean energy. A simpler counterexample uses y=cos(θ₁n)−cos(θ₂n) at one site. The unimproved expression there at n=0 equals −(cos θ₁−cos θ₂)²/(2H²). Positivity of the corrected density follows from the identity, independently of sampling.

## Exploratory failure of a local flux bound

In flow.py choose a periodic neutral axis of L sites with ε=100/L. Use three standing waves cos(Px)cos(θn) of windings 2,5,9. Let their coefficient vector be the normalized cross product of the two rows √[f(1+z)](cos(sP)−1), s=1,5. Add sin(Px)sin(θn) at winding 4. Every square in the density at n=x=0 vanishes. Average the four surrounding staggered current readings there. At L=100 this gives −0.02063076, with mean density 0.36424. Independent reconstruction by summing changes in density agrees to within 2 × 10⁻¹² in six boxes. The additive constant is fixed by zero mean current for these distinct standing waves. Thus this centered current cannot satisfy |current| ≤ c times the point density for any finite c. It is a comparison of a point with an average over faces. It does not measure a signal front. At L=3200 the current magnitude was only 2.34 × 10⁻¹⁰ times mean density. Coefficients were recalculated at each resolution.

## Exploratory test of an added tensor interaction

In exchange.py use the smooth limit c² = 2 f(0) 25(1+K)/16. Divide each tensor by T₀₀ and by c once per spatial index. With g=diag(1,−1,−1,−1) impose the contraction

    C(A,B) = 2 Σ gᵢᵢ gⱼⱼ Aᵢⱼ Bᵢⱼ − tr(gA) tr(gB).

For normalized traveling stresses (1,u)⊗(1,u), (1,v)⊗(1,v) it equals 2(1−u·v)²−(1−u²)(1−v²). For equal velocities this is Γ⁻⁴. For a static and a light-speed probe it is 2. These are algebraic properties of a chosen coupling. Test the lattice correction by launching at the momentum predicted from the limiting mass and target speed, without fitting the measured velocity. The diagnostic Γ⁸ C(A,A)² uses Γ of the target. It tests a coefficient only. Deriving a moving bound-state equation for the tensor theory would be a separate result.

Across ten charged bands, three orientations and speeds .4c, .8c and .9c the largest absolute deviation of that diagnostic from one drops from 478 at ε=1 to .00618 at 1/64 and .000386 at 1/256. The static and gapless contraction differs from 2 by at most .00000554 at 1/256. For a separate elastic pair with opposite transverse momenta ±0.1 we divided T by the nonzero wave operator symbol |K_space|²−K₀²/c². The resulting trace-reversed field satisfies the divergence constraint to normalized error below 3 × 10⁻¹⁶. This finite-transfer check repeats for each axis label with the same axial configuration. It is a consistency check at zero frequency, far from the radiation pole. A positive mean source is incompatible with the static zero mode on a flat torus. We have neither solved the full periodic source problem nor added feedback.

The nonlinear obstruction in R247 concerns a different question. A free conservation identity cannot be extended automatically to the two tested nonlinear laws.
