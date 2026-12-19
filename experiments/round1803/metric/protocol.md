# Does an autonomous covariant interaction keep a clock together?

Sections 7, 8 and 11. This is a new candidate continuum law, not the model used in the article. Let y be the radial mean field including the unit background (vacuum y=r), and z the internal radial components. Write D(a)=a_t²−B a_r². Consider the radial action density

    L = (Σ D(z_j) + H(z) D(y))/2
    H = 1 + Σ m_j² z_j²/B

The two m values come from the existing graph. In null coordinates the derivative product in every kinetic term cancels the coordinate Jacobian, and H is a scalar under composition. Thus an arbitrary common smooth increasing null map preserves this continuum law, without a prescribed multiplier. The linearized internal modes around y=r have the same masses as before. The mean has backreaction through ∂t(H y_t)=B ∂r(H y_r). The law is restricted to radial fields. It replaces the original nonlinear interaction and does not establish a symmetry of the original model.

First test binding without disturbance. For a static mean the exterior fixes H y_r=1. A strictly circular stationary solution with spatially decaying amplitudes would have constant radial stress. At the origin z=0 implies H=1 and y_r=1, already exhausting the exterior stress. Then z_r must vanish too. Uniqueness of the regular stationary amplitude ODE precludes a nontrivial profile in this class. This argument leaves open long-lived transients.

Use circular quadratures of both graph modes with RMS-normalized axes, starting amplitudes from the stored 1.25 and 1.5 profiles, no random perturbation. Set the static mean slope to the reciprocal of the bond average H. Evolve the autonomous Hamiltonian with a symmetric split composed to fourth order. Subtract the conserved exterior boundary term B y_r−B/2 in the energy. The internal binding diagnostic includes z kinetic and gradient energy and the potential B(1−1/H)/2 obtained by minimizing the mean spatial energy at fixed z. Compare its fraction inside 24 against the initial total, and track both mode charges there. Require ≥.5 through 768 and 2400 for both modes and the total internal diagnostic, total energy drift ≤1e−5 and charge drift <.001. Check spacing .5 and .25, time step .0625. Stop this candidate before GPU work if binding fails.
