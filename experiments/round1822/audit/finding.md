# Independent calculation of the new Section 7 figures

The first versions of the R1819 and R1820 late-time scripts included the last 100 and 50 units respectively beyond the stated observation windows. Archived their outputs here and corrected both scripts. The largest rate errors stayed the same. Final offset columns now refer to 2300 and 1150 respectively.

Using the R1820 and R1821 saved CPU data, check.py reconstructs the angles with atan2 and directly enumerates all intervals of length at least 32 over 630–1150. The coupled peak falls from 965.85685 to 240.94704 ppm. Uncoupled peaks are 12007.20510 and 12073.70941 ppm. The largest reversal errors are 0.57794% and 0.57882% across sites and signs. This independently checks the calculation on the original simulations. Full-duration GPU results remain a separate test.
