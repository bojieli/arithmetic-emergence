# A conditional conflict between scalar binding, clock rates and bending

The R369 timing discrepancy suggests an independent question. Suppose a weak self-bound wave were exactly stationary in coordinates translating at speed u. Would the leading effective dynamics even predict a relativistic clock? The answer for a single scalar at nonzero bending response is no, under the assumptions below. This is an analytical statement about an approximation. The translating stationary solutions of the full microscopic dynamics have not been constructed.

## Scope

Assume a broad, weakly bound packet in a single band at approximately fixed positive action A. In vacuum take the leading continuum dispersion √(m²+k²) for small momentum. The free seven-node law agrees to the order in momentum needed below. Assume the light scalar has canonical quadratic wave energy with speed one. The same scalar both mediates the binding and affects all carrier frequencies reciprocally. Drop radiation, finite-range contact terms, higher spatial derivatives and nonadiabatic mixing. The calculation keeps the leading term in binding at each small velocity. At finite velocity lattice dispersion can introduce independent errors. The algebraic identity at arbitrary u within this reduction is not exact for the lattice.

Write N(s) for the rest multiplier, v(s) for the acoustic speed, both one at zero. Set N′(0)=1 in model units, v′(0)=d. The lattice family varies d while preserving the entire vacuum linear spectrum. The local leading carrier energy at fixed momentum is

    ω(k,s) = √[m²N(s)² + k²v(s)²].

## Moving branch at fixed action

Use the constrained energy F=E−uP, where P is total longitudinal momentum. A stationary extremum at fixed action and u has co-moving phase frequency ∂F/∂A. One way to see this is to vary E−uP−νA; ν generates phase advance in translating coordinates. Momentum here is the continuum translation generator, not the local canonical field momentum. A lattice has only discrete spatial translations.

Let γ=(1−u²)^−½. Stationarity of the free carrier gives k=mγu, F₀=mA/γ. The Hessian of ω−uk has transverse eigenvalues 1/(mγ) and longitudinal eigenvalue 1/(mγ³). The scalar source per action is the derivative at fixed k,

    g = m γ [1+(d−1)u²].

Varying k as the background changes adds no first-order contribution since the free carrier is stationary. For the scalar the canonical momentum minimizing the quadratic E−uP is −u ∂∥s. Eliminating it gives gradient energy

    ½ ∫ (|∇⊥s|² + (1−u²)|∂∥s|²) d³x.

For solving the stationary equations let z′=γz along the direction of motion, preserving A by rescaling the normalized density. This is a change of integration variable. No microscopic launch was contracted or prepared with a Lorentz transformation. In the new coordinates both kinetic coefficients relative to rest are K=1/γ. The elliptic Green function acquires a Jacobian γ, so the scalar attraction strength relative to rest becomes D=γ(g/m)².

The [R366 dilation identity](../../round366/binding/report.md) then gives the binding magnitude B(u)=B(0)D²/K. Write B=B(0)>0. In this leading theory B is proportional to A³, by balancing gradient energy proportional to A and attraction proportional to A² under spatial dilation. Hence

    F = mA/γ − B f(u),      f(u) = γ⁷ [1+(d−1)u²]⁴
    ν(u)/ν(0) = [1/γ − 3x f(u)]/(1−3x),      x = B/(mA)
    transverse size / rest size = γ⁻⁴ / [1+(d−1)u²]²
    longitudinal size / rest size = γ⁻⁵ / [1+(d−1)u²]².

These equations predict stationary shapes. The traveling packets have transients that the calculation omits. R371 uses the nominal x=1/(m tB) fixed by the R366 profile, not a fit to timing data.

## Two consequences of one coefficient

Expanding f gives 1+(4d−½)u²+O(u⁴). The momentum P=−∂F/∂u therefore gives

    inertial mass − rest energy = 8d B
    √(1−u²) − ν(u)/ν(0) = 12dx u²/(1−3x) + O(u⁴)

at leading binding order in units with speed one. Both the inertia mismatch and the excess slowdown vanish for d=0. In the reduced formula f=1/γ exactly then. But the weak bending calibrated by slow fall is proportional to d, and is absent then. The previous static test could match binding charge at d=2 with a second derivative of N. That change cannot remove this leading moving discrepancy, which depends only on the first derivatives.

## Can more ordinary scalar fields help?

For several independent canonical massless scalars with the same wave speed let a=∇N and b=∇v at vacuum, a nonzero. Put w=b−a. The carrier sources become mγ(a+u²w). Since their gradient energies add, the same calculation replaces f by

    f = γ⁷ [|a+u²w|²/|a|²]².

The excess at order u² still depends only on d=(a·b)/|a|². A resting source produces a field in the a direction. Its calibrated optical response is this same d. At leading order adding more such positive-energy scalars cannot give both nonzero bending and ideal co-moving phase timing for a weakly bound stationary family. At all velocities within the continuum expression f=1/γ requires |a+u²w|²=|a|²(1−u²)². Equating coefficients gives a·b=0 and |b|²=0. This does not rule out other mediators, different binding interactions, stress-dependent responses, strongly bound objects or clocks unrelated to the carrier phase.

## Numerical cross-check

variational.py independently minimizes the constrained energy of a Gaussian with two freely varied widths. It computes g by a centered derivative of the positive square root, then integrates the anisotropic Green function in Fourier coordinates. It starts from identical trial widths at all velocities. It tests the analytic scaling, not actual microscopic dynamics. See variational.txt for five d values and four speeds per value.
