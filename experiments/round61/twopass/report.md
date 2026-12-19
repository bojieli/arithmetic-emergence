# Can a moving wave accept a replacement answer?

At the prescribed +42 observation, the first answer and the replacement both decoded correctly in isolation for all four inputs. **The replacement failed in all four when we wrote it into a packet already carrying the first answer.** The old product resurfaced in two cases. The detector returned zero in the other two.

## Two writes on a continuous trajectory

We launched the R52 neutral packet along W with speed parameter 0.35 on a periodic 150 × 150 × 300 spatial grid with five labels per position. At laboratory time 60 the first source added a cosine of the counter minus b times the Y coordinate. Two 0.2-unit steps later, the second source added a cosine of a times the X coordinate plus phase setting j. Arguments use units of 2π/5. Both perturbations have amplitude 0.01 and a Gaussian spatial envelope truncated at radius ten about the independently propagated neutral center. Each addition affects only the current field slice.

The first write used b=1 and a=1,2,3,4, giving the answers 1,2,3,4 modulo five. After 42 more time units we measured the original answer and immediately began the next operation. The second write used b=−1 and unchanged a, giving targets 4,3,2,1. It used the same pair of time steps and source shapes at the updated neutral center. The field was allowed to evolve continuously between and after these additions.

Each scan setting j=0 through 4 follows its own trajectory, with j held fixed across both writes. At one observation time the detector extracts the first counter cosine harmonic at every position of the radius-five moving disk on y=0, then its first Fourier coefficient Dᵢ across j. It sums Dᵢ² over positions and takes the nearest fifth-root phase divided by two modulo five. The rejection threshold is 10⁻²⁴ in magnitude of the sum. The detector sees neither the previous reading nor any subtracted old or solitary field. The five scans and an independent moving reference remain necessary external resources. This is an instantaneous readout of a prepared ensemble.

## The failure has a time dependence

The first readout before the second operation was correct in all four cases. At +36 after the second a input the answers were 4,0,0,1, giving two new products. At +42 and +48 the readings were 1,0,0,4. The first answer alone persisted in all four cases at all three observations. The second alone also decoded correctly in all 12 observations. Repeating the same answer on the carrier preserved it every time.

Two secondary interventions kept the opposite target. One reversed a instead of b. The other changed the sign of the second a-pattern by a π shift. Both gave two of four correct at +36 and zero at +42 and +48. There was no switch to the better of multiple observation times.

At +42 the moving ball held 67.5% of the measured projected volume intensity for the two stale readings and 41.1% for the two zero readings. Each blank held less than 0.004% of its corresponding total there. The blank nevertheless returned the new answer in four of four cases at +36 before failing in all four at +42. This spatial measure combines projected contributions from both writes and does not attribute the local field to the new answer.

## Why the conflict can survive the arithmetic readout

We compared the two-write signal after the fact with an artificial sum of the separately measured complex pixel vectors. These separate trajectories played no part in decoding the combined launch. The artificial sum gave the same classifications as the measured two-write result in all 12 carrier cases. Even adding their two squared statistics without the cross term predicted those classifications. The relative Euclidean discrepancies between the two-write field and the sum of separate fields were 18–30%, so the dynamics were measurably nonlinear. At +42 the old standalone response had 1.02–1.26 times the norm of the new one.

For a product k and its negative, ideal contributions of equal magnitude have doubled phases ±4πk/5. Their sum is real. For k=2 and 3 its real part is positive, so their combination gives the zero class. This illustrates one mechanism for a false zero. A reader that removes spatial sign cancellation can still mix two answers.

These are four prescribed nonzero message transitions, including phase-conjugate partners, on a single geometry. Their outcome does not imply that every writing strategy fails or that no information about the second input is present.

## Replication

The first-write test reproduced the archived W (1,1) pixels and powers within 1.06 × 10⁻¹⁵. The no-input projection before the second intervention was below 10⁻³². Run python3 run.py and python3 mixing.py with the R60/orientation prevalidation file available. The files results.json and mixing.json contain all scores and diagnostics. Each binary block comprises an ASCII line with blank flag, a, operation mode, tick, four coordinates and ten measurements, followed by 51 × 51 pairs of little-endian doubles. The mode ordering is in run.py. To regenerate simulations on the authorized CUDA host run python3 generate.py, sh launch.sh 1 and sh launch.sh 0, in order. The scripts use cloudml GPU 0.
