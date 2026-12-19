# Can the resting clock and the massless wave predict moving clocks?

This is an exploratory reanalysis of R250/projector, with the outcome expected from its limiting formulas. No fresh independent realizations are claimed. The moving observations do not enter calibration. The experiment compares **fractional frequency responses at fixed momentum**. It does not measure a trajectory.

## Necessary condition

In one isotropic static weak metric with no time-space mixing, fixed local rest masses and minimal coupling, the dispersion at a given field value B must be expressible as

    Ω²(B,p) = A(B) m² + D(B) c²p²,     A(0) = D(0) = 1.

The rest frequency m is in angular frequency units. Write s = −∂ log Ω / ∂B at zero. Differentiating gives

    s(p) = f s(rest) + (1−f) s(light),    f = m²/Ω²(0,p).

This also holds on one axis for a diagonal metric with unequal spatial coefficients when the light probe uses that axis. Divide each comparison by its own rest slope. This relaxes universality by allowing each species a separate rest calibration. At finite spacing use the actual free frequency ratio for f. The equation is a continuum target, so neither the free dispersion nor the instrument is expected to obey it exactly at finite spacing.

At resolution 64 the nonlinear finite-difference records for the split rule give 0.183971 and 0.194407 against forecasts of 0.999988 and 0.999983. Absolute errors are 0.816017 and 0.805577. The largest discrepancy for either uniform control is 0.000039. The independent derivative calculation on the same model gives split errors of 0.816029 and 0.805591. A very small neutral response makes the short-law finite difference inaccurate relative to itself. It remains small relative to the massive rest response. See results.json for resolutions 8, 32 and 64.

## Why a larger box cannot reconcile the three limits

Write b=v²/c² and ℓ=s(light)/s(rest). In the smooth dilute scalar binding calculation let R be the moving response divided by the rest response. Relative to the desired slowing the binding magnitude scales as [R/(1−b)]⁴. This scaling requires the specific scalar exchange and weak bound-profile approximation in R237 and R250. It is not a relation implied by the metric alone.

For a tolerance τ on that magnitude and nonnegative response, R ≤ (1−b)(1+τ)^(1/4). Therefore the shared metric prediction minus the observed R is at least

    b ℓ − (1−b)[(1+τ)^(1/4)−1].

At 0.9c, τ=.01 and ℓ≥.99 the discrepancy must exceed .8014. The projected interaction gives both desired limits precisely by violating this metric test. This bound does not assume that the interaction is a convex mixture or that the counter is small. The restrictions on the binding calculation matter. Tensor-mediated binding, extra dynamical fields, altered kinetic terms, and nonminimal couplings require independent analysis.

Run python3 -B test.py in this folder after extracting the whole research archive. The script loads R250's two response sets, evaluates the unperturbed transfer angle and records all 36 comparisons. The final assertions are regression checks selected after the exploratory calculation.
