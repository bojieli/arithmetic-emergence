# A spherical measurement isolates the dipole at first order

With ρ the isolated k2 intensity and z times B(r) its first-order perturbation per impulse in wave units, the center iteration takes the form x_next = d + e x. Angular integration gives d = ∫r⁴ B W dr / (3∫r² ρ W dr) and e = −∫r³ ρ W′ dr / (3∫r² ρ W dr). The linear taper W is an average of sharp spheres. Six iterations from zero give d(1−e⁶)/(1−e). The angular projection onto z removes higher odd harmonics at this order. Apply the R943 demodulation and slope to the R946 fields using the same 480–680 window as R957.

At R36 the predicted slopes per impulse are 1.001149, 1.000594 and .999593 for W/M/P. The predicted range .156% compares with .158% and .164% observed. The low P outcome was known before design. For the other five records the normalized RMS error is .000182 versus .000733 for a unit response, passing the [threshold](protocol.md). At R28 and R42 the errors are .000191 and .000179. All five R36 differences have the same negative sign. The continuum forecast omits cylindrical sampling errors, finite-amplitude changes and grid mismatch. No exact species equality follows.

Check freeze.sha256 before running compare.py with the R408 environment. The original generation script run.sh regenerates the manifest alongside the predictions. Scores (`latest.log`).
