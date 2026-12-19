# Exact energy and a failing candidate for relativistic momentum

## Scope

R372 in the sector independent of y, periodic in x with period 5, on an effectively infinite axial lattice. The energy is conserved in continuous time. If an ordinary symmetric conserved stress tensor represents this energy, the integral of energy flux must also be a conserved momentum (wave speed one). Assume its quadratic part assigns an isolated free mode of unit action the energy times the group velocity. This follows by following a narrow free packet, or by differentiating the dispersion. We test this specific quadratic part with arbitrary regular translation-invariant cubic and higher corrections, zero linear part, continuous time, and a divergence normalized to physical length. Staggered or modified symmetry conventions, singular charges and a restriction to selected modes need separate analysis.

## Resonance condition

Let x=hk, D(x)=M(x)+G(x) as in kernel.py. The five-component transverse cell has eigenvalues λ in each counter sector. A mode with frequency E has E²=λ+D(x), so the candidate charge per unit action is

    J(k)=E dE/dk=h D′(hk)/2.

For the quadratic Hamiltonian H₂ and cubic interaction H₃=〈Q²,M Q〉/2 (M here includes the cell part), conservation of I₂+I₃+… requires {I₂,H₃}+{I₃,H₂}=0. A cubic mode product with frequency difference zero has zero coefficient in the second bracket for any regular I₃. The first bracket multiplies that product's coupling by the signed sum of J. A nonzero mismatch on one coupled resonance therefore excludes the proposed analytic conservation law. Equivalently the change in any cubic correction on a closed free orbit is zero. This argument uses continuous wave numbers for a local law valid uniformly in box size. A particular finite box may miss the resonance.

## Controls and replay

scan.py found no sign changes for equal neutral inputs at the sampled spacings. This is a negative search, not a proof. charged.py uses counter addition 1+1=2 modulo five. Two equal ground inputs couple to the top output band. For h=1, x≈0.39987446, E≈0.525125, ΔJ≈−0.720879. The nearby odd output eigenvector has zero overlap with the even squared input. The roots are numerical. A second argument below establishes a branch analytically for sufficiently small h.

replay.py evaluates the full nonlinear force on phase samples of θ=kw+2πz/5, retaining all five cell components. Axial shifts translate θ by hk per site. Products use collocation, so the nonlinear finite-amplitude replay is an approximation. The leading cubic average already fits the smaller grid. Normalize the real profiles A,B to RMS one. For input a A cos θ and output a B cos(2θ+φ) with traveling initial velocities, the resonant cubic energy is a³ C cos φ/8, C=(2M₁+M₂)〈A²B〉, Mᵢ the full primitive eigenvalues. Under the quadratic current flow the relative phase shifts by ΔJ. With the sign convention of replay.py, the period-averaged current derivative divided by a³ sin φ tends to −C ΔJ/8. Eigenvector signs fix the phase convention.

We averaged four signed launches per estimate, reversing the full field and using φ=±π/2. This isolates a cubic coefficient. Raw single-launch changes also contain higher orders that can be comparable at these amplitudes. At 49 phase samples, 2048 steps per period and a=0.0005 the observed coefficients at h=1,1/4,1/16 were −0.000400207, −0.000220831, −0.000099381 versus predicted −0.000400274, −0.000220852, −0.000099374. All differ by less than 0.02%. The odd controls were below 2×10⁻¹² after averaging. replay.txt columns are h, zero-based output band, phase resolution, steps, prediction, means at a=.002,.001,.0005 and maximum signed-pair spread. This is a one-period test of a resonant coefficient, not a long-time drift rate.

## A second family with bounded physical momenta

The equal-input roots move to higher physical momenta as h shrinks. Instead fix the output momentum P and let p+q=P with unequal incoming momenta. At h=0 let m²=λ₁,ground≈0.129194 and L²=λ₂,top≈0.791594. Since L>2m, the two solutions are

    p,q = P/2 ± sqrt(P²+L²) sqrt(1−4m²/L²)/2.

The two input velocities differ, so the implicit function theorem continues these roots for sufficiently small h. The overlap is nonzero as checked by cell diagonalization. Expanding the exact axial stencil gives

    D(hk)=k²−(125/18) h⁴k⁶+O(h⁶)
    J(P)−J(p)−J(q)=−(125/6)h⁴(P⁵−p⁵−q⁵)+O(h⁶).

For P=0.4 the limiting p and q are about 0.487387 and −0.087387. The leading coefficient is nonzero. fixed.py solves the exact frequency condition at P=.1,.4,1 and eight spacings down to 1/512. At P=.4 the mismatch decreases from 0.00133069 at h=1/4 to 5.23×10⁻¹² at 1/512. The last digits are cancellation-sensitive. This part uses dispersion and cell overlaps, not a direct evolution. The results support an emergent current balance for these smooth conversions, without proving universal relativistic dynamics or gravity.

## Exact interval check of the key cell overlap

certificate.py uses rational interval arithmetic with a bracket for √5 from integer square root. In the even subspace the profile is (1,u,v,v,u). With A=(5∓√5)/2 for the two sectors, the eigenvalue equations give u=1−4λ, v=(2+A−8λ)u−1 and (6−A−8λ)v−u=0. Each cubic has three disjoint sign-changing brackets, exhausting its roots. For the lowest even input and highest even output the raw overlap 1+2u₁²u₂+2v₁²v₂ lies strictly between 0.00818 and 0.00824 before normalization. Thus no symmetry cancellation can invalidate the small-h branch. For P=0.4 the certified mass intervals give p>0.48 and q<−0.08 in the limit, so P⁵−p⁵−q⁵=5pqP(p²+pq+q²) is strictly negative. The obstruction for all sufficiently small positive spacings follows without assuming the numerical roots are exact.
