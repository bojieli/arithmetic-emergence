# Secondary temporal-dispersion prediction

This forecast is frozen after observing R121 intensity moments but before running any R124 charged current measurement. It augments the continuous approximation in forecast.py by retaining the actual discrete time update. It also predicts the upper branch, which lacks the lower branch's relativistic long-wave dispersion.

Approximate the spatial eigenvalue by λ(p) = λ₀ + A p²/2 with A = ±2 c², positive on the lower branch. Use the corresponding single-cell eigenvalue and previous slice F₋₁, normalized with F₀ = 1. For a Gaussian envelope f(p), the unperturbed spectral wave is f Fₙ, with Fₙ₊₁ = gₙ Fₙ − Fₙ₋₁ and gₙ = 2+.04(f′ₙ−λ). At fixed launch differentiate the recurrence to find ∂λFₙ, starting with two zero derivatives. Then ∂ₚW(f Fₙ) = p_W f Bₙ with Bₙ = −s² Fₙ + A∂λFₙ.

With a locally linear neutral profile eₙ G W, the discrete probe perturbation per γG is i p_W f Hₙ with initial slices zero. Its recurrence is

Hₙ₊₁ = gₙ Hₙ − Hₙ₋₁ + .04 eₙ(A Fₙ + 2λ Bₙ).

The current includes direct multiplication by the perturbed edge weight. At zero gradient its first variation per γG is

A ∫ p⁴ f² Im[Fₙ* (eₙ Bₙ−Hₙ)] dp / (3 Im[F₋₁]/.2 × ∫ p² f² dp).

The position change uses the trapezoid sum of these velocities, corresponding to the center of the two half-time positions. The approximation retains the quench at injection and neglects taper, anisotropy, spatial band corrections beyond quadratic order, radial field curvature and the higher temporal harmonics of the actual generated field. No measured radius-40 gradient is used for normalization.

At width 5 expect mean acceleration relative to the point prediction to be +.907 and −1.226 on lower and upper carriers respectively, with 20% relative tolerance for both. Corresponding endpoint velocity changes per γG are +7.316 and −9.887. Compare full velocity traces and keep the original continuum forecast separate.
