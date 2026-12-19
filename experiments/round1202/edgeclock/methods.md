# Methods and weak-limit calculation

## Completed equations

All coordinates are on the periodic interval [−160,160). In code x=X−1 denotes displacement. On the five-cycle, D=(shift−I)/√8 and M=DᵀD. Each label follows the same directed physical difference G, with g=GX on bonds. The density summed over the five labels is

    (‖Ẋ‖²+B‖g‖²+‖z+F‖²+‖p‖²)/2 + ‖D(X²)‖²/8,
    F=D(g²)/2.

The vacuum offset in the site potential cancels exactly after applying D. A kick updates Ẋ from stress g⊙(B+Dᵀ(z+F)) and the negative site gradient. It also updates p with −Ω(z+F). A drift advances X and z with velocities Ẋ and Ωp. Compose kick-drift-kick second-order maps with fractions α,1−2α,α, where α=1/(2−2^(1/3)). Use dt=h/8, and dt=h/16 for selected refinements. Mode 0 drops the edge system, 1 prepares z=−F,p=0, 2 uses z=p=0 and 3 prepares z=−F,p=−D(g⊙GẊ)/Ω. Unit-time norms in leading.csv compare each run to the homogeneous solution at the same mesh. For mode 1 we subtract the leading oscillations of [R1201](../../round1201/slow/report.md). Mode 3 needs only the nonoscillating correction p≈−F′(t)/Ω. For mode 2 residual columns merely use the same subtraction as mode 3. No small mismatch theorem is assumed for mode 2.

The initial field has amplitude envelope A exp(−γ²x²/(2W²)), with x now the spatial coordinate. Its carrier is cos(2πj/5+k₀x). Set k₀=γmv/B and m²=(2−2cos(2π/5))/8. Launch velocity is the same envelope multiplying γm sin(2πj/5+k₀x) + vγ²x cos(2πj/5+k₀x)/W². At rest take v=0, γ=1. A Gaussian is not exactly periodic, but the uncontracted amplitude at the ends has the factor exp(−88.89), and no continuum endpoint signal traveling at c=√B could reach the detector before T=60.

Ten-point Lagrange interpolation in space samples the first complex harmonic ∑ⱼ (Xⱼ−1) exp(−2πij/5)/5. Its unwrapped negative argument, relative to launch, is the indicated phase. Direct phase differences use a cubic spline of rest phase at proper time. Age inversion uses monotone piecewise cubic Hermite interpolation of time as a function of rest phase. The sampled inverse is not identical to evaluating the inverse of the phase spline. The diagnostic inv_sens compares a cubic spline inverse. Local energy uses node-centered cells clipped to the aperture [vt−24,vt+24], assigning each forward bond to its left node. Aperture quadrature has a half-cell convention and is used only as a localization diagnostic.

## Free dispersion

Use Gaussian Fourier weight with axial wave number k=k₀+δ and variance of δ equal to γ²/W² for the moving launch, 1/W² for the rest launch. Let Ω=√(m²+Bk²), Ω₀=γm, and d=Ω₀+vδ. At t=0 the complex carrier's time derivative is −id times its displacement in Fourier space. Thus the exact first harmonic on the path x=vt in the linear problem, scaled to one at launch, is the Gaussian expectation

    E[ (1+d/Ω) exp(−i(Ω−vk)t)/2
       + (1−d/Ω) exp(+i(Ω+vk)t)/2 ].

[free.py](free.py) uses 192 Hermite nodes and checks against 128. The reference is an infinite-line Gaussian, separate from the finite periodic evolution. The forward-only diagnostic drops the second term in each of the two signals before phase inversion.

At fixed t use Ω=Ω₀+vδ+Bδ²/(2γ³m)+O(δ³). The backward weight is Bδ²/(4γ⁴m²)+O(δ³). By Gaussian symmetry, odd powers in the Taylor expansion integrate to zero. Extracting exp(−imt/γ), the moving signal through order W⁻² becomes

    1 − iBt/(2γmW²) + B[exp(2iγmt)−1]/(4γ²m²W²).

The analogous rest expression uses γ=1 and t replaced by t/γ. Forward dispersion contributes the same imaginary shift in both. Taking the difference of negative arguments yields the oscillatory expression in the [report](report.md). The O(W⁻⁴) remainder is uniform on every fixed bounded time interval by Taylor expansion with Gaussian moments. For finite W the coefficients may grow with the interval. In particular backward envelope separation matters when vT is comparable with W. [wide.py](wide.py) checks the powers by doubling W from 768 to 1536. The full phase difference has observed power 1.99966, the remainder after subtraction 3.99771 and the forward-only phase difference 3.99984.

For the actual boost of the evolving continuum solution the chain rule requires sampling rest data at t′=−γvx/B, x′=γx on the lab launch slice. A rigid temporal rotation fails to include propagation and deformation on that slice. The leading free discrepancy is not a fundamental limit on the clock law for correctly prepared data.

## Reproduction

Run bash replay.sh for hash checks, the archived pair comparisons, weak Fourier quadrature and convergence checks. To regenerate all records, work in a fresh copy of this directory without the data directory and set SOLVE=1 when invoking replay.sh. The full path uses clang++, NumPy and SciPy and up to four CPU workers. The archive keeps compact observations and final field differences. Both denser temporal checks and leading edge norms are regenerated directly from clock.cpp. The separate edgecheck.py uses adaptive DOP853 in y,p and the measured shift cancels most of the common time-integration error.
