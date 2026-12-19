# A head-on encounter preserves much of each outgoing wave

## Matched propagation

The concentrated upper-band wave in [round 90](../../round90/persistence/report.md) changes shape and velocity even when propagated alone. The appropriate comparison for scattering therefore evolves the incoming packets separately until the same final time. We use the exact periodic nonlinear rule without a damping layer or any other intervention after launch. Each simulation also evolves one independent packet. Its reflected and counter-shifted image is an exact independent solution by symmetry. Superposing both independent solutions gives a reference field A. We compare this with the solution B obtained by superposing the initial data once and then evolving both together. A common checkerboard contribution is counted once.

The [protocol](protocol.md) fixes the wave number .16, launch width 9.5, axial centers ±50, amplitudes .2 or 70, and final time 512. The primary trials use 500×500×1200 spatial positions, each with five counters. The counter offset k of one launch changes the relative phase by 2πk/5. We measured k=0, 1 and 2 at both strengths. We repeated strong k=0 and 2 on 540×540×1440. The weak calibration for the larger replicas comes from the primary box. These deterministic comparisons probe sensitivity to the selected phase and volume. They are not independent statistical samples.

## Test and observation

At the two incoming and five outgoing observations, take two successive slices of the complex first harmonic in the separate moving cylinders of radius and half-length 19. For each outgoing side find the axial shift d between −10 and 10 units minimizing

    E(d)² = (‖A‖² + ‖B displaced by d‖² − 2|⟨A,B displaced by d⟩|) / ‖A‖².

The modulus allows an overall phase change. We also record the discrepancy before either adjustment and with only a phase adjustment. The normalized correlation is the modulus of the same inner product divided by the product of norms. Neither statistic alone tests projected action or velocity.

All three weak controls recover their independently propagated reference to within 0.00000082 in the phase-adjusted relative error at the observed outgoing times. For the strong equal-phase pair the central cylinder contains 93.33% of initial total counter contrast at peak overlap. At T=512 it contains just 0.045%. Measured against the independent solutions on each side at that same time, the outgoing cores retain 99.63% of the enclosed first-harmonic action. The ratio across all five strong runs and both sides ranges from 99.62% to 99.64%.

![Equal-phase collision and outgoing wave errors](collision.svg)

Across those runs the minimum outgoing two-slice correlation is .99120 and the largest relative error after allowing phase and position shifts is .13253. Both clear the prospective thresholds of .98 and .20. The equal-phase pair's final discrepancy before adjustment is .2074. It falls to .1279 after allowing a phase shift of −.1643 radians, and to .1224 with an additional fitted axial displacement of .4 units. Its inferred outgoing speed exceeds the independent reference's by 1.27% over the final 80 time units. The comparison uses positions quantized in .2-unit steps. In the two volume checks the largest change in minimum correlation or final enclosed-action ratio is below 0.0000055. All cases pass the finite recovery test.

## What this test leaves unresolved

The interaction produces a measurable phase difference and deformation. The final whole-volume first-harmonic action is 97.40% of launch for the equal-phase pair, while the independent single packet retains 97.89%. The raw whole-volume norm of the difference in counter contrasts' underlying mean-subtracted fields is 23.0% of the reference norm. The projected action is signed and does not measure conserved particle energy.

These results support approximate recovery in a selected head-on collision. Reflection and transmission of identical incoming waves lead to indistinguishable outcomes here. The test ends about 272 time units after impact. Its denominator includes the changing isolated packets, and [round 99](../../round99/long/report.md) shows substantial changes in a longer damped observation. This evidence cannot establish permanent self-localization, universal scattering or a conserved particle identity.

## Replay

Run sh replay.sh with Python 3 and shasum. It reads the archived GPU detector outputs, evaluates every tested position shift and reproduces the results and figure. For fresh acquisition, prepare.py uses the periodic source and cases of round 96. launch.py assumes cloudml GPU 0 with sufficient memory and skips acquired files.
