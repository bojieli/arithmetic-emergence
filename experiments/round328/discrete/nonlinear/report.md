# Nonlinear transfer depends on preparation

Across the 85 grating representatives, the finite detector correctly accepted the target and rejected every tested alternative on the broad pure Gaussian at signed amplitudes ±.01 and at +.1, at all four tested resolutions. The same happened for a fixed spread across labels sharing one Gaussian. Changing the carrier or allowing labels to have different spatial or temporal preparations breaks this result. No noise is added.

## Detector and scope

The initial W envelope is a periodic width-12 Gaussian on side 120. The projected five-label law uses γ=.032 on the exact transverse period-five grating. Its W grid has 600d points at d=1,2,4,8. We retain all five labels every tick through time 32 at the launch site. There are 12 launch conditions for each of 85 representatives per resolution, 4080 direct simulations in total. No replication or independent statistical sampling is implied.

Fourier transform the five labels. Normalize each available channel by its own initial value. If neutral or both charged pairs lack an amplitude of at least 10% of the strongest channel, abstain. The R328 band-restricted time operators predict each target charged signal from the neutral channel. At eight readout times form the largest complex difference over available charged channels, allowing either shared assignment of the two nontrivial pairs and taking the smaller resulting peak. Accept scores up to 0.9τ, reject at or above 1.1τ and abstain between, with τ=0.0024648391614018814 fixed by earlier experiments. The maximum linear discrepancy against the independent predicted scores was below 1.28×10⁻¹². A nonlinear score measures departure from a linear consistency condition. These tests do not establish a nonlinear identity.

## Failure modes

At carrier 2.8 and amplitude .01 the nonlinear target passes. At d=1, among 84 alternatives 14 also pass, 7 abstain and 63 are rejected. At d=2,4,8 the corresponding counts are 29, 25 and 30. The linear controls have the same counts at the three finer resolutions. A well-matched target trace does not guarantee rejection of a different rule.

An equal distribution over the five labels has no charged channel. All 85 abstain. When 5% of the launch instead occupies an adjacent label with width 6, the target abstains at d=1 and is rejected at d=2,4,8. The 25% version rejects it at every resolution. Altering the predecessor on the initial label or a neighboring label also rejects the target. These failures reflect the preparation assumption even though the microscopic rule remains fixed.

In summary.txt the last three columns count accepted, abstaining and rejected alternatives, following the target decision and score. A target decision of 1 means accepted, 0 means abstention and −1 means rejected. The residual thresholds and recorded waveforms are provided to support independent scoring.

Run sh replay.sh with Python 3.12 or newer for full score reconstruction from raw receiver traces. Run python3 summary.py in the smaller scores archive for a check of the saved per-case decisions against analytic linear predictions. The small archive omits raw receiver traces. Neither replay contacts a remote machine.
