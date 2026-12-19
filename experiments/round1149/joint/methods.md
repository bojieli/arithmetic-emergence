# Joint refinement and reference choices

The main four combinations are R1132 + R1124 rest at h1 dt.05 (B), R1136 at h1 dt.025 (T), R1142 at h.5 dt.05 (S) and R1149 at h.5 dt.025 (J). The stationary h1 runs use ±6000 in z. The moving and all h.5 runs use ±7000. The observer always reads graph mode 2 at ρ=10, z=vt. The smaller h resolves the half-speed nominal path at grid points. The larger h interpolates every other point.

For each pair of phase histories, PCHIP maps moving phase to stationary age. Compute the discrepancy relative to the nominal elapsed duration √.75 times lab interval, over all integer endpoint pairs in 2000…8000 with nominal duration ≥1000. Underlying signed errors are aligned by common endpoints. Each difference is measured as maximum absolute and RMS over all qualifying intervals. Changing the order of inversion and phase combinations probes decoder nonlinearity.

Three predictions have distinct information sets.

1. The original forecast used the h1 dt.025 measured endpoint plus the R1142 frozen free phase shift at dt.05.
2. The early numerical transfer adds the checked R1142 free phase difference separately to rest and moving h1 dt.025 measurements before inversion. This predicts a −2.597 ppm endpoint and −11.600 ppm worst interval. It leaves every other feature of the nonlinear h1 phase intact.
3. The inclusion-exclusion prediction uses S+T−B at each physical sample. Comparing to J tests the mixed change of phase shapes. Form the equivalent combination directly in inverse ages to test the mixed change of clock errors.

The conditional tensor-product extrapolation with leading spatial order p and quadratic time error is

    (4·2^p J − 4 T − 2^p S + B) / (3·(2^p−1)).

Evaluate for p=4 and p=2 as sensitivities. With only two spacings and two times, unmodeled higher powers are not bounded. In particular, a term proportional to (h²−1)(h²−.25) or (dt²−.05²)(dt²−.025²) vanishes identically on the four grids while affecting the continuum limit.

The independent CPU reduction evolves the five coupled fields after multiplication of each displacement by r, odd extension at r=0 and spherical rather than cylindrical spatial differencing. It need only supply the stationary phase at physical radius ten. Its truncation error differs at finite h. radial.sh reproduces all auxiliary traces from the R1124 solver. joint.py uses them as diagnostics even if the full cylinder is ready. The quantities called age correction proxy in that program divide a small phase difference by the median unperturbed phase increment, then compare stationary intervals. The direct substituted-reference comparison reruns PCHIP using the actual moving trajectory.
