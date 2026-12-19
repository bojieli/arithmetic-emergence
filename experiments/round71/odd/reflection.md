# Reflection limits on single-channel separation

This supplementary result assumes a W carrier centered symmetrically in X and Y, a B pattern cos(2π(z−by)/5), and the cosine counter projection summed over a symmetric X aperture. The A pattern is independent of the counter. The receiver uses opposite-line differences in Y. Write D(b) for the vector of all these differences, retaining the separate W coordinates.

## One X parity can lose the product sign

The graph sends (x,y,z) to (x,y+1,z+x) on a forward Y step. The reflection (x,y,z) → (sₓx,sᵧy,sₓsᵧz) for signs sₓ,sᵧ preserves its undirected bonds, including their different weights. The onsite force is the same at every label. The dynamics therefore commute with each such reflection. The argument applies to arbitrary elapsed time, without linearization.

If A is even in X, choose (sₓ,sᵧ)=(−1,+1). This preserves A and the measurement, and changes b to −b. Hence D(−b)=D(b). Even a sign-sensitive function of these differences cannot distinguish the two inputs.

If A is odd in both X and Y, choose (sₓ,sᵧ)=(−1,−1). This preserves A, changes b to −b and exchanges the two Y lines, giving D(−b)=−D(b). A receiver insensitive to a common sign, including every quadratic pooling rule on these differences, returns the same result for either input.

For nonzero a and b modulo five the targets ab and −ab differ. Pairing b with −b at each a and observation time therefore allows at most 72 correct among 144 nonzero readings and 153 among all 225, for either pure parity under the specified receiver assumptions. No conclusion about arbitrary detectors follows. For example, access to unsummed X sites or to an independent phase reference changes the symmetry constraints.

## What goes wrong with mixed parity

The R71 primary input contains both X parities. Reflection no longer forces identical or opposite differences. Nevertheless, for the doubled complex statistic define S=(Im Q(b)+Im Q(−b))/2 and T=(Im Q(b)−Im Q(−b))/2. Two correct nonzero answers require opposite imaginary signs, hence |T|>|S| away from ties. Their order must also match the signs of the target doubled phases. Both tests are necessary and can fail even on large signals.

The 144 nonzero observations make 72 such pairs per preparation. The impulse produced opposite signs in 14 pairs and the correct order in 10. The matched input produced opposite signs in 28 and the correct order in 12. Each gave both answers correctly in just eight pairs. Mixing the parities permits the desired phase. It does not ensure that the sign-changing contribution dominates the common one.

## Numerical checks

The CPU program reflection.py verifies 450,000 edge identities on a reduced 10 × 25 × 10 periodic base with five counter labels. A short independent wave experiment at a=1 and b=±1 illustrates the two identities. The even-X difference mismatch was below 2.47 × 10⁻¹⁵. The odd-X and odd-Y sum mismatch was below 1.11 × 10⁻¹⁵. The mixed input broke both equalities by more than 0.0025. These checks illustrate the symmetry argument. The paired counts above come from the full R71 simulations.
