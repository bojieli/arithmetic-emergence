# A common moving clock response costs a common source per energy

The [positive one/four interaction](../../round128/control/report.md) gives the scalar boost prediction on the tested low branches. In the limiting model, a wave moving at .9 times the neutral speed has **19% of the rest source per unit energy**. Its source per fixed action is 43.59% of the rest value. The fractional shift of its comoving phase tends to the same value as at rest. Gapless neutral radiation loses its direct source in this limit, although it still carries energy.

These are three different measurements. The earlier [full-edge law](../../round125/active/report.md) gave a common weak-wave source per energy and failed this scalar boost test. The revised law changes which quantity can be common.

## Exact finite-sampling test

Use K = K₀ ε², H = 1+K₀−K, K₀ = .20890894205, with .2 ε as the macroscopic length and time step. Let L_j denote the positive Laplacian made of forward and inverse j-step moves on all axes, including counter shifts. The bare Laplacian is L = K L₁ + H L₅. Only the bond energy changes, using

    D = K (.8 L₁ + .2 L₄).

Keep P the counter average, Q = I−P, T = I−L/C, J = Q+TP, and C = 12(1+K₀). The added potential is −γ Σ b(S) M_D(v) + Σ S⁶/6 with S = TPd, v = Jd, b(S) = S/√(ε²+S²) and γ = .001. Each incident bond contributes half its weighted squared difference to M_D. The exact acceleration from the addition is

    γ {TP[b′(S) M_D(v)] + J B_D(b,v)} − TP(S⁵),

where B_D sums the link differences multiplied by the link weights and both endpoint b values added together. The spatial integral of the direct source is nonnegative, while the local restoring term can counteract it. The quartic to sextic change does not affect this quadratic response near zero.

Take a complex free spatial mode χ with L eigenvalue λ. Its counter filter factor j is 1 on charged modes and 1−λ/C on neutral ones. Let dχ = (χ,Dχ)/(χ,χ). The four-tick complex waveform a has a₀ = 1 and a_(n+4) = exp(−iθ)a_n. Use unit-mean temporal soft vector e. The positive action energy is ωI with ω = θ/(.8ε), using the symplectic normalization derived in R125. The direct scalar source conjugate to a unit normalized displacement divided by this energy is

    R = 4 γ (.2)² j² dχ mean(e |a|²) / [θ Im(a₋₁)]
      = R_full dχ / λ.

Replacing λ by dχ affects the numerator only. The temporal waveform and energy still use λ. In a weak uniform neutral field Φ the diagonal variation of the spatial eigenvalue on tick n is −2γ j² dχ e_n Φ. Differentiating the four-tick transfer gives R = −∂Φ log ω at fixed momentum. This diagonal formula applies to the tested branch within its symmetry sector. For arbitrary unresolved degeneracies one must first diagonalize the perturbation in the degenerate subspace.

The code evaluates dχ as a quadratic form. It does not require L and D to commute. For example, the faithful r = 1 harmonic of modulus 25 at ε = 1 has a resting ratio .000843912, compared with .001000727 for r = 1 at modulus five. The two agree to better than one part in 100,000 at 1/128. The equality of all resting harmonics at finite spacing cannot be assumed.

## What is lost in the low-energy limit?

For modes in the kernel of the fifth-step Laplacian, the fourth move acts as the inverse unit move. The weighted combination preserves the relevant internal difference energy. At fixed slow momentum q, the fifth-step term still supplies the leading visible gradient energy in L. It no longer contributes to D. For a charged low branch with rest frequency m,

    ω² → m² + c² q²,
    dχ/λ → m²/ω² = 1−v²/c².

With g = γ mean(e³)/mean(e²) = .00100000617946 and Γ = 1/√(1−v²/c²), the resulting source per energy is g/Γ². The energy at fixed action grows by Γ, leaving total source at that action reduced by 1/Γ. In contrast the comoving phase rate ω−vq is m/Γ. Its fractional response at fixed velocity is Rω/(ω−vq) → g, because the momentum variation cancels in the Legendre transform. These relations use wave energy and action on the positive-frequency branch. They do not establish universal acceleration of localized bodies.

