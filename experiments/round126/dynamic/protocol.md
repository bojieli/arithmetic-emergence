# Radial evolution of the R125 dilute profiles

Use the R125/dilute logarithmic radial solver with p=5, N=1 and .5, log increment .005 and upper log coordinate 9. Export its profiles directly, interpolate to uniform r and normalize ∫r²|ψ|² dr=1, without a second relaxation. On this scaled domain solve

    iψ_t=−Δψ−φψ,      φ_tt/c²=Δφ−N⁶φ⁵+|ψ|²

in three spatial dimensions. Evolve u=rψ, v=rφ with centered radial differences. Use a Strang potential split and Crank–Nicolson kinetic step for u, leapfrog for v, and Courant ratio .8. Set u=0 at both ends and v=0 at the origin. Compare an outgoing wave condition for v with zero outer derivative. Track charge, transformed energy plus boundary flux, central wave density, rms radius, mass through radius 25 and overlap magnitude and phase with the unperturbed profile. Distinguish boundary losses from numerical drift and an rms response to small emitted tails from loss of the core.

Test both N at c=1,4 for t=960. Baseline R=160, Δr=.2. Use unperturbed, mass-preserving 10% compression or dilation of ψ alone and outward chirp exp(.0075 i r²/2). Initial φ is unperturbed at rest. Control with coupling removed from both equations, compare free-spreading rms at t=160 to the infinite-domain prediction. At c=1 check R=320, reflecting v, and Δr=.1 for both baseline and dilation. Test finer Δr=.05, independent halved Δt and R=640 for selected N=1 cases. Inspect perturbation of φ separately if observed responses require it.

Forecast unperturbed profile overlap squared >.999, mean frequency within .5% and rms within 1% over the record. Forecast all weakly perturbed profiles retain >90% mass within radius 25, with larger response than the baseline and a free control below 50% at t=160. Require sampled charge drift <10⁻⁸ and net energy discrepancy <.5% of initial energy magnitude. Test sensitivity to outer conditions and convergence without assuming exact cancellation of finite boundary effects. No claim of a nonlinear stability theorem, settling to a final state, or microscopic dynamics.
