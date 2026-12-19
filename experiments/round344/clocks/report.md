# The receiver limits a sixth-order stationary clock

The R344 free lattice closely follows the continuum positive-frequency dispersion on the smooth modes studied here. However, a common 5×5 spatial average introduces an additional second-order error in time readings. A single centered sample of the second magnetic harmonic removes most of that error. This is a stationary propagation and detector comparison. It neither tests time dilation nor applies a moving preparation.

## Resting comparison

Use d subdivisions, h=.2/d, period L, and wave vectors p=2πn/L. The Fourier data are fixed radial Gaussians of widths σ=.30,.45,.70 with |p|≤2π/5. At zero mean momentum, focus the exact positive branch at 14.35. Compare the center phase increments after t=10 with the continuum torus using the identical mode list and amplitudes. The reference maps monotonically to age by piecewise linear interpolation every .1 from t=8 to 20. The table gives the largest absolute age error over 86 samples through 18.5 for σ=.45 and L=60. Units are model times.

| d | Original point | R340 point | R344 point | R344 tile |
|---|---:|---:|---:|---:|
| 2 | .123995 | .013721 | 4.721×10⁻⁶ | .003886 |
| 4 | .030699 | .003386 | 7.647×10⁻⁸ | .000972 |
| 6 | .013617 | .001502 | 6.759×10⁻⁹ | .000432 |
| 8 | .007654 | .000844 | 1.206×10⁻⁹ | .000243 |

Across all 24 R344 cases, the point detector has a lower maximum error than the tile. The largest absolute difference between point and principal-only maximum age errors is 1.67×10⁻¹². Principal-only is an idealized comparison assigning unit weight to the lowest magnetic eigenmode. The physical point and tile readouts retain all five modes. The point assumes that the correct harmonic and center are available without noise. A spatially averaged continuum comparator would be appropriate for a different question about matched apertures.

## Why the two orders differ

For each microscopic phase b=hp, put t=4 sin²(5b/2). R344 uses J(t)=(1+κ)(t+t²/12+t³/90). Its primitive shift after filtering is u(b)=Σⱼ aⱼ exp[i(1−5j)b] with j from −3 to 3. Lagrange weights at 1/5 give Σⱼ aⱼ jⁿ=(1/5)ⁿ exactly for n=0,…,6. Hence u(b)=1+O(b⁷). The normalized transverse eigenvectors approach those of the zero-phase Harper matrix. The principal eigenvalue is simple, and the launch vector χ=(1,a,a,a,a), a=(√5−1)/4, spans that eigenmode at b=0. At a point with zero gauge phase, the weight on a normalized magnetic eigenvector v is ⟨v,χ⟩v₀. These weights sum to one. Spectral projection onto the principal eigenstate changes by O(|b|⁷), so at fixed smooth momenta the other modes contribute at most that order for bounded observation time.

The tile instead applies an extra transverse geometric factor. For the principal eigenvector at zero-phase shape this factor is

    [Σⱼ exp(i j bₓ)/5] [Σⱼ χⱼ² exp(i j bᵧ)/Σⱼ χⱼ²],

with centered indices −2,…,2. Its small-phase expansion is 1−bₓ²−5a² bᵧ²/(1+4a²)+O(|b|⁴). This changes the relative frequency amplitudes of a packet even when every individual plane wave is exact. Normalizing a single overall amplitude cannot eliminate it.

The spectral calculation diagonalizes a 5×5 Hermitian matrix per transverse wave vector, combines all three terms in Y and applies λ=Y−bₜY²+(2bₜ²−cₜ)Y³−.00004Y⁴ to the combined eigenvalue. The temporal phase comes from the trace of the exact four-step canonical transfer matrix. The R316 coefficients cancel lower-order terms in squared frequency, and J(4 sin²(x/2))=(1+κ)(x²+O(x⁸)). At fixed momentum the spatial remainder after division by the squared step is O(d⁻⁶). The first odd imaginary primitive-filter remainder has zero expectation on the real zero-phase eigenstate. Its real part starts at order eight. The computations retain the residual and do not suppress other magnetic modes. See the sibling full study for the global symbol and stability analysis.

## Reproduction and checks

Run `python3 run.py` with a system LAPACK implementation. Python packages outside the standard library are unnecessary. The program checks exact rational moments, the zero-phase gap, complex eigenvectors, completeness at the point detector, shell symmetry and enumeration against an independent integer count. The initial L36 momentum enumeration missed part of one transverse shell. The corrected code and all reported results include it. The point detector was introduced after the first tile result, as recorded in point.md. The raw complex disagreement in results.json uses the nearest earlier focus sample t=14.3 for amplitude normalization. The age calculation uses phase differences directly.
