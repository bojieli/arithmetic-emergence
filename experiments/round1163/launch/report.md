# Which pairs of internal waves preserve the approximate symmetry best?

**Two waves can give different powers even on the same ring.** For 15 internal sites, adding the fifth mode to the first gives a linear fractional violation. Adding the sixth instead gives a quadratic one. The mode numbers determine which symmetry-breaking products can occur.

The [predictions](protocol.md) used the minimum number of injected waves needed to generate the four signed indices of a term whose total wraps around the cycle. Two powers are removed because the initial charge is quadratic. [R1162](../../round1162/winding/) studies the underlying counting problem. [R1160](../../round1160/cycles/report.md) gives the radial dynamics, charge definition and torque method. The only changes here are the cycle sizes, amplitude divisors and which mode accompanies the first.

| N | Exponents in order of k from 1 to (N−1)/2 |
|---|---|
| 11 | 9, 4, 2, 2, 1 |
| 13 | 11, 5, 3, 2, 2, 1 |
| 15 | 13, 6, 3, 2, 1, 2, 1 |
| 17 | 15, 7, 4, 3, 2, 2, 2, 1 |
| 19 | 17, 8, 5, 4, 2, 2, 2, 2, 1 |

The k=1 column means only the first mode. The others use equal initial amplitudes in 1 and k. All 35 combinations agreed with their predictions at both time steps using A/512 and A/1024. The largest exponent discrepancy was .002421 at N=17 and k=7. For N=15, k=5 and 6 gave .999993 and 2.001440 at dt=.05. The former permits the cubic product 5+5+5=15. The latter requires an additional degree, for example the generated mode 3 from −6−6 modulo 15, followed by 6+6+3. Counting alone cannot guarantee a nonzero coefficient.

The refinement test (`refine.log`) repeats both the largest discrepancy and the highest power with strict floating-point operations at two spatial spacings and three time steps. At N=19 with only the first mode, halving dt from .05 changed the smallest peak by 3.36%, and halving it again changed the peak by another .88%. The measured exponent stayed within .00011 of 17. Spatial halving changed peaks by less than one part in a billion in these two cases. The very small inferred signals rely on explicitly summing symmetry-breaking terms. Absolute changes as small as 10⁻⁶⁹ cannot be resolved by direct subtraction in double precision. These results concern a prepared harmonic population at fixed early time. They give no such precision for arbitrarily perturbed states.

Run `sh replay.sh` then `sh refine.sh`. Raw results (`data.log`) · Scored powers (`score.log`). Scored columns are N, k, prediction, three successive measured exponents, final exponent at half step, final peak at original step and relative sensitivity to step halving.
