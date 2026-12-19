# Predicting the charge trace at new angles

All 384 target traces stayed within 5% of their respective peak magnitudes at every integration step through time 100. The worst error was 0.0677%. Keeping the phase fixed passed 167 targets. Omitting the higher-order phase-independent term passed 373. Thus most of the gain for the full trace comes from predicting the phase. The additional term matters more when examining the phase average separately.

The four new angles were excluded from calibration. Four amplitudes, three harmonic gaps, four cycle sizes and two step sizes are included. Each size, gap and step used two calibration amplitudes with four angles each. The model uses the full time-dependent calibration traces. These are deterministic tests of transfer across launches. They establish neither prediction at future times nor continuum convergence.

Section 3 of the article can keep its simple one-wave explanation. The important qualification for multiple waves is that one measured slope may reflect several powers. Their phase dependence can be predicted from signed harmonic counts. Section 11 asks whether the same field can support multiple properties. The [next experiment](../../round1278/clock/report.md) measures charge directly on an existing arithmetic clock.

[Prediction and controls](protocol.md) · Results (`snapshot.txt`) · All targets (`summary.csv`)
