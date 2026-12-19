# Why a good average clock rate is insufficient

We tested the R134/clock broad polynomial pulse under the same revised interaction and γ=.25 that resolved the separate collision at the original threshold. The clock here consists of two freely propagating oscillations without the two incoming senders. These are distinct launches.

The maximum discrepancy of a fitted rate from the prediction based on a fitted common velocity was 0.800% across the four enhanced-coupling preparations. This passes the 1% test. However a clock should also give consistent elapsed time over a measured trajectory.

## Primary trajectory test failed

We used the position weighted by the sum of the two projected intensities. For a time increment h we attempted to compute

    Δτ = h √(1 − (ΔX / hc)²).

At h=.2, 13 of 240 intervals had |ΔX| greater than hc in each of 12 conditions, including zero coupling. The peak apparent speed reached 1.323c. The real square root was undefined. We neither discard nor clip these observations. A weighted center can move as intensity redistributes. This test provides no evidence for faster-than-light communication. It shows that this estimator cannot define a timelike path at this cadence.

## Coarser observations

At h=1 two invalid intervals remained. At h=2 all intervals became admissible, but accumulated times disagreed substantially. At h=4, using the complete measured rest phase history to infer elapsed time, the largest discrepancy as a fraction of predicted final time was 0.188% or less for zero and weak coupling. At γ=.25 and ε=1/8 the discrepancy was 0.282% for amplitude .1 and 1.673% for amplitude .25. The stronger launch therefore fails even this coarser 1% test. These comparisons depend on sampling and cannot replace the primary result. The next experiment will compare a center weighted by a conserved charge with this intensity estimator.

## Files
Run sh replay.sh. The original test.py had a module alias overwritten by a wildcard import. reproduce.py fixes the alias. The first path.py encountered an undefined square root. segments.py records invalid intervals explicitly and also computes the coarser diagnostic. path.log prints grid inverse scale, coupling and amplitude followed by five cadences. Valid entries give maximum percentage discrepancies with constant and age-dependent rest calibration. The original pre-run file hashes are retained.
