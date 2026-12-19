# Numerical notes

## Angular response

The solver differs from R1090 in the angular degree, initial radial power and number of projected probes. For degree four the regular reduced field is odd across the origin, so the first grid point uses the ghost value −x(h). In the interior the stencil is fourth order for radial curvature, with a potential barrier ℓ(ℓ+1)/r². The reduced background u = r(X−1) obeys the original graph law. The reduced angular displacement x obeys the tangent operator

    ∂²ₜ x = ∂²ᵣ x − ℓ(ℓ+1)x/r² − X M(X x) − x M[r(X²−1)]/(2r)

with pointwise products and graph Laplacian M. The free control replaces the last two terms by −M x. The selected polarization is in its eigenspace of eigenvalue μ = .172745751406263. Probe records at t=30,000 precede angular initialization while norm diagnostics at t=30,000 include it. The first analyzed wave record is at 40,000. Internal fields have no angular back reaction here.

The stored binary data for each case have 60,001 rows of 12 float64 values. The first six are projections of x onto the launch displacement at radii 40 through 240 in steps of 40. The other six project u. Text columns are time, three enclosed background energies at radii 50,100,150, three angular phase-space norms at 50,100,300, alignment and background gradient norm. The angular norm uses the sum of x² + 6.25 (∂ₜx)² with the R1090 radial and field averaging convention. This norm is a diagnostic, not an exactly conserved angular energy.

## Fixed-source model

For m ≈ 1−Q/r, Q = 11.35/(4π) and a single massive graph polarization, approximate the radial tangent by ∂²ₜx = −H x with

    H = −∂²ᵣ + ℓ(ℓ+1)/r² + μ(1−Q/r)².

The continuum Coulomb formulas and leapfrog frequency map are in prediction4.py. The finite-domain eigenproblem in exterior.py uses the same radial stencil with the absorber σ = .25[max(0,(r−onset)/400)]³. Substituting exp(−iωt) into the damped discrete time step gives

    (H − 2iσ sin(ω dt)/dt) x = [4 sin²(ω dt/2)/dt²] x.

Iterate the frequency-dependent damping, choosing among four nearby eigenvectors by overlap with the analytic shape. Each reported complex root has residual below 10⁻¹⁰. An initial mode amplitude evolves by exp(t Im ω). This scalar calculation extrapolates an exterior tail down to the origin and fixes a time-independent source. It omits the internal motion and extended shape of a nonlinear core.

The separate scalar.cpp integrator projects the same initial displacement and velocity, without adjusting the scale to measured waves. signaltest.py compares signed predictions against observations. Its extra fitted comparison applies a two-coefficient regression to the model's real signal and quadrature on the training window. It never reads the held-out observations for that fit.

## Reproduction

Run in this directory using the project's Python environment with NumPy and SciPy, plus a C++17 compiler. The original setup uses Apple clang and native optimization. Archived measurements are sufficient to run analyze.sh. To regenerate the large simulation files run sh launch.sh beforehand.

    sh analyze.sh
    ../../round408/clocks/.venv/bin/python3 synthetic.py
    ../../round408/clocks/.venv/bin/python3 exterior.py

The protocol, initial data, polarizations and generator were hashed before launching. The main score and supplemental analyses were recorded while the jobs ran, before inspecting simulated wave and norm outcomes. The SHA files identify the committed versions locally and do not constitute an external timestamp. The synthetic check deliberately uses a noiseless known pair and varies the relative phase and observation time. A provisional 10⁻⁷ absolute accuracy check on that pair failed. The largest discrepancy at the actual run duration was 2.27 × 10⁻⁷ due to finite-window leakage, falling below 5 × 10⁻⁹ when doubling the duration. The physical transfer tolerances were unchanged.
