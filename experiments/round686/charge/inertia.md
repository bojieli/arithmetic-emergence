# What the charge residual says about composition

The R682 comparison is a test of scalar sourcing within a finite aperture. It does not directly measure inertia. There is an exact way to distinguish these quantities in the **canonical Lorentz-invariant continuum** used to interpret these calculations. It also exposes the physical size of a purely aperture-induced mismatch.

## Infinitesimal boost through a fixed aperture

Boost the entire solution by a velocity v about the event (t₀,0). At the same lab time t₀ collect its three-momentum Pᵢ=∫χ jᵢ for a fixed radial weight χ with w=−χ′. Differentiate at v=0. To first order the rest coordinates at that slice have unchanged spatial position and shifted time t₀−v·x. Transformation of the symmetric stress tensor gives

    Iᵢⱼ ≡ ∂Pᵢ/∂vⱼ = ∫χ [δᵢⱼ e + Πᵢⱼ − xⱼ ∂ₜ jᵢ]
                     = δᵢⱼ Eχ + ∫ w xⱼ Πᵢᵣ.

The second equality integrates ∂ₜjᵢ=−∂ₖΠᵢₖ by parts. Omitting the simultaneity term generally gives the wrong answer for moving or oscillating energy. This is a susceptibility defined by exact boosts of a history. A velocity-dependent preparation that simply kicks the core, or that leaves the tail behind, need not have this susceptibility. The derivative is a continuum statement with no claim of exact finite-mesh boost covariance.

Set Hₚ=∫w r Πᵣᵣ and Hᵧ=∫w⟨Y∂ᵣX⟩ in the notation of R680. Then

    Tr I / 3 = Eχ + Hₚ/3,
    ρ bar S − mean(Tr I / 3) = −δD − 4 bar Hₚ/3 − bar Hᵧ.

An anisotropic distribution can also produce a directional finite-volume tensor. In the whole-space rest frame of an isolated system with a conserved canonical four-momentum, the boost derivative is δᵢⱼE_total. This follows by letting the aperture tend to infinity with w bounded by a constant over the radius on its support, since |Π| is energy-controlled. It holds for the **complete** system. Radiation and escaping matter count in that energy. The boost argument alone assigns no unique inertia to an open decaying core.

The archived R682 columns only give Hₚ+Hᵧ. They cannot determine this finite-aperture inertia, even after removing the R686 timestep bias. An additional output ∫w r Πᵣᵣ suffices for the trace in the canonical theory. It would still infer inertia using the assumed transformation law. An independent dynamics test would compare ±v boosted preparations with correct space-dependent initial times and transformed momenta, record all three components of ∫χ j, and check linearity, shell contributions and the dependence on mesh and domain. Even mirror planes in the R682 octant suppress net momentum. A longitudinal boost test needs at least the corresponding half-space restriction lifted. Passive response to an applied external gradient is a third observable.

## A scale for the apparent mismatch

Consider the ideal limit with a periodic object at rest, vacuum ρ=1 and only a static monopole m=1−q/(4πr) from the start of the taper outward. The R670 identity gives q=E_total, and no source lies outside the inner taper edge. Define k=∫w(r)/r dr/(8π). The missing gradient energy is kq². Direct evaluation gives

    Hₚ=kq²,    Hᵧ=−2kq²,
    S=q=Eχ+kq²,    Tr I / 3 = Eχ+kq²/3.

So the aperture alone contributes 2kq²/3 to active charge minus the mean boost response even with exact continuum equality for the full system. This term depends on concentration and energy. With the actual R682 χ and the two sampled energies, the resulting toy discrepancies in S/(Tr I/3)−1 are +2523 and +2579 ppm. These are **not direct measurements** of the two octants' inertia. The measured stresses differ from this ideal exterior. For equal total energy and the same aperture a pure monopole gives identical corrections, but matter overlapping the shell need not. A mass-dependent or internal-state-dependent finite-aperture difference therefore cannot by itself establish an equivalence-principle violation.

For a check including the simultaneity term, take an exact free wave on the uniform orig branch, X=1+.08 cos(.057(z−t)+.123). Integrate over the same finite taper at t=0. It has no isolated rest frame, which is unnecessary for this local check. The prediction Izz=Eχ+Hₚ is 149.055260919, compared with a direct two-sided Lorentz boost derivative of 149.055260955 at |v|=10⁻⁵. Centered relative errors decrease from 2.39×10⁻⁴ to 2.39×10⁻¹⁰ as |v| decreases from .01 to .00001. See [inertia.py](inertia.py) and data (`inertia.txt`).

## Conditional conclusion

For an isolated, periodic finite-energy state at fixed vacuum ρ in the canonical orig theory, the total active charge satisfies ρQ=E_total by the quartic virial identity. The complete rest inertia equals E_total by Lorentz covariance. Thus within those assumptions the active-to-inertial ratio is independent of composition, including binding. This result presumes the common kinetic terms and does not derive them. [R467](../../round467/audit/report.md) shows how an alternative theory can retain a static charge equality with different inertia. Actual forming and radiating states do not automatically meet the periodic hypothesis. Finite-volume residuals should first be separated into stress, endpoint motion, discretization and escaping flux. Their small corrected balance residual checks the equations, not the universality of passive response.
