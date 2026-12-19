# Predicting the sign of nonlinear focusing on the tuned carrier

[Round 87](../../round87/matter/report.md) found reduced spreading in an upper-band packet at high amplitude and increased spreading in a lower-band packet. We derive a weak-amplitude mechanism for the sign of that effect. The derivation came after seeing the finite-packet trend. The [prospective test](protocol.md) independently predicted frequency shifts in extended plane waves.

## A nonlinear coefficient fixed by the microscopic rule

Use F(u)=u(−1+0.2 log|u|) on the nonzero carrier, h=0.2, and the same checkerboard oscillation σUₜ as round 87. Write σ=(−1)^(x+y+w). On an infinite or compatible periodic cover let φ=qw+2πz/5−ωht, with z the five-valued arithmetic counter. For the lower branch let P=1 and for the upper P=σ. To second order in peak modulation α, expand the field as

    u = σUₜ + 2αP Re(p exp(iφ))
        + α²σ [b₀ + 2 Re(b₂ exp(2iφ))] + …

Here p, b₀ and b₂ depend on x modulo five and t modulo eight. The first Fourier coefficient is normalized to p=cell(x)/2 at t=0. Because F is odd, its second derivative changes sign on reversing the carrier. Since P²=1, the second-order forcing lies in the checkerboard branch for both launches. This is why the average and double-frequency components must both enter the prediction.

Let Dₘ(ω) be the linearized residual of the mth harmonic, after removing its phase and parity factor. It acts on 40 complex values. Its terms are

    [exp(−imωh)v(t+1) + exp(imωh)v(t−1) − 2v(t)] / h²
      + [Lₘ − F′(Uₜ)]v(t).

In this notation Lₘ already includes the parity choice. Without the checker factor the spatial operator acting on x residues is

    L v(x) = [λ(mq)+κ(4−2 cos(2πmx/5))]v(x)
             − κ[v(x−1)+v(x+1)],
    λ(q) = 4κ sin²(q/2)+4 sin²(5q/2).

With the factor it is replaced by 12(1+κ)I−L. The time operator is periodic and Hermitian. Solve

    D₁p = 0,
    D₀b₀ = F″(U)|p|²,
    D₂b₂ = F″(U)p²/2.

We have F″(U)=0.2/U and F‴(U)=−0.2/U². At order α³ the resonant source in the first harmonic is

    R = F″(U)(p b₀ + conjugate(p)b₂) + F‴(U)|p|²p/2.

The residual must be orthogonal to p to avoid a secular first-harmonic term. This gives the frequency expansion and coefficient

    ω(α) = ω(0) + gα² + higher orders,
    g = ⟨p,R⟩ / ⟨p,(∂D₁/∂ω)p⟩.

This is a formal weak-amplitude calculation. It does not prove existence of an exact periodic nonlinear family.

## Test using extended plane waves

Use q=2π/40 so that d=w+8z modulo 40. The tuple of x modulo five, d and checker parity closes exactly under the original nonlinear update and samples the entire plane-wave preparation. The CPU solver propagates the 400 real values directly. It uses no frequency-shift correction in the evolution or the initial phase. We predict the shift from the calculation above and measure it over 2048 ticks by the slope of the fundamental phase after removing the linear frequency.

At amplitudes 0.25, 0.5 and 1, including the computed second-order terms on both initial slices yielded frequency-shift coefficients within 0.0147% of 7.974735 × 10⁻⁶ on the lower band and 0.0312% of 2.380353 × 10⁻⁶ on the upper band. At amplitude 4 both discrepancies remained below 0.38%. Omitting the second-order terms on launch produced discrepancies of 4.31–4.78% over the same observation duration. A calculation using only the direct third derivative gives about 61% and 60% of the full coefficients respectively. The cascade through induced additional harmonics is quantitatively important.

## Consequence for a slowly varying packet

At q=0.16 the calculated coefficients are 7.874 × 10⁻⁶ on the lower branch and 2.374 × 10⁻⁶ on the upper. Both are positive. The two branches have opposite curvatures Dᵢ=∂²ω/∂kᵢ². The lower branch gives +1.105 transversely and +0.085 axially. The upper gives −0.292 and −0.214.

For a broad, weak packet the candidate envelope equation in the frame moving with the group velocity is

    i ∂ₜa = −½ Σ Dᵢ ∂ᵢ²a + g |a|²a.

A Gaussian with peak α, width s, zero initial phase curvature and density |a|² has initial variance s²/2 on each axis. Integrating by parts in the envelope equation gives its initial second derivative

    d²⟨xᵢ²⟩/dt² = Dᵢ²/s² + Dᵢg α²/2^(3/2).

The nonlinear term increases spreading on the lower band and competes with it on the upper band. The two terms balance at αs≈590 transversely and ≈505 axially on the upper branch. These estimates differ even before accounting for higher orders. A zero initial second derivative does not imply a stationary profile. High-amplitude launches can violate the small-amplitude expansion, and their preparation does not include the plane-wave second-order correction. This estimate motivates a range of scales for testing confinement. It is not evidence for a bound particle.

## Replay

Run sh replay.sh with Python 3 and a C++17 compiler to regenerate the coefficient calculation, all 20 nonlinear plane-wave launches and the recorded results. The direct solver in plane.cc uses a different representation from the linear harmonic solver in coefficient.py. Both use the same microscopic recurrence.
