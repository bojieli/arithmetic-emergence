# R491 — A common clock metric beyond uniform backgrounds

**Conditional theorem.** Keep the original independent sign symmetries, graph translations, regular classical scaling and the local first-derivative action. The principal cone remains constant even on an inhomogeneous branch. If we give up scaling and Lorentz invariance while retaining the internal symmetries, a positive kinetic deformation gives both redshift and achromatic bending. Within the isotropic unit-inertia amplitude ansatz there is exactly one bending power giving a minimally coupled Klein–Gordon equation for every weak mode throughout static source-free exteriors. It fails a time-dependent test. This is an extension of orig and does not describe the default rev code.

## 1. How far the R484 symmetry argument goes

Assume a translation-invariant density L(X,Y), Y=∂X, smooth through (0,0), no additional fields or spacetime tensors varying over the sample, and pointwise classical scaling in three space dimensions,

    L(λX, λ²Y) = λ⁴ L(X,Y).

Taylor expansion at zero through fourth order and λ→0 shows that only weighted-degree four terms survive. These are X⁴, X²Y and Y². The middle term is odd under the common field sign reversal. Independent component sign flips then require diagonal internal derivative coefficients, and transitive graph translations equate them. Thus even allowing nonlinear functions of first derivatives under these smoothness assumptions leaves a constant principal cone. With the canonical coefficients the linearized operator about arbitrary smooth solutions has a background-dependent lower-order potential Hessian. Derivatives of the background cannot change that characteristic cone. On X=ρ1, the potential Hessian is ρ²M₀. Canonical orig gives a varying rest gap, a conformal null cone and no geometric-optics bending. More generally one common anisotropic flat cone can be reduced by a constant coordinate transformation. This statement does not cover higher derivatives, singularities at zero, quantum scaling violations or scale invariance only up to boundary terms.

## 2. A controlled change to the gradient law

Use the full orig potential and a field-dependent positive spatial factor f:

    2L = ⟨X_t²⟩ − f(ρ)² ⟨|∇X|²⟩ − 2V_orig(X),    ρ²=⟨X²⟩.

Near the normalized vacuum take f=ρᵖ. The candidate p=2 preserves every signed graph symmetry and all components share the same cone even on arbitrary field histories. The deformation supplies an inverse amplitude scale and a preferred frame. In dimensional variables use f=(ρ/ρ₀)². To obtain strictly positive stiffness through the origin one may take f=ρ²+exp[−1/(1−4ρ²)] below ρ=1/2 and f=ρ² above. This smooth continuation in ρ² leaves the tested region unchanged. Energy is the sum of positive terms. Scaling is broken even without the continuation.

On the radial vacuum branch X=ρ1 the potential and first derivative vanish. Write F'=f. The field equation is

    ρ_tt = f ΔF(ρ).

Thus F is harmonic in a static exterior. A spherical solution with asymptotic ρ=1 and tail −A/r has ρ^(p+1)=1−(p+1)A/r. This is an exterior solution with a specified monopole. No self-consistent source or force normalization was inferred. We work away from the center.

