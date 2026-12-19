# R1198 · Can a neutral standing wave amplify the high-frequency branches?

**Yes on a finite grid.** A standing wave with 12 sites per wavelength drove an edge-dominated perturbation to 1.08254 times its amplitude per period. The strain and rate lie within the [R1191](../../round1191/oblique/report.md) common frozen speed region. This resonance disappeared below numerical resolution after refinement. In the same high transverse wavenumber sector the physical Floquet exponent is bounded by C exp(−c/h) for small h. A separate low-frequency resonance persisted through all four grids. The maximum speed and parametric amplification answer different questions.

## Exact background and linear problem

Use the [R1197](../../round1197/variable/report.md) compensated lattice with B=.95, c=√B, spatial step h=2π/N, r=Ωh fixed, and μ=(5+√5)/8. The neutral wave

    aⱼ(t) = A cos(j₁h) cos(νt),     ν = 2c sin(h/2)/h,    A=.45

is identical on all labels and has zero edge fields. It solves the full nonlinear equations because the internal differences annihilate label constants and a solves the free discrete wave equation. Its strain sᵢ=Δᵢa/h has norm ≤.45. All rates used exceed .44575390. The frozen principal group speeds therefore stay at or below c. There is no external drive. Linearization neglects depletion of the background by the perturbation.

Use physical time, unscaled forward differences Δᵢ, and displacement vector Q=(u,y) in the unit-mass lattice coordinates of R1188. On a spatial Bloch fiber with period N along the wave and any transverse wavevector, the full contrast equation is

    h² Q̈ + K(t)Q = 0,
    ⟨Q,K Q⟩ = B‖Δu‖² + Σᵢ‖r yᵢ+√μ sᵢ Δᵢu‖² + μh²‖a u‖².

All coefficients of K have temporal harmonics at most two. For constants independent of mesh and fiber, with RQ=(Δu,y),

    c₀‖RQ‖² ≤ ⟨Q,K Q⟩ ≤ C(‖RQ‖²+h²‖Q‖²).

The lower bound uses r>0 and bounded strain to recover y from the completed square and Δu. At any transverse lattice wavenumber bounded away from zero on the torus, ‖Δu‖≥d₀‖u‖, so K≥κI uniformly. This means a gap from zero, with no gap between positive-frequency branches required.

## Uniform energy estimate

Set E=‖h Q̇‖²+⟨Q,KQ⟩+h²‖u‖². Differentiation cancels the acceleration terms. The strain derivative in the square is bounded by C‖RQ‖². The site derivative is bounded by Ch²‖u‖² and the extra term by 2h²‖u‖‖u̇‖. Thus |Ė|≤CE in physical time. This precludes rates diverging under refinement and bounds finite-time transients independently of h. The added term retains control at zero crossings of the background. This estimate alone allows finite nonzero physical growth.

## Floquet bound including longitudinal sectors

For any multiplier use Q=e^(αt) Σₙ qₙ exp(iσₙt), σₙ=β+nν with |β|≤ν/2. The real exponent α is bounded uniformly by the energy estimate and periodicity. The coefficients are smooth and the Fourier equations are

    (Kq)ₙ + h²(α+iσₙ)²qₙ = 0,

where K now denotes the self-adjoint block convolution of bandwidth two. Normalize Σ‖qₙ‖²=1. Pair with sign(σₙ)qₙ and take the imaginary part. Only pairs straddling zero, including zero itself, contribute from K. They have |n|,|m|≤3. The individual K blocks are bounded in form by C times the product of the norms (‖Rq‖²+h²‖q‖²)¹ᐟ², directly from the square. Hence

    2h²|α| Σ |σₙ| ‖qₙ‖² ≤ C Σ_{|n|≤3} (‖Rqₙ‖²+h²‖qₙ‖²).

The right side is O(h²). To see this use wₙ=(1+|n|/L)⁻¹ for a large fixed L. Pair the equations with w²q and take real parts. Replacing Re⟨w²q,Kq⟩ by ⟨wq,Kwq⟩ costs at most

    (C/L²) Σ wₙ²(‖Rqₙ‖²+h²‖qₙ‖²).

Indeed the symmetrized difference has factor (wₙ−wₘ)²/2≤C wₙwₘ/L² whenever |n−m|≤2. Absorb the gradient and edge error into the lower bound. The remaining frequency term is bounded by h² supₙ(wₙ²σₙ²)≤C_L h². This proves the stated estimate near zero.

