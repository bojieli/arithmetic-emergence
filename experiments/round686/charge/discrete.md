# Leapfrog correction to the charge balance

Write C(a,b)=∫χ⟨a b⟩, Y=X−1 and T=x·∇+1. Let p± denote the forward and backward one-sided velocity across each adjacent step, both with positive time orientation. Write v=(p+ + p−)/2 for the centered velocity, a=(p+ − p−)/dt for the leapfrog acceleration at X. On the undamped aperture the code computes precisely these v and a. The half-step quantities

    K± = −C(p±, T(Y ± dt p±/2))

are shared by successive steps. Direct algebra gives

    (K+−K−)/dt = −C(a,TY) − C(v,Tv) − dt² C(a,Ta)/4.

For smooth fields with continuum spatial derivatives,

    C(g,Tg) = −½∫(χ−r w)⟨g²⟩,
    −C(a,TY) − C(v,Tv) = E−S−H.

The first is a spatial integration by parts in three dimensions, with w=−∂ᵣχ. The second is the R680 fixed-time dilation calculation using the canonical equations. It uses v to evaluate kinetic terms in E and H. Thus

    (K+−K−)/dt = E−S−H+Bdt,
    Bdt = dt² ∫(χ−r w)⟨a²⟩ / 8.

The entire dt² term follows from the product of two centered velocities, without expanding in small dt or fitting a carrier. The sign in the shell is important. Only far from the taper in a weak nearly monochromatic core does Bdt/E approach dt²ω²/8.

Trapezoidal summation at **every solver step** telescopes the left side into the endpoint difference of

    (K++K−)/2 = D + dt² ∫(χ−r w)⟨a v⟩ / 4,
    D = −C(v,TY).

The archived D lacks this endpoint correction. Sampling only every one or two time units is another error source. Finite stencil derivatives do not obey the two integrations by parts exactly. The corrected residual should therefore be treated as a combined spatial, sampling and endpoint check. A fully discrete test can evaluate K directly with any fixed linear stencil T and replace the right side by the first algebraic line, avoiding the spatial product rule entirely. The acceleration includes damping and boundary forces if those overlap the aperture. In that case the continuum E−S−H reduction needs extra terms.
