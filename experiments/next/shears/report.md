# A reversible product with global degree one

**Question.** Can a device write the product of two signed counts without its controller multiplying the input labels? Yes, using two fixed noncommuting maps, their inverses, and separate unary pulse records. This construction also distinguishes the topology of a whole process from the topology of one accessible output.

## Mechanism and proof

Use three coordinates (x,y,z) on the torus ℝ³/ℤ³, in turns. Define X to add y into x and Y to add z into y, leaving other coordinates unchanged. A negative pulse subtracts instead. For signed counts a,b execute the following blocks in chronological order.

|Action|First coordinate|Second coordinate|
|---|---|---|
|Start|x|y|
|Y repeated b times|x|y+bz|
|X repeated a times|x+a(y+bz)|y+bz|
|Reverse the Y block|x+a(y+bz)|y|
|Reverse the X block|x+abz|y|

Every step is mod 1. The controller needs $2(|a|+|b|)$ pulses. It concatenates and inverts separate input words without a multiplication instruction. The state updater in shears.py receives one letter at a time, with no integer operands or target. The product enters the exact and pointwise tests only as the external grading oracle. This is the classical elementary matrix commutator relation, a special case of the [Steinberg relations, Weibel, K-book III, §1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.III.pdf). No claim of mathematical priority is intended.

Writing the result as $C_p(x,y,z)=(x+pz,y,z)$ makes addition visible as composition, $C_p C_q=C_{p+q}$. The coefficient $p=ab$ is created by the commutator of noncentral transformations. All three families are invertible with determinant one. The full map acts trivially on top homology. On first homology the loop winding once in z maps to (ab,0,1). Project onto x to read the product. Thus a single scalar invariant of the full map can miss all the arithmetic in a lower-dimensional channel. The projected channel discards z, so this does not violate the degree bound for invertible maps.

**Cost and scope.** This is a reversible map on prepared coordinates, with externally supplied, reusable signed words, modular addition, calibrated axes and readout. The control order encodes the algorithm. No autonomous timing or physical torus actuator is demonstrated. A shear acts nontrivially on first homology, so it cannot itself be the finite-time map of a continuous evolution from the identity on the same torus. A physical implementation would need switching, extra variables, or discrete registers. The numerical experiment makes no assumption that such an interface is supplied by electromagnetism.

## Exact discrete experiment

The q-grid version uses x,y,z in units of one grid step and integer residues mod q. Initialize z=1, random x and y with seed 392. Read the centered final x displacement for each ordered pair from −16 to 16. In every trial both other coordinates returned exactly to their starting values. Swapping X and Y blocks before forming the commutator reversed the sign. Canceling each block directly or replacing Y by a commuting shear gave zero. These controls also passed for all pairs and q.

|Grid q|Correct modular result out of 1,089|Correct signed result out of 1,089|
|---:|---:|---:|
|17|1,089|145|
|67|1,089|421|
|257|1,089|901|
|521|1,089|1,089|

The centered interpretation is guaranteed when $q>2|ab|$. This is sufficient for signed reconstruction by this decoder. For inputs of magnitude at most B, choose an odd q above $2B^2$. The gate count alone hides the precision required to recover large products.

## Nonlinear distortion and a readout certificate

Replace X by addition of $f(y)=y+α\sin(2πy+φ)/(2π)$ and Y by addition of $g(z)=z+α\sin(2πz+ψ)/(2π)$. Subtract the same functions for inverse pulses. They are well-defined shears because both lifts gain one under a unit shift. The output lift is

$$
D(z)=x+a\big[f(y+b g(z))-f(y)\big].
$$

Even though an individual output can be badly distorted, $D(z+1)-D(z)=ab$ exactly. Sample z on an N-point circle, decode by summing adjacent principal differences of x in turns including the wrap, then round. If the added error per sample is bounded by σ turns, the sufficient condition

$$
|ab|(1+|α|)^2/N+2σ<1/2
$$

prevents a branch slip by the mean value theorem. Then sample errors telescope, giving the exact integer. A predeclared range B can replace $|ab|$ by $B^2$ for an input-independent certificate. This guarantee requires repeatable coherent shears along the loop, and the bounded noise refers to readout only.

For each row we used every ordered pair from −6 to 6 with random starting offsets and phase distortions (seed 63118). Random draws differ by row. The single-point decoder rounds N times the centered displacement at z=1/N, without noise. The winding decoder has independent uniform errors in [−σ,σ] each sample.

|N|α|σ|Single-point errors / 169|Winding errors / 169|Certified / 169|
|---:|---:|---:|---:|---:|---:|
|17|0|0|80|80|89|
|17|0.5|0|137|111|45|
|65|0.5|0.02|142|51|117|
|129|0.5|0.02|141|12|157|
|257|0.5|0.02|143|0|169|

No certified case failed. This is a trade between reading one prepared state and probing the whole response. A high-resolution loop needs repeated preparations rather than a single shot.

## An experimentally discriminating asymmetry

Use linear gates with independent additive zero-mean Gaussian error of standard deviation σ in grid steps on each updated coordinate. Let E and E′ sum the errors on the first and reverse Y blocks, U and U′ those on the two X blocks. Before reduction modulo q the output error is exactly $U+U'-aE'$. E cancels because the two X blocks see the same earlier Y error. Thus

$$
s^2=σ^2(2|a|+a^2|b|),\qquad
P(|\text{error}|<1/2)=\operatorname{erf}(1/(2\sqrt{2}s)).
$$

The probability is the additive Gaussian prediction before wrapping. Modulo q=521 the other successful intervals are more than 1,000 standard deviations away for these settings. The simulation uses σ=0.03, seed 909881, 10,000 trials per row, and exact initial coordinates (0,0,1). No parameters were fitted.

|a|b|Pulses|Predicted hit rate|Simulated hit rate|
|---:|---:|---:|---:|---:|
|1|16|34|99.99%|100.00%|
|2|8|20|99.45%|99.45%|
|4|4|16|95.05%|95.25%|
|8|2|20|83.51%|83.77%|
|16|1|34|67.39%|66.49%|

The equal-length reversed assignments produce identical arithmetic and a large measurable reliability difference. An experimental test should calibrate covariance per primitive before testing reversed pairs. Correlated drift, asymmetric axes and errors on z invalidate the independent-noise law. A 100% finite sample carries no claim of exact reliability. For each row, the probability that the measured hit fraction differs from its ideal independent Bernoulli rate by more than 0.025 is at most $2\exp(-2\times10000\times0.025^2)$ by Hoeffding's inequality. The union bound over five rows is below 0.000038. This is a simulation consistency check, not a confidence statement about real hardware.

Run python3 shears.py from this directory with Python 3.10+ and assertions enabled. The script regenerates results.json, including absolute errors, noise RMS and control outcomes.
