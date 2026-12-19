# Can an observer recognize a prime counter without seeing its size?

**Three measured overlaps suffice for an ideal cyclic counter with complete coherent access.** The detector receives no label, harmonic index or port dimension. It tests whether repeated propagation creates a third independent response. A prime counter gives two. A composite counter gives at least three.

## Measurement and scope

Let T shift the internal counter by one. Prepare an input with channels indexed by b. The block taking channel b to channel a applies the measured a-by-b loop T^(ab). Add the contributions coherently to give the output in channel a. Write M for this block operator, scaled by 1/√n for convenience. The classifier does not need this scale. A reciprocal port provides M*. Use an arbitrary complex probe x, with continuous random components to avoid accidentally missing a mode. Collect the three outputs

    y = Mx,     Ay,     A²y,      A = MM*.

The instrument normalizes each output separately and transmits the three pairwise complex inner products to the observer. The diagonal of their three-by-three Gram matrix is one. Its smallest eigenvalue is the score. The noiseless criterion is zero.

Unknown input and output bases may independently scramble all channels, mixing the counter and the operands. Padding the port with dark states hides even the ambient dimension. Under M → g V M U* for nonzero scalar g and isometries U,V, the three outputs transform by V with the same global phase and different positive scales, for the corresponding probe. Unitarily invariant random probes keep the same distribution of normalized overlaps.

The apparatus must build and sum over all channels, access adjoint propagation, and retain phase information. It knows how to route the labels. Only the observer is blind. This experiment is constructed from the rectangular transport response. It is not an autonomous observation of a new mode of the nonlinear lattice, an efficient primality algorithm or a derivation of the distribution of primes.

## Why the test works

Apply a counter Fourier transform in the proof only. The k sector is the normalized Fourier array of [R382](../../round382/lifts/report.md). With d=gcd(k,n) its Gram matrix has entries one if b−c is divisible by n/d and zero otherwise. Grouping by residue gives n/d identical d-by-d blocks of ones. The positive eigenvalue d has multiplicity n/d within that sector. The k=0 sector contributes n, while k=1 contributes one. The set of positive eigenvalues across all sectors is therefore **exactly the set of divisors of n**, up to one common scale.

For any polynomial f, the vector f(A)y multiplies each spectral component with eigenvalue d by f(d). A generic probe has a nonzero projection on every positive eigenspace and y has no component in the kernel. A nonzero polynomial of degree at most two can annihilate y precisely when there are at most two distinct positive eigenvalues. For n≥2 this proves the criterion. Extending the sequence until the first dependence would count distinct divisors in exact arithmetic.

## Tests and limitations

The classifier used a fixed numerical threshold 10⁻¹⁰. At counter sizes 2 through 24, explicit shifts obtained by repeated addition and dense independent random unitary matrices gave the same three overlaps as a fast transform, within 1.56×10⁻¹⁵. For 2 through 128 all ports had dimension 16,384. Three random probes and basis pairs at each size yielded 93/93 correct prime cases and 288/288 correct composite cases. The largest prime score was 1.24×10⁻¹⁵ and the smallest composite score was .001695. These are finite simulation checks of an exact algebraic fact.

After each forward and adjoint transit, we also added complex Gaussian noise rescaled to a fixed fraction of the noiseless signal norm. At 10⁻⁷ relative noise the same classifier stayed correct throughout. At 10⁻⁵ it recognized 51/93 prime trials, at 10⁻³ none. All composite trials remained correctly classified. The threshold matters.

Two exact counterexamples isolate the assumptions. Restrict a size-six input to harmonics 0, 1, 5 and the observer incorrectly reports prime. Replace cyclic arithmetic at size four with addition and multiplication in the field of four elements and the observer again reports prime. A field makes every nonzero multiplication invertible. This detector tests a spectral property of the presumed arithmetic law. The law itself cannot be identified from a positive verdict.

There is no uniform numerical gap for arbitrary probes. One can suppress the intermediate eigenspaces almost completely without removing them. Even typical random probes encounter an asymptotic difficulty for n=p². The eigenvalues 1,p,p² have multiplicities p³(p−1), p(p−1), 1. For complex Gaussian inputs the expected squared weights of Ay scale as p⁴, p⁵, p⁶ and those of A²y as p⁴, p⁷, p¹⁰. The component on the largest eigenvalue dominates both vectors in probability as p grows. They become nearly parallel, forcing the smallest eigenvalue toward zero.

Reproduce on cloudml with bash run.sh and bash follow.sh. The scripts use NumPy and produce the archived trial files. See protocol.md for the separation between initial and subsequent thresholds.

## Prospective noise check

After seeing the initial failure we set the threshold to 100 times squared relative noise. On previously unused sizes 129–256, one probe per size with a common dimension 65,536 and noise .001, the new rule correctly classified all 23 prime and 105 composite sizes. At .01 noise it recognized all primes and 101/105 composites. The change assumes a calibrated noise level and has no guarantee for arbitrarily large n.
