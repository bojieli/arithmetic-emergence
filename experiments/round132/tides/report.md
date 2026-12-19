# A gravitational contrast can carry a phase under an imposed tensor law

This is post-processing of a plane-symmetric wave. We assume linearized Einstein gravity, select the first spatial Fourier harmonic, and compute leading curvature and changes of relative geodesic separation. We do not solve for the spatially uniform field, which is incompatible with the flat periodic background for a positive source. We do not feed curvature back into the matter equation. This experiment cannot show that the scalar model generates gravity or that an integer has a gravitational mass.

## Measurement

Use the [R131 winding marker](../../round131/hidden/winding.md). The sender waves and a marked neutral wave share a real multiplet field. The marker phase advances by one turn along a slow spatial ring. Without this reference a permutation of the internal states would leave the aggregate stress unchanged. With it the first spatial harmonic can retain the product phase. A phase change of the marker shifts the answer. We evaluate the full first harmonic over the ring. The transverse directions are homogeneous.

In coordinates x=X/c with unit physical wave speed, write the metric perturbation as h₀₀=−2A and hᵢⱼ=−2Bδᵢⱼ. Let E, P and Q denote energy density, pressure along x and pressure in either transverse direction. We use the convention R₀ᵢ₀ⱼ=∂ᵢ∂ⱼA+δᵢⱼ∂ₜ²B. The linearized equations in the nonuniform plane sector require

    Bₓₓ = 4πG E,    Bₜₜ = 4πG P,    (A−B)ₓₓ = 8πG(Q−P).

Accordingly the longitudinal tide divided by 4πG is E−P+2Q, the transverse tide is P and the spatial curvature Rₓᵧₓᵧ in these units is E. With kinetic, spatial and internal energies K,G_s,U the corresponding stresses are E=K+G_s+U, P=K+G_s−U, Q=K−G_s−U. The longitudinal result reduces to 2(K−G_s). This response has no independent radiative tensor mode in this symmetry sector.

For initially stationary neighboring geodesics, fractional separation changes at leading order are minus the time integral of the tide weighted by remaining duration. For the first harmonic, conservation requires E″+c²P=0. Hence the transverse fractional separation divided by 4πG is [E(t)−E(0)]/c², since the matter starts at rest. This supplies a second estimate from endpoints alone. At finite spatial resolution the continuum pressure is an approximation to the conserved flux law.

## Results

At t=.8 on a 20-point ring both normalized curvature channels recovered all 75 expected residues at thresholds 10⁻¹² and 10⁻¹⁰. Of these, 25 are ordinary products, 25 use reversed twist and 25 use zero twist. For either integrated separation the finer threshold gave 75 and the coarser gave 45 with 30 blanks. All 83 omissions, disabled interactions and missing markers stayed silent. Changing only the phase reference by a fifth-turn shifted all 25 answers by one step in the opposite direction at the finer threshold.

For five held operand values the largest relative difference between the two transverse separation estimates fell from .00827 at 20 points to .000130 at 160 points. At 80 points halving the time step changed that error from .00051831 to .00051841. The convergence supports the continuum interpretation. The weakest separation difference channel at 20 points was only 1.19×10⁻¹². At this size a decision above threshold alone does not certify accuracy.

All quoted magnitudes factor out 4πG in model units. Actual displacements also scale with initial separation. The gravitational coefficient is not derived. No claim of physical detectability follows.

Run sh replay.sh for a fresh acquisition and analysis. The wave solver is a temporary specialization of R131/hidden/field.cpp. The spatial sampling and time history are retained in records.bin as little-endian binary64 first harmonics of K, G_s, U and flux.
