# Moving packets that resist dispersion over a fixed observation interval

## Prediction

[Round 87](../../round87/matter/report.md) found reduced spreading on the upper branch but no launch passed every confinement criterion. The next question is whether weaker diffraction helps. The relative linear spreading of an initially Gaussian packet with width s depends principally on T/s². Keeping that ratio nearly fixed while increasing s allows the nonlinear phase to accumulate over a longer time at the same amplitude.

Use the same tuned, unforced checkerboard with h=0.2, κ=0.20890894205034952 and five counter copies, and the same first-harmonic upper-band carrier with q=0.16 radians per site. The two new widths are 7.5 and 9.5. The corresponding observation durations are T=224 and 361.6. Grid sizes are 400×400×900 and 500×500×1000 visible positions respectively. The [protocol](protocol.md) fixes all 16 launches. The GPU code is identical to the implementation checked against the small independent CPU reference in round 87.

At each visible point we measure the sum of the ten squared pairwise differences among its five counter copies divided by five. This nonnegative weight M needs no reference simulation. It tests localization of the counter pattern. For each sample in the second half of the run, we require RMS width ratios below or equal to 1.25 in both directions, participation volume below twice launch, more than 70% of the weight inside a cylinder of radius and half-length 2s, total M between half and twice launch, and at least 70% of M in harmonic one. The center must travel in the predicted direction at least half the predicted distance. The larger final width ratio must improve by at least 20% relative to that family's weak-amplitude reference.

## Results

Eight of the sixteen trials passed all finite-duration gates. For launch width 7.5 these were amplitudes 70, 80 and 100. For width 9.5 they were 50, 60, 70, 80 and 100. The width 7.5 case with amplitude 60 retained over 89% of the counter signal in the moving cylinder and met the absolute width limits, yet missed the stipulated 20% improvement over its weak reference.

**Weak controls.** At amplitude 0.2 the wider packet's transverse and axial RMS widths grew by factors 1.539 and 1.315. The Gaussian curvature prediction gave 1.539 and 1.316. The analogous values for width 7.5 were 1.533 and 1.313 against predictions of 1.534 and 1.313. The relative spreading in the two controls was nearly identical by design.

**A strong moving case.** For width 9.5 and amplitude 70, the center moved −75.0 model units by T=361.6. Throughout the second half, the transverse width never exceeded 0.995 times launch, and the axial width stayed below 1.021 times launch. The moving cylinder retained at least 94.39% of M. The first harmonic accounted for at least 99.59% of M. Participation volume stayed below 0.718 times its initial value. At the last observation the local central harmonic was about 1.31 times its initial amplitude.

## Interpretation

The signed Hamiltonian excess relative to the unperturbed evolving checkerboard crossed zero in every trial. This quantity can vary in the discrete time update and has not been shown to define a positive conserved particle energy. The nonnegative counter pattern can remain concentrated even as this signed quantity changes substantially.

A preparation that passes these thresholds can still spread at later times. For example, with width 7.5 and amplitude 80, transverse growth progressed from 1.023 times launch by T=64 to 1.169 by T=224. Increasing duration and volume is necessary to distinguish long-lived focusing from a temporary reduction in dispersion.

Run sh replay.sh for the archived analysis. Run python3 prepare.py to rebuild the cases. Running python3 launch.py in a clean copy with no packet files requires SSH access to cloudml and CUDA GPU 0. The recorded fields use the layout given in round 87.
