# Derivation and numerical methods

For the homogeneous free first harmonic write the Gaussian as F(s), s=γx at launch and F(s)=A exp(−s²/(2W²)). The complex carrier is exp(iγmvx/B). A Fourier component at lab wave number k=γmv/B+γq has

    Ω(k) = γm + vγq + Bq²/(2γm) + O(q³).

The standard rigid velocity gives −i times the first two terms. Multiplication by −q² is F″ in the rest coordinate s. Thus adding iB F″/(2γm) times the carrier corrects the launch through quadratic order. Apply the same rule at rest with v=0. The central error from the odd q³ coefficient averages away to leading order in a symmetric spectrum, leaving O(W⁻⁴) at fixed time. Forward dispersive phase through order W⁻² is common to both paths. Correcting only the moving velocity leaves the rest backward phase term B sin(2mt/γ)/(4m²W²) from [R1202](../../round1202/edgeclock/methods.md).

For the moving-slice expansion, begin with the rigid rest preparation and the free equation uₜₜ+m²u=B uₛₛ. Its zeroth-order solution is F(s) exp(−imt′). At first order in B∂ₛ² solve the forced oscillator with zero added displacement and velocity at t′=0. The result is

    u = exp(−imt′)F + B F″ H(t′)/(2m),
    H(t′)=i[t′ exp(−imt′)−sin(mt′)/m].

At t′=−γvx/B evaluate u and γ(∂t′−v∂s)u. Here H′(t′)=mt′ exp(−imt′)+sin(mt′). This is a local approximation to the tilted initial data. On bounded spacetime regions the next free term is O(W⁻⁴) at fixed times, since it contains a fourth spatial derivative. This is not uniform over all positions as W grows. The finite time observation depends only on a bounded region in the continuum.

[generate.py](generate.py) applies these changes to the [R1202 discrete solver](../../round1202/edgeclock/clock.cpp). It keeps the same energy, five-cycle incidence, completed equilibrium edge preparation, symplectic order-four splitting and ten-site spatial interpolation. Each graph mass is m²=(2−2cos(2πK/5))/8. The solver records the Fourier coefficient of the displacement and its partial time derivative. The normalized current in fields.csv is −4 Im(q* q̇)/(γm A²) with the actual launch amplitude. Energy in the aperture uses the specified ±2W. The [scoring code](score.py) inverts the unwrapped negative phase by monotone cubic interpolation. The phase discrepancy itself uses a cubic-spline evaluation of the rest phase at nominal proper age. Paired rates use the subtraction of indicated ages at identical endpoints. The stationary and moving paths are fixed and timelike.

The [Fourier prediction](free.py) evolves each initial Fourier component with the exact linear dispersion and integrates the Gaussian by Gauss–Hermite quadrature. The moving-slice correction contains opposite carriers. For Fourier weight w(q), multiplying F″ by s gives i∂q[−q²w(q)]. Keeping this derivative and both carriers is needed to transform the initial time derivative. The [independent check](check.py) FFTs the direct coordinate formulas including a centered finite difference for H′, then evolves the exact periodic Fourier modes. The largest complex signal mismatch at W=12 is 1.54×10⁻¹¹. The observed large-width phase orders between W=384 and 768 are 1.999 and 1.999 for rigid launch, 3.992 and 3.991 for corrected velocities, and 3.966 and 3.945 for the moving-slice expansion. At higher widths the numerical spline and floating-point errors affect the tiny remaining discrepancy.

Run bash replay.sh to verify launch and history hashes and recompute the tables. For a full integration use SOLVE=1 with a copy without the saved data directory. The script regenerates missing histories and the denser cadence test, using up to four local CPU threads.
