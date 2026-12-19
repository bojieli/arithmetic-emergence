# A constraint on any reciprocal correction

Let E(s,w) denote the charged spatial energy when the neutral field is translated uniformly by s with the charged field w fixed. A fixed nonuniform neutral background is allowed. Subtract all neutral-only terms, so E(s,0)=0. For a differentiable reciprocal spatial potential, its integrated added neutral force due to w is

    J(s,w) = −∂E(s,w)/∂s.

The uniform derivative indeed sums the forces at all sites, since each counter coordinate changes at unit rate. One can normalize both sides by site count. The free gradient has no uniform derivative. This identity concerns the **direct** response of this potential. Neutral displacement after evolving a trajectory also depends on the onsite potential, the initial data, the neutral dynamics and w's evolution.

Suppose for this fixed w the charged energy has a uniform lower bound B(w) for all s≥0. Integration gives

    ∫₀ᴬ J(s,w) ds = E(0,w) − E(A,w) ≤ E(0,w) − B(w).

Take the sign convention γ>0. For negative coupling follow the opposite ray and use the opposite signed force. A strictly positive lower bound J(s,w)≥j(w)>0 across the entire ray is impossible. If J≥0 everywhere, it is integrable on this ray, has vanishing long-interval average and has liminf zero. No pointwise limit follows solely from this argument. It holds without locality or a quadratic assumption in w. It can be evaded by limiting admissible s, allowing negative source values, dropping the lower bound, or dropping the common potential.

With D=⟨w,Lw⟩ and zero neutral background, the unsaturated spatial cost is (½−γs)D. A uniform response J≥αγD with an energy floor of βD/2 can extend at most to length (1−β)/(2αγ). At γ=.001 this is 500 units for α=1 and β=0. For the positive-bond model with R=1 and β=.998, a response at least half the initial one cannot last beyond two units. In this specific model J(s,w)=γ D (1+s²)^(−3/2), reaching half by s=√(2^(2/3)−1)≈.7664. Its integrated budget is γD and saturates the inequality as A tends to infinity. The site-saturated model has that same law along this particular uniform ray but can reverse sign on nonuniform backgrounds. The square completion instead gives J=γ D (1−γs), eventually reversing sign even on this ray.

For R115's nonuniform bond model write each local density Mᵢ≥0 and Sᵢ=(TPu)ᵢ. Since T maps constants to themselves, translating the neutral field shifts every Sᵢ by s. Integrating over the entire real line yields a sharper equality

    ∫_{−∞}^{∞} J(s,w) ds = 2γ Σᵢ Mᵢ = 2γ D.

The sum rule is independent of the initial neutral background. No temporal integration of a moving packet can be substituted for the fixed-field integral. Its numerical check in bound.py uses a random nonuniform state and an independent composite midpoint quadrature, with analytic finite-end corrections.
