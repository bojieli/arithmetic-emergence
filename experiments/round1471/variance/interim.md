# Five measurements favor a quadratic fit under independent noise on seed 3301

Section 7. At h=1, dt=.125 the theoretical independent noise gain including target error is 3.796 for the five-point quadratic, 4.472 for the .01 pair and 23.126 for the five-point cubic. The previous three rules reproduced R1470 exactly. Polynomial and minimum norm checks passed.

At independent low noise the maximum detector endpoint errors are .001688, .001787 and .005838 respectively. At high noise they are .006911, .008890 and .070944. The cubic misses at least one high-noise classification. In the shared low-noise comparison the cubic instead wins among these three at .00000277. The quartic remains the most accurate with shared noise on this seed.

The comparison changes with the measurement assumptions. Wait for the other directions before selecting an estimator. A lower gain alone does not prove a better prediction of a nonlinear response.
