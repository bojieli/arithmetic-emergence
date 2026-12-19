# R1059 · Which mass couples to the scalar field?

**The four profiles support a coupling given by the derivative of energy at fixed cycle action.** The derivative agrees with the integrated scalar source within .084 ppm in the discrete harmonic calculation. Holding the oscillation frequency fixed instead gives 10.7 to 130 times the energy. In unforced evolution the broad .414 profile exposes a separate failure mode. Its usual short cutoff creates a 1116 ppm source versus boost discrepancy, of which 1084 ppm comes from a changing internal dilation moment.

The classical periodic identity is established in [R405](../../round405/mass/report.md) and [R670](../../round670/boundary/report.md). [R686](../../round686/charge/inertia.md) and [R694](../../round694/boost/report.md) give finite-aperture inertia, and [R571](../../round571/sensitivity/report.md) uses cycle action to vary propagation speeds. Here I vary the vacuum amplitude independently of frequency, compare two thermodynamic constraints, solve the profiles again at half radial spacing and release the same four profiles into the nonlinear equations. [Protocol](protocol.md).

## Effective action and its assumptions

Use wave-speed-one coordinates, unit inertia and averages over labels and a rest cycle. For a differentiable branch of localized periodic orbits with angular frequency ω write θ=ωt, kinetic, gradient and potential energies T,G,U, and

    J = ∫⟨X_t X_θ⟩ = 2T/ω,     E = T+G+U,
    E−ωJ = G+U−T.

J is conjugate to shifting the entire time phase. It differs from the folded counter charge used in some harmonic diagnostics. On a stationary orbit, varying the last functional cancels the bulk profile variation by the field equation and phase integration by parts. The explicit frequency term is −J dω. For exterior scalar X≈ρ−Q/(4πr) the remaining spatial surface term is Q dρ, assuming the other fields have vanishing boundary work. Thus

    dE = ω dJ + Q dρ.

The microscopic scaling X(t,x) ↦ λX(λt,λx) at fixed wave speed leaves J unchanged and multiplies E, ω and ρ by λ. It gives ρQ=E. With spherical symmetry the period-averaged derivative of boosted total momentum is I=2T+2G/3. Integrated spatial stress vanishes for a finite-energy periodic orbit, hence I=E. For a slowly varying background with conserved action, negligible radiation, scale separation and a fixed shape branch, this supports a worldline term −∫E(J,1)ρ ds and local rest-phase frequency ρ ∂_J E(J,1). It requires the common kinetic law. A pulse can change the action or excite shape modes. This calculation does not show adiabaticity for any particular pulse or guarantee a periodic object exists.

## Independent variations of the harmonic equations

Use [R486](../../round486/mixed/report.md) N=4 profiles W=.407, mixed M and pure P at .394591845, and mixed .414, as loaded by R1039. Radius 500, radial midpoints, spacing .5. Differentiate the pinned system in ω and ρ. For the latter, write y=r(X−ρ) in the zero harmonic and use the force Jacobian applied to a uniform unit shift. Both solves include the change in the outgoing boundary matrix from its edge scalar via a scalar feedback equation. Compute the two independent columns of the derivatives of E and J, and form the fixed-J direction ∂ρ−(Jρ/Jω)∂ω. The energy derivatives use the analytic variations of kinetic energy, radial differences and potential. No charge estimate enters the variation. Checks by finite differencing these functionals along the same tangents are less precise due to cancellation.

| Profile | J | E | Q from force | (∂ρ E)ω / E | (∂ρ E)J / Q − 1 ppm | (∂ρ ω)J / ω − 1 ppm |
|---|---:|---:|---:|---:|---:|---:|
| W (`W.log`) | 27.04035 | 11.158504 | 11.158480 | 27.770 | <.001 abs | −9.42 |
| M (`M.log`) | 44.51887 | 18.169204 | 18.168993 | 11.628 | .0074 | −49.47 |
| P (`P.log`) | 44.69957 | 18.249851 | 18.249627 | 10.742 | .0838 | −58.61 |
| .414 (`414.log`) | 11.36962 | 4.719314 | 4.719314 | 129.865 | <.001 abs | −.40 |

The large constrained-frequency terms are ω(∂ρ J)ω, which would require changing the clock state. The independent ratio Eω/(ωJω) differs from one by at most .028 ppm. The close first-law check partly reflects the variational structure of the finite equations, whereas the scale derivative is sensitive to mesh error. None of these discrepancies is an uncertainty bound.

## Tail and residual checks

