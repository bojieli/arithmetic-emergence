# How many successive products can distinct spatial frequencies separate?

The ideal receiver has m cyclic axial harmonics. Sender pair j occupies two distinct indices aⱼ and bⱼ, separate from all earlier indices. In a neutral quadratic readout each product with a complex conjugate contributes at a difference of frequencies. The observation is real, so k and −k represent conjugate components. We want a phase-bearing difference, excluding zero and m/2 for even m. At the read time of pair j require its difference to be unique up to sign among all pairs from slots 1 through j. Later slots do not enter yet.

**Under these assumptions the maximum number L of successive labels is floor((m+1)/4).**

## Upper bound

Let S contain the 2L occupied indices. At the final reading the target k occurs in precisely one ordered difference b−a. Its conjugate is a different index. Therefore S and S+k intersect at exactly one point. Their union contains 4L−1 points, so m≥4L−1.

## Construction

Number slots from zero. In slot j use −j and j+1 modulo m. By this time all occupied indices lie in the consecutive interval [−j,j+1]. Its endpoints are the unique pair at difference 2j+1. This length is strictly below m/2 whenever m≥4L−1, so no other pair realizes its conjugate. This attains the bound. Each earlier difference may become contaminated later. The bound assumes the previous answer has already been recorded.

For two slots the minimum is seven. At m=7 the assignment (0,1),(2,6) reverses the order of the final pair in the construction. The new difference is 4 and its conjugate is 3. Earlier or mixed differences are ±1 and ±2. The same argument applies to composite m. For m=5 the relaxed rule excluding only opposite-side interference allows (1,4),(2,0),(2,4) after (0,1). Every option has an unwanted same-side difference at the desired second frequency. Two reuse an input index. Same-side pulses may be too far apart to contribute appreciably.

The program enumerates all even-sized subsets for 3≤m≤17 by recursively removing a valid last pair. It finds 0, 0 and 21 valid four-index subsets for m=5,6 and 7. It also verifies explicit constructions through m=200. The result bounds one decoder architecture. Counter-rotating waves, higher-order interactions, spectral leakage, physically negligible interactions, multiple observations and access to other modes can all change the inference. In particular m counts axial frequencies, not necessarily internal counter values. The two coincide by design in the current lattice.

## What changes with one shared operand?

With a single input pulse at index zero and a sequence of other inputs at 1 through L, the jth desired absolute difference is j. At that moment the occupied set is [0,j]. Its extreme pair is the unique pair at difference j, provided 2j<m. Earlier products need distinct frequencies, so there are at most floor((m−1)/2) complex difference channels. This construction attains that bound. For m=5 the independent-pair capacity is one while two products can share a pulse in the ideal design. This is a smaller computational task. Every answer shares one factor, and the construction assumes that each later pulse can still encounter the earlier one while maintaining a measurable response. R170 directly tests that assumption.
