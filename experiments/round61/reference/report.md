# A shared phase origin is a computational resource

Suppose a scan has a perfectly known direction but the first phase setting has an unknown offset j. In the periodic cell the entire translated response at fixed a has the form S(k+j+ab) as the observer advances k. If j is uniform modulo p, this history has the same distribution for every b, even with noiseless readings over many times. The phase-only channel is x=j+ab. Doubling and inverting the phase works at odd p if j is known. The algebra below analyzes the ideal additive phase observation before any extra sign ambiguity.

For fixed a, uniform b and unknown j the product is uniform on a subgroup of size p/gcd(a,p). The largest possible probability of a correct answer is gcd(a,p)/p. When p is prime and a is nonzero this equals 1/p. Including all a changes the average because zero is an unusually common answer. At p=5 even a receiver given a is correct at best 45 times in 125 equally probable cases. The statistic is a Bayes optimum for the stated prior. It cannot be extrapolated to other observables in a localized experiment.

A second transmission with a+1 reveals b by differencing, but the product is still ambiguous without knowing a. A further transmission with b+1 and original a also reveals a. These two differences give the receiver enough information to compute the result itself. A cleaner control transmits the known zero product with the same slot offset. Subtraction isolates the unknown product without recovering its operands. All comparisons were counted exactly for p=2 through 21 by run.py.

## Check on the localized wave records

We applied all five common slot shifts to the complex spatial-strip estimates from the two observed speeds in round 60. A receiver assuming the wrong labeling distribution, with no correction, was right on 225 of 1,125 cases for each speed. A control trajectory with both frequencies zero and the same unknown offset restored 1,125 of 1,125. Deliberate one-slot misalignment gave zero. Independent uniform reference offsets gave 1,125 of 5,625. Blanks showed exactly the same pattern. These are algebraic relabelings of recorded phase settings, not new simulated histories. They do not exclude algorithms using additional spatial structure, timing or waveform amplitudes.

Run python3 validation.py with the archived sibling round60/instant measurements. The analysis was designed after observing calibrated outcomes. Its value is to state precisely what information was preserved by that apparatus.
