# The choice of probe determines whether it feels a force

An external probe with a normalized Gaussian density g centered at R can be assigned potential −q Σ g u. A second probe uses −q Σ g u²/(2A), with A the initial sampled peak. The force at fixed R is the negative derivative with respect to R, evaluated with the probe absent from the evolution. For the linear detector its axial component is q Σ (x−R)g u for the unit width used here. We measured the analogous expression on the quadratic detector. The source signs, checkerboard signs and strengths ±1 and ±10 are independently varied on the N=800 grid. The law, time average and normalizations match R73 gradient. The sum extends six standard deviations with a fixed symmetric support at each sampled position.

For each sign of the checkerboard, each law and each amplitude we compared the force odd in the source strength to the predicted inward unit-charge value at radii 8–24 in steps of four. The maximum fractional discrepancy of the direct linear probe was .410% or less. The largest normalized odd force for the quadratic probe was below 2.1 × 10⁻¹¹. It can have small even-in-source terms. Complete reversal of the orbit and drive negated the linear force and preserved the quadratic one at every sample.

The probe charge, coupling and density are imposed. Reversing q reverses the measured force. This establishes the dependence of the response on the probe law. No freely evolving test body or gravitational mass is inferred.

Run python3 run.py. Each binary contains records for the two initial signs and strengths 1, −1, 10, −10. Within each record two arrays store the 40-tick averages of u and u²/(2A), ordered with x fastest on a 151 × 31 × 31 subvolume. Reflection supplies the negative y and z halves.
