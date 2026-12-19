## Can the delay of the first return be predicted?

Two unseeded periodic volumes give almost identical central mean fields until radiation from the nearest periodic copies arrives. Their difference lets us time the first return. In a linear continuum approximation each of six neighbors contributes an eventual change −α/N where α=mA/(4π). Define the delay as the first crossing of the half-step −3α/N minus the vacuum time N. Evaluate the waveform around the first arrival as well as this one crossing. No measured time shift is used in generating the predictions.

A slowly varying scalar background changes the low-frequency neutral speed to c(s)√v(s)≈1+2s. Integrating this correction along a vacuum ray through the time-dependent leading field yields a first-order travel estimate. For a spherical source switched on at launch its large-box form is

    Δt ≈ 3α [1+log(N/(2R))−⟨log(ρ/R)⟩].

The average uses the initial density and equals −.22209 for this family. The factor three follows from the retarded field at the emitter and the nearly static field near the receiver. The numerical prediction uses the full retarded linear field and includes nearby images. See images.md, travel.md and delaylaw.md. No motion of the source profile is included.

After inspecting two exploratory cases, the six new volume pairs, forecasts and error measures were frozen in hold.sha256. At R16, N=270 and 300, measured delays were 19.52 and 20.43 lattice time units against 22.84 and 23.52 predicted. At R20, N=340 and 400, the delays were 15.27 and 15.45 against 18.31 and 19.15. At R28, N=390 and R40, N=460 they were 9.78 and 6.00 against 12.35 and 8.15. The larger reference boxes reached N=730. Before N−4.5R, absolute central differences never exceeded 1.12×10⁻⁷ in the six comparisons.

The first-order model reduced the RMS error of the six crossing times from 15.29 to 3.01 time units. A model with half the speed correction gave 6.19, and using the unexpanded inverse speed in the same straight-ray calculation gave 3.44. All six measured delays were smaller than the leading predictions. In the waveform comparison every first-order prediction improved over no delay. However, half the correction performed better at R28 and R40. The R40 predicted carrier phase difference also had 9.5% larger RMS error than the no-delay model. The broad pulse is sensitive to source dynamics, impedance and dispersion. The results support a delay on the predicted scale while leaving its physical decomposition and precise coefficient unresolved.
