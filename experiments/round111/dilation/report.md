# When can binding favor three active dimensions?

A conditional argument points to three spatial dimensions. It requires unscreened linear response, a nonzero isolated source, a quadratic gradient cost and a strictly restoring response to changes in width at fixed action. Weakening those assumptions changes the conclusion. The calculation studies an effective wave energy, not the existence of stable particles in the microscopic update.

## Scaling argument

For a slow wave ψ let ρ=|ψ|² have unit integral. Broaden the profile by a factor R while preserving that integral. A quadratic spatial-gradient cost K scales as R⁻². The unscreened potential energy magnitude V obtained by inverting the Laplacian scales as R^(2−d) for d>2. This attractive interaction is of the [Choquard or Schrödinger–Newton type](https://arxiv.org/abs/1606.02158). We derive the elementary dilation test here.

At fixed source strength the far field gradient scales as r^(1−d), so its exterior energy is proportional to the integral of r^(1−d) out to infinity. Finiteness requires d>2. This lower bound assumes a nonzero net charge with no screening.

Set E = K − aV and differentiate in log R. Stationarity gives a(d−2)V = 2K. Substitution gives

    E″/K = 2(4−d).

Thus a strictly positive continuum curvature requires d<4. The only integer meeting both criteria is three. At d=4 the leading formula has zero curvature. A positive value in this one direction is necessary for a nondegenerate minimum along dilations, and insufficient for full stability.

## Lattice experiment

Use the normalized Laplacian of the [gradient experiment](../../round110/flux/report.md), and T = I−L/C. On a periodic lattice the trial energy terms are K = ⟨ψ,Lψ⟩ and V = ⟨Tρ,(L+μ)⁻¹Tρ⟩ with the zero mode removed. At each R we choose a = K′/V′ to test local curvature. These are separate stationary trials. We have not obtained a particle family at a single microscopic coupling.

Use the Fourier weights exp(−R²|q|²) normalized to unit sum for K and exp(−R²|q|²/2) for the density power spectrum. These describe a Gaussian up to small periodization and lattice alias corrections. The derivative weights follow analytically by multiplying by powers of R²|q|². We factor the resolvent using an integral of the lattice heat operator and split off the constant and linear terms in (1−λ/C)²/(λ+μ). The program sums single-axis modes up to R²q²=100 and integrates log time from −30 to 20. Doubling quadrature density changed curvature by less than 10⁻¹². A direct independent sum on the two- and three-dimensional 1,200-site cases at widths 40 and 80 agreed within 10⁻¹⁰ relative on V. Finite differences confirmed the scaled derivatives within 2 × 10⁻⁶.

At width 80 and period 19,200 the unscreened curvatures were 3.99832, 1.99933, .000051 and −1.99917 for d=2 through 5. At d=4 the sign changed with resolution and box size. At d=2, width 40, V grew from .00856 to .01438 to .02022 on periods 1,200, 4,800 and 19,200. Dilation curvature alone would accept this case.

## Counterexample to unconditional selection

With μ=.001 in two dimensions, V at width 40 instead approached .00708. Positive μ bounds the inverse operator by 1/μ. The infrared divergence is absent, while the measured curvature was still +3.77. Even the nominal finite decimal tuning has a small residual gap. A short-distance correction to the microscopic law, a nonlinear neutral response, a finite periodic volume or a nonquadratic envelope can also change the hypotheses. This test therefore motivates checking the actual effective dynamics before making any dimension selection claim.

Run python3 run.py and python3 check.py with C++17. The protocol states the assumed reduction and measurements. The calculation is independent of charged mode, counter twist and source timing once the effective energy is prescribed.
