# Five counter translations do not imply a continuously conserved charge

## Two forms of arithmetic enter the dynamics

Each spatial position carries five real values uₖ. Translation k↦k+1 is an exact symmetry of the recurrence, including its twisted spatial links. Write θₖ=2πk/5, m for their mean and

    Zⱼ = (2/5) Σₖ uₖ exp(−ijθₖ),    j=1,2.
    u(θ) = m + Re[Z₁ exp(iθ) + Z₂ exp(2iθ)].

This polynomial interpolates all five samples. The unit translation adds 2π/5 and 4π/5 to the two mode phases. With spatial inner products taken over the periodic volume, the natural candidate for an action associated with fractional counter translations is

    Q = J₁ + 2J₂,   Jⱼ = Im⟨Zⱼ,ₙ,Zⱼ,ₙ₋₁⟩ / h.

Integer weights 1 and 2 come from differentiating a putative rotation through phases α and 2α. The difference between addition modulo five and addition of real angles matters for conservation.

## The phase symmetry can be classified exactly

Consider independent rotations Z₁↦exp(iφ₁)Z₁, Z₂↦exp(iφ₂)Z₂ leaving the mean fixed. These are orthogonal on the real counter vector and commute with the spatial links. A rotation is a universal symmetry of the onsite force if and only if it preserves the sum of its site potentials. The implication in either direction follows by differentiating, or integrating, the orthogonal equivariance relation for the gradient. An integration constant vanishes at the zero vector.

At a positive mean m above the logarithm floor the third derivative of the local potential is −.2/m, which is nonzero. In the cubic expansion about that mean the terms Z₁² conjugate(Z₂) and Z₁ Z₂² and their complex conjugates survive summation over k. The first has counter exponent 1+1−2=0. The second has exponent 1+2+2=5, so the five samples cannot distinguish its phase factor from 1. Their coefficients are nonzero and their phases can vary independently. A universal phase symmetry must satisfy

    2φ₁−φ₂ = 0 mod 2π,
    φ₁+2φ₂ = 0 mod 2π.

The integer matrix of these two relations has determinant 5. The solutions are exactly φ₁=2πr/5, φ₂=4πr/5 modulo 2π with r=0,1,2,3,4. Each is a counter translation, hence sufficient. For an infinitesimal rotation with rates (a,b), the same equations are 2a−b=0 and a+2b=0 over the reals. Only the zero generator survives. Consequently no nonzero fixed combination aJ₁+bJ₂ is conserved for all states. This conclusion classifies the diagonal phase rotations described above. It does not classify all possible symmetries of the field.

## Exact one-tick identity

For the force F=−V′ use the differentiable potential

    V(x) = .5 x²[1−.1 log(max(x²,f))] + .05 max(0,x²−f),   f=10⁻¹⁰⁰.

An additive constant outside the floor has no dynamical effect. Define the sampled potential W(α)=Σₖ V(u(θₖ+α)) at a site. The derivative at zero is

    W′(0) = −(5/2) Σⱼ j Im[conj(Zⱼ) Fⱼ],

where Fⱼ is the jth Fourier coefficient of the five actual force values with the same normalization as Zⱼ. Multiplying the two projected recurrences by their complex conjugate fields and taking the imaginary parts cancels the Hermitian spatial term after summation. Therefore

    Qₙ₊₁ − Qₙ = (2h/5) Σₓ W′ₓ(0) ΔV.

Here ΔV is the spatial cell volume .008. The angular average over five samples retains Fourier orders divisible by five in V(u(θ)). The zero order contributes no derivative. The remaining orders ±5, ±10, … are precisely the terms that can change Q through the onsite force. Continuous angular averaging of the interpolated profile would instead remove them, changing the microscopic rule.

## Numerical checks and application

The [independent test](protocol.md) evaluates a full 10×10×20 periodic update with all twisted links and five counter values. The three calculations of the Q increment, direct update, projected nonlinear torque and analytic angular derivative, agree to 4.1 × 10⁻¹⁴ of the summed absolute local torque. Centered finite differences of the potential agree to 2.2 × 10⁻¹⁰ on the same scale. The linear control changes by less than 3.3 × 10⁻¹⁵. All five discrete translations commute exactly with this numerical update.

For two smooth positive interpolated profiles, five-angle sampling leaves weighted torques .00788 and .05732 relative to the chosen absolute force scale. With 80 angles both values fall below 4 × 10⁻¹⁷. The independent sum of multiples of the sampling frequency in the angular potential agrees to within 1.8 × 10⁻¹² in those examples. When a profile crosses zero the 80-angle value is still .000176 and the truncated Fourier sum has maximum discrepancy .0000556. This slower convergence matters near the logarithmic force's sharp variation. The changing number of sample angles tests a projection procedure, not a physical lattice enlargement.

In the unchanged periodic [round 103](../../round103/periodic/report.md), weak Q stays within 1.1 × 10⁻¹⁴ of launch at the 17 sampled times. The amplitude-70 result ends at .83221. Its matrix of normalized whole-volume action changes has singular values .5581 and .01695. Even along these sampled states, no nonzero fixed linear combination of the two actions remains exactly constant. Inside the moving cylinder the final-quarter weighted nonlinear change is −.12699 and signed outward transport is .03952. These statistics do not imply physical energy loss.

A separate [general obstruction](obstruction.md) shows why searching for a finite-degree polynomial or rational conserved scalar of the full two-slice state cannot succeed universally in this model. It places no such restriction on a genuinely nonrational invariant. The arithmetic calculation here explains specifically how the finite counter changes a conservation law. Neither result derives the choice of five from first principles.

Run sh replay.sh for the phase and polynomial checks. The analysis requires Python 3 and the archived summary in round 103.
