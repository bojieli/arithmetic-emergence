# Independent numerical audit of the pump

**Verdict.** The finite-speed response is reproducible on the tested cases. The analytic degree law applies to maps of parameter space. The simulations do not independently establish an apparatus that multiplies two physical inputs by cascading them.

## Independent methods

1. A complex two-component Schrödinger integrator in `verify.cpp` evaluates the hopping amplitude as a complex exponential. It starts from a direct lower eigenvector and evolves the amplitudes and integrated current with conventional fourth-order Runge–Kutta. The expectation of the centered numerical derivative of the Hamiltonian uses momentum increment 10⁻⁵. No analytic velocity expression, Bloch rotation or source code in the pump directory is used. Reported and independent solutions use the same momentum samples. Time resolutions are twice and four times the original number of steps. The independent spinor is never renormalized.
2. A pure Python sparse real-space walk alternates on-site and inter-cell two-mode mixing. It starts localized at A and retains **all** complex amplitudes on the unbounded line. This method tests the probability at the target even when it is not the mode of the distribution. The parent check uses an upper bound in that case. The walk cannot reach the periodic cut in the 256-cell timing tests.
3. A separate grid test uses the **original** solver, preserving its temporal step while varying only the momentum grid. This is a resolution test, not a third independent solver.

| Model | Archived Q | Independent Q, 4× steps | Absolute difference |
|---|---:|---:|---:|
| Basic, T=160 | 0.99978907 | 0.99978868 | 0.00000039 |
| Diagonal (2,3) | 5.99670064 | 5.99669179 | 0.00000886 |
| Mixed (2,1,1,2) | 3.00877932 | 3.00879722 | 0.00001790 |
| Largest absolute slow mixed residual | 2.06024784 | 2.06032369 | 0.00007585 |
| First fast mixed sample | 2.01057253 | 2.01047990 | 0.00009264 |
| Offset 0.99 | 0.54144017 | 0.54143942 | 0.00000075 |

The maximum spinor squared-norm drift at the final time was below 7.4×10⁻⁸ on the finer grid. The largest change between 2× and 4× was 1.51×10⁻⁵. These are empirical discrepancies. They do not bound all numerical errors. Cases were chosen after seeing the results to stress the claim.

Across the 30 real-space timing tests, maximum deviation of the mean from the archived Fourier-space calculation was below 4.14×10⁻¹¹. Maximum target probability discrepancy relative to the unique extremal path formula was below 3.45×10⁻¹⁵. The formula assumes identical coherent gates and no wraparound. With individual angular errors δⱼ on the 2N gates, the same path argument gives the product of cos²(δⱼ). It does not guarantee that the full distribution or its mean remains correct.

The grid-only study repeated all 64 slow mixed rows at 256 momenta instead of 128. The largest shift in Q was 0.00157. The largest residual from the signed determinant was 0.06025. Thus **all 64 remain inside 0.1**, though an inference of accuracy below 0.001 from a few chosen refinement cases would be unsafe. At offsets 0.99 and 1.01, grids of 512, 1024 and 2048 gave the same Q within 2×10⁻¹² of the archived 256-point result. This verifies spatial convergence of those finite-time values to the reported precision under the chosen time discretization.

## Scope and corrections

- For the torus matrix A, C=ad holds whenever bc=0, including triangular shears. The diagonal is one special case. An integer linear map of nonzero determinant gives a covering. Outside the linear family a map of absolute degree above one must be noninjective, yet critical points can preclude a covering. At a regular value the signed preimage count still equals the degree.
- In a comparison of AB and BA with A,B directly precomposed in software, multiplication enters drive construction. Current computation tests a response prediction, not an autonomous multiplier. At finite speed one must distinguish rounding each of Q(A),Q(B) before taking a product from multiplying two raw noisy measurements.
- The signed determinant follows from integration over the **whole** momentum–drive torus. The instantaneously occupied state at a fixed momentum, or a bare apparatus observed only at the end of a period, need not carry that integer.
- A design requiring both adiabatic robustness and exact target-site memory needs independent evidence for each property. The two-step swaps exploit a prepared sublattice, calibrated pulse durations and a position register. Their unitary has determinant +1 with opposite shifts in the two channels. No net translation of the entire Hilbert space follows.
- The two methods share the same Hamiltonian and unit conventions. This is an internal reproducibility audit, not a hardware measurement or evidence for an origin of natural numbers.

## Reproduction

From this directory run `python3 audit.py` and `python3 grids.py` with a C++17-capable clang++ on PATH and the sibling study at ../../pump. The first command writes audit.json. The second writes grids.json, whose indices refer to zero-based data rows excluding the CSV header. No existing pump output is overwritten.
