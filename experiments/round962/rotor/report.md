# R962 · A sharp cone from an aperiodic arithmetic walk

**A single deterministic rule at every group vertex gives the sharp speed .712768190 without recognizing a tour or synchronizing departures.** The rule is to count prior visits at the active vertex. Take Y when the binary digit sum of that count is even, X when it is odd. All counters start at zero. A newly discovered finite return structure allows the R949 energy argument to cover every frequency and launch location. The lower speed follows by a smooth-pulse construction that needs no periodicity. Independently perturbing the initial counters preserves the smooth-pulse result. It changes the return words, so the all-frequency proof has a narrower scope.

[Protocol](protocol.md). This construction uses the original H₅ arithmetic and the fixed 125-label stiffness table. It adds an oriented walker, one unbounded integer tally per group vertex, and writing successive positions as static offsets of the spatial bonds. The tally uses O(log visits) bits and need not know any other tally. Each axis runs independently. A separable medium copies one axial sequence across transverse coordinates. This **is** transverse coordination. The scalar equations themselves do not generate the stiffness or the walk. A bounded-state deterministic walker on the finite graph would necessarily become periodic.

## Rule and finite verification

Use left multiplication by the positive primitive generators X,Y of R734. At step m emit p, increment its counter after reading it, and move to Xp or Yp according to the rule. The emitted p assigns b(pg) to the bond of label g. The same label is compared at both endpoints. No special origin is detected. Any starting vertex gives a right translate of the same walk. The first four departures at a vertex are YXXY. In bits 1=Y, 0=X the stack t_j is the complemented Thue–Morse sequence. It satisfies

    t_{2j}=t_j,   t_{2j+1}=1−t_j,
    t_{4j+d}=t_j XOR parity(popcount(d)),   d=0,1,2,3.

Every neighboring pair starting at an even index is complementary. Hence no triple of equal digits occurs. The itinerary is aperiodic. If its positions were eventually periodic the sequence of departures at the repeatedly visited start would be eventually periodic too. The stack has no eventual period. An even period would halve by restricting to even indices. An odd period would force every late neighboring pair to be complementary and hence period two, contradicting the doubled equal digits across some pair boundaries.

The following counts are an analysis of the trajectory. They are never read by the generator. Just before visit number 4j to the starting vertex, numbering visits from zero, subtract 4j from each vertex's prior visit count. After startup the resulting deficit vector depends only on the two bits (t_{j−2},t_{j−1}). The computation [proof.py](proof.py) uses a finite prefix to furnish four candidate vectors. It checks the initial vector and proves closure by all six allowed transitions. Vectors have entries between −5 and 0. During the next four departures every counter read lies between 4j−8 and 4j+3. Thus the three bits shown determine every move. The code explicitly verifies the read range and resulting vector, so dependence on earlier digits has been eliminated.

| Triple | Spatial steps to next four-visit checkpoint |
|---|---:|
|001|520|
|010|500|
|011|480|
|100|480|
|101|500|
|110|520|

The pair 01 first used for the partition occurs after 1660 steps. Its next appearance is two, three or four bits later. Enumerating all returns under the no-triple condition gives the following exact words, where the bit string includes both endpoints.

| Bits | Spatial length | Visits per offset |
|---|---:|---:|
|0101|1000|8|
|01001|1500|12|
|01101|1500|12|
|011001|2000|16|

Visits are exactly equal because the deficit state has returned. The four spatial words share their last 446 offsets. Transition checks (`states.txt`). In particular, the table is a result of the individual stack dynamics. There is no instruction to run for these lengths or evaluate these bits jointly.

## High frequencies and startup

Use the scalar area criterion of [R942](../../round942/front/report.md). For each label a cut can be moved backward by any fixed amount within the common suffix. This cyclically rotates each block, even if its neighbors have different lengths. The offsets and the cuts are analysis devices, with no effect on the physical bonds. [cuts.py](cuts.py) selects one such cut per label from 0 to 440 in steps of 20 by a preliminary low-frequency scan. It uses the *same* cut across all four words at that label. This leaves the complete uniform occupation unchanged. Right-translating the starting vertex only permutes the label tests.

