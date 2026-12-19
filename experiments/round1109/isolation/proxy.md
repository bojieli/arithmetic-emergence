# Independent boundary response calculation

Write u=X−1, M the positive graph Laplacian divided by 8 and a=mean_y u. Expanding the exact projected force gives

    (∂t²−∇²)a = −mean_y[u M u] − ½ mean_y[u M(u²)].

If only the rotating first harmonic u=G cos(θ+φ) is present, the second term averages to zero and the first equals −m²G²/2 for every φ. Replace the actual evolving source by this fixed initial Gaussian, translated at the nominal speed. It starts at t=0, with zero initial a and a_t. Include the continuum damping term 2σ a_t in each finite box and use the identical leapfrog discretization as the field solver, now with only a scalar and spacing 8 or 4. The leading predicted launch source integral is approximately the launch energy divided by γ² in speed-one volume units. The actual core contracts and radiates, so the predicted absolute scalar signal close to the center need not be good.

For detector comparison form δa(t) = a_box(t) − a_large(t) on the same path ρ=10, z=vt. This removes the near-source discrepancy common to this approximation. A slowly varying, approximately homogeneous background shift a changes the linear mass of the internal graph wave to m(1+a). At fixed wave vector k, d√[k² + m²(1+a)²]/da at a=0 is m/γ. This gives the forecast phase shift

    δφ(t) = (m/γ) ∫₀ᵗ δa(u) du.

Here γ=1 on the reference at rest. The formula is approximate for a self-bound oscillating body with a changing internal phase gradient. There is no fit of effective source strength or phase gain. The linear transfer is applied to the phase before inverse calibration, allowing for distinct moving and rest corrections. Numerical records in scalar are full-time histories of this independent model. They contain no field or phase measurement from the isolated GPU jobs.

The finite-domain controls all use cubic damping in the last 800 units. Mode zero in exterior.cpp selects the large undamped box. Modes 1–3 select the primary, symmetric and wider asymmetric domains, respectively. Tags 0–2 select rest, original moving and amplitude-adjusted moving. The scalar source has transverse and axial widths 70 for all three. The extra axial-contraction trace has a different source shape and was excluded from the quantitative forecast.
