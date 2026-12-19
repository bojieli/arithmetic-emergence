# How much of the transverse signal enters through the slab?

A signed beam on the charged background has a nonzero inward transverse momentum flux. About two thirds of the outgoing magnitude at refinement d=2 is accounted for by the pure neutral interaction inside the slab. Roughly one third enters at the lower face. A gate covering only the pulse at the upper face misses most of the interior interaction.

Use the R260 offset +16 and carrier k=1. The model evolves the two signs independently and includes their effect on the source. Take the difference of the two neutral solutions. Its equation has a known linear operator and a measured, inhomogeneous force. Contracting with the centered transverse derivative and summing by parts gives the exact balance of protocol.md,

    P(final)−P(initial) + exit−entry = interaction.

The temporal gain produces zero transverse sum by antisymmetry. All terms below use the integrated normal stress diagnostic as common denominator, scaled by 10⁶.

## What each term contributes

At d=2 and side 110 the full interval through pulse reception gives

    −.001219 − 0 − 2.236704 + .736140 ≈ −1.501783.

The pure neutral contribution is −1.501598 or 67.13% of the absolute exit signal. The remaining charged-density input is −.000186 and the stabilizer is below 6×10⁻¹¹ in these scaled units. The split is an accounting of explicit terms. The neutral background itself arose from the charged source. Fifth-neighbor links carry 99.81% of the exit flux in the measured scalar balance.

During the detector gate alone the interaction contributes −.384434, about 17.19% of the exit signal. At gate opening the interior momentum already equals −1.853462. Ignoring this initial term would give a large apparent deficit even with the correct microscopic force. At d=1 and side 120 the corresponding full interval gives an exit −2.405631 and a neutral term −1.702687, or 70.78%.

## Accuracy of the detector

At d=2 the gate exit −2.236704 is 95.02% of the local stress statistic −2.353901. At d=1 the two values are −2.406114 and −2.944497. The difference decreases with refinement while the side also changes. The gate centroids shift by −54.788 and −74.786 millionths respectively. Independently recorded d=1 angle and centroid agree with R260 to better than 3×10⁻¹³ relative. At d=2 reducing the side from 120 to 110 changes them by 3.36% and 1.19%. Source-off gate exit signals are below 7×10⁻¹⁴ relative. Relative closure in every active interval is better than 4.6×10⁻¹².

All declared checks pass. This balance concerns the difference of the neutral fields in two runs. The total momentum of the full charged-plus-neutral system and the exact normal stress of the interacting model are outside its scope.

Run sh replay.sh for scoring and python3 compare.py for the R260 comparison. The copied R260 primary measurements and comparison script are listed in discussion.sha256.