Compute Q by integrating the mean zero-harmonic force. The charge inferred from the imposed static boundary agrees within 10⁻⁹ absolute on the original profiles. For y=r(X−ρ), the radial gradient integral reduces to ∫|y′|²dr minus the edge value of |y|²/r. Continue only the mean static exterior, adding C=Q_edge²/(8πR) to energy and 2C/3 to the boost derivative at last midpoint R. Use centered differences of y between adjacent midpoints and the odd extension at zero. Outgoing higher harmonics cannot be continued indefinitely with finite energy.

| Profile | Q/I−1 without tail, ppm | Q/E−1, ppm | Q/I−1, ppm | Q/I−1 at .25, ppm | Unpinned retained residual | Omitted harmonic residual |
|---|---:|---:|---:|---:|---:|---:|
| W | 589.75 | −2.151 | −2.868 | −.717 | 7.3e−12 | 1.87e−5 |
| M | 949.80 | −11.609 | −15.478 | −3.874 | 4.2e−9 | 7.22e−4 |
| P | 953.24 | −12.244 | −16.325 | −4.163 | 4.5e−8 | 6.82e−4 |
| .414 | 250.45 | −.082 | −.109 | −.027 | 7.6e−12 | 2.09e−8 |

Halving radial spacing and solving Newton again reduces the charge-to-inertia discrepancy about fourfold. Residual norms are volume-weighted L² with phase and label averages for the original grid. The retained unpinned residual evaluates the balance after deleting the phase constraint, with the original discrete operator and outgoing ghost. The omitted residual uses the original cubic force through harmonic 12. Its orthogonality to all retained variations hides its effect in the first-law test. The approximation is not an exact solution.

## Unforced dynamics after release

[direct.py](direct.py) reconstructs the original .5-grid fields with cubic interpolation, extends the mean as 1/r, tapers harmonics ≥2 over 200–280 and all nonuniform components over 400–480. A separate release applies the shorter R494-style nonuniform cutoff over 80/c to 96/c as well. [evo.cpp](evo.cpp) integrates the unpinned nonlinear radial problem on 65 exact graph orbits with fourth-order spatial differences and RK4 through 384. The radius 950 boundary lies outside the continuum past cone. Use a half-cosine aperture χ falling from 1 to 0 over 300–400, w=−χ′. For p=X_t and g=X_r the direct instantaneous momentum derivative including the tilted rest time is

    Iχ = ∫χ ⟨p² + [g² + r(g X_tt + p ∂ᵣp)]/3⟩ d³x.

Compute Eχ and the integrated scalar source S separately. Add the initial static exterior estimate C=Q_edge² ∫w/r dr /(8π) to Eχ and 2C/3 to Iχ, calling these E* and I*. This is an aperture convention during release. With endpoint difference per time δ and temporal averages implicit, define

    D = −∫χ⟨(rg+X−1)p⟩,    H = ∫w r Π_rr,    Y = ∫w⟨(X−1)g⟩.

Then R680 and R686 give S−I* = −δD−4(H−C)/3−(Y+2C). The static exterior pieces cancel in this combination. Scores (`summary.log`) are ppm of E* with dr=.5, dt=.0625.

| Profile | S−E*, 0–384 | I*−E*, 0–384 | S−I*, 0–384 | S−I*, 192–384 | Short cutoff S−I*, 0–384 |
|---|---:|---:|---:|---:|---:|
| W | −2.225 | .003 | −2.228 | −1.283 | −3.286 |
| M | 1.004 | .013 | .991 | 10.391 | .993 |
| P | −3.641 | .017 | −3.659 | −13.441 | −3.635 |
| .414 | −.131 | .004 | −.135 | −.132 | −1115.955 |

For the short .414 launch the contributions are −1084.37, +19.73 and −51.32 ppm with residual .004 ppm. The static tail alone cannot correct a changing source. The wider release retains E*=4.71931 against 4.47039 on the short release. The large discrepancy therefore diagnoses the prepared state and finite window. It is not evidence for a different stationary scalar coupling. Halving dr from 1 changes the full-window differences by at most .241 ppm. Halving dt from .125 at dr=1 changes the wide differences by at most .013 ppm. No independent acceleration or two-body force is measured.

Run `sh round1059/charge/replay.sh` from project root. The .log files contain harmonic results and the .fine files the new radial solves. The .evo and .cut files give profile, dr, dt, short-cut flag, window start, E*, then ppm columns for S−E*, I*−E*, S−I*, the source and boost balance residuals, δD, H−C, Y+2C, Gauss flux minus S, potential charge minus S and integrated shell scalar velocity.
