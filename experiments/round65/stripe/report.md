# Which boundary contaminates the detector?

Both initial slices and both writes have the same transverse mask. The uniform case, a taper along x alone, a taper along y alone and a square taper were tested at L=25 and 50 on two transverse sizes. Each nonzero count is out of 16 per time. W uses 300 sites throughout. The angular calibration and times are as in R64 core.

With only x tapered, the first input alone remains periodic in y with period five. The field evolution respects this translation. All five detector lines see the same cosine projection and the first Fourier coefficient vanishes. The largest measured B-only magnitude was below 8 × 10⁻¹⁷. Tapering y alone gave peak magnitudes .191 and .0118 for L=25 and 50. This explains why where the pulse ends matters.

With L=50, tapering only x preserved every nonzero reading at every observation. Tapering only y gave the same direct success counts as the square, 16 through tick 36, eight at 48, zero at 60. With L=25 the y taper again reproduced the square's counts. The x taper recovered every nonzero case except eight at tick 48. Suppressing leakage does not guarantee preservation of the mixed signal. Changing both transverse sizes from 150 to 300 left all these counts unchanged.

Run python3 run.py using samples.txt. The first column combines flags for y taper (1), x taper (2), width 25 (4) and larger grid (8). The remaining fields match R64 edge. The untapered configurations at either width are repeats.
