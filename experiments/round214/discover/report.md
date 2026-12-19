# Recovering the loop law from globally scrambled measurements

## Information available

The simulator permutes every state, including the counter index, before reporting the response to a series of one-tick launches. No field equation, dimensions, link strengths or modulus appear in the decoder. The observer controls every scalar, knows the label correspondence across resets and has a common clock. Its algorithm assumes a sparse positive response and looks specifically for a homogeneous rectangular geometry with a possible noncommuting plane. This is an informed reconstruction, not independent discovery of the model class.

## From responses to edges

For each of 24 random partitions, launch each of 32 disjoint groups at ±.01 separately. Subtract responses, divide by twice the launch magnitude and quantize to 10⁻⁶. Ignore sensors inside the group. This cancels the even response. For an outside sensor a positive value indicates a possible connection. A candidate survives if its group was positive or excluded in every partition. Estimate a coefficient by the median of trials in which that candidate is the only survivor in its group. Separate the weakest coefficients by the largest adjacent ratio. All seven graphs have signals 65 and 24028 in units of 10⁻⁶. Coincident fifth links produce 48057 in three of the main or control configurations and the single-counter control. These responses are specific to the chosen amplitude and rounding. A positive detection is not guaranteed with arbitrary noise.

## From edges to multiplication

Count unoriented unit squares incident on each edge. In the four uniform twisted cases two of the six links at each vertex belong to four squares each and the other four to two each. Removing the first pair leaves the plane. Among the remaining walks of length four, the endpoints reached in exactly four ways form cycles. Contract each cycle to a position. On the contracted graph two incident edges are opposite when their other endpoints share no second neighbor. This pairs edges. Choose a frame at one position, transport it by opposite edges and across squares, then check consistency on every edge. Lift the inferred directed steps uniquely to the original graph.

Read C by applying X, Y, inverse X, inverse Y. Verify that C commutes with every move. Interchanging adjacent moves accumulates the same C each time, so an a by b rectangle produces C raised to ab, including negative sides. Enumeration checks the result against the original simulator steps. Arbitrary axis orientation and counter units remain unidentifiable.

## Results

All 124,000 state adjacencies agree with the key. Each of four uniform cases recovers order five. Every start and every signed pair of sides from −8 through 8 gives 5,780,000 correct path comparisons per graph. These are algebraically dependent checks. In the two untwisted controls every edge participates in four squares and the detector reports no distinguished plane. The x² twist makes square counts nonuniform and is rejected. The initial compiler macro conflicted with an array identifier and was renamed before data acquisition.

Run python3 replay.py. Acquisition and inference share a directory, with answer keys read only by score.py. The process is inspectable and deterministic. It supplies no independent blinding or cryptographic timing guarantee.