For a gapless neutral mode with wave number k = .2 ε q, the interaction eigenvalue is 4K[.8 sin²(k/2)+.2 sin²(2k)]. The ordinary eigenvalue is 4K sin²(k/2)+4H sin²(5k/2). Consequently

    R_neutral/g ~ [4 K₀ / (25(1+K₀))] ε².

At q = 1 the measured symbol ratio R_neutral is 3.03234 × 10⁻⁵ at ε = 1, 4.32319 × 10⁻⁷ at 1/8 and 1.68759 × 10⁻⁹ at 1/128. At the finest of these scales the old law gives .000999996. A wave whose energy is carried entirely by smooth visible gradients and time variation thus fails to generate the same direct scalar field as resting matter. No massless comoving clock is invoked.

## Moving waves and common fits

The matched R125 low sweep covers harmonics 1 and 2 at modulus five, 1 and 5 at modulus 25, and the gapless neutral branch. Use q = 0, ±.25, .5, 1 and 2, omitting the neutral origin. At ε = 1/128, r = 1 at modulus five gives .001000006 at rest and .000151544 at q = 1. The old coefficients are .001000006 and .001000006 to the shown precision. The best common relative-error fit over the revised charged sweep misses by 91.80%. Adding the neutral modes drives the error above 99.99%. The minimax measure for extreme positive ratios l and u is (u−l)/(u+l).

The separate ε = 1 high-frequency scan includes checkerboard partner modes. Their unit-link Rayleigh quotient changes from d₁ to 12−d₁, while the fourth-link quotient is unchanged. Even restricting to charged modes the best common fit misses by 81.88%. Neither 1% nor 5% universality survives these moving and finite-frequency tests.

An independent fixed-velocity sweep uses all five axial representatives for both modulus-five harmonics and speeds 0, ±.5, ±.68 and ±.9 times the measured neutral speed. The momentum origin is the zero-velocity point on the corresponding branch. At ε = 1/8, 54 of 70 targets lie inside the search interval. All 70 are reached from 1/16 onward. At ε = 1/256, the worst relative deviation from g/Γ² is 5.84 × 10⁻⁵, from the fixed-action prediction 1/Γ it is 2.97 × 10⁻⁵, and from the common comoving coefficient g it is 2.00 × 10⁻⁵. For the unshifted r = 1 representative at .9c the corresponding measurements are .000189999314, .43588817 and .00100000415.

## Real-space validation

The 93 four-tick microscopic checks use the full nonlinear affine recurrence, the sextic restoring force and no imposed source. The W period is 40/ε for nonzero momentum, with a single turn of either sign. The initial symplectic action is measured from a spatial phase shift and projected momenta of the two launch slices. The direct acceleration is integrated independently by summing positive edge squares. The summed Wronskian balance also includes the restoring term.

At normalized amplitude .001 the worst direct ratio error against the quadratic prediction is below 4.00 × 10⁻⁷, and at .01 it is below 4.00 × 10⁻⁵. The maximum relative balance discrepancy is 3.11 × 10⁻⁵, larger because the summed deviations nearly cancel in the weakest neutral case. All physical deviations stay below .054. These checks are over one cycle and do not bound long-time growth.

For a separate derivative test, gradient.py extracts the very same force implementation and contracts it with a mixed perturbation. It differentiates an independently assembled forward-edge energy by centered differences. Twelve cases cover both moduli, ε = 1, 1/8, 1/128 and both inclusion and omission of the local sextic term. At step 10⁻⁵ the maximum relative discrepancy is 2.23 × 10⁻⁹ or less. The omission control ensures that the restoring term does not mask an incorrect interaction gradient.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py`, `python3 gradient.py` and `python3 velocities.py`. A C++17 compiler and standard Python library suffice. modes.json records the symbol comparisons, checks.json the direct dynamics, grad.json the energy derivatives, and velocities.json the speed-matched sweep. raw.txt contains case, microscopic action, averaged direct source, restoring term, measured Wronskian rate and peak. The full-edge comparisons are evaluated on the identical free modes at quadratic order.
