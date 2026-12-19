# Multiplication with independent inputs and a fixed scalar output

The two senders prepare a sum of waves on both initial slices of the real dynamics in R285/source. The first input a sets a neutral grating and the second input b sets a winding of the field across the counter.

    u = .06 cos(2πax/m + φ) + .2 cos[2π(z+by)/m].

Each sender needs its own number and a shared orientation, period and preparation time. The receiver observes only the arithmetic mean over x,y,z once per tick. That measurement requires global access or a separate aggregation apparatus. It is not a single local probe. The mean is invariant under any permutation and under normalized translation averaging. No spatial Fourier transform is used to decode individual trials.

## Exact mechanism

Put s=q⁻¹ modulo m. Applying the R285/source relabeling to a b=0 input at phase φ−2πasb/m gives precisely the stated two-wave launch. Equivariance of the complete evolution and invariance of the receiver imply at all times

    mean(a,b,φ) = mean(a,0,φ−2πasb/m).

The two input frequencies interact in the nonlinear equation. With γ=0 the mean of a nonuniform grating and counter wave stays zero. For a=0 the grating is uniform and the product is always zero. No regime change, intermediate projection or assumed phase on the output is required. The identity alone does not guarantee enough signal to distinguish all phase shifts.

## Fixed phase and calibrated traces

For each geometry use φ=π/(2m) and separately collect b=0 traces with all nonzero grating frequencies a and all m phase shifts labeled by the corresponding output ℓ. Include the uniform a=0 template only at ℓ=0. Among templates for each answer choose the smallest maximum absolute discrepancy over 32 ticks. Withhold the two input labels during classification. This is an exhaustive calibration of a known finite family. We include b=0 repetitions and zero factors in the count. The source code generates calibration and trials in one sweep and scores disjoint records. Test labels are available for scoring.

All 1,053 main input pairs at orders 5,7,9,11 were classified correctly, including all 792 with a,b nonzero. The smallest margin over a different answer exceeded 4.45 × 10⁻⁹ absolute mean. For exact templates and independent of a noise distribution, perturbing the trial trace by less than half its margin in maximum norm preserves the decision. One fixed pseudorandom realization of bounded uniform errors at 10⁻¹⁰ and 10⁻⁸ preserved all answers. At 10⁻⁶ only 729 survived. These latter counts are examples, not probabilities or worst-case guarantees. We did not model timing, preparation or calibration errors.

For φ=0 the reflection (x,y,z)→(−x,−y,z) preserves the links and sends b to −b. Zero and nonzero products therefore behave differently. No nonzero product in the m=5 reflection control passed the required margin to every different answer. The same abstention occurred when the interaction, twist or either sender was disabled. Numerical forced guesses on tied records have no physical significance.

## A second detector with no library of answers

Vary only the grating phase through −2πj/m, j=0,…,m−1. For each time compute the first complex Fourier coefficient over the m **launches**. The above identity cyclically advances the sequence by ℓ. Dividing that coefficient by its separate b=0 counterpart therefore gives exp(2πiℓ/m). Round the angle to the nearest of m equally spaced directions. The timing rule uses only the tick of largest baseline first harmonic in the 32-sample window.

All 648 comparisons with a,b nonzero and q=1,2,−1 passed. The smallest baseline amplitude was 1.18 × 10⁻⁷ at order five and 1.62 × 10⁻⁸ across the whole test. The worst complex error was below 6.74 × 10⁻¹⁰. In the commuting m=5 control the largest first harmonic was below 4.3 × 10⁻¹⁷. This second method uses two sets of m launches and a known zero input. It is a follow-up to the template test. It trades the output library for extra preparations.

The matrices in R281/ambiguity show that a description in terms of ordinary translations combined with internal routing is possible. The observable constrains the whole evolution together with its fixed input and output operations. It cannot determine which part of that description an observer should regard as physical space.

Run sh replay.sh with C++17 and Python 3. Both launch series are reconstructed from the real update. The cycle driver reuses only the trial function from real.cpp.
