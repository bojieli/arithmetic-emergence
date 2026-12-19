# How a balanced source can excite the spatial mean

Write the field with signed source strength q as

    u = σU + q v + q² σb + q³ z + O(q⁴),

where σ is the checkerboard sign and U is the undriven scalar orbit. Let D be the centered time difference divided by h². Let L be the spatial difference operator with nonpositive eigenvalues. The short-step weight .25 gives Lσ = −15σ. Each edge flips σ, so L(σb) = σ(−15b − Lb). The onsite force at s away from zero is −s + .1s log(s²), with its first three derivatives .1 log(s²) − .8, .2/s, −.2/s².

For c = .1 log(U²) − .8 and unit balanced signed drive J, the first two coefficient fields obey

    Dv = Lv + cv + J,
    Db = −Lb + (c − 15)b + .1 v² / U.

All perturbation coefficients start with zero in both initial slices. Spatial averaging eliminates L and the average of J. Therefore the mean of v is exactly zero. The cubic spatial mean Z = average(z) obeys

    DZ = cZ + .2 average(v b) / U − average(v³) / (30 U²).

The first nonlinear term is feedback through the second-order field. The second is the direct cubic response. With identical opposite companions and odd isometry R, v is odd under R, while b is even. Both cubic terms then average to zero. Unequal widths break that protection even when their integrated strengths still cancel.

We evolved v and b on the original N = 400 grid with the +.1% detuned launch. The solver logs U, c and both spatial moments before each update. Its forecast is fixed by those coefficients. The nonlinear comparison uses the odd part of the measured mean divided by q³. Our scope is finite time, sufficiently small drive and trajectories away from the log cutoff. The expansion does not predict the eventual saturation amplitude.

## Quantitative check

With source widths 1.60 and 1.52, the predicted RMS of Z across ticks 7,168–10,240 was 1.66664 × 10⁻⁶. For a 1.68 companion it was 1.58992 × 10⁻⁶. We compared the complete sampled time series with the [direct nonlinear study](../oddmean/report.md), using the RMS difference divided by the measured RMS.

* At q = 2 and 4 the largest relative discrepancy over the four unequal-width cases was .0243%. At q = 1 it was .140% or less.
* Omitting either cubic contribution increased the discrepancy to 48.7–51.3%. The two terms contribute almost equally under this preparation.
* At matched widths the predicted RMS was 1.45 × 10⁻²⁰. This is consistent with exact cancellation. The nonlinear matched-width residuals are much larger and this calculation does not predict their values.

All prospective checks passed. This solver uses separate coefficient trajectories without adjusting any amplitude to the nonlinear readings. Both solvers share the lattice, drive definition and convention for spatial differences.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. Inputs are moments.txt and the neighboring oddmean/400.log. Reconstruct the moments with `sh launch.sh` on cloudml GPU 2. Each line records companion width times 100, tick, U, c, average(v b), average(v³).
