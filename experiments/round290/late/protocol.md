# Prospective late-time prediction without second-order preparation

R284 gives an exact infinite-volume result at fourth order in amplitude. R272 found that the corresponding unprepared signal is initially much smaller than on prepared states. Test the prediction that the missing second harmonic builds up a response on its long beat scale, without preparing any second-order modes.

## Ring and endpoint

Fix the three-dimensional neutral diagonal sector at n=32, full stencil and coupling .32. The soft wave has physical wave number near 1. A search over diagonal rings of length divisible by five with soft index 5 through 90 and mismatch in that physical wave number below .5% gave the lowest absolute four-wave mismatch on a 20,895-site ring at indices 12, 10,319 and −10,343, taking the smallest length among equal minima. This search used free dispersion only. The matching phases sum to within $4.3\times10^{-10}$ radians of one turn per period. The primary endpoint is the closest integer period to $\pi/|\theta(2q)-2\theta(q)|$ at the actual finite-ring soft wave number. This is the first positive zero of the sinc term in R284. Use all powers of two before this endpoint and 32 equally spaced fractions of it, rounded down.

## Hypotheses

Choose the incoming product phase for the largest positive prepared secular response. Hold the phase fixed for unprepared primary amplitudes $10^{-7}$ and twice that, with high-wave amplitudes one tenth of the soft input. Record the finite-ring prediction from the summed free transients and direct sign-cycled nonlinear measurements separately. No algebraic correction to measured Q is applied. Keep all generated modes and report uniform energy separately.

At the endpoint require the unprepared response to cross 80% of the predicted prepared response, given that the same ratio is below 10% near period 131072. Also require the greatest absolute prediction error across all sampled times below 10% of the predicted peak, correct sign at the endpoint, and a response ratio between 14 and 18 on doubling if both are resolved. Require absolute peaks above $10^{-10}$ of initial Q and above twenty times the phase-cycled free drift for resolution. Keep unresolved cases.

Nulls include changing the third phase to set the analytic finite-ring endpoint response to zero, and turning off the cubic coupling. For the phase null require endpoint below 10% of the primary prediction at the same amplitude and retain the earlier predicted transient. For the coupling null require raw relative drift below $10^{-8}$. Repeat with second-order preparation at the lower amplitude for a direct late-time ratio, and include a detuned high frequency with the same initial product phase as the primary. The detuned response should be below 10% of the primary at the endpoint. Keep this order to prioritize the primary measurements and nulls before the machine cutoff.

A preliminary implementation check before this design replays an earlier R272 trajectory through period 4096 on its original ring. It compared 168 samples of Q and uniform energy with no discrepancies. The new primary ring, amplitudes and late-time tests have not been observed. The cutoff may prevent completing some controls. A successful result would concern finite-time coherent transfer in a numerical model. No infinite-time stability or energy-conservation conclusion follows.