For each perturbation χ along an eigenvector of M₀ with eigenvalue μ, expansion of the action about this branch gives

    χ_tt − div(f² ∇χ) + (μρ² + W)χ = 0,
    W_transverse = (ff'/ρ)|∇ρ|²,
    W_radial = −f Δf − f' ΔF.

Radial means parallel to the uniform internal direction. Transverse denotes the other 624 directions, not spatial polarization. The radial eigenvalue is zero. The principal speed is f; the frozen local rest frequency is ρ√μ. Thus both the cone and the weak massive clocks require the eikonal metric

    ds² = −ρ²dt² + (ρ/f)² dx².

It follows that pointlike rest clocks at two positions have frequency ratio ρ₁/ρ₂, independently of μ. Finite cavities also respond to size and tidal gradients. This result assumes weak probes and locally uniform calibration.

## 3. Uniqueness, first derivatives and failure beyond the static branch

In a static exterior Δρ=−(f'/f)|∇ρ|². Equality of W for the two sectors for all such backgrounds requires

    f'² − f f'' = f f'/ρ,

which integrates to f=Cρᵖ on any positive interval. Use f(1)=1. All modes then have W=pρ^(2p−2)|∇ρ|². To compare to a minimally coupled metric field set y=wχ with w=f^(3/2)/ρ. In the metric action the time and space derivative coefficients of y are ρ²/f³ and ρ²/f. Substitution of y matches the time, gradient, first derivative transport and mass terms of χ for every f, including time-dependent backgrounds. Remaining differences are quadratic in derivatives of ρ or linear in second derivatives. Thus the eikonal and first-gradient match alone does not select p.

In a static harmonic exterior the extra metric potential is −w div[(ρ²/f)∇w]. For q=3p/2−1, w=ρ^q, the actual minus metric potential is

    p(1−q/2) ρ^(2p−2) |∇ρ|².

It vanishes exactly for p=0 and p=2. The first is canonical. For the second, y=ρ²χ and the equation is exactly

    ρ⁻⁴ y_tt − Δy + μρ⁻² y = 0

on static source-free exteriors. The common metric has lapse ρ and spatial scale 1/ρ. Equalizing characteristic speeds by itself does not imply this stronger identity. The uniqueness claim assumes the amplitude ansatz above, matching all masses with no new curvature coupling, and first derivative field normalization with asymptotic value one. It does not classify all graph-invariant actions.

For a rolling homogeneous solution ρ=1+.2t, a constant radial χ is an exact linearized solution. At p=2 its metric residual ∂t(ρ⁻⁴∂t(ρ²χ)) at t=0 is −.24χ. transport.py gives −.2400075 at h=.0125. For general dynamic radial solutions W_radial−W_transverse=−2(f'/f)ρ_tt for these powers. A common metric alone cannot supply this split. The failure enters at second derivative order. Even in the static exterior a conformal scalar field in a fixed foliation cannot supply a freely propagating spin-two field. The preferred-frame exchange problem of R474 requires separate tests.

## 4. Operator and cavity tests

test.py differentiates the original nonlinear acceleration with a centered, extrapolated perturbation difference in the 25-component invariant block. It evaluates the static harmonic polynomial background in three spatial dimensions at three positions, then tests the predicted metric equation on an independent smooth profile. Radial and three distinct massive modes at h=.2,.1,.05,.025 show second-order errors. The radial residual drops from 2.20×10⁻⁴ to 3.43×10⁻⁶. For the lowest massive mode it drops from 1.52×10⁻⁴ to 2.37×10⁻⁶. At h=.0125 all four errors are below 8.6×10⁻⁷. The smallest h shows roundoff sensitivity. A p=1 background tested against the p=2 equation retains .07813 error. transport.py checks p=1 against its *own* metric and finds residual .749993 per squared gradient against .75, showing a genuine lower-order difference.

clock.py tests finite clocks on a separate spherical Dirichlet shell at radii 100..125 with A=9. One solve uses the χ radial flux and W. A second uses the minimally coupled metric generalized eigenproblem in y. No fitted coefficients. For p=2, h=.03125 and three overtones per species including the fundamental:

| μ | Fundamental frequency | Largest relative metric error | Error using f=ρ in the metric |
|---:|---:|---:|---:|
| 0 | .10459908 | 9.30×10⁻⁹ | .0879 |
| .129194 | .34415700 | 4.45×10⁻⁹ | .0451 |
| .172746 | .39328384 | 3.79×10⁻⁹ | .0387 |
| .862764 | .85316491 | 1.13×10⁻⁹ | .0120 |

At h=.125 and .0625 the largest of the twelve metric errors was 1.49×10⁻⁷ and 3.72×10⁻⁸. These are physical boundary conditions imposed on a weak wave. They do not demonstrate self-assembly or the inertia of bound clocks.

## 5. Held-out wave deflection

For speed v at infinity, the local wave number divided by the asymptotic wave number is

    n(r)=√[1+(v⁻²−1)(1−ρ²)] / f.

Weak attraction therefore gives α=(2A/b)(p−1+v⁻²) at impact parameter b. In particular p=2 yields light deflection 4A/b. This is a conditional consequence of the new law. At finite strength lens.py integrates the independent ray quadrature and compares wave phase shifts by Numerov on r f χ. Use ℓ±1 partial waves, subtract the free phase at the same matching radius and take the centered phase-shift derivative. The high centrifugal barrier isolates the exterior. Inner boundaries .30b and .42b are compared with half-step refinement. The momentum of each massive probe is given in units adjusted to that mass; fixed v and varying ℓ at fixed b formally scan the dimensionless mass–size product, rather than independent frequencies of one fixed massive species.

At A/b=.002, ℓ=120, outer radius 80b, normalized by 2A/b:

| p | asymptotic speed | ray | wave |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 0 | .6 | 1.77497 | 1.77513 |
| 2 | 1 | 2.02228 | 2.02247 |
| 2 | .6 | 3.82572 | 3.82609 |

The two nonzero p=2 predictions agree to about 0.01%. The first finite-strength correction is real. At A/b=.00001 the ray ratios approach 2.00011 and 3.77801. For light the ℓ=30,60,120 wave results at fixed b are 2.02300,2.02258,2.02247. Matching at approximately 40b instead changes the finest result by .00046. The canonical massless control uses identical wave operators, so its exact zero is a code check. This is a high-frequency achromatic limit, with finite-frequency corrections allowed.

## Replay

From this directory run test.py, transport.py, clock.py and lens.py with ../../round408/clocks/.venv/bin/python and NumPy/SciPy. Text files of the same names hold the measurements. No background jobs. The result is a common test-wave metric in an extended static orig model, without evidence for tensor gravity, universal nonlinear clocks or a dynamical spacetime.
