# R1245 | Why one of the two rotations reverses

The central carrier gives the two standing components of the ordinary carrier different frequencies. It can therefore convert forward rotation into reverse rotation. The predicted sign and scale match the Gaussian run. An independent test replacing the internal eigenvectors while keeping all 25 eigenvalues reduces the largest smoothed reverse fraction from **70.68% to 0.234%**. This supports the mode-coupling explanation. It does not identify the original group uniquely.

## Measured reversal

Take the [R1242](../../round1242/binding/branch.md) trace at radius .5, h=.5, dt=.125 through time 3072. If c and s are the real projections on cos(2πx/5) and sin(2πx/5), construct C=c+iċ/m₀, S=−i(s+iṡ/m₀). Forward rotation gives C≈S. Demodulate both by exp(.39it) and take a centered 65-sample mean at .5 cadence. This is a retrospective diagnostic. The lag is −arg(C/S), unwrapped. The reverse fraction is |C−S|²/[2(|C|²+|S|²)]. It is a local projection statistic, distinct from total energy transfer. Raw instantaneous values in diagnostics.csv (`diagnostics.csv`) agree with R1242.

|Launch|Peak raw reverse|Peak smoothed reverse|First smoothed half|Final lag|Final reverse|
|---|---:|---:|---:|---:|---:|
|Gaussian|.76398|.70676|1973.5|−2.240|.702|
|R1240 ground|.48679|.44726|None|−1.329|.447|

At radius 12 the final lags are −2.286 and −1.291 radians respectively. The smoothed Gaussian half crossing is 1968.0 at h=1 and 1968.5 after halving that timestep. Amplitude troughs and initial raw phase failure in R1242 precede the smoothed half crossing. These are different events.

## Prediction and failure

The primary forecast (`frozen.log`) integrates quadratic responses on the initial mean potential with unaltered launch frequencies, keeping both envelopes fixed. R1242's overall reversal fractions and first raw failures were already known. The prediction was frozen (`forecast.sha256`) before extracting the standing-mode lags. It predicts negative cosine-minus-sine frequency splitting −.00097061 for the Gaussian and −.00121584 for ground. With equal-amplitude standing modes the first half crossing occurs at π/(2|splitting|). This gives 1618 and 1292 respectively. It is early by 18% for Gaussian and **incorrectly predicts a ground crossing**. Ground starts narrower and relaxes. Also the nonlinear shift of the ordinary rotation itself becomes important as the reverse branch grows.

A subsequent two-amplitude calculation includes this self-interaction with no adjusted parameters. It gives a Gaussian crossing at 1829.5, 7.3% early, and no ground crossing. It still overestimates late Gaussian conversion and misses the ground lag. The table gives RMS errors against the entire observed smoothed reverse fraction, and the predicted fraction at 3072.

|Approximation|Gaussian RMS|Gaussian final|Ground RMS|Ground final|
|---|---:|---:|---:|---:|
|Local algebraic elimination|.181|.996|.079|.633|
|Frozen radial splitting|.176|.994|.445|.915|
|Plus ordinary self-interaction|.105|.924|.109|.476|
|Plus measured envelopes|.108|.936|.077|.278|
|Measured envelopes and frequencies|.044|.649|.047|.353|

The last two rows use evolving profiles from additional h=1 runs. The last uses R1242's positive-branch mean frequencies, .38525887 and .33514368 for Gaussian, .39433022 and .34228347 for ground. This is explanatory reconstruction. It predicts a Gaussian half crossing at 2300, later than observed despite its smaller RMS error. Full scores (`score.csv`) · Coefficients (`coefficients.csv`) · [Derivation](methods.md)

## Isospectral control

The arithmetic central mode ψ=v(x) exp(2πiz/5) has an intensity varying with x. For a uniform transverse plane wave, ordinary x momentum is instead preserved by the product of this wave with its conjugate. The projected coupling into the opposite ordinary orientation must vanish at this order. The computed coefficient is below 10⁻¹².

We [registered](control.md) a direct nonlinear control before its runs. In each z momentum block replace the Harper eigenvectors by x plane waves, assigning the same eigenvalues in ascending order to x momenta 0,1,−1,2,−2 for z=1,2 and imposing conjugation for their negatives. Leave the z=0 block intact. This makes the matrix translationally invariant on the commuting label torus. Launch the same modal radial profiles, velocities and mean with the uniform transverse mode replacing ψ. All 25 eigenvalues agree to 6×10⁻¹⁶. The control is a positive semidefinite convolution with signed couplings, including a positive off-diagonal matrix element .03193. It need not be a positive-edge graph. Mode shapes, internal launch fields and nonlinear overlaps change, so this is a test of dependence on information beyond the spectrum. It cannot isolate a commutator alone.

|h=.5|Peak raw reverse|Peak smoothed reverse|Peak absolute lag|Min nonneutral fraction in 24|
|---|---:|---:|---:|---:|
|Arithmetic Gaussian|.76398|.70676|2.3235|.7731|
|Commuting Gaussian|.01061|.00234|.0928|.6745|
|Arithmetic ground|.48679|.44726|1.3295|.5324|
|Commuting ground|.00222|.00014|.0210|.4180|

The two commuting trials pass the registered .1-radian and .01 smoothed-fraction limits, with both raw phases monotonic and amplitudes above .36. The ground control fails half retention. The Gaussian comparison retains both modes and clears half retention for either operator. The commuting raw Gaussian reverse peak slightly exceeds .01. At h=1 and either dt=.25 or .125 the commuting Gaussian peak smoothed reverse remains below .00234. Fine energy drifts are below 2.5×10⁻⁷. A second control omitting the central carrier on the original graph at h=1 reduces peak reverse fractions to .00250 and .000032. Its minimum retention falls to .231 and .024, limiting its interpretation. Measurements (`measurements.csv`)

Run `bash replay.sh` here to check stored histories and recompute all comparisons. `SOLVE=1 bash replay.sh` builds C++ and fills in absent supplemental trials. R1242 branch histories and R1240 solver code are shared dependencies. Replay log (`replay.log`) · [Protocol](protocol.md)
