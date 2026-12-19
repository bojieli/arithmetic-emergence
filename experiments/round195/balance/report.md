# What is conserved when the phase tag changes?

The four independently measured phase-channel action changes sum to zero within 6.74×10⁻¹⁵ of the initial detector action across all 32 preparations. Initial leakage into the second and third channels is below 1.25×10⁻³² on that scale. A separate subtraction of integrated channel totals agrees with the sum of local differences to 1.10×10⁻¹³. The main residual uses local differences to avoid cancellation of large baseline values.

At d=20 in the full interaction, γ=.032, the positive tag changes by −5.88354×10⁻⁸ and the zero tag by +5.88345×10⁻⁸. The second and conjugate phases acquire +2.78×10⁻¹⁴ and +9.50×10⁻¹³ respectively. At d=32 the first two signs reverse. Across all couplings and stations the zero tag gains in 20 cases and loses in 12. The positive tag does the converse. The two other tags gain in all 32. Action has a sign and these observed signs need not hold in arbitrary preparations.

At .032 all eight dominant pairs compensate to within .0188% of the positive tag change. The ratio of the .128 to .032 changes for the two initially empty channels matches the fourth-power prediction 256 to within .195% in all 16 tests. R181's quadratic positive-tag estimate agrees within .0126% at .032 and .202% at .128. Its largest discrepancies at .256 and .512 are .811% and 3.30%. Two of four cases exceed 1% at the largest coupling.

The measured change of a controlled tag coexists with an exact conserved sum. The sum follows from the symmetric hopping update and Fourier orthogonality over the four initial phases. This tests repeatable coherent preparation. It supplies no microscopic particle-number interpretation for the tags.

Run `sh replay.sh` with Python 3 to recompute the balance and scaling tests from the archived initial and final records. The forecast coefficients come from R181. The CUDA evolution launcher is separate.
