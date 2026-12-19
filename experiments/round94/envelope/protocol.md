# Predicting packet motion from a nonlinear plane response

The simpler additive shift in round 93 missed the phase of most concentrated packets. The width 7.5 doubled-duration trials also showed spreading of the tail. Freeze this variant before any width 9.5 doubled-duration strong-amplitude observations. Those cases in round 90 are the primary test. Earlier cases are development checks.

Use the bare upper plane shifts of round 91 scaled by g(.16)/g(2π/40). Interpolate the measured shift as a piecewise linear function f of intensity I=α², including (0,0). Predictions crossing α=160 are outside the calibrated domain and count as failures. Assume a Gaussian variational approximation for the nonlinear envelope, preserving norm over three dimensions. The width coordinates are sx=sy and sz, with zero initial derivatives and equal initial values s. The instantaneous peak intensity is α²s³/(sx²sz). Let V(I) be the integral of f from zero to I, μ the Gaussian-density-weighted mean shift and P the mean of f−V(I)/I under the same weight. Then use

    sᵢ″ = Dᵢ²/sᵢ³ + 2DᵢP/sᵢ,
    θ′ = Σ Dᵢ/(2sᵢ²) + μ + 3P/2.

Initialize θ=0. This is a deliberately restricted effective description. General packets can deform or radiate. Predict final transverse and axial width ratios and whole-window residual phase slope with exactly the same Floquet parameters as round 93. Require both final width ratios to within 0.10 and the phase slope to within 0.001 in each primary case. Compare the cubic and free-envelope alternatives, including any modeled collapse or domain failure. Report all cases, comparing phase with the same measured-center geometric phase removal as in round 93. No fitting to packet trajectories.
