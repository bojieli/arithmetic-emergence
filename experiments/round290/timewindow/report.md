# Does longer observation compensate for the weakening of the counter signal?

Yes, but the answer depends on which waves are allowed. In the free magnetic rule, any three of the five labels determine the state after six exact observations. Under refinement, fixed precision imposes a stronger requirement. **For arbitrary free waves the sharp order of a uniformly stable observation window is d² ticks.** Since a tick lasts .2/d in physical units, that duration grows in physical time. For a bounded set of smooth waves in the exact-zero-mode convention, a fixed positive physical duration eventually suffices.

## Quantity measured

For each free trajectory divide the Euclidean norm of three observed labels over all positions and recorded times by the corresponding norm of all five labels. Let σ denote the smallest possible ratio over the two initial field levels. Small σ means that a full-field difference is difficult to detect. This comparison concerns trajectory norms, not the initial velocity or an instrument's power budget.

The proof in proof.md uses a spatial estimate from two successive nearest moves and an exact cancellation in the time sum. It gives a universal bound σ≥1/13062 once T≥510000000 d². The large constant is a sufficient analytic bound, far from an estimate of the best practical duration. Conversely, an explicit high-frequency input can make the observed fraction at most a constant times (T/d²)² when T/d² tends to zero. Thus no shorter asymptotic order guarantees a fixed positive fraction for arbitrary spatial modes. This is a statement about the free model and complete spatial observations of three labels.

## Numerical checks

The calculation uses Bloch blocks of 25 field entries. For each spatial eigenvector, orthonormalize its two independent time series over the observation window. These give an orthonormal basis of the full trajectories. Multiply their spatial components by the observation projection and take the smallest singular value. A second QR decomposition compresses the temporal matrix before forming this product. Over windows of at most 96 ticks the compressed and direct singular values differ by at most 1.24×10⁻¹⁶ in absolute value.

For observed labels 0,1,2 the following comparisons illustrate the separate regimes.

* Over six ticks, doubling d from 32 to 64 reduces σ by a factor near 16 in all five blocks. The smallest ratios are near 10⁻¹³ and are sensitive to floating-point error. The scaling also follows from the R288 two-hop estimate.
* Over 6d ticks, the generic smooth block changes from 4.867×10⁻⁶ to 4.870×10⁻⁶. At W momentum π/5 per site the ratio drops from 1.739×10⁻⁷ to 4.359×10⁻⁸. The ratio is nearly four times smaller on the finer grid.
* Over 6d² ticks the high-frequency ratio remains about .0001799 at both resolutions. A high-frequency mode in Y exhibits the same pattern. The two inequivalent choices of observed triples have the same trends. These are samples of specified blocks. The uniform claim comes from the analytical bound.

## Which smooth limit?

The four-update free checker gains are often treated as exactly reciprocal. The decimal constants in the source code give a product about 1−1.82×10⁻¹⁷ if interpreted as exact real inputs. The numerical comparison found identical ratios to working precision across d=1 through 64. The mathematical smooth-sector proof assumes the exact periodic zero mode. This distinction matters to a literal infinite-refinement claim and is kept separate in proof.md. Both conventions satisfy the unrestricted observation-window bounds.

Run sh replay.sh to check the rational inequalities and the stored singular values with Python 3. The optional sh run.sh regenerates the numerical arrays with NumPy on cloudml. The protocols list the exact phases.
