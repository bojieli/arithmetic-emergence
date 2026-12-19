# R484 — Which symmetries force a common clock cone?

**The original interaction can protect a single common cone.** Require independent sign changes of the real X components and transitive graph translations to be symmetries of the *whole action*. For constant quadratic kinetic terms these conditions force every component to see the same derivative coefficients. Classical scale invariance plus regularity can replace the constant-coefficient assumption in the two-derivative class. The revised potential instead allows exactly three independent internal quadratic forms, even after imposing **every** orthogonal linear symmetry of that potential. Thus the change which makes an exactly rotating matter clock possible also weakens this route to universal clocks.

This is a selection theorem. It does not demonstrate dynamical attraction toward the symmetric law. A separate Bloch experiment shows when unequal local speeds do and do not average to a common one.

## Constant kinetic terms in the smooth theory

Consider one real scalar X per cell vertex. Use first derivatives only and a positive time kinetic matrix A. Up to boundary terms the time-reversal-even principal Lagrangian is

    2Lkin = (∂t X)ᵀ A (∂t X) − Σ (∂a X)ᵀ Bᵃᵇ (∂b X).

Take real symmetric internal matrices with constant coefficients, B symmetric in the spatial indices. Assume translations act on the internal graph at a common macroscopic point, as in R404's smooth envelopes. Their physical microscopic versions can also shift sample positions. At leading order no shift survives. For any such matrix K, invariance under flipping Xᵢ alone implies Kᵢⱼ=0 if j differs from i. The left translations act transitively on all 625 vertices, forcing all diagonal values equal. This argument does not rely on the detailed Heisenberg multiplication. The independent signs are signs of X=1+Q, not Q. These transformations move the chosen uniform vacuum. The theorem applies to the action before selecting that vacuum.

| Internal subgroup | Symmetric matrices | Also impose independent signs |
|---|---:|---:|
| Left translations | 313 | 1 |
| Vertex stabilizer of size 16 | 13,075 | 60 |
| Both | 54 | 1 |

The counts are dimensions per independent spacetime coefficient when the internal action is independent of spatial rotations. symmetry.py checks the permutation generators against the actual 625 Hessian and enumerates invariant unordered pairs, or vertices with signs imposed. If the point group acts simultaneously on spatial indices, the diagonal and transitivity argument still works first. The signed flips and interchange of x,y spatial axes then allow B=diag(b,b,d) in physical (x,y,w) space. The untwisted w axis belongs to a distinct orbit. A cubic spatial group acting on all three axes independently of the internal labels would force b=d. With only the graph point group, a common positive ellipsoid survives. A single spatial coordinate rescaling makes it spherical for all species. Its anisotropy relative to microscopic graph steps can still be observable.

With A=aI and Bᵃᵇ=bᵃᵇI the principal cone is common. The continuum scalar potential then respects Lorentz transformations in the corresponding coordinates. Inertial comoving clock histories follow proper-time dilation. Neither existence of a good clock nor absence of acceleration-induced excitation follows. Unit speed is a convention. This analysis assumes common spacetime, second-order dynamics, time reversal, a single internal orbit and no extra fields.

### Beyond constants

At d=3 the canonical scaling X(x,t)→λX(λx,λt) makes each quadratic derivative product scale as λ⁴. For a pointwise scale-invariant kinetic density with K(X) and no other dimensional arguments, K(λX)=K(X). Continuity through X=0 implies K(X)=K(0). Thus scale invariance and regularity at the origin recover the constant class without assuming quadratic kinetic coefficients independent of amplitude. We assume a representative Lagrangian with these scaling properties and exclude higher derivatives, singular dependence on gradients and additional compensator fields. No quantum protection has been shown.

If the scaling condition is dropped, set A=I and use isotropic spatial stiffness

    B(X)=I+diag(X) M₀ diag(X).

The coefficient of the new term uses a fixed inverse field scale squared, set to one. It is positive and covariant under all the graph symmetries and independent signs. To see that no extra orthogonal symmetry of orig forbids this example, observe that on the unit sphere the quartic attains its maximum exactly at the coordinate axes. The common positive diagonal and nonpositive off-diagonal entries imply X²·M₀ X² ≤ (6/8)Σ Xᵢ⁴ ≤ 6/8, with equality only on those axes. Orthogonal symmetries must therefore be signed graph permutations. Alternatively divide the added term in B by mean X². This preserves scaling away from zero but loses continuity through zero. Both cases have B(1)=I+M₀. No symmetry of the potential alone guarantees universal propagation in this larger class.

## Why rev is different — complete count for orthogonal symmetries

Write a vertex as a base triple (x,y,w) and a counter z. Let P₀,P₁,P₂ project onto the real central Fourier classes 0,±1,±2 respectively. R406 defines F=I−2P₁ and averages V(X) with V(FX). A sign change of an entire five-site block commutes with F, while a single-site sign change generally fails. The block signs force any invariant symmetric kinetic matrix to be block diagonal. Central translations make each block symmetric circulant. Base translations equate these blocks, leaving at most three coefficients. The point symmetries and imposed U(1) preserve each class.

Could an unknown symmetry force these coefficients equal? Let Tᵢⱼₖₗ denote the fourth derivative of V, suppressing the common cell average. It is the sum over the three pairings of δᵢⱼ δₖₗ Mᵢₖ. Form

    Rᵢⱼ = Σₐᵦ𝑐 Tᵢₐᵦ𝑐 Tⱼₐᵦ𝑐.