Consequently |α|≤C h if a fixed positive fraction of the squared displacement norm is in temporal harmonics |σₙ|≥δ/h. The same holds if Σ‖Rqₙ‖² is bounded below. Indeed the unweighted real identity gives h² Σ σₙ²‖qₙ‖²≥c₀ Σ‖Rqₙ‖². The equations and bounded K give h⁴ Σ σₙ⁴‖qₙ‖²≤C. Together they force a positive high-frequency fraction by Cauchy–Schwarz. This includes a nonvanishing fraction in the edge coordinates or in displacements with spatial lattice wave number bounded away from zero. It also covers optical modes with high temporal frequencies at small spatial wave number. The normalization is on the periodic part of the displacement. A predominantly low-frequency Floquet mode may have small high-frequency sidebands sharing its growth rate.

## Stronger estimate on gapped fibers

When K≥κI, choose J=floor(δ/h) with δ small enough that h²σₙ²≤κ/2 on |n|≤J. The Fourier equations restricted to that interval have a matrix A with Hermitian part ≥κ/2, norm ≤C and bandwidth two. The forcing from omitted coefficients is supported on the outer two indices on either end and has bounded norm. With γ>0 small and fixed, ‖I−γA‖²≤1−γκ+γ²C²<1. In

    A⁻¹=γ Σ_{m≥0}(I−γA)^m

the first floor((J−5)/2) powers cannot reach |n|≤3 from that forcing. Thus the low harmonic amplitudes there are O(exp(−c₁/h)). The sign identity and the positive high-frequency fraction proven above yield |α|≤C exp(−c₂/h), absorbing polynomial factors in the exponent. Crossings of positive-frequency branches have no effect on this argument. No claim of exact stability or absence of narrow resonance intervals at finite h follows.

## Numerical evidence

The [primary experiment](protocol.md) used periodic longitudinal data and one transverse Fourier component. The unstrained transverse edge oscillator decouples. [Direct integration](check.py) propagates all coordinate and velocity basis vectors of the remaining 4N-dimensional system over 2π/ν. Growth is log spectral radius divided by the physical period. The low-frequency fiber is selected by B[2 sin(k⊥/2)/h]²=ν²−μA²/4, matching the longitudinally constant mode's mean squared frequency to ν² before spatial mixing. Here k⊥ is in lattice units. The actual evolution includes the spatial mixing and the full on-site curvature.

| N | Low-frequency growth, r=.5 | Growth at k⊥=1.5, r=.5 |
|---:|---:|---:|
| 8 | .01187505 | <3×10⁻¹⁵ |
| 16 | .01167300 | <3×10⁻¹⁵ |
| 32 | .01161650 | <3×10⁻¹⁵ |
| 64 | .01160628 | <3×10⁻¹⁵ |

The last column is at numerical precision. The low-frequency rates agree within 5×10⁻¹³ under tightening the solver tolerance from 2×10⁻⁹ to 10⁻¹¹. At N=64 the unstable multiplier was 1.07772131 and the longitudinal mean contained 99.992% of the initial u norm squared. The trend suggests a finite physical instability, without a proof of its continuum limit.

A [follow-up scan](scan.py) tried Ω/ν from 1 through 1.1 by .01 at N=12 with k⊥=1.5. Four points from 1.01 through 1.04 had resolved growth. The largest, at Ω/ν=1.03, gave r=.5196671371, physical exponent .01216313 and multiplier 1.08254140. The launch carried 94.73% of its bare energy in y, measuring the oscillator kinetic and uncoupled spring terms relative to those plus u kinetic and B gradient energy. This diagnostic omits coupling and site energy. The reciprocal multiplier product differed from one by less than 5×10⁻¹⁵. Tightening tolerance to 10⁻¹² preserved the rate. Holding r and the transverse lattice wave number fixed at N=24 and 48 gave absolute rates below 2×10⁻¹⁵. At the coarse resonance the exchange and background frequencies are comparable. At fixed r their ratio diverges with refinement.

Replay with `sh replay.sh`. See primary data (`check.log`) and scan (`scan.log`). These numerical witnesses use Bloch modes. The strict multiplier excess also persists in a neighborhood by continuity. The results concern infinitesimal perturbations and periodic backgrounds. They do not imply nonlinear runaway, or change the finite-time exterior speed bound.
