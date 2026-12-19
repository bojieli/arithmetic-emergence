# Refraction is optional at fixed algebra and vacuum spectrum

The observable is a signed change in transverse phase gradient divided by the longitudinal wave number. The background is externally held. This experiment isolates wave response, with no assumptions about how matter sources a gradient. See protocol.md. The response is normalized so a local speed proportional to exp(dS) predicts d in the broad, slowly varying limit. It is neither a far-field scattering angle nor a measurement of a gravitational constant.

For each longitudinal wave number k, take the transverse Hessian of the physical energy at S. A static linear holding term makes S stationary without changing this Hessian. For an energy row V(q)(Aq)²/2 the Hessian includes AᵀVA, both cross terms involving V′(S)AS, and V″(S)(AS)²/2. Omitting the latter terms can give misleading small residuals. Evolve the complex amplitude with the quadratic kinetic coefficient and this Hessian by staggered time stepping. The carrier is initialized at the vacuum frequency with no transverse phase. The final two columns of results.txt compare energy curvature and force derivatives for the transverse part using a separate real perturbation at zero longitudinal wave number. Columns 1–7 give N, ε, time step, rule, normalized result and the two signed raw phase slopes divided by k.

At N=8192 the responses for d=−1,0,1,2 were −1.00460, −0.000612, 1.00338 and 2.00734. At N=4096 halving either ε or the time step changed each response by less than .0003. N increases background scale, beam width and elapsed time together. This is not a continuum extrapolation. The calculation tests the linearized microscopic equations. It does not use a ray equation to propagate the wave.

## Why does the canonical model have a small residual?

This follow-up was motivated by the nonzero 0.00006438 at k=.12. On a uniform background the canonical squared frequency is G(k)+(1+S)²M(k). Its logarithmic frequency slope at S=0 is M/(G+M). M begins at eighth order for this neutral harmonic and G at second, so the response vanishes as k⁶. The slope is predicted from the vacuum stencil without fitting beam results. A scan of six wave numbers .06 through .18 agreed within .8% relative (spectrum.txt gives k, measured, predicted, ratio). The .12 point was already known. At .06 the measured response was 1.055×10⁻⁶. No universal long-wave bending follows. The residual depends on wavelength and the chosen stencil.

Replay with bash check.sh on cloudml.