On these actual rotated words the full criterion is √det G(s) ≥ n/c, where G is the two-variable kinetic and elastic Gram matrix of R942, n is the segment length and c=1/√mean(1/b). The inequality is needed on 0≤s≤3. All 500 columns in allwords.txt (`allwords.txt`) pass adaptive tests (`check.log`). The preliminary scan does not supply the bound. R965 independently reconstructs the words (`../../round965/audit/walk.txt`) and certifies the determinant tests (`../../round965/audit/log.txt`), including the marked variant below. Its reconstruction also checks the shared suffix immediately before milestone 1660. Our own adaptive computation uses floating-point arithmetic with analytical between-node bounds.

The [R949 proof](../../round949/oblique/report.md) then applies on every two-sided shift limit. Indeed each finite window inherits a partition into complete words with at most two cut ends. Taking a subsequence of the partitions gives a bi-infinite partition since lengths are bounded. There is no need to match phases across axes. For high scaled frequency the constant-current inequality is applied separately on each longitudinal block and label. Transverse separation still holds on the infinite lattice by the spectral theorem for the two commuting bounded transverse operators at each label, even when they have no Bloch basis. For scaled frequency tending to zero use the bounded primitive of H/b−1 with H=c². It returns to zero at every block boundary.

The actual forward startup may also be retained. Join two independently grown half-lines pointing outward with a finite primitive bridge. Read the left sequence in its natural outward orientation during the transfer analysis. Reflection changes the current sign only. An arbitrary bounded number of leftover bonds has vanishing contribution to the limiting current. The following argument was supplied independently in R965.

* At scaled longitudinal frequency s≥δ>0, write the square-summable longitudinal channel as w with residual ρ. Its normalized current J obeys |ΔJ_j|≤|w_j ρ_j|/δ. The current tends to zero at spatial infinity, so sup |J|≤‖w‖₂‖ρ‖₂/δ. Summed over channels the contribution of any fixed number of exceptional bonds vanishes with the residual. Energy on that set can be discarded in the lower bound by positivity.
* At vanishing scaled frequency, set the primitive constant through the unmatched gap and integrate it on both arms. The norm of a site velocity v on each exceptional slice tends to zero since sup_j ‖v_j‖²≤2‖v‖‖Δ_i v‖, using transverse Hilbert norms. Thus the missing corrector term on the bounded gap has negligible pairing with a bounded energy state.

Consequently for every ε>0, and sufficiently small h, exterior energy norm beyond R in a unit direction is bounded by K exp(−κ[R−(c+ε)t]/h) times the initial norm for a half-space launch. This includes growing band indices and arbitrary orientations. [R956](../../round956/nonlinear/report.md) transfers the estimate to finite differences of nonlinear onsite histories with h times their maximum magnitude tending to zero, including bounded physical energy with a bounded anchor at infinity. No strict finite support holds at fixed spacing. No result here treats hρ tending to a positive constant.

## Independent counter changes and the lower speed

An independent discrepancy bound uses only the complementary pairs in each stack. It survives arbitrary nonnegative initial counts. On any contiguous walk segment of length m let r be its vector of visits. At each vertex the number of X exits is r/2 plus a discrepancy d of absolute value at most one, since all complete pairs cancel and at most two singletons remain. Let P be the stochastic transition matrix averaging X and Y, and Q the X permutation matrix minus the Y permutation matrix, using source rows. Then

    (I−Pᵀ) r = δ_start − δ_end + Qᵀd.

P is irreducible and doubly stochastic. On the zero-sum subspace invert I−Pᵀ using its pseudoinverse A. For any zero-mean row ℓ this gives

    |ℓ r| ≤ range(ℓ A) + ‖ℓ A Qᵀ‖₁.

The same formula for an arbitrary row bounds its action on r−m1/125. Numerical constants (`pert.txt`) are 11.067 for the largest absolute offset-count discrepancy and 168.157 for the sum of H/b(pg)−1 at any label. The finiteness follows analytically from the fixed graph. These are worst-case interval bounds, independent of how many counters were changed or their initial size.

