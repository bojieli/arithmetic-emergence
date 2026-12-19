# Changing the boundaries independently

All eight combinations of two transverse half-widths, 10 and 50 sites, were tested separately on the two initial slices, the first write B, and the second write A. The window and reads match the finite-core study. Only nonzero cases are discussed here to exclude success by always returning zero.

Keeping all three widths at 50 gave 16/16 through sampled tick 36, 8/16 at tick 48 and 0/16 at 60. Subtracting a separately prepared B-only response at each longitudinal position before squaring restored all 16 at every sampled time. This locates one source of failure in the measurement. The response still contains the answer.

Narrowing only A gave 16/16 at tick 1 and 8/16 at tick 2, with or without subtraction. Narrowing B alone gave no direct successes at any time. Subtraction then restored between 8 and 16 depending on time. Narrowing only the initial carrier gave no direct successes and just 4/16 at the final time after subtraction, zero at all earlier observations. The localized carrier also alters the interaction itself. A single correction for the first input cannot account for all failures.

Run python3 run.py with samples.txt. The first column encodes narrowing the carrier (4), B (2) and A (1) by adding these values. The second specifies subtraction. The remaining columns follow R64 core with a=−1 for B only. The paired measurement requires one extra evolution. Calculating both receivers on the same joint trajectory provides a matched comparison.
