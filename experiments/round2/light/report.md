# Can two launches carry two polarizations?

A scalar field and a Maxwell field can have exactly the same wave frequency at every tested wave vector. A more discriminating measurement is the complex rank of the response to two independently prepared inputs at the **same positive frequency**. The following simulation is a positive control on a chosen cubic geometry. It does not derive that geometry or electromagnetism from arithmetic.

## Protocol

Use the periodic cubic lattice of side N with unit spacing, time step h = 1/2 and wave coefficient v = 1/2. Choose the oblique wave vector k = (2π/N)(1,2,−1). Fields depending only on j = x+2y−z modulo N form an invariant subspace. The code stores all N real samples in each component. A unit shift along each coordinate shifts j by 1, 2 or −1 respectively. This is an exact reduction for these plane preparations. No full three-dimensional pulse experiment is claimed.

Let D be the three forward differences, C = D × acting on vector fields, and D* the row of adjoint differences. Place electric components on edges and magnetic components on elementary square faces, identifying each oriented coordinate face with its normal component. With a common base vertex for indexing, evolve

    B(t+h/2) = B(t−h/2) − hv C E(t)
    E(t+h)   = E(t) + hv C* B(t+h/2).

Commutation of the shifts gives D·C = 0 and D* C* = 0. Hence D·B and D*E are conserved. In particular a longitudinal error in the electric initialization would persist. A discrete potential has redundancy A → A + Df because C Df = 0. The propagation uses field strengths directly and does not test quantum gauge dynamics.

Write ξᵢ = exp(ikᵢ)−1, p = ‖ξ‖ and θ = 2 asin(hvp/2). The symbol of C*C is p²I−ξξ*. In the plane ξ*e = 0 choose orthonormal e₁ proportional to (−conj ξ₂, conj ξ₁, 0) and e₂ proportional to conj(ξ × e₁). For each independently chosen e, launch real parts of the following complex amplitudes multiplied by exp(2πij/N).

    E(0)    = e
    B(−h/2) = −i exp(iθ/2) (ξ × e)/p

Substitution gives a common temporal multiplier exp(−iθ) per step. No frequency parameter enters the update after initialization. The code checks the entire time series against that solution, demodulates the electric field at +k, and projects each launch onto the two transverse vectors. For the resulting columns a,b define the score |det(a,b)|/(‖a‖‖b‖). It equals one for orthogonal amplitudes and zero for collinear ones. The first launch's one-step phase correlations give the measured frequency. Agreement with the predicted trajectory checks the implementation, while the independence of the preparations is a premise of the vector model.

The scalar control uses the same lattice, time step, speed and nearest-neighbor Laplacian. Its positive-frequency solutions have the identical phase step θ. Launch complex amplitudes 1 and i, taking real parts in space as above. Embed both measured amplitudes along e₁. Choosing this embedding makes rank one explicit. In fact any fixed linear readout commuting with space and time translations on these modes multiplies their one-dimensional complex amplitude by a single vector at (k,ω). Delays supply scalar phase factors. Two phase quadratures therefore cannot produce two independent complex polarizations. Additional fields, frequency conversion or nonlinear readouts lie outside this argument.

## Results

Run `python3 run.py` to regenerate `results.json` with the Python standard library. Each run includes 160 updates. The table gives the measured phase speed ω/|k|, largest absolute constraints over both launches and all times, and a deliberately invalid unit longitudinal electric preparation's initial Gauss residual.

| N | Speed | Electric residual | Magnetic residual | Longitudinal residual |
|---:|---:|---:|---:|---:|
|16|0.491594|1.31e−15|1.31e−15|0.94354|
|32|0.497893|1.85e−15|1.86e−15|0.47864|
|64|0.499473|1.75e−15|1.94e−15|0.24019|
|128|0.499868|2.19e−15|2.47e−15|0.12020|

The minimum Maxwell score was 0.9999999999999998. The maximum scalar score was 8.78 × 10⁻¹⁷ or smaller. The maximum absolute Maxwell component error over all sites and recorded times was below 5.5 × 10⁻¹⁵. These discrepancies measure floating-point accuracy in a deterministic model. Doubling N halves |k| at fixed microscopic spacing and tests the long-wave limit. The speed approaches the prescribed value 1/2.

The experiment isolates one necessary ingredient for this linear response, a second independently preparable complex amplitude. The staggered vector field, commuting spatial shifts and curl action supply an explicit sufficient construction. The data do not establish uniqueness of that construction or imply that two polarizations alone identify Maxwell theory.