This suffices to prove convergence for smooth launches directly. Let U solve the continuum equation U_tt=H ΔU−F(U) on a fixed time interval with bounded smooth derivatives, constant vacuum outside a bounded set. In each direction choose a bounded discrete primitive χ_i with forward increment H/b_i−1 on every label. Form

    U_app = U + h Σ_i χ_i ∂_i U,
    V_app = ∂_t U_app,
    E_i,app = H ∂_i U(x+h e_i/2) / √b_i.

The auxiliary edge field differs from the actual weighted gradient of U_app by O(h) in physical ℓ², by Taylor expansion with bounded χ. Its time derivative differs from the weighted gradient of V_app by O(h) for the same reason. Its weighted divergence has no microscopic coefficient left, and differs from H ΔU by O(h²). The force changes by O(h) on this bounded profile. Thus the first-order system with state (U,V,E) has residual O(h), including the nonlinear force. It is important to use the auxiliary edge field in this comparison. Applying a second difference directly to the O(h) gradient error need not be small.

Initialize the exact nonlinear lattice with U_app,V_app and the compatible actual gradient. On a bounded-amplitude bootstrap interval the local force is uniformly Lipschitz. The energy estimate for displacement, velocity and edge errors gives O_T(h) by Gronwall. To close the bootstrap, the actual displacement error gradient is O_T(h), since the auxiliary mismatch is O(h). The 3D discrete point estimate of R956 now gives O_T(√h) pointwise displacement error. This proves the convergence claim.

For sharpness take U a neutral smooth compact pulse on a constant vacuum, all labels equal, so F vanishes. A right-moving bump with a broad transverse cutoff carries positive kinetic energy at speed c in the central cylinder. This excludes every smaller uniform cap. The lower test works for every axial word with the stated discrepancy, every starting offset and every fixed launch direction. It uses prepared gradients. Arbitrary uncorrected lattice data can carry additional microscopic energy. The upper test for the equal-counter rule covers those too.

The pulse check (`pulse.txt`) uses a smooth axial bump of unit amplitude on vacuum one. Across nine startup and late windows the maximum ℓ² gradient mismatch fell from .9110 at h=1/64 to .02682 at 1/2048. The auxiliary flux evolution and acceleration residuals fell from 3.522 and 2.356 to .1073 and .07179. This tests local consistency, without evolving a full 3D packet.

**Scope of robustness.** In [single.py](single.py) one of 125 initial counters is raised by one. The same short-state transition test passed 104 of 125 trials and produced 104 different sets of transitions. Twenty others failed the proposed state test and one exceeded the search cutoff. Neither result demonstrates a faster sector. The unchanged all-frequency certificate cannot simply be reused. The discrepancy and smooth-pulse results require no exceptional set even for independent draws of all counters. A universal microscopic cap under those perturbations remains open.

## A variant with a marked vertex

A preliminary construction uses conventional alternating rotors everywhere except the starting vertex, where departures follow the binary digit rule. The first two pairs return after 30 and 230 steps. The two possible orderings in each pair give the same off-root state at each checkpoint. Subsequently either order gives a balanced 250-step return A or B, restoring the off-root state. Individual returns at the chosen cut fail the simple determinant test. This failure concerns the bound. It does not imply excess group speed. The root rule combines returns as AB or BA, and both 500-step segments pass all 125 column tests (`bound.log`). Here *any* arbitrary ordering of these two larger blocks works, including iid choices per group of four root departures. This version needs a marked root and adds a local four-departure constraint. It is a control for the more symmetric rule above.

## Replay

Use `sh replay.sh` for the finite-state, input reconstruction, perturbation and pulse checks. Use `SLOW=1 sh replay.sh` to repeat the original floating-point full-frequency tests. The script compares regenerated inputs bytewise to the four-word table (`allwords.txt`) and the marked variant (`words.txt`). The R965 arithmetic certificate is separate. All tests use local CPU.