Every orthogonal linear symmetry preserves this contraction. For orig it is C I, with C=9(6/8)²+3·6(1/8)²=171/32. For rev it is computed with T'=(T+F^⊗4 T)/2. The three-leg mixed contraction T·(F^⊗3 T) is C times the **entrywise cube** of F. Indeed, each nonzero tensor entry has either all four sites the same or two identical pairs separated by a graph edge. Every edge changes base. F preserves base, forcing matching paired-leg positions between the two tensors. For corresponding neighbors the same shift of z occurs at both ends, so each of the three factors is Fᵢⱼ. The diagonal term contributes the same factor. This step uses the full graph, not the 25 reduction.

In Fourier space let f(±1)=−1 and f=1 otherwise. The eigenvalue in class k is

    Rₖ = C [25 + f(k) Σᵢⱼ f(i)f(j)f(k−i−j)] / 50.

The signed sums are 13,11,5. The resulting eigenvalues are **3249/800, 1539/400, 513/160**, of multiplicities 125,250,250. Direct sparse contraction agrees within 5×10⁻¹⁶. A dense 25-component control checks the contraction code to 2.5×10⁻¹⁵, with different eigenvalues as expected. Each Pₖ is therefore a polynomial in the invariant R. No orthogonal symmetry can mix the three classes. The exact dimension is three.

Thus rev admits A=Σ aₖ Pₖ and B=Σ bₖ Pₖ for each independently invariant spatial coefficient. Equality of bₖ/aₖ is extra. This does not imply that the implemented rev kinetic terms actually differ.

## Dispersion and clock tests

Use units where A=I. At the uniform vacuum, mass squares are the eigenvalues μ of M₀. For a degenerate rest eigenspace U, first slopes dω²/d|k|² are the eigenvalues of Uᵀ B U. Front speeds are square roots of eigenvalues of B. They are distinct concepts and neither equals the group velocity of a generic massive packet.

* Canonical orig or rev yields unit slopes and front speeds. With graph and sign symmetries broken separately, both kinds of deviations appear.
* Keeping independent signs and point symmetry but dropping translations, choose Bᵢᵢ=1+.3 cos(2πwᵢ/5). Front speeds span .870227–1.140175 and slopes span .85–1.15. The two lightest massive eigenspaces still have unit slopes. Low probes can miss a real splitting.
* Preserving translations and point symmetries but dropping single-site signs in the **constant** class, choose B=I+M₀. Slopes run from 1 to 2.35676. The two regularity counterexamples above reproduce this stiffness after vacuum selection. Their two lightest massive phase rates at matched v=.5 are .882385 and .887032, a relative difference .527%.
* The **rev** stiffness B=P₀+.81P₁+1.21P₂ has all its internal symmetries. At the identical squared gap μ=(5−√5)/16 there are six P₀ and ten P₂ modes. Their normalized phase rates at v=.5 are **.866025 and .890724**, a 2.85% relative difference despite equal rest frequency.

These ideal phase clocks use ω²=μ+c²k², v=dω/dk, and rate (ω−kv)/√μ=√(1−v²/c²). The numbers are predictions for weak plane-wave phases followed at the packet velocity. They are not measurements of accelerated composite bodies.

## Can unequal microscopic speeds converge anyway?

medium.py adds an auxiliary fast periodic spatial coordinate to each of the 25 y,w-independent modes of the canonical operator. The four-site inertia pattern is (.5,1,1.1,1.4) and stiffness is (.5,1,1.5,3). Their arithmetic and harmonic means respectively equal one, deliberately choosing the effective speed unit. Different species see shifted patterns, so at the same site they can have different local rates. A common four-site cell with link lengths h is repeated. This is a controlled auxiliary medium, not R404's fifth-step gradient. Propagation is along the normal to the layers. In other directions arithmetic stiffness averaging can give a different common speed.

The small-period prediction follows by keeping leading flux constant along each component's series of microscopic links. The spring elongations add in proportion to inverse stiffness, giving the harmonic mean. The slowly varying displacement has common leading value across the four sites within each component, giving arithmetic inertia and unaltered M₀. The 100-dimensional Bloch problem is solved before averaging. Compare its 25 lowest eigenvalues at fixed physical k to the generalized eigenvalues of (M₀+k² diag B_harm, diag A_mean). All h values halve from .25 to .0078125.

| Pattern | Local speed range | Max relative error vs effective ω², k=.8, finest h | Max absolute difference vs canonical ω² |
|---|---|---:|---:|
| Common | 1–1.464 | 1.14×10⁻⁵ | 1.02×10⁻⁵ |
| Species-shifted | 1–1.464 | 8.94×10⁻⁶ | 1.34×10⁻⁵ |
| Shifted with fixed x-residue bias | .870–1.669 | 9.38×10⁻⁶ | .095208 |
| Bias alone | .870–1.140 | 2.99×10⁻⁶ | .095216 |

The bias multiplies each component's stiffness by 1+.3 cos(2πxᵢ/5), with xᵢ its internal coordinate. Final convergence orders at k=.8 are 2.000 to three decimals. Tests at k=0 and .25 agree with the corresponding effective prediction. The uniform relative tolerance excludes the zero eigenvalue. Refinement does not mix persistent species labels. In particular a fixed bias on a residue carried unchanged by fifth steps need not average away. Common effective statistics provide one mechanism for a universal cone. They have not been derived from these dynamics.

## Replay and next test

Run symmetry.py, revised.py, contract.py and medium.py in this folder with NumPy and SciPy. The interpreter used was ../../round408/clocks/.venv/bin/python with OPENBLAS_NUM_THREADS=1. Text outputs have the corresponding names. CPU only.

The project can now distinguish two conditional claims. Orig supports a symmetry argument for common time under a regular scale-invariant two-derivative ansatz. Rev supports stronger stationary matter, but its own internal symmetry permits speed splitting. A direct extension would evolve rev bound profiles under independent Pₖ kinetic deformations and ask which composite clock comparisons remain blind because they occupy only a subset of sectors.
