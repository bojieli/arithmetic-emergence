# Can clock readings predict relative acceleration?

This retrospective check uses the seven [R769](../../round769/distances/report.md) trajectories and one isolated clock per mesh. Let S be the average fractional slowdown of the two clocks relative to the isolated clock. For each adjacent interval compare the arithmetic mean of the two closure accelerations to −2c² ΔS/ΔD. The factor two accounts for both bodies moving. This uses the common effective c but no Q or fitted distance exponent.

At h=.04, R36, 560–760 the six ratios using initial D are .978, .990, 1.005, 1.019, 1.026, 1.033. Using mean measured separation gives 1.009, 1.013, 1.024, 1.034, 1.038, 1.043. The corresponding maximum errors at h=.08 are 12.9% and 14.0%. Later windows and different apertures retain a systematic trend on the finer grid. [Analysis](compare.py) and values (`results.log`).

Neighboring runs change both the source history and the receiver trajectory. This difference across simulations only approximates a spatial derivative at a fixed time. Kinematic dilation, a finite interval between samples, and centroid bias all enter. For a pure inverse distance law, even ideal endpoint averaging overstates the secant prediction by (ΔD)²/(2D₁D₂), at most .46% here. Agreement to a few percent supports a shared scalar explanation. The trend remains unresolved.
