# R1162 · Which phase harmonics protect a cyclic launch?

Predicted fractional powers ordered by added harmonic k=1,…,(N−1)/2. The first entry means a pure first harmonic. Sent to R1163 before running solvers here.

    11    9 4 2 2 1
    13   11 5 3 2 2 1
    15   13 6 3 2 1 2 1
    17   15 7 4 3 2 2 2 1
    19   17 8 5 4 2 2 2 2 1

Use homogeneous real site recurrence, charge from consecutive site vectors without integrating torque, zero phases with equal amplitudes rotating clockwise, fixed first mass as in R1160, nearest-neighbor, dt=.05, T=100. Launch A=.009208151015845567 divided by 2^j. For all 35 entries test j=9,10. For (11,3),(13,3),(15,5),(17,3),(19,1),(19,2),(19,4),(19,7) also j=13,14 and the latter pair at half step. Run 140 decimal digits and repeat (19,1),(19,7) j=14 dt=.05 at 170 digits. Expect log2 ratios within .1 of predictions on final pair, compare j=9 to 10 separately when refined. Require precision agreement to relative 1e−12. Any discrepancy will be retained and investigated.

Predictions come from minimizing the sum of shortest signed cyclic word lengths for four mode indices whose signed representatives total N. This gives a lower bound on the degree of fractional change after subtracting two. Possible cancellation needs checking especially when the minimal wrapping quartet originates from launch labels summing to zero, or has negative labels.
