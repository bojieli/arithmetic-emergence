# How closely does a discrete five-state field conserve a continuous rotation charge?

**Over 8,000 time units the total charge stayed within .057% of its initial value in every tested launch.** The full five-state equations permit small violations. In a weak wave, halving the initial amplitude should reduce the fractional violation about eightfold. The measured factors approached eight on both graphs.

## Definition

Use the [R1145 fields](../../round1145/feedback/report.md) B, q and z for the uniform, first and second harmonics. Rotating q by θ and z by 2θ is an exact symmetry of the truncated potential. In the full system the same transformation is guaranteed only for multiples of 2π/5. The approximate charge is proportional to

    J = −∫ Im(q* q_t + 2 z* z_t) d³x.

This internal rotation charge is unrelated to an identification of electric charge. The first weight-five terms in the potential include q z² and q³ z with their conjugates. A shift by θ multiplies them by exp(5iθ). Because z starts at zero and is driven by q², both terms scale as the fifth power of a small launch amplitude A at fixed short time. Dividing the resulting torque by the initial charge, proportional to A², predicts a fractional variation of order A³. This argument is specific to the preparation. An independently excited second harmonic changes the counting.

## Short prediction

At W70, measure the largest absolute fractional change during the first 100 time units at dt=.05 and h=1. The [predeclared test](scaling.md) requires both final ratios on each graph within 5% of eight.

| Graph | A to A/2 | A/2 to A/4 | A/4 to A/8 | A/8 to A/16 |
|---|---:|---:|---:|---:|
| Original | 8.077 | 8.038 | 8.019 | 8.009 |
| Rescaled second carrier | 8.155 | 8.072 | 8.035 | 8.017 |

The smallest measured peak was 5.24 × 10⁻¹¹ of launch. The integrated torque reproduced this charge trajectory to within 9 × 10⁻¹⁵. The short and long domain runs at full amplitude agree on the first 100 units. These results (`scaling.log`) concern early weak excitation. A small fractional variation is not a bound valid for arbitrary time.

## Concentrated clocks

Evolve the exact five Fourier modes in real coordinates, recording the adjacent-time-level version of J on a radial grid through t=8000. The table gives the maximum over all steps in ppm of initial charge. Both end graphs are expressed in matched carrier units.

| Width | Original dt=.05 | Original dt=.025 | Second dt=.05 | Second dt=.025 |
|---|---:|---:|---:|---:|
| 60 | 24.768 | 24.780 | .525 | .525 |
| 70 | 176.873 | 176.572 | 3.774 | 3.772 |
| 80 | 568.701 | 568.299 | 14.226 | 14.220 |

The continuously symmetric truncation gave less than 10⁻⁷ ppm variation. Changing the launch phase to π/7 at W70 gave 178.191 and 3.733 ppm on the full equations. Total conservation is far tighter than local retention. At W80 on the original graph the fraction inside radius 100 varies from about 70% to 83% of the initial total between 2,000 and 8,000.

The W80 original run changed its final deviation from +12.96 ppm to −6.44 ppm between steps. In contrast, the last 2,001 sampled values averaged about 2.80 ppm higher than the first 2,000 at either step. The mean difference exceeds the step sensitivity, but this short comparison cannot distinguish a slow drift from a bounded oscillation. We find no basis here for a universal decay rate. [R457](../../round457/normalform/report.md) studied a related weighted charge in the earlier 25-component model with different mode assignments.

## Checks

The radial fourth-order spatial stencil is symmetric under the odd extension at the origin. In the adjacent-level product, summing the discrete torque cancels the spatial terms. The [initial diagnostic](repair.md) mixed physical and staggered units and shadowed the secondary-channel sum. The corrected program uses dt² in the accumulated torque and a distinct sum. Both versions were run and the total and enclosed charges cross-checked. The full data (`results.log`) include the torque discrepancy. The spatial grid was held fixed.

Run `sh replay.sh` in this directory. [Protocol](protocol.md) · [Corrected solver](fixed.cpp) · [Independent scoring](score.py).
