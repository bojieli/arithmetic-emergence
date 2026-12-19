# Equal group speed leaves an ambiguity in the initial clock state

For each harmonic let the displacement be F cos θ with θ varying as kz, F=A exp[−(r²/W²+z²/d²)/2]. Set initial velocity to F(ω sin θ + uz cos θ/d²). The five phases are equally spaced by the internal angle a=2πj/5, j=1 or 2. Define N=π^(3/2)A²W²d, m²=(1−cos a)/4. Averaging over the five internal labels gives

    E/N = [ω²+m²+k²+1/W²+(1+u²)/(2d²)]/4 + A²(1−cos 2a)/(256√8)
    P/N = ωk/2+u/(4d²).

The quadratic averages follow from ⟨sin² θ⟩=⟨cos² θ⟩=1/2 and the weighted variance d²/2 of z. The cubic term vanishes by the five phases. The quartic term uses ∫F⁴/N=A²/√8. Momentum is the integral of minus velocity times axial derivative. Define M=√(E²−P²) for the continuum initial data. This counts the entire field, including energy traveling in the opposite direction. The recorded center only samples a small part of it.

| Initialization | P/E light | P/E heavy | M/rest light | M/rest heavy |
|---|---:|---:|---:|---:|
| Phase gradient alone | .444094 | .444311 | 1.0078785 | 1.0078190 |
| Corrected rate | .446896 | .447092 | 1.1180339 | 1.1180340 |
| Corrected rate and reduced amplitude | .446896 | .447092 | .99999966 | .99999995 |
| Contracted and advected | .447107 | .447173 | .99999999 | 1.00000000 |

All four have k=m/2 and nominal group speed 1/√5. R1174 uses ω=m. The others use ω=γm with γ=√1.25. Only the last uses d=W/γ and u=1/√5. As [shown earlier](../../round1115/cauchy/report.md), the contracted Gaussian omits the tilted nonlinear rest history. It is a rigid-carrier preparation.

## What the rescaling holds fixed

At u=0, both integrated momentum and single-mode rotation charge at launch are proportional to A²ω for fixed k,d,W and internal label. Reducing A by 1/√γ while raising ω by γ preserves both exactly. It also brings M within .4 ppm of its rest value. This does not preserve spatial shape relative to the contracted control, nor guarantee that the subsequent motion partitions the energy similarly. In particular the two forward amplitudes relative to rest for phase-only and reduced-amplitude rate correction are the arithmetic and geometric means of 1 and 1/γ respectively. Their close agreement is second order in γ−1. The unwanted backward component differs at first order.

The [calculation](budget.py) includes independent fourth-order derivative sums with the GPU radial quadrature. Results (`budget.log`) reproduce both R1174 launch energies within 10⁻⁹. These discrete measurements use a diagnostic stencil. They need not be exact conserved quantities under leapfrog. The fine-spacing check requires a fixed physical integration range. An initial fixed-point-count run truncated the tails and failed. The corrected calculation integrates to 1000 at each spacing.
