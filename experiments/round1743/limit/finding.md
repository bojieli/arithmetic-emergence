# A limit on four local corrections

The best possible maximum elapsed error on the R1724 training set is 0.158945 at the core and 0.123630 at the sensor. Both exceed .05 even with no restrictions on rate or coefficient magnitude. The errors include each rhythm against incident elapsed time and their difference since 1204. This conclusion applies only to the fixed phase template plus linear corrections from power, polarization and their integrals.

For each site, nine signed errors suffice. Their nonnegative weights sum to one and cancel all eight coefficients. Their weighted average therefore lower bounds the largest absolute error for any coefficients. [Verification](verify.py) reconstructs the weights in exact rational arithmetic on the stored numerical rows (`certificate.json`). Simulation and feature extraction use floating point. The fitted upper and verified lower bounds agree to within 1e-7.

Each support label gives the zero-based record index, measurement, half-step index after 1204 and sign. Records are 4401 control, positive F, negative F, then controls 4404 through 4408. Measurements 0 and 1 compare rhythms with incident time and 2 compares the two rhythms. The witness uses only signed pulses on 4401 and the control on 4405.

Section 7 asks about agreement under disturbances. R1739 found little benefit from a constant frequency correction. R1742 improved some rates but increased the peak single-pulse sensor spread from 1.304 to 1.496. The next test should vary the memory model. A finite relaxation time gives recent motion more weight than distant history, unlike a cumulative integral. Test whether this reduces the lower bound before launching more calibration runs.
