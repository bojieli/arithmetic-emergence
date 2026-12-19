# R507 — Measuring the external field independently of the companion model

**The saved axial samples are insufficient at the required precision.** An incoming characteristic of a spherical average can instead remove outgoing self-radiation. R511 implements the test in a new replay of the R504 solver.

## Axial data

Read the archived mean of X−1 (the CUDA variable is a deviation) and spatial coordinates at t=800..1100 every 4 units plus the isolated initial mean. No other raw columns or archives were copied. For the phase comparison take times 900…1100 at that cadence, using the independently archived axial intensity centers, velocities and counter phases in R504/compact. No partner model enters this predictor. The first extraction subtracted one unnecessarily. Correcting that offset before interpreting the rescaled self-field was essential. The planned synthetic test was done after the failed extrapolation and before the spherical replay.

At each event form the even mean of the two axial measurements at displacements ±r. Subtract the isolated receiver signal. Trial variants include the static control at rest, the initial control rescaled by the inferred local amplitude and Lorentz contracted, and the similarly scaled evolving receiver. The evolving template samples time t(1+mean provisional deviation). This is an approximation. The provisional deviation comes from extrapolating the static subtraction through r⁴. Then extrapolate the corrected external estimate to r=0 using polynomials in r². Multiply by √(1−v²), integrate and compare to the clock phase difference relative to the isolated trace on the same grid. A follow-up uses a [1/1] rational function for the time-weighted even signal. It is flexible enough to model a single axial pole. Allowing additional 1/r terms tests sensitivity to imperfect self-field cancellation.

Examples below show the residual in ppm for j=0, h=2, dt=.1 at radii 56–90. Runs start at D=220.

| Receiver | Initial unscaled, degree 8 | Initial unscaled, rational | Evolving scaled, degree 8 | Evolving scaled, rational |
|---|---:|---:|---:|---:|
| AA left | 3.08 | −3.07 | 23.93 | 9.39 |
| AB left | .30 | −7.39 | 1.70 | −7.86 |
| AB right | 28.18 | 50.90 | 91.97 | 71.06 |

The co-rotating AB phase-dependent SD of the left residual at fixed evolving subtraction and degree 8 is 10.65 ppm. It is .39 for the right receiver. Those diagnostics are sensitive to extrapolation assumptions. In particular the alternative fit with a free 1/r coefficient and terms through r⁶ gives a mean residual −50.9 ppm on the left versus +12.5 ppm without that nuisance and degree 8. The predeclared 5 ppm robustness test fails. Output is useful for diagnosing the inverse problem. It does not establish the absolute external field near a clock.

## Incoming monopole estimator

At a fixed spatial center x₀ let m(t,r) be the spherical average of the neutral field deviation around x₀. In an annulus where the field is a free massless wave,

    r m(t,r) = F(t−r) + G(t+r).

All multipoles with ℓ>0 cancel in the exact average. An outgoing contribution to F from inside is arbitrary. An external field that extends regularly to the center in the absence of the receiver has monopole [G(t+r)−G(t−r)]/r. Thus the external field at (T,x₀) is

    C(T,r) = [(∂t + ∂r) (r m)] evaluated at (t,r)=(T−r,r) = 2G'(T).

The derivative is taken **before** substituting t=T−r. When differencing, move time and radius in the same direction. Hold the coordinate center fixed at x₀=x_clock(T) through all samples used for this event. A static 1/r self contribution cancels, and a constant background is retained. No self-field rescaling is needed. The result is the incoming field continued freely through the receiver. If its own scattered waves return from outside the shell they are included in the incoming field. It is not a decomposition by original source identity. Massive radiation and interaction terms in the annulus can break free continuation. Radius convergence and isolated controls matter.

More generally if □m gives a spherical source, use the convention (∂tt−Δ)m=S. Then dC/dr at fixed T equals −r S(T−r,r). Radius drift diagnoses nonlinear contamination on the past light cone. Finite-difference and angular errors can also contribute to drift.

character.py adds a regular static off-center field, a traveling plane wave, a static self monopole and a time-dependent outgoing wave. At 16 angular quadrature nodes and characteristic step .01 the maximum absolute error at the central event is 5.2×10⁻¹². With only the two axial directions the same estimator misses by .00627. This is a synthetic check of the continuum identity, not a guarantee of precision for the R504 fields.

## Replay

The compressed sample.npz is a snapshot. To regenerate from current archives use ssh cloudml2 'cd /public-tools/r504; python3 -' <fetch.py >new.npz. Additional runs can change available records. With ../../round408/clocks/.venv/bin/python run predict.py, pade.py, relative.py and character.py in this directory. Text outputs are pred.txt, pade.txt, relative.txt, character.txt respectively. pred.csv holds per-run extrapolations. R504 remote files were read only.
